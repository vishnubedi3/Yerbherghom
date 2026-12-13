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

 1. Merge boxes into column clusters by x-interval overlap. A page-wide box
    (header, section rule) does not merge two columns.
 2. Prefix each bare number box ("7.", "(c)", "3") onto the text box on the
    same row; else onto the next text box below it in the same column (wrapped
    question text).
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
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reading_order import reading_order  # noqa: E402  shared implementation
from recovery_questions import rules_for, usability  # noqa: E402


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def native_lines(row, src_root):
    """Return (line boxes, flat text) from a PDF's own text layer."""
    import pymupdf  # lazy: only native-text pages need the PDF library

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
            lines, flat = native_lines(row, src_root)
            text_source = "native_text_layer"
            if not lines:
                print("  no text lines for %s" % row["page_id"], flush=True)
                continue
        ordered, ncols = reading_order(lines)
        text = "\n".join(t for t, _ in ordered)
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
