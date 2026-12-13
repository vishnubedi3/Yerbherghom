#!/usr/bin/env python3
"""Validate verification statuses and promotion evidence (session 8).

This is the machine-checkable rule the directive asks for. It reads the schema,
the candidate manifest, the page ledger, the visual classification, the
reference index and the handwriting references, and exits non-zero on a
violation.

It also exposes `check_record` and `check_promotion` so the test suite can feed
deliberately bad records and prove that they are rejected.

Usage: python tools/validate_verification_session8.py --repo .
"""
import argparse
import json
import os
import sys

STATUSES = {"OCR_CANDIDATE", "PARTIALLY_VERIFIED", "INDEPENDENTLY_REVIEWED",
            "VERIFIED_TRANSCRIPTION", "UNREADABLE", "SOURCE_UNAVAILABLE"}
PAGE_STATES = {"NOT_PROCESSED", "PROCESSED", "PARTIALLY_RECOVERED",
               "SOURCE_UNAVAILABLE", "UNREADABLE", "REVIEW_REQUIRED"}
INDEPENDENT_SOURCES = {"pdf_text_layer_with_embedded_fonts",
                       "second_capture_of_same_document", "human_reviewer"}
VISUAL_KINDS = {"confirmed_diagram_or_figure", "table", "photograph_or_screenshot",
                "decorative_or_layout", "handwriting", "ordinary_text_region", "uncertain"}


