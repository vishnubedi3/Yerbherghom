#!/usr/bin/env python3
"""Rebuild reading order with bounding boxes and emit a verification manifest.

This tool does NOT verify anything against the source. It re-derives the
candidate numbered addresses with full provenance (page, file, text source,
column count, line bbox, OCR engine) so each candidate can be checked
against its original page image. Every candidate is written with status
OCR_CANDIDATE; none is promoted to VERIFIED_TRANSCRIPTION, because no
human or independent check is performed here.

Reading order and number pairing come from tools/reading_order.py, the same
implementation the read-order tool uses.

Usage:
  python tools/recovery_verify_addresses.py --out OUT [--work WORK]
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reading_order import reading_order  # noqa: E402
from recovery_questions import rules_for  # noqa: E402


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def auto_classify(line_text, printed_number, page_numbers_seen, rule):
    """Heuristic label only. Never a verification result."""
    t = line_text.strip()
    low = t.lower()
    if rule == "paired_number_space":
        return "candidate_question_unverified"
    if re.match(r"^\(?\s*[a-h]\s*[.)]\s", t, re.I) and not re.match(r"^\(?\s*\d", t):
        return "answer_option"
    if "section" in low and len(t) < 60:
        return "heading_or_section_number"
    if len(t) < 6:
        return "page_number_or_heading"
    if page_numbers_seen.get(printed_number, 0) > 1:
        return "duplicate_occurrence"
    return "candidate_question_unverified"


def native_lines(row, src_root):
    import pymupdf
    root = os.path.join(src_root, "needed1" if row["archive"] == "N1" else "needed2")
    path = os.path.join(root, row["file"])
    if not os.path.exists(path) or not row.get("page"):
        return []
    lines = []
    with pymupdf.open(path) as doc:
        d = doc[row["page"] - 1].get_text("dict")
    for block in d.get("blocks", []):
        for line in block.get("lines", []):
            text = "".join(span.get("text", "") for span in line.get("spans", [])).strip()
            bbox = line.get("bbox")
            if text and bbox:
                lines.append({"text": text, "bbox": list(bbox)})
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--work", default="")
    args = ap.parse_args()

    out = os.path.abspath(args.out)
    work = os.path.abspath(args.work) if args.work else os.path.join(
        os.path.dirname(out), "ocr-work")
    if not os.path.exists(os.path.join(work, "out", "ocr_results.jsonl")):
        work = os.path.join(os.path.dirname(out), "ocr-work")

    triage = load_jsonl(os.path.join(out, "unresolved", "triage.jsonl"))
    targets = list(triage)

    ocr_by_id = {}
    for rec in load_jsonl(os.path.join(work, "out", "ocr_results.jsonl")):
        if rec.get("kind") == "pdf_page":
            pid = "%s-pdf-%s-p%03d" % (rec["archive"], rec["sha256"][:12],
                                       int(rec["page"]))
        else:
            pid = "%s-img-%s" % (rec["archive"], rec["sha256"][:12])
        ocr_by_id[pid] = rec

    src_root = os.path.join(work, "src")
    inv = {p["page_id"]: p for p in
           load_jsonl(os.path.join(out, "pages", "page_inventory.jsonl"))}

    candidate_id = 0
    out_manifest = os.path.join(out, "readorder", "verified_addresses.jsonl")
    os.makedirs(os.path.dirname(out_manifest), exist_ok=True)
    fh = open(out_manifest, "w", encoding="utf-8")

    total = 0
    for row in targets:
        pid = row["page_id"]
        rec = ocr_by_id.get(pid)
        if rec:
            lines = rec.get("lines") or []
            text_source = "ocr_rapidocr"
        else:
            lines = native_lines(row, src_root)
            text_source = "native_text_layer"
        if not lines:
            continue
        ordered, ncols = reading_order(lines)
        found = []
        for text, bbox in ordered:
            rr = rules_for(text)
            if rr:
                found.append((text, rr[0][1], rr[0][2], bbox))
        page_numbers_seen = {}
        for _t, _r, num, _b in found:
            page_numbers_seen[num] = page_numbers_seen.get(num, 0) + 1

        for text, rule, num, bbox in found:
            candidate_id += 1
            total += 1
            img_rel = "unresolved/images/%s.png" % pid
            if os.path.exists(os.path.join(out, "unresolved", "images", pid + ".png")):
                img_rel = "unresolved/images/%s.png" % pid
            elif os.path.exists(os.path.join(out, "unresolved", "images", pid + ".jpg")):
                img_rel = "unresolved/images/%s.jpg" % pid
            else:
                img_rel = "unresolved/images/%s" % pid

            invrow = inv.get(pid, {})
            record = {
                "candidate_id": "VQA-%04d" % candidate_id,
                "page_id": pid,
                "archive": row["archive"],
                "file": row["file"],
                "page": row.get("page"),
                "medium": row.get("medium"),
                "image_path": img_rel,
                "text_source": text_source,
                "ocr_engine": (rec.get("engine") if rec else "native_pdf_text_layer"),
                "columns": ncols,
                "printed_number": num,
                "rule": rule,
                "recovered_text": text,
                "source_region_bbox": bbox,
                "content_type": invrow.get("content_type"),
                "verification_status": "OCR_CANDIDATE",
                "auto_classification": auto_classify(text, num, page_numbers_seen, rule),
                "verification_evidence": "none - requires human check against source image",
                "reviewer": "not_reviewed",
                "timestamp": "2026-12-13",
            }
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    fh.close()
    print("candidates: %d" % total)
    print("manifest: %s" % out_manifest)


if __name__ == "__main__":
    sys.exit(main())
