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

# 10. Session 7 candidate verification
S7 = load_jsonl(os.path.join(EVAL, "verified_question_addresses_session7.jsonl"))
if not S7:
    errors.append("session 7 candidate manifest missing or empty")
else:
    if len(S7) != len(new_addrs):
        errors.append("session 7 manifest has %d rows, base manifest has %d"
                      % (len(S7), len(new_addrs)))
    if {r["candidate_id"] for r in S7} != {r["candidate_id"] for r in new_addrs}:
        errors.append("session 7 manifest does not cover the same candidate ids")
    S7_CLASSES = {
        "confirmed_complete_question", "confirmed_incomplete_question",
        "question_with_missing_subparts", "subquestion", "answer_option",
        "heading", "page_number", "figure_or_table_number",
        "ordinary_numerical_content", "ocr_digit_error", "false_positive",
        "duplicate_occurrence", "incorrect_reading_order_association",
        "unreadable", "uncertain", "further_processing_required",
    }
    for r in S7:
        cid = r.get("candidate_id")
        if r.get("session7_classification") not in S7_CLASSES:
            errors.append("session 7 %s bad classification %r" % (cid, r.get("session7_classification")))
        if r.get("verification_status") == "VERIFIED_TRANSCRIPTION":
            errors.append("session 7 %s is VERIFIED_TRANSCRIPTION with a single reviewer" % cid)
        if r.get("verification_status") == "PARTIALLY_VERIFIED":
            if not r.get("session7_evidence"):
                errors.append("session 7 %s partially verified without evidence" % cid)
            if not r.get("evidence_sheet"):
                errors.append("session 7 %s partially verified without a sheet reference" % cid)
        if r.get("session7_classification") in ("ocr_digit_error", "incorrect_reading_order_association"):
            if not r.get("visible_number") and r.get("session7_classification") == "ocr_digit_error":
                errors.append("session 7 %s digit error without the visible number" % cid)
        if r.get("verification_status") not in {
                "VERIFIED_TRANSCRIPTION", "OCR_CANDIDATE", "PARTIALLY_VERIFIED",
                "UNCERTAIN_TRANSCRIPTION", "PARTIALLY_LEGIBLE", "UNREADABLE",
                "RECONSTRUCTED_INTERPRETATION", "SUPPLEMENTARY_CONTENT",
                "DUPLICATE_SOURCE", "NOT_APPLICABLE"}:
            errors.append("session 7 %s bad status %r" % (cid, r.get("verification_status")))

# 11. Reference transcription must be a plain reading of the page
GT = load_jsonl(os.path.join(EVAL, "ground_truth", "tissues_N1-img-83951dd0e1ab.jsonl"))
if not GT:
    errors.append("reference transcription missing")
else:
    kinds = {"header", "section", "question", "footer"}
    qnums = [r.get("number") for r in GT if r.get("kind") == "question"]
    if qnums != list(range(1, 51)):
        errors.append("reference transcription question numbers are not 1..50 in order")
    for r in GT:
        if r.get("kind") not in kinds:
            errors.append("reference transcription bad kind %r" % r.get("kind"))
        if not r.get("text"):
            errors.append("reference transcription has an empty line")
        if "[UNREADABLE]" in r.get("text", ""):
            errors.append("reference transcription must not contain markup in a clear line")

# 12. Visual manifests: every region has coordinates and a crop on disk
for name, idkey in (("diagram_inventory_session7", "visual_id"),
                    ("table_inventory_session7", "table_id"),
                    ("caption_inventory_session7", "caption_id"),
                    ("formula_inventory_session7", "formula_id")):
    rows = load_jsonl(os.path.join(EVAL, name + ".jsonl"))
    for r in rows:
        if not r.get(idkey) or not r.get("page_id"):
            errors.append("%s row without id or page" % name)
        if not r.get("bbox"):
            errors.append("%s %s without bbox" % (name, r.get(idkey)))
        if "status" not in r:
            errors.append("%s %s without status" % (name, r.get(idkey)))
        if r.get("status") in ("VERIFIED_TRANSCRIPTION", "VERIFIED"):
            errors.append("%s %s claims verification without a reviewer" % (name, r.get(idkey)))
        cp = r.get("crop_path")
        if cp:
            full = os.path.join(ROOT, "..", "archive_recovery", cp)
            if not os.path.exists(full):
                errors.append("%s %s crop missing on disk" % (name, r.get(idkey)))

# 13. Page accounting: no page may be VERIFIED
PR = load_jsonl(os.path.join(EVAL, "page_recovery_session7.jsonl"))
if not PR:
    errors.append("page recovery manifest missing")
else:
    allowed = {"NOT_INSPECTED", "INSPECTED", "CLASSIFIED", "PROCESSING", "OCR_CANDIDATE",
               "PARTIALLY_RECOVERED", "VERIFIED", "UNREADABLE", "UNRESOLVED", "DUPLICATE"}
    for r in PR:
        if r.get("page_status") not in allowed:
            errors.append("page %s bad status %r" % (r.get("page_id"), r.get("page_status")))
        if r.get("page_status") == "VERIFIED":
            errors.append("page %s marked VERIFIED; visual content is unchecked" % r.get("page_id"))
        if r.get("candidates") and r.get("page_status") not in ("PARTIALLY_RECOVERED", "OCR_CANDIDATE"):
            errors.append("page %s has candidates but status %r" % (r.get("page_id"), r.get("page_status")))