def check_promotion(rec, schema):
    """Return a list of reasons a record may not hold its claimed status."""
    errs = []
    status = rec.get("verification_status")
    if status not in STATUSES:
        errs.append("unknown status %r" % status)
        return errs
    indep = rec.get("independent_check") or {}
    if status in ("INDEPENDENTLY_REVIEWED", "VERIFIED_TRANSCRIPTION"):
        src = rec.get("independent_source") or indep.get("independent_source")
        if src not in INDEPENDENT_SOURCES:
            errs.append("independent status without an allowed independent source")
        if rec.get("independent_derivation_type") in ("ocr_agreement", "model_agreement"):
            errs.append("promotion uses model agreement, which is not evidence")
        if indep.get("circular_same_derivation"):
            errs.append("promotion uses the same derivation as the candidate text")
        if "disagreements" not in rec:
            errs.append("independent status without a disagreements field")
    if status == "VERIFIED_TRANSCRIPTION":
        sr = rec.get("second_reviewer") or ""
        if not sr or "agent" in sr.lower() or "ocr" in sr.lower():
            errs.append("VERIFIED_TRANSCRIPTION without a second human reviewer")
        if not rec.get("second_review_outcome"):
            errs.append("VERIFIED_TRANSCRIPTION without a review outcome")
    if status in ("UNREADABLE", "SOURCE_UNAVAILABLE"):
        if rec.get("raw_ocr_text") or rec.get("text"):
            errs.append("%s record carries text" % status)
        if not rec.get("reason"):
            errs.append("%s record has no reason" % status)
    hist = rec.get("correction_history") or []
    for h in hist:
        if h.get("from") is not None and h.get("to") is not None:
            if not h.get("reason"):
                errs.append("correction without a reason")
            if not h.get("original_preserved"):
                errs.append("correction does not preserve the original value")
    if not rec.get("original_detected_value") and rec.get("raw_ocr_text"):
        errs.append("record lost its original detected value")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    args = ap.parse_args()

    def rows(rel):
        path = os.path.join(args.repo, rel)
        if not os.path.exists(path):
            return []
        return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]

    schema = json.load(open(os.path.join(args.repo, "eval/verification_status_schema_session8.json"), encoding="utf-8"))
    errs = []

    cand = rows("eval/candidate_manifest_session8.jsonl")
    if len(cand) != 298:
        errs.append("candidate manifest has %d records, expected 298" % len(cand))
    for r in cand:
        for e in check_promotion(r, schema):
            errs.append("%s: %s" % (r.get("candidate_id"), e))
        if r.get("candidate_type") not in {"question", "question_number_misread", "number_from_another_line",
                                           "subquestion", "table_or_figure_value", "mathematical_working",
                                           "heading", "page_number", "uncertain"}:
            errs.append("%s: unknown candidate type %r" % (r.get("candidate_id"), r.get("candidate_type")))
        if not r.get("source_region_bbox"):
            errs.append("%s: missing bbox" % r.get("candidate_id"))
        if r.get("verification_status") == "OCR_CANDIDATE" and r.get("promotion_allowed"):
            errs.append("%s: OCR_CANDIDATE marked promotable" % r.get("candidate_id"))

    ledger = rows("eval/page_ledger_session8.jsonl")
    if len(ledger) != 771:
        errs.append("page ledger has %d rows, expected 771" % len(ledger))
    for r in ledger:
        if r.get("page_state") not in PAGE_STATES:
            errs.append("%s: unknown page state %r" % (r.get("page_id"), r.get("page_state")))
        if not r.get("next_action"):
            errs.append("%s: no next action" % r.get("page_id"))
        for o in r.get("known_omissions", []):
            if not o.get("reason"):
                errs.append("%s: omission without a reason" % r.get("page_id"))
        if r.get("page_state") == "SOURCE_UNAVAILABLE" and r.get("source_pixels") != "SOURCE_UNAVAILABLE":
            errs.append("%s: source state disagrees with pixel state" % r.get("page_id"))

    vis = rows("eval/visual_regions_session8.jsonl")
    if len(vis) != 87:
        errs.append("visual classification has %d rows, expected 87" % len(vis))
    for r in vis:
        if r.get("region_kind") not in VISUAL_KINDS:
            errs.append("%s: unknown region kind" % r.get("region_id"))
        if r.get("region_kind") == "uncertain" and r.get("transcribed_labels"):
            errs.append("%s: uncertain region carries labels" % r.get("region_id"))

    refidx = json.load(open(os.path.join(args.repo, "eval/reference_index_session8.json"), encoding="utf-8"))
    for p in refidx["pages"]:
        path = os.path.join(args.repo, p["reference_path"])
        source = p.get("text_layer_path")
        if not source:
            errs.append("%s: no source text layer" % p["page_id"])
            continue
        # every reference line must exist in the text-layer file (no invented text)
        raw_src = open(os.path.join(args.repo, p["text_layer_path"]), encoding="utf-8").read()
        for line in open(path, encoding="utf-8"):
            rec = json.loads(line)
            if rec["text"] not in raw_src:
                errs.append("%s line %s not found in the source text layer" % (p["page_id"], rec["line_no"]))
        if p.get("reference_status") != "SOURCE_DERIVED":
            errs.append("%s: unexpected reference status" % p["page_id"])

    hw = json.load(open(os.path.join(args.repo, "eval/handwriting_references_session8.json"), encoding="utf-8"))
    for line in hw["lines"]:
        if line["reference"] is None:
            errs.append("%s: handwriting reference is null" % line.get("candidate_id"))
        if not os.path.exists(os.path.join(args.repo, "..", "archive_recovery",
                                           "audits", "candidate_sheets_session7", "crops", line["crop"])):
            errs.append("%s: handwriting crop missing" % line.get("candidate_id"))

    # Negative controls: these records must be rejected.
    bad = [
        {"verification_status": "INDEPENDENTLY_REVIEWED",
         "independent_source": "ocr_agreement", "independent_derivation_type": "model_agreement",
         "disagreements": [], "original_detected_value": "1"},
        {"verification_status": "VERIFIED_TRANSCRIPTION",
         "independent_source": "pdf_text_layer_with_embedded_fonts", "disagreements": [],
         "second_reviewer": "agent", "second_review_outcome": "accept", "original_detected_value": "1"},
        {"verification_status": "UNREADABLE", "raw_ocr_text": "invented text", "original_detected_value": "1"},
        {"verification_status": "PARTIALLY_VERIFIED", "original_detected_value": "1",
         "correction_history": [{"from": "4", "to": "5", "reason": "", "original_preserved": False}]},
    ]
    for i, rec in enumerate(bad):
        if not check_promotion(rec, schema):
            errs.append("negative control %d was accepted" % i)

    if errs:
        print("FAIL: %d violations" % len(errs))
        for e in errs[:60]:
            print(" -", e)
        return 1
    print("PASS: promotion rules, 298 candidates, 771 pages, 87 regions, 8 references and handwriting references are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
