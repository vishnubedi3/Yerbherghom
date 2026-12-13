#!/usr/bin/env python3
"""Apply the 2026-12-13 manual page evidence to the candidate manifest.

The input manifest (`<out>/readorder/verified_addresses.jsonl`) is produced by
tools/recovery_verify_addresses.py from stored OCR output. This tool adds an
evidence field and a candidate classification to every record:

  * On the six pages inspected on 2026-12-13, a candidate that contradicts the
    visible numbering is classified as an OCR digit error, a false positive, a
    subpart label or a duplicate. The page image is the evidence.
  * Every other candidate stays "requires_further_processing", because no
    check has been made against its page.

No text is added and no number is changed. verification_status stays
OCR_CANDIDATE for every record.

Usage:
  python tools/apply_manual_evidence.py --out OUT --repo REPO [--write]
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EVIDENCE_DATE = "2026-12-13"
EVIDENCE_DOC = "eval/SUSPICIOUS_CANDIDATES_RESOLUTION_2026-12-13.md"


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="archive_recovery directory")
    ap.add_argument("--repo", required=True, help="repository worktree")
    ap.add_argument("--fixture", default="")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    out = os.path.abspath(args.out)
    repo = os.path.abspath(args.repo)
    fixture_path = args.fixture or os.path.join(
        repo, "eval", "fixtures", "readorder_regression_2026-12-13.json")
    fixture = json.load(open(fixture_path, encoding="utf-8"))
    pages = {p["page_id"]: p for p in fixture["pages"]}

    rows = load_jsonl(os.path.join(out, "readorder", "verified_addresses.jsonl"))
    if not rows:
        print("no candidate manifest", file=sys.stderr)
        return 1

    occurrences = {}
    counts = {}
    for r in rows:
        pid = r["page_id"]
        occ_key = (pid, str(r["printed_number"]))
        occurrences[occ_key] = occurrences.get(occ_key, 0) + 1
        page = pages.get(pid)
        classification = "requires_further_processing"
        reason = "no check against the source page has been made"
        if page:
            num = None
            try:
                num = int(r["printed_number"])
            except (TypeError, ValueError):
                num = None
            misreads = set(page.get("known_digit_misreads", []))
            allowed_dup = set(page.get("allowed_duplicates", []))
            if num in misreads:
                classification = "ocr_digit_error"
                reason = ("page shows %d-%d only; %s is an OCR misread of a "
                          "handwritten digit"
                          % (page["expected_numbers"][0],
                             page["expected_numbers"][-1], r["printed_number"]))
            elif num is not None and num not in set(page["expected_numbers"]):
                classification = "false_positive"
                reason = ("page shows %d-%d; %s is a false detection"
                          % (page["expected_numbers"][0],
                             page["expected_numbers"][-1], r["printed_number"]))
            elif num in allowed_dup and occurrences[occ_key] > 1:
                classification = "duplicate_occurrence"
                reason = ("second occurrence of %s; page evidence: a subpart "
                          "label or a repeat, not a new question" % r["printed_number"])
            else:
                classification = "requires_further_processing"
                reason = ("number is consistent with the visible numbering; "
                          "text still needs a check against the page")
        r["candidate_classification"] = classification
        r["classification_evidence"] = reason
        r["evidence_record"] = EVIDENCE_DOC if page else None
        r["evidence_date"] = EVIDENCE_DATE if page else None
        counts[classification] = counts.get(classification, 0) + 1

    out_path = os.path.join(repo, "eval",
                            "verified_question_addresses_2026-12-13.jsonl")
    if args.write:
        with open(out_path, "w", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        print("wrote %s (%d records)" % (os.path.relpath(out_path, repo), len(rows)))
    print(json.dumps({"total": len(rows), "by_classification": counts,
                      "pages_inspected": sorted(pages)}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
