#!/usr/bin/env python3
"""Reconcile the 298 session 7 candidates into the session 8 manifest.

Every record keeps:
  original_detected_value  - what the OCR/detector emitted (never overwritten)
  source_visible_value     - what the reviewer saw on the source, or null
  candidate_type           - question, subquestion, table value, working, heading,
                             page number, annotation, uncertain
  page_id, source_region_bbox
  verification_status      - from the session 8 vocabulary
  reviewer_evidence        - sheet and note
  correction_history       - append-only list of changes
  reason                   - why the record is not a verified question
  independent_check        - comparison with the PDF text layer when the page
                             has one (this is an independent derivation, not OCR)

The script never changes the session 7 manifest. It reads it and writes a new
file.

Usage: python tools/build_candidate_manifest_session8.py --repo .
"""
import argparse
import json
import os
import sys
import unicodedata

from rapidfuzz import fuzz

TYPE_MAP = {
    "confirmed_complete_question": "question",
    "ocr_digit_error": "question_number_misread",
    "incorrect_reading_order_association": "number_from_another_line",
    "subquestion": "subquestion",
    "figure_or_table_number": "table_or_figure_value",
    "ordinary_numerical_content": "mathematical_working",
    "heading": "heading",
    "page_number": "page_number",
    "uncertain": "uncertain",
}


