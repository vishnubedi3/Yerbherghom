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

if errors:
    print("FAIL: %d violations" % len(errors))
    for e in errors[:50]:
        print(" -", e)
    sys.exit(1)
else:
    print("PASS: all no-fabrication checks passed")
    print("  addresses: %d, pages: %d" % (len(addrs), len(pcs)))
    sys.exit(0)
