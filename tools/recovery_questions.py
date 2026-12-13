#!/usr/bin/env python3
"""Re-derive question, sub-question and equation candidates from stored page text.

Usage:
  python tools/recovery_questions.py --out OUT

Input:  OUT/pages/page_inventory.jsonl and OUT/pages/text/<page_id>.txt
Output: OUT/questions/question_inventory.jsonl
        OUT/questions/subquestion_inventory.jsonl
        OUT/mathematics/equation_inventory.jsonl
        OUT/pages/question_coverage.json

This runs without the source PDFs, so improved rules can be applied to the
stored text without re-opening 95 PDFs. Every candidate stays marked
unverified: these are candidates, not approved transcriptions.
"""
import argparse
import json
import os
import re
import sys

STRONG = re.compile(r"^\s*(?:Q(?:uestion)?\.?\s*)?(\d{1,3})\s*[.)]\s*(\S.*)$")
WEAK_Q = re.compile(r"^\s*[Qq]\s*[.:)\-]?\s*(\d{1,3})\b[.:)]?\s*(.*)$")
WEAK_PAREN = re.compile(r"^\s*\((\d{1,2})\)\s*(\S.*)$")
ROMAN = re.compile(r"^\s*([ivx]{1,4})[.)]\s+(\S.*)$")
SUBQ = re.compile(r"^\s*\(([a-h])\)\s*(\S.*)$")
OPTION = re.compile(r"\(([a-d])\)\s")
# A number paired with its text by the reading-order step can lose the dot in
# OCR ("2 Why are tissues ..."). This rule is used only after the other three
# so it cannot take precedence over a punctuated number.
MERGED_NUMBER = re.compile(r"^(\d{1,2})\s+([A-Z][^\n]{3,})$")
MATH_HINT = re.compile(r"[=^_]|[₀-₉⁰-⁹]|\d\s*[/⁄]\s*\d|√|∑|∫|[α-ωΑ-Ω]|->|→")


def rules_for(text):
    """Return [(line, rule, printed_number)] using the rule order below."""
    found = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        strong = STRONG.match(line)
        if strong:
            found.append((line, "number_dot", strong.group(1)))
            continue
        weak_q = WEAK_Q.match(line)
        if weak_q:
            found.append((line, "q_prefix", weak_q.group(1)))
            continue
        weak_p = WEAK_PAREN.match(line)
        if weak_p:
            found.append((line, "paren_number", weak_p.group(1)))
            continue
        roman = ROMAN.match(line)
        if roman:
            found.append((line, "roman", roman.group(1)))
            continue
        merged = MERGED_NUMBER.match(line)
        if merged:
            found.append((line, "paired_number_space", merged.group(1)))
    return found