# 14. Session 8: the status schema and its promotion rules must exist and the
# validator must accept the manifests and reject deliberately bad records.
SCHEMA = os.path.join(EVAL, "verification_status_schema_session8.json")
if not os.path.exists(SCHEMA):
    errors.append("session 8 verification schema missing")
else:
    sch = json.load(open(SCHEMA, encoding="utf-8"))
    for st in ("OCR_CANDIDATE", "PARTIALLY_VERIFIED", "INDEPENDENTLY_REVIEWED",
               "VERIFIED_TRANSCRIPTION", "UNREADABLE", "SOURCE_UNAVAILABLE"):
        if st not in sch.get("statuses", {}):
            errors.append("schema lacks status %s" % st)
    if "second_reviewer" not in json.dumps(sch["statuses"]["VERIFIED_TRANSCRIPTION"]):
        errors.append("schema does not require a second reviewer for VERIFIED_TRANSCRIPTION")

import subprocess
v = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "validate_verification_session8.py"),
                    "--repo", ROOT], capture_output=True, text=True)
if v.returncode != 0:
    errors.append("session 8 validator failed: %s" % (v.stdout.strip().splitlines() or [""])[0])

# 15. Candidate manifest: original value preserved, correction history explicit.
CM = load_jsonl(os.path.join(EVAL, "candidate_manifest_session8.jsonl"))
if len(CM) != 298:
    errors.append("candidate manifest has %d rows" % len(CM))
for r in CM:
    if r.get("original_detected_value") is None and r.get("raw_ocr_text"):
        errors.append("candidate %s has no original detected value" % r.get("candidate_id"))
    if r.get("source_visible_value") is not None and not r.get("correction_history"):
        if str(r["source_visible_value"]) != str(r.get("original_detected_value")):
            errors.append("candidate %s changed value without a history entry" % r.get("candidate_id"))
    for h in r.get("correction_history", []):
        if not h.get("reason") or not h.get("source_evidence"):
            errors.append("candidate %s correction lacks evidence" % r.get("candidate_id"))

# 16. Page ledger: 771 rows, explicit state, reason for every omission.
PL = load_jsonl(os.path.join(EVAL, "page_ledger_session8.jsonl"))
if len(PL) != 771:
    errors.append("page ledger has %d rows, expected 771" % len(PL))
for r in PL:
    if not r.get("page_state"):
        errors.append("page %s has no state" % r.get("page_id"))
    if r.get("page_state") == "PARTIALLY_RECOVERED" and r.get("verification_status") == "VERIFIED_TRANSCRIPTION":
        errors.append("page %s overstates verification" % r.get("page_id"))
    for o in r.get("known_omissions", []):
        if not o.get("reason"):
            errors.append("page %s omission without reason" % r.get("page_id"))

# 17. Visual regions: classified against the source, uncertain kept unresolved.
VR = load_jsonl(os.path.join(EVAL, "visual_regions_session8.jsonl"))
if len(VR) != 87:
    errors.append("visual classification has %d rows" % len(VR))
for r in VR:
    if r.get("region_kind") == "confirmed_diagram_or_figure" and not r.get("review_note"):
        errors.append("region %s confirmed as a figure without a note" % r.get("region_id"))
    if r.get("region_kind") == "uncertain" and r.get("transcribed_labels"):
        errors.append("region %s is uncertain but carries labels" % r.get("region_id"))

# 18. Reference transcriptions: every line must exist in the source text layer.
RI = os.path.join(EVAL, "reference_index_session8.json")
if not os.path.exists(RI):
    errors.append("reference index missing")
else:
    ridx = json.load(open(RI, encoding="utf-8"))
    if len(ridx.get("pages", [])) < 6:
        errors.append("fewer than six reference pages")
    for p in ridx["pages"]:
        src = open(os.path.join(ROOT, p["text_layer_path"]), encoding="utf-8").read()
        for line in open(os.path.join(ROOT, p["reference_path"]), encoding="utf-8"):
            rec = json.loads(line)
            if rec["text"] not in src:
                errors.append("%s line %s not in the source text layer" % (p["page_id"], rec["line_no"]))

# 19. Handwriting: every reference line has a crop and marked uncertainty.
HWR = os.path.join(EVAL, "handwriting_references_session8.json")
if not os.path.exists(HWR):
    errors.append("handwriting reference file missing")
else:
    hw = json.load(open(HWR, encoding="utf-8"))
    for line in hw["lines"]:
        if "uncertain_chars" not in line:
            errors.append("handwriting line %s has no uncertainty field" % line.get("candidate_id"))
        full = os.path.join(ROOT, "..", "archive_recovery", "audits",
                            "candidate_sheets_session7", "crops", line["crop"])
        if not os.path.exists(full):
            errors.append("handwriting crop missing for %s" % line.get("candidate_id"))

# 20. No record anywhere claims VERIFIED_TRANSCRIPTION without a second human reviewer.
for rel in ("candidate_manifest_session8.jsonl", "page_ledger_session8.jsonl"):
    for r in load_jsonl(os.path.join(EVAL, rel)):
        if r.get("verification_status") == "VERIFIED_TRANSCRIPTION":
            errors.append("%s in %s claims VERIFIED_TRANSCRIPTION" % (r.get("candidate_id") or r.get("page_id"), rel))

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
