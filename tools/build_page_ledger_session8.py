#!/usr/bin/env python3
"""Build the archive-wide page ledger for session 8 (all 771 inventory rows).

Each row has: source file identity, page id, page type, source pixel availability,
text-layer availability, OCR execution status, extraction status, verification
status, known omissions, failure reason, next action.

A page is not complete because OCR ran on it. The ledger separates:
  NOT_PROCESSED      no OCR and no extraction record
  PROCESSED          OCR text exists, nothing was checked against the page
  PARTIALLY_RECOVERED some content was checked against the page
  REVIEW_REQUIRED    an extraction exists that a reviewer must check
  UNREADABLE         pixels exist but the text cannot be read with confidence
  SOURCE_UNAVAILABLE no pixels and no file

Usage: python tools/build_page_ledger_session8.py --repo .
"""
import argparse
import glob
import hashlib
import json
import os
import sys
from collections import Counter


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--inventory", default="../archive_recovery/pages/page_inventory.jsonl")
    ap.add_argument("--images", default="../archive_recovery/unresolved/images")
    ap.add_argument("--pdf-root", default="../ocr-work/src")
    ap.add_argument("--refs", default="eval/source_references_session8.jsonl")
    ap.add_argument("--recovery", default="eval/page_recovery_session7.jsonl")
    ap.add_argument("--classification", default="eval/page_classification.jsonl")
    ap.add_argument("--out", default="eval/page_ledger_session8.jsonl")
    ap.add_argument("--reconcile", default="eval/page_ledger_reconciliation_session8.json")
    args = ap.parse_args()

    inv = [json.loads(l) for l in open(os.path.join(args.repo, args.inventory), encoding="utf-8") if l.strip()]
    refs = {}
    for line in open(os.path.join(args.repo, args.refs), encoding="utf-8"):
        r = json.loads(line)
        refs[r["page_id"]] = r
    recovery = {}
    for line in open(os.path.join(args.repo, args.recovery), encoding="utf-8"):
        r = json.loads(line)
        recovery[r["page_id"]] = r
    cls = {}
    for line in open(os.path.join(args.repo, args.classification), encoding="utf-8"):
        r = json.loads(line)
        cls[r["page_id"]] = r

    pdf_shas = {}
    for path in sorted(glob.glob(os.path.join(args.repo, args.pdf_root, "*", "*.pdf"))):
        pdf_shas.setdefault(sha_file(path), path)
    image_files = sorted(glob.glob(os.path.join(args.repo, args.images, "*")))
    source_images = sorted(glob.glob(os.path.join(args.repo, args.pdf_root, "*", "*.jpg"))
                           + glob.glob(os.path.join(args.repo, args.pdf_root, "*", "*.jpeg"))
                           + glob.glob(os.path.join(args.repo, args.pdf_root, "*", "*.png")))
    image_by_sha, image_by_name = {}, {}
    for path in image_files + source_images:
        if not os.path.isfile(path):
            continue
        image_by_sha.setdefault(sha_file(path), path)
        image_by_name.setdefault(os.path.basename(path), path)

    rows, unmatched = [], []
    for r in inv:
        pid = r["page_id"]
        is_pdf = bool(r.get("page"))
        ref = refs.get(pid, {})
        rec = recovery.get(pid)
        c = cls.get(pid, {})
        if is_pdf:
            src = pdf_shas.get(r["sha256"])
            pixels = "available_by_render" if src else "SOURCE_UNAVAILABLE"
            text_layer = "native_text_layer" if ref.get("independent_derivation") else "none"
        else:
            src = image_by_sha.get(r["sha256"])
            if not src and r.get("file"):
                src = image_by_name.get(os.path.basename(r["file"]))
            if not src:
                # page_id is the stable link to the preserved image file
                for ext in (".jpg", ".jpeg", ".png", ".JPG", ".PNG"):
                    cand = os.path.join(args.repo, args.images, pid + ext)
                    if os.path.exists(cand):
                        src = cand
                        break
            pixels = "available" if src else "SOURCE_UNAVAILABLE"
            text_layer = "none"
            if not src:
                unmatched.append(pid)
        ocr_status = "EXECUTED" if r.get("text_source") in ("ocr_rapidocr", "native_text_layer") else "NOT_EXECUTED"
        if rec:
            extraction = rec.get("page_status", "PROCESSED")
        else:
            extraction = "NOT_PROCESSED"
        # Verification never exceeds PARTIALLY_RECOVERED: no page has independent
        # character-by-character review of all its content.
        if extraction == "PARTIALLY_RECOVERED":
            verification = "PARTIALLY_VERIFIED"
        elif extraction in ("CLASSIFIED", "OCR_CANDIDATE"):
            verification = "OCR_CANDIDATE"
        else:
            verification = "NOT_PROCESSED"
        if pixels == "SOURCE_UNAVAILABLE":
            page_state = "SOURCE_UNAVAILABLE"
        elif extraction == "PARTIALLY_RECOVERED":
            page_state = "PARTIALLY_RECOVERED"
        elif rec and (rec.get("diagram_regions") or rec.get("table_regions") or rec.get("formula_candidates")):
            page_state = "REVIEW_REQUIRED"
        elif ocr_status == "EXECUTED" or text_layer == "native_text_layer":
            page_state = "PROCESSED"
        else:
            page_state = "NOT_PROCESSED"
        omissions = []
        if rec and rec.get("unresolved"):
            for key in rec["unresolved"]:
                omissions.append({"item": key, "reason": "not checked against the page in session 7"})
        if not rec:
            omissions.append({"item": "whole_page", "reason": "no extraction record exists for this page"})
        if text_layer == "none" and is_pdf:
            omissions.append({"item": "text_layer", "reason": "PDF page has no embedded text; only OCR text exists"})
        if r.get("visual_review") == "pending":
            omissions.append({"item": "visual_content", "reason": "page image was never reviewed visually"})
        failure = None
        if pixels == "SOURCE_UNAVAILABLE":
            failure = "source file not found by sha256"
        elif not r.get("text_chars"):
            failure = "no text extracted from the page"
        next_action = ("check the page against its source" if extraction != "NOT_PROCESSED"
                       else "extract text or record why the page cannot be read")
        page_type = c.get("content_type") or (ref.get("page_type") if ref else None) or "UNKNOWN"
        rows.append({
            "page_id": pid, "archive": r.get("archive"), "file": r.get("file"),
            "sha256": r.get("sha256"), "page": r.get("page"),
            "pages_in_file": r.get("pages_in_file"),
            "page_type": page_type,
            "source_pixels": pixels, "source_path": os.path.relpath(src, args.repo) if src else None,
            "text_layer": text_layer,
            "text_source": r.get("text_source"), "text_chars": r.get("text_chars"),
            "ocr_status": ocr_status,
            "extraction_status": extraction,
            "page_state": page_state,
            "verification_status": verification,
            "independent_reference": bool(ref.get("independent_derivation")),
            "known_omissions": omissions,
            "failure_reason": failure,
            "next_action": next_action,
            "date": "2026-12-13",
        })

    with open(os.path.join(args.repo, args.out), "w", encoding="utf-8") as fh:
        for rec in rows:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    pdf_rows = [r for r in inv if r.get("page")]
    img_rows = [r for r in inv if not r.get("page")]
    unique_pdf = {r["sha256"] for r in pdf_rows}
    rec_out = {
        "date": "2026-12-13", "session": 8,
        "expected_pages": 771,
        "inventory_rows": len(inv),
        "inventory_image_rows": len(img_rows),
        "inventory_pdf_page_rows": len(pdf_rows),
        "unique_pdf_files_in_inventory": len(unique_pdf),
        "pdf_files_on_disk": len(pdf_shas),
        "pdf_pages_sum_unique": sum({r["sha256"]: r for r in pdf_rows}[s]["pages_in_file"] or 0 for s in unique_pdf),
        "image_files_on_disk": len(image_files),
        "image_files_unique_sha": len(image_by_sha),
        "image_rows_without_source_file": unmatched,
        "ledger_rows": len(rows),
        "status_counts": dict(Counter(r["page_state"] for r in rows)),
        "verification_counts": dict(Counter(r["verification_status"] for r in rows)),
        "extraction_counts": dict(Counter(r["extraction_status"] for r in rows)),
        "text_layer_counts": dict(Counter(r["text_layer"] for r in rows)),
        "pixels_counts": dict(Counter(r["source_pixels"] for r in rows)),
        "explanation": {
            "771": "112 image rows + 659 PDF page rows, from the page inventory",
            "659": "95 unique PDFs with 659 pages; the archive holds 101 PDF files because six files exist in both needed1 and needed2 with the same sha256",
            "276": "276 image files exist in unresolved/images, but only 112 distinct image pages are in the inventory; the rest are duplicate copies or derived PNG renders and are not separate pages",
        },
    }
    with open(os.path.join(args.repo, args.reconcile), "w", encoding="utf-8") as fh:
        json.dump(rec_out, fh, indent=1)
    print(json.dumps(rec_out, indent=1)[:3000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
