#!/usr/bin/env python3
"""Automated no-fabrication validation checks.

Run: python tools/test_no_fabrication.py
Exits non-zero on any violation.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVAL = os.path.join(ROOT, "eval")

REQUIRED_ADDR_FIELDS = {
    "candidate_id", "page_id", "archive", "file", "text_source",
    "printed_number", "rule", "recovered_text", "source_region_bbox",
    "verification_status", "image_path",
}

errors = []


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


# 1. Verified addresses manifest
addr_path = os.path.join(EVAL, "verified_question_addresses.jsonl")
addrs = load_jsonl(addr_path)
seen_ids = set()
for r in addrs:
    missing = REQUIRED_ADDR_FIELDS - set(r.keys())
    if missing:
        errors.append("address %s missing fields %s" % (r.get("candidate_id"), missing))
    cid = r.get("candidate_id")
    if cid in seen_ids:
        errors.append("duplicate candidate_id %s" % cid)
    seen_ids.add(cid)
    if r.get("verification_status") == "VERIFIED_TRANSCRIPTION":
        if not r.get("verification_evidence") or r.get("verification_evidence", "").startswith("none"):
            errors.append("address %s claims VERIFIED without evidence" % cid)
    if not r.get("image_path"):
        errors.append("address %s missing image_path" % cid)
    if r.get("source_region_bbox") is None:
        errors.append("address %s missing bbox" % cid)

# 2. No OCR candidate promoted without evidence
for r in addrs:
    if r.get("verification_status") == "OCR_CANDIDATE":
        # must not have reviewer set to verified
        if r.get("reviewer") == "verified":
            errors.append("address %s OCR_CANDIDATE but reviewer=verified" % r.get("candidate_id"))

# 3. Page classification covers 276
pc_path = os.path.join(EVAL, "page_classification.jsonl")
pcs = load_jsonl(pc_path)
if len(pcs) != 276:
    errors.append("page_classification has %d rows, expected 276" % len(pcs))
pids = {r["page_id"] for r in pcs}
for r in addrs:
    if r["page_id"] not in pids:
        errors.append("address page %s not in page_classification" % r["page_id"])

# 4. Every unresolved page has a content_type
for r in pcs:
    if not r.get("content_type"):
        errors.append("page %s missing content_type" % r["page_id"])
    if not r.get("verification"):
        errors.append("page %s missing verification status" % r["page_id"])

# 5. Diagram inventory: all extracted_awaiting_visual_review (none verified)
chat_root = os.path.dirname(ROOT)
diag_path = os.path.join(chat_root, "archive_recovery", "diagrams", "diagram_inventory.jsonl")
if os.path.exists(diag_path):
    diags = load_jsonl(diag_path)
    for d in diags:
        if d.get("verification") == "VERIFIED_TRANSCRIPTION":
            errors.append("diagram %s claims verified without check" % d.get("visual_id"))

# 6. Raw OCR preserved check: ocr_results exists
ocr_path = os.path.join(chat_root, "ocr-work", "out", "ocr_results.jsonl")
if not os.path.exists(ocr_path):
    errors.append("raw OCR output missing: %s" % ocr_path)

# 7. 2026-12-13 manifest: evidence field, classification, no promotion.
NEW_ADDR = os.path.join(EVAL, "verified_question_addresses_2026-12-13.jsonl")
ALLOWED_CLASS = {
    "requires_further_processing", "ocr_digit_error", "false_positive",
    "duplicate_occurrence", "subpart_label", "answer_option",
    "heading_or_section_number", "page_number", "incorrect_pairing",
    "unreadable", "uncertain",
}
new_addrs = load_jsonl(NEW_ADDR)
if not new_addrs:
    errors.append("2026-12-13 candidate manifest is missing or empty")
seen_new = set()
for r in new_addrs:
    cid = r.get("candidate_id")
    if cid in seen_new:
        errors.append("2026-12-13 duplicate candidate_id %s" % cid)
    seen_new.add(cid)
    missing = REQUIRED_ADDR_FIELDS - set(r.keys())
    if missing:
        errors.append("2026-12-13 %s missing fields %s" % (cid, missing))
    if r.get("verification_status") != "OCR_CANDIDATE":
        errors.append("2026-12-13 %s is not OCR_CANDIDATE (%s)"
                      % (cid, r.get("verification_status")))
    if r.get("candidate_classification") not in ALLOWED_CLASS:
        errors.append("2026-12-13 %s bad classification %r"
                      % (cid, r.get("candidate_classification")))
    if r.get("candidate_classification") != "requires_further_processing":
        # A decision against the page must name its evidence.
        if not r.get("classification_evidence"):
            errors.append("2026-12-13 %s classified without evidence" % cid)
        if not r.get("evidence_record"):
            errors.append("2026-12-13 %s classified without evidence_record" % cid)

# 8. The six-page fixture, its results and the page classification must agree.
FIXTURE = os.path.join(EVAL, "fixtures", "readorder_regression_2026-12-13.json")
if not os.path.exists(FIXTURE):
    errors.append("six-page regression fixture missing")
else:
    fixture = json.load(open(FIXTURE, encoding="utf-8"))
    fixture_ids = {p["page_id"] for p in fixture.get("pages", [])}
    if len(fixture_ids) != 6:
        errors.append("fixture has %d pages, expected 6" % len(fixture_ids))
    for pid in fixture_ids:
        if pid not in pids:
            errors.append("fixture page %s not in page_classification" % pid)
    results_path = os.path.join(EVAL, "readorder_regression_results_2026-12-13.json")
    if not os.path.exists(results_path):
        errors.append("regression results file missing")
    else:
        res = json.load(open(results_path, encoding="utf-8"))
        seen_pages = {p["page_id"] for p in res.get("pages", [])}
        if seen_pages != fixture_ids:
            errors.append("regression results do not cover the fixture pages")
        for p in res.get("pages", []):
            if p.get("verdict", "").startswith("FAIL"):
                errors.append("regression page %s failed" % p.get("page_id"))
    for r in new_addrs:
        if r["page_id"] in fixture_ids and r.get("verification_status") != "OCR_CANDIDATE":
            errors.append("inspected page %s has a non-candidate status" % r["page_id"])

# 9. Recorded detection gaps must not be blank: a gap without a reason is a
#    hidden failure.
if os.path.exists(FIXTURE):
    for p in json.load(open(FIXTURE, encoding="utf-8")).get("pages", []):
        for num, why in (p.get("known_detection_gaps") or {}).items():
            if not why or len(why) < 20:
                errors.append("fixture gap %s/%s has no reason" % (p["page_id"], num))

if errors:
    print("FAIL: %d violations" % len(errors))
    for e in errors[:50]:
        print(" -", e)
    sys.exit(1)
else:
    print("PASS: all no-fabrication checks passed")
    print("  addresses (2026-12-12): %d, addresses (2026-12-13): %d, pages: %d"
          % (len(addrs), len(new_addrs), len(pcs)))
    sys.exit(0)
