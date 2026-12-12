#!/usr/bin/env python3
"""Checkpointed RapidOCR batch runner for scanned PDF pages and photographs.

Usage:
  python tools/ocr_batch.py --work DIR [--limit N] [--kind pdf|photo|all]

Input: DIR/manifest.json (archive_manifest.py) and DIR/pdf_pages.json
       (pdf_page_analysis.py). Scanned PDF pages are rendered at --dpi.
Output: DIR/ocr_results.jsonl  (one JSON record per item, append-only)
        DIR/ocr/<key>.json     (same record, one file per item)

Resume: items whose key already appears in ocr_results.jsonl are skipped, so a
failed run continues where it stopped. Source files are only read.
"""
import argparse
import json
import os
import time
import traceback

ROOTS = {"N1": ("src", "needed1"), "N2": ("src", "needed2")}


def source_path(work, archive, rel):
    return os.path.join(work, *ROOTS[archive], rel)


def done_keys(path):
    keys = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                try:
                    keys.add(json.loads(line)["key"])
                except Exception:
                    continue
    return keys


def build_items(work, kind):
    items = []
    pages_path = os.path.join(work, "pdf_pages.json")
    if kind in ("pdf", "all") and os.path.exists(pages_path):
        for row in json.load(open(pages_path))["rows"]:
            if row["has_native"]:
                continue
            items.append({
                "key": "pdf:%s:p%d" % (row["sha256"][:16], row["page"]),
                "kind": "pdf_page", "archive": row["archive"],
                "file": row["file"], "page": row["page"],
                "sha256": row["sha256"],
            })
    if kind in ("photo", "all"):
        inv = json.load(open(os.path.join(work, "manifest.json")))
        seen = set()
        for item in inv["entries"]:
            if item["ext"] not in (".jpg", ".jpeg") or item["sha256"] in seen:
                continue
            seen.add(item["sha256"])
            items.append({
                "key": "img:%s" % item["sha256"][:16], "kind": "photo",
                "archive": item["archive"], "file": item["rel"], "page": None,
                "sha256": item["sha256"],
            })
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--kind", default="all", choices=["all", "pdf", "photo"])
    ap.add_argument("--dpi", type=int, default=300)
    args = ap.parse_args()

    from rapidocr_onnxruntime import RapidOCR
    import pymupdf

    results = os.path.join(args.work, "ocr_results.jsonl")
    outdir = os.path.join(args.work, "ocr")
    render_dir = os.path.join(args.work, "pages")
    os.makedirs(outdir, exist_ok=True)
    os.makedirs(render_dir, exist_ok=True)

    items = build_items(args.work, args.kind)
    done = done_keys(results)
    todo = [i for i in items if i["key"] not in done]
    if args.limit:
        todo = todo[:args.limit]
    print(f"items={len(items)} done={len(done)} this_run={len(todo)}", flush=True)

    engine = RapidOCR()
    for n, item in enumerate(todo, 1):
        started = time.time()
        try:
            if item["kind"] == "pdf_page":
                png = os.path.join(render_dir,
                                   item["sha256"][:16] + "_p%03d.png" % item["page"])
                if not os.path.exists(png):
                    doc = pymupdf.open(source_path(args.work, item["archive"], item["file"]))
                    doc[item["page"] - 1].get_pixmap(dpi=args.dpi).save(png)
                    doc.close()
                src = png
            else:
                src = source_path(args.work, item["archive"], item["file"])
            result, _ = engine(src)
            lines = []
            for box, text, score in result or []:
                xs = [p[0] for p in box]
                ys = [p[1] for p in box]
                lines.append({"text": text, "score": round(float(score), 5),
                              "bbox": [round(min(xs)), round(min(ys)),
                                       round(max(xs)), round(max(ys))]})
            lines.sort(key=lambda l: (l["bbox"][1], l["bbox"][0]))
            record = dict(item)
            record.update({
                "engine": "rapidocr-onnxruntime",
                "settings": {"dpi": args.dpi if item["kind"] == "pdf_page" else None,
                             "preprocess": "none"},
                "elapsed_s": round(time.time() - started, 2),
                "n_lines": len(lines),
                "text": "\n".join(l["text"] for l in lines),
                "lines": lines,
                "status": "ok" if lines else "empty",
            })
        except Exception as exc:
            record = dict(item)
            record.update({
                "engine": "rapidocr-onnxruntime", "status": "error",
                "error": "%s: %s" % (type(exc).__name__, exc),
                "traceback": traceback.format_exc()[-1500:],
                "elapsed_s": round(time.time() - started, 2),
                "n_lines": 0, "text": "", "lines": [],
            })
        with open(results, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
        with open(os.path.join(outdir, record["key"].replace(":", "_") + ".json"),
                  "w", encoding="utf-8") as fh:
            json.dump(record, fh, ensure_ascii=False, indent=1)
        print(f"[{n}/{len(todo)}] {record['key']} {record['file']} "
              f"p{record['page']} {record['status']} lines={record['n_lines']} "
              f"{record['elapsed_s']}s", flush=True)


if __name__ == "__main__":
    main()
