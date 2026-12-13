#!/usr/bin/env python3
"""Line-level handwriting benchmark on the six regression pages, on CPU.

For each page the columns are cut from the fixture's column count, the page is
split into line bands with an ink projection, and every band is given to the
chosen recogniser. Raw text, box, and time are kept per line.

Scoring, against the six-page fixture:
  number_recall  - share of expected question numbers that appear as a leading
                   number in some line output. This measures the number, which
                   the fixture has checked against the source image. It is not
                   a transcription score.
  CER/WER        - only computed when --reference is given (a verified
                   transcription of that page). Otherwise NOT ESTABLISHED.

Usage:
  python tools/handwriting_benchmark.py --fixture eval/fixtures/readorder_regression_2026-12-13.json \
      --images ../archive_recovery/unresolved/images --out ../archive_recovery/reeval_2026-12-13/handwriting \
      --model microsoft/trocr-base-handwritten --pages N1-img-d179bd51bc05,N1-img-3db5f48395a5
"""
import argparse
import json
import os
import re
import sys
import time

import numpy as np
from PIL import Image

NUM_RE = re.compile(r"^\s*[\(]?\s*(\d{1,2})\s*[\.\)]?")


def line_boxes(gray, ink_thresh=200):
    """Line boxes via illumination normalisation, then a horizontal word-merge.

    A plain ink projection merges every line on these photographs: the ruled
    margin and page shadow keep ink on almost every row. Normalising the light
    and dilating horizontally first gives text-line components instead.
    """
    import cv2
    arr = np.asarray(gray, dtype=np.uint8)
    h, w = arr.shape
    bg = cv2.GaussianBlur(arr, (0, 0), 15)
    norm = cv2.divide(arr, bg, scale=255)
    _, bw = cv2.threshold(norm, ink_thresh, 255, cv2.THRESH_BINARY_INV)
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (max(9, w // 60), 2))
    d = cv2.dilate(bw, k, iterations=1)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(d, 8)
    boxes = []
    for i in range(1, n):
        x, y, ww, hh, _area = stats[i]
        if hh < 10 or hh > 0.12 * h or ww < 0.10 * w:
            continue
        boxes.append((int(y), int(x), int(ww), int(hh)))
    boxes.sort()
    return boxes


def make_engine(name):
    if name == "rapidocr":
        from rapidocr_onnxruntime import RapidOCR
        eng = RapidOCR()

        def run(crop):
            res, _ = eng(np.array(crop.convert("RGB")))
            return " ".join(r[1] for r in res).strip() if res else ""
        return run

    import torch
    from transformers import TrOCRProcessor, VisionEncoderDecoderModel
    proc = TrOCRProcessor.from_pretrained(name)
    model = VisionEncoderDecoderModel.from_pretrained(name).eval()

    def run(crop):
        im = crop.convert("RGB")
        h = im.size[1]
        if h and im.size[0] / h < 1.2:
            im = im.resize((int(h * 1.2) + 1, h))
        px = proc(images=im, return_tensors="pt").pixel_values
        with torch.no_grad():
            ids = model.generate(px, max_new_tokens=80)
        return proc.batch_decode(ids, skip_special_tokens=True)[0].strip()
    return run


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixture", required=True)
    ap.add_argument("--images", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default="microsoft/trocr-base-handwritten")
    ap.add_argument("--pages", default="")
    ap.add_argument("--y0", type=float, default=0.15)
    ap.add_argument("--y1", type=float, default=0.98)
    ap.add_argument("--max-lines", type=int, default=60)
    args = ap.parse_args()

    fx = json.load(open(args.fixture))
    wanted = {s for s in args.pages.split(",") if s}
    os.makedirs(args.out, exist_ok=True)
    raw_name = "raw_%s.jsonl" % re.sub(r"[^a-z0-9]+", "_", args.model.lower())
    raw_path = os.path.join(args.out, raw_name)
    summary = {"model": args.model, "date": "2026-12-13", "pages": []}

    with open(raw_path, "w") as raw:
        for page in fx["pages"]:
            pid = page["page_id"]
            if wanted and pid not in wanted:
                continue
            img_path = None
            for ext in (".jpg", ".png"):
                p = os.path.join(args.images, pid + ext)
                if os.path.exists(p):
                    img_path = p
                    break
            if not img_path:
                summary["pages"].append({"page_id": pid, "error": "image not found"})
                continue
            im = Image.open(img_path).convert("L")
            w, h = im.size
            cols = max(1, int(page.get("columns") or 1))
            run = make_engine(args.model)
            lines, times = [], []
            for c in range(cols):
                x0 = int(w * (0.015 + c * (0.97 / cols)))
                x1 = int(w * (0.015 + (c + 1) * (0.97 / cols)) - 4)
                col = im.crop((x0, int(h * args.y0), x1, int(h * args.y1)))
                rows = []
                for (y, xx, ww, hh) in line_boxes(col):
                    # a question number is often a separate component; merge any
                    # boxes that share a row band, then cut the full column width
                    if rows and y <= rows[-1][1] + 6:
                        rows[-1] = (rows[-1][0], max(rows[-1][1], y + hh))
                    else:
                        rows.append((y, y + hh))
                for (ya, yb) in rows[:args.max_lines]:
                    box = (max(0, x0 - 6), max(0, ya + int(h * args.y0) - 8),
                           min(w, x1 + 6), min(h, yb + int(h * args.y0) + 8))
                    crop = im.crop(box)
                    crop = crop.resize((crop.size[0] * 2, crop.size[1] * 2), Image.LANCZOS)
                    t = time.time()
                    try:
                        text = run(crop)
                    except Exception as exc:  # noqa: BLE001
                        text = "ERROR: %s" % exc
                    dt = time.time() - t
                    times.append(dt)
                    lines.append({"col": c, "bbox": [int(v) for v in box], "text": text, "sec": round(dt, 2)})
                    raw.write(json.dumps({"page_id": pid, "model": args.model, **lines[-1]}, ensure_ascii=False) + "\n")
            got = []
            for ln in lines:
                m = NUM_RE.match(ln["text"])
                if m:
                    got.append(int(m.group(1)))
            expected = page["expected_numbers"]
            found = sorted(set(n for n in got if n in expected))
            any_number = sorted({int(t) for ln in lines for t in re.findall(r"\b(\d{1,2})\b", ln["text"] or "")
                                 if int(t) in expected})
            summary["pages"].append({
                "page_id": pid,
                "document": page["document"],
                "columns": cols,
                "lines": len(lines),
                "non_empty": sum(1 for l in lines if l["text"] and not l["text"].startswith("ERROR")),
                "expected": len(expected),
                "numbers_found": len(found),
                "number_recall": round(len(found) / len(expected), 3) if expected else None,
                "number_found_anywhere": len(any_number),
                "mean_sec_per_line": round(sum(times) / len(times), 2) if times else None,
                "total_sec": round(sum(times), 1),
                "sample": [l["text"] for l in lines[:6]],
            })
            print(pid, summary["pages"][-1]["number_recall"], flush=True)

    spath = os.path.join(args.out, "summary_%s.json" % re.sub(r"[^a-z0-9]+", "_", args.model.lower()))
    with open(spath, "w") as fh:
        json.dump(summary, fh, indent=1)
    print("wrote", spath)
    return 0


if __name__ == "__main__":
    sys.exit(main())
