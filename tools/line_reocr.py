#!/usr/bin/env python3
"""Re-OCR a page line by line with a chosen engine, on the original pixels.

Why: the stored full-page OCR merges the number and the question text, and the
engine's layout step then loses some numbers (Tissues 1 and 4, Journey 1). This
tool cuts the page into text lines with a horizontal ink projection, pads each
line, scales it, and runs the recogniser on the line alone. Nothing is invented:
the output is raw engine text from the original image.

Engines:
  rapidocr  (default) - rapidocr-onnxruntime, line crop recognition
  trocr               - microsoft/trocr-base-handwritten, CPU, for handwriting

Usage:
  python tools/line_reocr.py --image page.jpg --out result.json \
      --x0 0.04 --x1 0.98 --y0 0.18 --y1 0.60 --engine rapidocr --scale 2
"""
import argparse
import json
import os
import sys

import numpy as np
from PIL import Image


def bands(gray, y0, y1, min_gap=4, min_h=8):
    arr = np.asarray(gray, dtype=np.uint8)
    ink = (arr < 160).sum(axis=1)
    rows = np.where(ink > max(2, arr.shape[1] * 0.002))[0]
    rows = rows[(rows >= y0) & (rows < y1)]
    if len(rows) == 0:
        return []
    out, start, prev = [], rows[0], rows[0]
    for r in rows[1:]:
        if r - prev > min_gap:
            if prev - start >= min_h:
                out.append((start, prev))
            start = r
        prev = r
    if prev - start >= min_h:
        out.append((start, prev))
    return out


def run_rapidocr(crop):
    from rapidocr_onnxruntime import RapidOCR
    global _RAPID
    try:
        _RAPID
    except NameError:
        _RAPID = RapidOCR()
    res, _ = _RAPID(np.array(crop.convert("RGB")))
    if not res:
        return ""
    return " ".join(r[1] for r in res).strip()


_TROCR = {}


def run_trocr(crop, model_name="microsoft/trocr-base-handwritten"):
    import torch
    from transformers import TrOCRProcessor, VisionEncoderDecoderModel
    if model_name not in _TROCR:
        proc = TrOCRProcessor.from_pretrained(model_name)
        model = VisionEncoderDecoderModel.from_pretrained(model_name)
        model.eval()
        _TROCR[model_name] = (proc, model)
    proc, model = _TROCR[model_name]
    im = crop.convert("RGB")
    h = im.size[1]
    if h > 0 and im.size[0] / h < 1.2:
        im = im.resize((int(h * 1.2) + 1, h))
    px = proc(images=im, return_tensors="pt").pixel_values
    with torch.no_grad():
        ids = model.generate(px, max_new_tokens=96)
    return proc.batch_decode(ids, skip_special_tokens=True)[0].strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--image", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--x0", type=float, default=0.0)
    ap.add_argument("--x1", type=float, default=1.0)
    ap.add_argument("--y0", type=float, default=0.0)
    ap.add_argument("--y1", type=float, default=1.0)
    ap.add_argument("--scale", type=float, default=2.0)
    ap.add_argument("--padding", type=int, default=10)
    ap.add_argument("--engine", default="rapidocr, trocr".replace(" ", ""))
    ap.add_argument("--margin-only", action="store_true", help="crop only the left margin strip of each band")
    ap.add_argument("--margin-frac", type=float, default=0.12)
    args = ap.parse_args()

    im = Image.open(args.image).convert("L")
    w, h = im.size
    x0, x1 = int(args.x0 * w), int(args.x1 * w)
    y0, y1 = int(args.y0 * h), int(args.y1 * h)
    gray_box = im.crop((x0, y0, x1, y1))
    found = [(int(a), int(b)) for a, b in bands(gray_box, 0, gray_box.size[1])]

    engines = [e for e in args.engine.split(",") if e]
    out = {"image": args.image, "region_frac": [args.x0, args.y0, args.x1, args.y1],
           "scale": args.scale, "engine": engines, "lines": []}
    for (a, b) in found:
        box = (x0, y0 + a - args.padding, x0 + (int((x1 - x0) * args.margin_frac) if args.margin_only else (x1 - x0)),
               y0 + b + args.padding)
        box = (max(0, box[0]), max(0, box[1]), min(w, box[2]), min(h, box[3]))
        crop = im.crop(box)
        crop = crop.resize((max(1, int(crop.size[0] * args.scale)), max(1, int(crop.size[1] * args.scale))), Image.LANCZOS)
        rec = {"bbox_abs": [int(v) for v in box], "ocr": {}}
        for eng in engines:
            try:
                text = run_rapidocr(crop) if eng == "rapidocr" else run_trocr(crop)
                rec["ocr"][eng] = str(text)
            except Exception as exc:  # noqa: BLE001
                rec["ocr"][eng] = "ERROR: %s" % exc
        out["lines"].append(rec)

    with open(args.out, "w") as fh:
        json.dump(out, fh, indent=1)
    print("lines:", len(out["lines"]), "engines:", engines, "->", args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
