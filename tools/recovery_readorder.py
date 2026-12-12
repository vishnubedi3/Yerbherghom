#!/usr/bin/env python3
"""Rebuild reading order for pages whose OCR lines did not match a question rule.

Usage:
  python tools/recovery_readorder.py --out OUT [--statuses ...] [--limit N]

Why this exists: the stored OCR text is a flat list of lines in the engine's
own order. On a worksheet the question number often sits in its own box, far
from its text, and the flat text becomes "1." / "What is a tissue?" in a
different order, or 4 columns interleaved. The plain line rule then finds
nothing, and the page is filed as "rules did not match" even though the
questions are printed plainly on it. On the 276 open pages this tool turned
0 addresses into 249.

This tool rebuilds the order with the stored boxes:

 1. Merge boxes into column clusters by x-interval overlap.
 2. Prefix each bare number box ("7.", "(c)", "3") onto the nearest text box
    at the same height, so the number and its text become one line.
 3. Sort each cluster by the top of the box, then run the same question rules
    as tools/recovery_questions.py on the result.
 4. If a page has no OCR boxes, rebuild from the PDF's own text line boxes
    (`page.get_text("dict")`) with the same three steps.

No image is re-OCRed and no text is changed. Only the order of the stored
lines changes, so every recovered address still points at stored engine or
text-layer text that already existed.

Input:  OUT/pages/page_inventory.jsonl, ocr results with `lines` and `bbox`,
        and the source PDFs for pages that have a native text layer only
Output: OUT/readorder/text/<page_id>.txt
        OUT/readorder/results.jsonl
        OUT/readorder/summary.json
"""
import argparse
import json
import os
import re
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recovery_questions import STRONG, WEAK_Q, WEAK_PAREN, ROMAN  # noqa: E402
from recovery_reocr_typed import rules_for, usability  # noqa: E402

BARE_NUMBER = re.compile(r"^\(?\s*(\d{1,2}|[ivxlcdm]{1,5}|[a-h])\s*[.)]?$", re.I)


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def x_clusters(boxes, min_gap_ratio=0.015, page_width=None):
    """Group boxes whose x-intervals overlap into column clusters."""
    if not boxes:
        return []
    width = page_width or max(b["bbox"][2] for b in boxes)
    min_gap = max(8.0, width * min_gap_ratio)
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


def merge_numbers(cluster):
    """Prefix each bare number box onto the text box at the same height.

    A question number is often its own OCR box. The nearest text box by height
    is the line it belongs to. If no box shares its row, the number stands
    alone. No text is altered; the number is only moved in front of its line.
    """
    numbers = [b for b in cluster if BARE_NUMBER.match(b["text"].strip())]
    texts = [b for b in cluster if not BARE_NUMBER.match(b["text"].strip())]
    used = set()
    prefix = {}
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
            continue  # the text already carries a number; do not double it
        used.add(best)
        prefix[best] = num["text"].strip()

    rows = []
    for i, t in enumerate(texts):
        text = t["text"].strip()
        if i in prefix:
            text = prefix[i] + " " + text
        rows.append((t["bbox"][1], t["bbox"][0], text))
    for num in numbers:
        if not any(prefix.get(i) == num["text"].strip() for i in used):
            rows.append((num["bbox"][1], num["bbox"][0], num["text"].strip()))
    rows.sort(key=lambda r: (r[0], r[1]))
    return [r[2] for r in rows]


def reading_order(lines):
    """Return column-aware, number-merged lines for one page."""
    boxes = [l for l in lines if l.get("bbox") and l.get("text", "").strip()]
    if not boxes:
        return [], 0
    width = max(b["bbox"][2] for b in boxes)
    clusters = x_clusters(boxes, page_width=width)
    ordered = []
    for cluster in clusters:
        ordered.extend(merge_numbers(cluster))
    return ordered, len(clusters)