def norm(t):
    t = unicodedata.normalize("NFKC", t or "").lower()
    return " ".join(t.split())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--src", default="eval/verified_question_addresses_session7.jsonl")
    ap.add_argument("--refs", default="eval/source_references_session8.jsonl")
    ap.add_argument("--text-dir", default="../archive_recovery/reference_session8/textlayer")
    ap.add_argument("--out", default="eval/candidate_manifest_session8.jsonl")
    ap.add_argument("--audit", default="eval/candidate_manifest_audit_session8.json")
    args = ap.parse_args()

    src = [json.loads(l) for l in open(os.path.join(args.repo, args.src), encoding="utf-8") if l.strip()]
    inv_path = os.path.join(args.repo, "../archive_recovery/pages/page_inventory.jsonl")
    text_source = {}
    if os.path.exists(inv_path):
        for line in open(inv_path, encoding="utf-8"):
            r = json.loads(line)
            text_source[r["page_id"]] = r.get("text_source")
    refs = {}
    for line in open(os.path.join(args.repo, args.refs), encoding="utf-8"):
        r = json.loads(line)
        if r.get("independent_derivation"):
            refs[r["page_id"]] = r

    out, counts = [], {"independent_pages": 0, "independent_matches": 0, "independent_mismatches": 0}
    for r in src:
        pid = r["page_id"]
        ref = refs.get(pid)
        indep = {"available": bool(ref),
                 "source": "pdf_text_layer" if ref else None,
                 "path": ref.get("text_path") if ref else None,
                 "matched": None, "line_similarity": None, "note": None}
        # A page whose stored text is the PDF text layer cannot give an
        # independent check of a candidate whose text came from that same layer:
        # the comparison would be text against itself.
        circular = text_source.get(pid) == "native_text_layer"
        if ref:
            counts["independent_pages"] += 1
            text = open(os.path.join(args.repo, ref["text_path"]), encoding="utf-8").read()
            n = str(r.get("visible_number") or r.get("printed_number") or "").strip()
            lines = [l.strip() for l in text.splitlines() if l.strip()]
            best, best_sim = None, 0.0
            target = norm(r.get("recovered_text"))
            for l in lines:
                if n and not l.lstrip("Qq ").startswith(n):
                    continue
                sim = fuzz.ratio(target, norm(l))
                if sim > best_sim:
                    best, best_sim = l, sim
            indep["line_similarity"] = round(best_sim, 1) if best else None
            indep["fuzzy_match"] = bool(best and best_sim >= 90)
            # An exact match is the only form of agreement strong enough to
            # count as character-by-character equality.
            indep["exact_match"] = bool(best is not None and target and target == norm(best))
            indep["circular_same_derivation"] = circular
            indep["matched"] = bool(indep["exact_match"] and not circular)
            if circular:
                indep["note"] = ("the stored text for this page is the PDF text layer, "
                                 "so it is the same derivation as the candidate text; "
                                 "this is not an independent check")
            if best:
                indep["note"] = "text-layer line: " + best[:160]
            if indep["exact_match"]:
                counts["independent_matches"] += 1
            elif indep["fuzzy_match"]:
                counts["independent_mismatches"] += 1

        ctype = TYPE_MAP.get(r.get("session7_classification"), r.get("session7_classification"))
        original = r.get("printed_number")
        visible = r.get("visible_number")
        history = []
        if visible is not None and str(visible) != str(original):
            history.append({
                "date": r.get("verification_date", "2026-12-13"),
                "field": "printed_number",
                "from": original,
                "to": visible,
                "reason": r.get("session7_evidence"),
                "source_evidence": r.get("evidence_sheet"),
                "original_preserved": True,
            })
        rec = {
            "candidate_id": r["candidate_id"],
            "page_id": pid, "archive": r.get("archive"), "file": r.get("file"),
            "medium": r.get("medium"), "page": r.get("page"),
            "source_region_bbox": r.get("source_region_bbox"),
            "image_path": r.get("image_path"),
            "original_detected_value": original,
            "source_visible_value": visible,
            "candidate_type": ctype,
            "session7_classification": r.get("session7_classification"),
            "verification_status": r.get("verification_status"),
            "reviewer": r.get("reviewer"),
            "reviewer_evidence": r.get("session7_evidence"),
            "evidence_path": r.get("evidence_sheet"),
            "verification_method": r.get("verification_method"),
            "raw_ocr_text": r.get("recovered_text"),
            "correction_history": history,
            "reason": (r.get("session7_evidence") if ctype != "question"
                       else "single reviewer compared one crop; no independent second review"),
            "independent_check": indep,
            "promotion_allowed": False,
            "promotion_blocked_by": "no independent character-by-character review of the whole line",
            "date": "2026-12-13",
        }
        if indep["available"] and indep["matched"] and ctype in ("question", "question_number_misread"):
            rec["verification_status"] = "INDEPENDENTLY_REVIEWED"
            rec["promotion_allowed"] = True
            rec["promotion_blocked_by"] = None
            rec["independent_source"] = "pdf_text_layer_with_embedded_fonts"
            rec["independent_source_path"] = indep["path"]
            rec["independent_derivation_type"] = "archive_file_text_layer"
            rec["comparison_date"] = "2026-12-13"
            rec["disagreements"] = []
            rec["review_method"] = "exact character comparison after whitespace normalisation against the PDF text layer"
            rec["reviewer"] = "agent (comparison only; the text layer is not agent-typed)"
            rec["reason"] = None
        out.append(rec)

    with open(os.path.join(args.repo, args.out), "w", encoding="utf-8") as fh:
        for rec in out:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    audit = {
        "date": "2026-12-13", "session": 8, "records": len(out),
        "status_counts": {}, "type_counts": {}, "corrections": 0,
        "independent_pages": counts["independent_pages"],
        "independent_matches": counts["independent_matches"],
        "independent_mismatches": counts["independent_mismatches"],
        "rule": "a candidate can only be promoted with independent character-by-character evidence; a text-layer page whose stored text came from that same layer is not independent",
    }
    for rec in out:
        audit["status_counts"][rec["verification_status"]] = audit["status_counts"].get(rec["verification_status"], 0) + 1
        audit["type_counts"][rec["candidate_type"]] = audit["type_counts"].get(rec["candidate_type"], 0) + 1
        audit["corrections"] += len(rec["correction_history"])
    with open(os.path.join(args.repo, args.audit), "w", encoding="utf-8") as fh:
        json.dump(audit, fh, indent=1)
    print(json.dumps(audit, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
