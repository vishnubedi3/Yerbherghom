#!/usr/bin/env python3
"""Rebuild reading order with bounding boxes and emit a verification manifest.

This tool does NOT verify anything against the source. It re-derives the
candidate numbered addresses with full provenance (page, file, text source,
column count, line bbox, OCR engine) so each candidate can be checked
against its original page image. Every candidate is written with status
OCR_CANDIDATE; none is promoted to VERIFIED_TRANSCRIPTION, because no
human or independent check is performed here.

Usage:
  python tools/recovery_verify_addresses.py --out OUT [--work WORK]
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recovery_questions import STRONG, WEAK_Q, WEAK_PAREN, ROMAN  # noqa: E402
from recovery_reocr_typed import rules_for  # noqa: E402

BARE_NUMBER = re.compile(r"^\(?\s*(\d{1,2}|[ivxlcdm]{1,5}|[a-h])\s*[.)]?$", re.I)


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def x_clusters(boxes, page_width=None):
    if not boxes:
        return []
    width = page_width or max(b["bbox"][2] for b in boxes)
    min_gap = max(8.0, width * 0.015)
    ordered = sorted(boxes, key=lambda b: b["bbox"][0])
    clusters = [[ordered[0]]]
    right = ordered[0]["bbox"][2]
    for b in ordered[1:]:
        if b["bbox"][0] <= right + min_gap:
            clusters[-1].append(b)
            right = max(right, b["bbox"][2])
        else:
            clusters.append([b])
            right = b["bbox"][2]
    return clusters


def y_center(box):
    return (box["bbox"][1] + box["bbox"][3]) / 2.0


def merge_numbers_with_bbox(cluster):
    """Like recovery_readorder.merge_numbers but keeps the text box bbox."""
    numbers = [b for b in cluster if BARE_NUMBER.match(b["text"].strip())]
    texts = [b for b in cluster if not BARE_NUMBER.match(b["text"].strip())]
    used = set()
    prefix = {}  # text index -> number text
    prefix_num_box = {}
    for num in numbers:
        ny = y_center(num)
        nh = max(1.0, num["bbox"][3] - num["bbox"][1])
        best, best_dy = None, None
        for i, t in enumerate(texts):
            if i in used:
                continue
            ty = y_center(t)
            th = max(1.0, t["bbox"][3] - t["bbox"][1])
            dy = abs(ty - ny)
            if dy > max(nh, th) * 0.75:
                continue
            if t["bbox"][0] < num["bbox"][0] - 4:
                continue
            if best_dy is None or dy < best_dy:
                best, best_dy = i, dy
        if best is None:
            continue
        head = texts[best]["text"].strip().split()
        if head and BARE_NUMBER.match(head[0]):
            continue
        used.add(best)
        prefix[best] = num["text"].strip()
        prefix_num_box[best] = num["bbox"]

    rows = []
    for i, t in enumerate(texts):
        text = t["text"].strip()
        bbox = list(t["bbox"])
        if i in prefix:
            text = prefix[i] + " " + text
            # bbox covers number+text horizontal span
            nb = prefix_num_box[i]
            bbox = [min(nb[0], bbox[0]), min(nb[1], bbox[1]),
                    max(nb[2], bbox[2]), max(nb[3], bbox[3])]
        rows.append((t["bbox"][1], t["bbox"][0], text, bbox))
    for num in numbers:
        if not any(prefix.get(i) == num["text"].strip() for i in used):
            rows.append((num["bbox"][1], num["bbox"][0], num["text"].strip(),
                         list(num["bbox"])))
    rows.sort(key=lambda r: (r[0], r[1]))
    return [(r[2], r[3]) for r in rows]


def reading_order_with_bbox(lines):
    boxes = [l for l in lines if l.get("bbox") and l.get("text", "").strip()]
    if not boxes:
        return [], 0
    width = max(b["bbox"][2] for b in boxes)
    clusters = x_clusters(boxes, page_width=width)
    ordered = []
    ncols = 0
    for cluster in clusters:
        ncols += 1
        for text, bbox in merge_numbers_with_bbox(cluster):
            ordered.append({"text": text, "bbox": bbox})
    # flatten: ordered is list of dicts already
    flat_list = []
    for cluster in clusters:
        for text, bbox in merge_numbers_with_bbox(cluster):
            flat_list.append({"text": text, "bbox": bbox})
    return flat_list, len(clusters)


def auto_classify(line_text, printed_number, page_numbers_seen):
    t = line_text.strip()
    low = t.lower()
    # option-like
    if re.match(r"^\(?\s*[a-h]\s*[.)]\s", t, re.I) and not re.match(r"^\(?\s*\d", t):
        return "answer_option"
    if "section" in low and len(t) < 60:
        return "heading_or_section_number"
    if len(t) < 6:
        return "page_number_or_heading"
    # duplicate number within page
    if page_numbers_seen.get(printed_number, 0) > 1:
        return "duplicate_occurrence"
    # subpart style (a),(b) handled by rule? rules only capture digit paren
    return "candidate_question_unverified"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--work", default="")
    args = ap.parse_args()

    out = os.path.abspath(args.out)
    work = os.path.abspath(args.work) if args.work else os.path.join(
        os.path.dirname(out), "ocr-work")
    # fallback: work sibling of out parent? out=archive_recovery, work=ocr-work
    if not os.path.exists(os.path.join(work, "out", "ocr_results.jsonl")):
        work = os.path.join(os.path.dirname(out), "ocr-work")

    triage = load_jsonl(os.path.join(out, "unresolved", "triage.jsonl"))
    targets = [r for r in triage if r.get("status") in
               ("candidate_rules_did_not_match", "text_unusable")]
    # Actually readorder processed all 276 open pages; use triage all entries
    targets = list(triage)

    ocr_by_id = {}
    for rec in load_jsonl(os.path.join(work, "out", "ocr_results.jsonl")):
        if rec.get("kind") == "pdf_page":
            pid = "%s-pdf-%s-p%03d" % (rec["archive"], rec["sha256"][:12],
                                       int(rec["page"]))
        else:
            pid = "%s-img-%s" % (rec["archive"], rec["sha256"][:12])
        ocr_by_id[pid] = rec

    import pymupdf
    src_root = os.path.join(work, "src")

    def native_lines(row):
        root = os.path.join(src_root, "needed1" if row["archive"] == "N1"
                            else "needed2")
        path = os.path.join(root, row["file"])
        if not os.path.exists(path) or not row.get("page"):
            return [], "native_text_layer"
        lines = []
        with pymupdf.open(path) as doc:
            d = doc[row["page"] - 1].get_text("dict")
        for block in d.get("blocks", []):
            for line in block.get("lines", []):
                text = "".join(span.get("text", "")
                               for span in line.get("spans", [])).strip()
                bbox = line.get("bbox")
                if text and bbox:
                    lines.append({"text": text, "bbox": list(bbox)})
        return lines, "native_text_layer"

    # page inventory for page numbers
    inv = {p["page_id"]: p for p in
           load_jsonl(os.path.join(out, "pages", "page_inventory.jsonl"))}

    candidate_id = 0
    manifest_path = os.path.join(os.path.dirname(out), "work001_placeholder")
    # output goes to repo eval dir; write to a staging path under out first
    out_manifest = os.path.join(out, "readorder", "verified_addresses.jsonl")
    # Also we will copy to repo later; write both? We'll write to out and print path.
    # The deliverable path is eval/verified_question_addresses.jsonl in repo.
    # We'll write to repo path directly using --repo? Simpler: write to out then copy.
    fh = open(out_manifest, "w", encoding="utf-8")

    total = 0
    for row in targets:
        pid = row["page_id"]
        rec = ocr_by_id.get(pid)
        if rec:
            lines = rec.get("lines") or []
            text_source = "ocr_rapidocr"
        else:
            lines, text_source = native_lines(row)
        if not lines:
            continue
        ordered, ncols = reading_order_with_bbox(lines)
        text = "\n".join(o["text"] for o in ordered)
        found = rules_for(text)
        # map found lines back to ordered entries by text match
        # Build a lookup from line text -> bbox (first occurrence)
        # We'll iterate ordered and run rules per line to capture bbox.
        page_numbers_seen = {}
        for o in ordered:
            rr = rules_for(o["text"])
            if not rr:
                continue
            line, rule, num = rr[0]
            page_numbers_seen[num] = page_numbers_seen.get(num, 0) + 1

        # second pass emit
        for o in ordered:
            rr = rules_for(o["text"])
            if not rr:
                continue
            line, rule, num = rr[0]
            candidate_id += 1
            total += 1
            img_rel = "unresolved/images/%s.png" % pid
            # check actual extension
            img_abs_png = os.path.join(out, "unresolved", "images", pid + ".png")
            img_abs_jpg = os.path.join(out, "unresolved", "images", pid + ".jpg")
            if os.path.exists(img_abs_png):
                img_rel = "unresolved/images/%s.png" % pid
            elif os.path.exists(img_abs_jpg):
                img_rel = "unresolved/images/%s.jpg" % pid
            else:
                img_rel = "unresolved/images/%s" % pid

            invrow = inv.get(pid, {})
            auto = auto_classify(line, num, page_numbers_seen)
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
                "recovered_text": line,
                "source_region_bbox": o["bbox"],
                "verification_status": "OCR_CANDIDATE",
                "auto_classification": auto,
                "verification_evidence": "none - requires human check against source image",
                "reviewer": "not_reviewed",
                "timestamp": "2026-12-12",
            }
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    fh.close()
    print("candidates: %d" % total)
    print("manifest: %s" % out_manifest)


if __name__ == "__main__":
    sys.exit(main())
