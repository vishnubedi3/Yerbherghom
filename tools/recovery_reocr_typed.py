#!/usr/bin/env python3
"""Re-OCR the typed unresolved pages at 300 dpi and count the questions found.

Usage:
  python tools/recovery_reocr_typed.py --work WORK --out OUT [--limit N] [--dpi 300]

The triage step marks typed pages that need a fresh render: their 150 dpi text
was empty, or their text layer held only a header such as a class name. This
tool renders those PDF pages again at 300 dpi, runs RapidOCR on the render, and
applies the same question rules as tools/recovery_questions.py. The rules are
imported from that script, so the two tools cannot drift apart.

Each page result is appended as soon as it is measured, so a run that stops
can be started again and will skip the pages already done.

Input:  OUT/unresolved/triage.jsonl, OUT/pages/page_inventory.jsonl
        WORK/src/{needed1,needed2}/<file>
Output: OUT/recovery_reocr/text/<page_id>.txt
        OUT/recovery_reocr/results.jsonl
        OUT/recovery_reocr/summary.json

This measures how many pages now yield a question address. It does not measure
accuracy: no page here is transcribed or checked by a person.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recovery_questions import (  # noqa: E402  same rules, one source
    STRONG, WEAK_Q, WEAK_PAREN, ROMAN,
)

import pymupdf  # noqa: E402
from rapidocr_onnxruntime import RapidOCR  # noqa: E402

DEFAULT_EFFORT = "render_300dpi_and_reocr"


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def rules_for(text):
    """Return [(line, rule, printed_number)] using the recovery_questions order."""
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
    return found


def usability(text):
    import re
    tokens = re.findall(r"[A-Za-z]+", text)
    if not tokens:
        return 0.0
    return round(sum(1 for w in tokens if len(w) >= 3 and w.islower()) / len(tokens), 3)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--effort", default=DEFAULT_EFFORT)
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    work = os.path.abspath(args.work)
    out = os.path.abspath(args.out)
    src = os.path.join(os.path.dirname(work), "src")
    roots = {"N1": os.path.join(src, "needed1"), "N2": os.path.join(src, "needed2")}
    res_dir = os.path.join(out, "recovery_reocr")
    text_dir = os.path.join(res_dir, "text")
    os.makedirs(text_dir, exist_ok=True)
    results_path = os.path.join(res_dir, "results.jsonl")

    triage = load_jsonl(os.path.join(out, "unresolved", "triage.jsonl"))
    targets = [r for r in triage if r["effort"] == args.effort and r.get("page")]
    if not targets:
        print("no pages match effort %s" % args.effort, file=sys.stderr)
        return 1
    pages = {p["page_id"]: p for p in
             load_jsonl(os.path.join(out, "pages", "page_inventory.jsonl"))}
    done = {r["page_id"] for r in load_jsonl(results_path)}

    todo = [t for t in targets if t["page_id"] not in done]
    if args.limit:
        todo = todo[:args.limit]
    print("targets %d, already done %d, this run %d"
          % (len(targets), len(done), len(todo)), flush=True)

    engine = None
    doc_cache = {}
    started = time.time()
    for i, row in enumerate(todo, 1):
        page = pages.get(row["page_id"], {})
        path = os.path.join(roots[row["archive"]], row["file"])
        doc = doc_cache.get(path)
        if doc is None:
            doc = pymupdf.open(path)
            doc_cache[path] = doc
        t0 = time.time()
        pix = doc[page["page"] - 1].get_pixmap(dpi=args.dpi)
        image = pix.tobytes("png")
        if engine is None:
            engine = RapidOCR()
        ocr, _ = engine(image)
        lines = [{"text": t, "score": round(float(s), 4), "bbox": b}
                 for b, t, s in (ocr or [])]
        text = "\n".join(l["text"] for l in lines)
        found = rules_for(text)
        open(os.path.join(text_dir, row["page_id"] + ".txt"), "w",
             encoding="utf-8").write(text)
        record = {
            "page_id": row["page_id"], "archive": row["archive"], "file": row["file"],
            "page": page["page"], "dpi": args.dpi,
            "old_text_chars": row["text_chars"], "old_mean_ocr_score": row["mean_ocr_score"],
            "new_text_chars": len(text), "new_lines": len(lines),
            "new_mean_score": (round(sum(l["score"] for l in lines) / len(lines), 3)
                               if lines else None),
            "new_usability": usability(text),
            "question_candidates": len(found),
            "questions": [{"text": l[:200], "rule": r, "printed_number": n}
                          for l, r, n in found[:40]],
            "elapsed_s": round(time.time() - t0, 1),
            "verification": "unverified_rules_over_new_ocr",
        }
        with open(results_path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
        print("%2d/%d %s chars %d->%d questions %d (%.1fs)"
              % (i, len(todo), row["page_id"], row["text_chars"],
                 len(text), len(found), record["elapsed_s"]), flush=True)
    for doc in doc_cache.values():
        doc.close()

    rows = load_jsonl(results_path)
    summary = {
        "target_pages": len(targets),
        "pages_done": len(rows),
        "pages_with_questions": sum(1 for r in rows if r["question_candidates"]),
        "question_candidates": sum(r["question_candidates"] for r in rows),
        "pages_with_more_text": sum(1 for r in rows if r["new_text_chars"] > r["old_text_chars"]),
        "median_new_usability": median([r["new_usability"] for r in rows]),
        "elapsed_s": round(time.time() - started, 1),
        "dpi": args.dpi,
    }
    json.dump(summary, open(os.path.join(res_dir, "summary.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))
    return 0


def median(values):
    values = sorted(v for v in values if v is not None)
    if not values:
        return None
    mid = len(values) // 2
    if len(values) % 2:
        return values[mid]
    return round((values[mid - 1] + values[mid]) / 2, 3)


if __name__ == "__main__":
    sys.exit(main())
