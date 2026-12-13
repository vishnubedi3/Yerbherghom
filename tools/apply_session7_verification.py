#!/usr/bin/env python3
"""Apply the session 7 visual verdicts to the candidate manifest.

Reads eval/verified_question_addresses_2026-12-13.jsonl and
eval/candidate_verdicts_session7.json, then writes
eval/verified_question_addresses_session7.jsonl.

Every record keeps the fields it had. New fields are added:
  session7_classification, visible_number, session7_evidence,
  verification_method, reviewer, verification_date, evidence_sheet.

The old manifest is never edited. A record is only promoted to
PARTIALLY_VERIFIED when the verdict file says so; no record becomes
VERIFIED_TRANSCRIPTION because one agent checked it.

Usage:
  python tools/apply_session7_verification.py --repo .
"""
import argparse
import json
import os
import sys

STATUSES = {
    "VERIFIED_TRANSCRIPTION", "OCR_CANDIDATE", "PARTIALLY_VERIFIED",
    "UNCERTAIN_TRANSCRIPTION", "PARTIALLY_LEGIBLE", "UNREADABLE",
    "RECONSTRUCTED_INTERPRETATION", "SUPPLEMENTARY_CONTENT",
    "DUPLICATE_SOURCE", "NOT_APPLICABLE",
}

CLASSES = {
    "confirmed_complete_question", "confirmed_incomplete_question",
    "question_with_missing_subparts", "subquestion", "answer_option",
    "heading", "page_number", "figure_or_table_number",
    "ordinary_numerical_content", "ocr_digit_error", "false_positive",
    "duplicate_occurrence", "incorrect_reading_order_association",
    "unreadable", "uncertain", "further_processing_required",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--manifest", default="eval/verified_question_addresses_2026-12-13.jsonl")
    ap.add_argument("--verdicts", default="eval/candidate_verdicts_session7.json")
    ap.add_argument("--sheets", default="eval/candidate_sheet_index_session7.json")
    ap.add_argument("--out", default="eval/verified_question_addresses_session7.jsonl")
    args = ap.parse_args()

    base = os.path.join(args.repo, args.manifest)
    rows = [json.loads(l) for l in open(base) if l.strip()]
    verdicts = json.load(open(os.path.join(args.repo, args.verdicts)))
    default = verdicts["default_verdict"]
    overrides = verdicts["overrides"]

    sheet_of = {}
    sheets_path = os.path.join(args.repo, args.sheets)
    if os.path.exists(sheets_path):
        idx = json.load(open(sheets_path))
        for s in idx["sheets"]:
            for cid in s["candidates"]:
                sheet_of[cid] = s["sheet"]

    out_rows = []
    for r in rows:
        v = overrides.get(r["candidate_id"])
        if v:
            cls, status, visible, note = v
        else:
            cls = default["candidate_classification"]
            status = default["verification_status"]
            visible = None
            note = default["note"]
        if cls not in CLASSES or status not in STATUSES:
            print("bad vocabulary for", r["candidate_id"], cls, status)
            return 2
        rec = dict(r)
        rec["session7_classification"] = cls
        rec["visible_number"] = visible
        rec["session7_evidence"] = note
        rec["verification_method"] = "source crop cut at source_region_bbox, visual check"
        rec["reviewer"] = "agent (single reviewer; not independent second-party review)"
        rec["verification_date"] = verdicts["date"]
        rec["evidence_sheet"] = sheet_of.get(r["candidate_id"])
        rec["verification_status"] = status
        out_rows.append(rec)

    dest = os.path.join(args.repo, args.out)
    with open(dest, "w") as fh:
        for rec in out_rows:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    from collections import Counter
    print("records:", len(out_rows))
    print("status:", dict(Counter(r["verification_status"] for r in out_rows)))
    print("class:", dict(Counter(r["session7_classification"] for r in out_rows)))
    print("wrote", dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