def usability(text):
    """Fraction of word tokens that look like ordinary lower-case words."""
    tokens = re.findall(r"[A-Za-z]+", text)
    if not tokens:
        return 0.0
    return round(sum(1 for w in tokens if len(w) >= 3 and w.islower()) / len(tokens), 3)


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def write_jsonl(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return len(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = os.path.abspath(args.out)

    pages = load_jsonl(os.path.join(out, "pages", "page_inventory.jsonl"))
    questions, subqs, equations = [], [], []
    coverage = []

    for page in pages:
        pid = page["page_id"]
        text_path = os.path.join(out, "pages", "text", pid + ".txt")
        text = ""
        if os.path.exists(text_path):
            text = open(text_path, encoding="utf-8").read()
        base = {
            "page_id": pid, "archive": page["archive"], "file": page["file"],
            "page": page["page"],
            "assignment_id": "A-%s-%s" % (page["archive"], page["sha256"][:12]),
        }
        current = None
        page_q = 0
        for idx, raw in enumerate(text.splitlines()):
            line = raw.strip()
            if not line:
                continue
            strong = STRONG.match(line)
            weak_q = WEAK_Q.match(line) if not strong else None
            weak_p = WEAK_PAREN.match(line) if not (strong or weak_q) else None
            roman = ROMAN.match(line) if not (strong or weak_q or weak_p) else None
            if strong or weak_q or weak_p or roman:
                if strong:
                    num, body, rule, conf = strong.group(1), strong.group(2), "number_dot", "strong"
                    wid = "Q-%s-%03d" % (pid, int(num))
                elif weak_q:
                    num = weak_q.group(1)
                    body = weak_q.group(2) or ""
                    rule, conf = "q_prefix", "weak"
                    wid = "Q-%s-w%03d" % (pid, int(num))
                elif weak_p:
                    num = weak_p.group(1)
                    body = weak_p.group(2)
                    rule, conf = "paren_number", "weak"
                    wid = "Q-%s-p%03d" % (pid, int(num))
                else:
                    num = roman.group(1)
                    body = roman.group(2)
                    rule, conf = "roman", "weak"
                    wid = "Q-%s-r%s" % (pid, num)
                existing = {q["question_id"] for q in questions}
                suffix = 1
                cand = wid
                while cand in existing:
                    suffix += 1
                    cand = "%s-(%d)" % (wid, suffix)
                current = {
                    "question_id": cand, "origin": rule, "confidence": conf,
                    **base, "printed_number": num, "line_index": idx,
                    "text": line[:400],
                    "subquestions": 0, "has_options": bool(OPTION.search(line)),
                    "verification": "unverified_%s_rule" % conf,
                }
                questions.append(current)
                page_q += 1
                continue
            if current is not None:
                s = SUBQ.match(line)
                if s:
                    current["subquestions"] += 1
                    subqs.append({
                        "subquestion_id": current["question_id"] + "-" + s.group(1),
                        "question_id": current["question_id"], "label": s.group(1),
                        "text": line[:300], "page_id": pid,
                        "verification": current["verification"],
                    })
            if MATH_HINT.search(line) and len(line) > 5:
                equations.append({
                    "equation_id": "E-%s-%04d" % (pid, idx), "page_id": pid,
                    "archive": page["archive"], "file": page["file"],
                    "page": page["page"], "line_index": idx, "text": line[:300],
                    "source": page["text_source"],
                    "verification": "unverified_heuristic",
                })

        tokens = re.findall(r"[A-Za-z]+", text)
        usable = (sum(1 for w in tokens if len(w) >= 3 and w.islower()) / len(tokens)
                  if tokens else 0.0)
        if page["text_source"] == "duplicate_of_earlier_photo":
            status, reason = "duplicate_record", "same_photo_stored_under_other_name"
        elif page_q:
            status, reason = "question_candidates_found", None
        elif page["text_chars"] == 0:
            status, reason = "no_text", "page_has_no_text_layer_and_no_ocr_output"
        elif usable < 0.45:
            status, reason = "text_unusable", "ocr_or_scan_text_not_interpretable"
        elif page["text_source"] == "native_text_layer" and usable >= 0.55:
            status, reason = "prose_page", "readable_text_without_question_numbering"
        else:
            status, reason = ("candidate_rules_did_not_match",
                              "text_present_needs_manual_question_review")
        coverage.append({"page_id": pid, "file": page["file"], "archive": page["archive"],
                         "page": page["page"], "text_source": page["text_source"],
                         "text_chars": page["text_chars"], "question_candidates": page_q,
                         "text_usability": round(usable, 3),
                         "status": status, "no_candidate_reason": reason})

    write_jsonl(os.path.join(out, "questions", "question_inventory.jsonl"), questions)
    write_jsonl(os.path.join(out, "questions", "subquestion_inventory.jsonl"), subqs)
    write_jsonl(os.path.join(out, "mathematics", "equation_inventory.jsonl"), equations)
    os.makedirs(os.path.join(out, "pages"), exist_ok=True)
    reasons = {}
    for c in coverage:
        reasons[c["status"]] = reasons.get(c["status"], 0) + 1
    json.dump({"pages": len(coverage),
               "with_candidates": sum(1 for c in coverage if c["question_candidates"]),
               "status_counts": reasons,
               "questions": len(questions), "subquestions": len(subqs),
               "equations": len(equations), "unresolved_pages": sum(
                   v for k, v in reasons.items()
                   if k in ("text_unusable", "candidate_rules_did_not_match"))},
              open(os.path.join(out, "pages", "question_coverage.json"), "w"), indent=1)
    json.dump(coverage, open(os.path.join(out, "pages", "page_coverage.json"),
                             "w"), indent=0)
    print(json.dumps({"questions": len(questions), "subquestions": len(subqs),
                      "equations": len(equations),
                      "pages_with_candidates": sum(1 for c in coverage
                                                   if c["question_candidates"])},
                     indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
