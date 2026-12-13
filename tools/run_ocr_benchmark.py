#!/usr/bin/env python3
"""Render selected PDF pages and run RapidOCR on them at several resolutions.

Every run is recorded with its settings, model name, elapsed time and raw line
boxes. Output is append-only per page and dpi, so a stopped run continues.

Usage:
  python tools/run_ocr_benchmark.py --repo . \
      --selection eval/ocr_benchmark_selection_session8.json \
      --out-dir ../archive_recovery/ocr_benchmark_session8 \
      --dpi 300 --limit 12
"""
import argparse
import glob
import hashlib
import json
import os
import sys
import time

import pymupdf


def pdf_index(root):
    index = {}
    for path in sorted(glob.glob(os.path.join(root, "*", "*.pdf"))):
        h = hashlib.sha256(open(path, "rb").read()).hexdigest()
        index.setdefault(h, path)
    return index


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--selection", default="eval/ocr_benchmark_selection_session8.json")
    ap.add_argument("--pdf-root", default="../ocr-work/src")
    ap.add_argument("--out-dir", default="../archive_recovery/ocr_benchmark_session8")
    ap.add_argument("--dpi", type=int, nargs="+", default=[150, 200, 300])
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--resume", action="store_true", default=True)
    args = ap.parse_args()

    sel = json.load(open(os.path.join(args.repo, args.selection), encoding="utf-8"))
    index = pdf_index(os.path.join(args.repo, args.pdf_root))
    base = os.path.join(args.repo, args.out_dir)
    os.makedirs(os.path.join(base, "renders"), exist_ok=True)
    os.makedirs(os.path.join(base, "ocr"), exist_ok=True)

    from rapidocr_onnxruntime import RapidOCR
    engine = RapidOCR()

    done = 0
    for page in sel["pages"]:
        path = index.get(page["sha256"])
        if not path:
            print("MISSING PDF", page["page_id"])
            continue
        doc = pymupdf.open(path)
        pno = page["page"] - 1
        for dpi in args.dpi:
            out_path = os.path.join(base, "ocr", "%s_dpi%d.json" % (page["page_id"], dpi))
            if args.resume and os.path.exists(out_path):
                continue
            if args.limit and done >= args.limit:
                print("limit reached; stopping")
                print("records this run:", done)
                return 0
            png = os.path.join(base, "renders", "%s_dpi%d.png" % (page["page_id"], dpi))
            if not os.path.exists(png):
                pix = doc[pno].get_pixmap(dpi=dpi)
                pix.save(png)
            t0 = time.time()
            result, _ = engine(png)
            elapsed = time.time() - t0
            lines = []
            for item in result or []:
                box, text, score = item[0], item[1], float(item[2])
                xs = [p[0] for p in box]
                ys = [p[1] for p in box]
                lines.append({"text": text, "score": round(score, 4),
                              "bbox": [round(min(xs), 1), round(min(ys), 1),
                                       round(max(xs), 1), round(max(ys), 1)]})
            rec = {
                "page_id": page["page_id"], "page_type": page["page_type"],
                "file": page["file"], "sha256": page["sha256"], "page": page["page"],
                "engine": "rapidocr-onnxruntime", "engine_version": "installed",
                "settings": {"dpi": dpi, "preprocess": "none", "render": "pymupdf get_pixmap"},
                "elapsed_s": round(elapsed, 3), "n_lines": len(lines),
                "text": "\n".join(l["text"] for l in lines), "lines": lines,
                "date": "2026-12-13",
            }
            with open(out_path, "w", encoding="utf-8") as fh:
                json.dump(rec, fh, ensure_ascii=False)
            done += 1
            print(page["page_id"], dpi, "lines", len(lines), "s", round(elapsed, 2), flush=True)
    print("records written:", done)
    return 0


if __name__ == "__main__":
    sys.exit(main())