def native_lines(row, src_root):
    """Return (line boxes, flat text) from a PDF's own text layer."""
    root = os.path.join(src_root, "needed1" if row["archive"] == "N1" else "needed2")
    path = os.path.join(root, row["file"])
    if not os.path.exists(path) or not row.get("page"):
        return [], ""
    lines = []
    with pymupdf.open(path) as doc:
        d = doc[row["page"] - 1].get_text("dict")
    for block in d.get("blocks", []):
        for line in block.get("lines", []):
            text = "".join(span.get("text", "") for span in line.get("spans", [])).strip()
            bbox = line.get("bbox")
            if text and bbox:
                lines.append({"text": text, "bbox": list(bbox)})
    flat = "\n".join(l["text"] for l in lines)
    return lines, flat


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--ocr", default="",
                    help="ocr results jsonl (default: OUT/../ocr-work/out/ocr_results.jsonl)")
    ap.add_argument("--statuses", default="candidate_rules_did_not_match,text_unusable")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--redo", action="store_true",
                    help="recompute pages that already have a result")
    args = ap.parse_args()

    out = os.path.abspath(args.out)
    ocr_path = args.ocr or os.path.join(os.path.dirname(out), "ocr-work", "out",
                                       "ocr_results.jsonl")
    res_dir = os.path.join(out, "readorder")
    text_dir = os.path.join(res_dir, "text")
    os.makedirs(text_dir, exist_ok=True)
    results_path = os.path.join(res_dir, "results.jsonl")

    triage = load_jsonl(os.path.join(out, "unresolved", "triage.jsonl"))
    statuses = {s.strip() for s in args.statuses.split(",") if s.strip()}
    targets = [r for r in triage if r.get("status") in statuses]
    if args.limit:
        targets = targets[:args.limit]

    # key the OCR records by page_id
    ocr_by_id = {}
    for rec in load_jsonl(ocr_path):
        if rec.get("kind") == "pdf_page":
            pid = "%s-pdf-%s-p%03d" % (rec["archive"], rec["sha256"][:12], int(rec["page"]))
        else:
            pid = "%s-img-%s" % (rec["archive"], rec["sha256"][:12])
        ocr_by_id[pid] = rec
    src_root = os.path.join(os.path.dirname(out), "ocr-work", "src")
    done = set() if args.redo else {r["page_id"] for r in load_jsonl(results_path)}
    if args.redo and os.path.exists(results_path):
        os.remove(results_path)

    todo = [t for t in targets if t["page_id"] not in done]
    print("targets %d, done %d, this run %d" % (len(targets), len(done), len(todo)),
          flush=True)

    for i, row in enumerate(todo, 1):
        rec = ocr_by_id.get(row["page_id"])
        text_source = "ocr_rapidocr"
        if rec:
            lines = rec.get("lines") or []
            flat = rec.get("text", "")
        else:
            # No OCR boxes: the page has a native text layer. Use its own
            # line boxes, which is exact text with exact coordinates.
            lines, flat = native_lines(row, src_root)
            text_source = "native_text_layer"
            if not lines:
                print("  no text lines for %s" % row["page_id"], flush=True)
                continue
        ordered, ncols = reading_order(lines)
        text = "\n".join(ordered)
        open(os.path.join(text_dir, row["page_id"] + ".txt"), "w",
             encoding="utf-8").write(text)
        found = rules_for(text)
        flat_found = rules_for(flat)
        rec_out = {
            "page_id": row["page_id"], "archive": row["archive"], "file": row["file"],
            "page": row.get("page"), "medium": row["medium"],
            "text_source": text_source, "columns": ncols, "lines": len(ordered),
            "chars": len(text), "usability": usability(text),
            "flat_questions": len(flat_found),
            "ordered_questions": len(found),
            "gained": max(0, len(found) - len(flat_found)),
            "questions": [{"text": l[:200], "rule": r, "printed_number": n}
                          for l, r, n in found[:60]],
            "verification": "unverified_rules_over_reordered_ocr",
        }
        with open(results_path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec_out, ensure_ascii=False) + "\n")
        print("%3d/%d %s cols=%d flat=%d ordered=%d gained=%d"
              % (i, len(todo), row["page_id"], ncols, len(flat_found), len(found),
                 rec_out["gained"]), flush=True)

    rows = load_jsonl(results_path)
    summary = {
        "target_pages": len(targets),
        "pages_done": len(rows),
        "pages_with_questions_after": sum(1 for r in rows if r["ordered_questions"]),
        "pages_gaining_questions": sum(1 for r in rows if r["gained"]),
        "questions_after": sum(r["ordered_questions"] for r in rows),
        "questions_before": sum(r["flat_questions"] for r in rows),
        "sum_gained": sum(r["gained"] for r in rows),
        "multi_column_pages": sum(1 for r in rows if r["columns"] > 1),
    }
    json.dump(summary, open(os.path.join(res_dir, "summary.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
