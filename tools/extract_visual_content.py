#!/usr/bin/env python3
"""Extract diagram regions, table regions, caption lines and formula candidates.

This is extraction, not interpretation: every output is a crop cut from the
source page plus the engine text found inside it. Nothing is guessed.

Inputs: the stored OCR line boxes (ocr_results.jsonl) and the preserved page
images. PDF pages are rendered on demand from their source file.

Outputs (under --out):
  diagrams/<visual_id>.png       cropped visual region
  tables/<visual_id>.png         cropped table region
  label_crops/<visual_id>.png    region sent to the recogniser
Manifests are written into --repo eval/.

Usage:
  python tools/extract_visual_content.py --ocr ../ocr-work/out/ocr_results.jsonl \
      --images ../archive_recovery/unresolved/images --inventory ../archive_recovery/pages/page_inventory.jsonl \
      --roots ../ocr-work/src --out ../archive_recovery/visuals_session7 --repo .
"""
import argparse
import hashlib
import json
import os
import re
import sys

import numpy as np
import cv2
from PIL import Image

CAPTION_RE = re.compile(r"\b(fig\.?|figure|table|diagram|flow ?chart|graph|chart)\b", re.I)
FORMULA_RE = re.compile(r"([A-Z][a-z]?\d+[A-Za-z0-9]*|[=→⇌]|\d+\s*°\s*C\b|cm\s*[23²³]|\b[A-Za-z]\d\s*[+\-])")
DIAGRAM_HINT = re.compile(r"\b(diagram|figure|fig\.|label|draw|structure|apparatus|circuit)\b", re.I)


def page_key(rec):
    return rec["key"]


def render_pdf(path, page_no, dpi=200):
    import pymupdf
    doc = pymupdf.open(path)
    pix = doc.load_page(page_no - 1).get_pixmap(dpi=dpi)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    return img


def find_pdf(sha, roots):
    for root in roots:
        for dirpath, _d, files in os.walk(root):
            for name in files:
                if not name.lower().endswith(".pdf"):
                    continue
                p = os.path.join(dirpath, name)
                try:
                    if hashlib.sha256(open(p, "rb").read()).hexdigest() == sha:
                        return p
                except OSError:
                    continue
    return None


def ink_mask(gray):
    arr = np.asarray(gray, dtype=np.uint8)
    bg = cv2.GaussianBlur(arr, (0, 0), 21)
    norm = cv2.divide(arr, bg, scale=255)
    _, bw = cv2.threshold(norm, 190, 255, cv2.THRESH_BINARY_INV)
    bw = cv2.morphologyEx(bw, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    return bw


def table_lines(gray):
    arr = np.asarray(gray, dtype=np.uint8)
    bw = cv2.adaptiveThreshold(arr, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 25, 12)
    h, w = bw.shape
    horiz = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (max(20, w // 12), 1)))
    vert = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, max(20, h // 12))))
    return horiz, vert


def grid_boxes(horiz, vert, w, h):
    grid = cv2.add(horiz, vert)
    n, _lab, stats, _ = cv2.connectedComponentsWithStats(cv2.dilate(grid, np.ones((3, 3), np.uint8)), 8)
    boxes = []
    for i in range(1, n):
        x, y, ww, hh, area = stats[i]
        if ww > 0.25 * w and hh > 0.05 * h:
            boxes.append((int(x), int(y), int(ww), int(hh)))
    return boxes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ocr", required=True)
    ap.add_argument("--images", required=True)
    ap.add_argument("--inventory", required=True)
    ap.add_argument("--roots", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--pages", default="", help="comma separated page ids; empty = all pages with an image")
    ap.add_argument("--max-pages", type=int, default=400)
    ap.add_argument("--region-ocr-scale", type=float, default=1.5)
    ap.add_argument("--max-visuals-per-page", type=int, default=3)
    ap.add_argument("--max-region-px", type=int, default=900000, help="skip OCR on oversized regions")
    args = ap.parse_args()

    os.makedirs(os.path.join(args.out, "diagrams"), exist_ok=True)
    os.makedirs(os.path.join(args.out, "tables"), exist_ok=True)
    os.makedirs(os.path.join(args.out, "label_crops"), exist_ok=True)

    inv = {r["page_id"]: r for r in (json.loads(l) for l in open(args.inventory) if l.strip())}
    ocr = {}
    for l in open(args.ocr):
        rec = json.loads(l)
        ocr[rec["key"]] = rec

    # page_id -> ocr record
    by_sha = {}
    for key, rec in ocr.items():
        try:
            kind, sha = key.split(":")[0], key.split(":")[1]
        except IndexError:
            continue
        by_sha.setdefault((kind, sha[:12]), rec)
    by_pid = {}
    for pid in inv:
        kind = "pdf" if "pdf" in pid else "img"
        sha12 = pid.split("-")[2][:12]
        rec = by_sha.get((kind, sha12))
        if rec:
            by_pid[pid] = rec

    wanted = [s for s in args.pages.split(",") if s]
    if not wanted:
        wanted = [pid for pid in by_pid
                  if os.path.exists(os.path.join(args.images, pid + ".jpg"))]
    wanted = wanted[:args.max_pages]
    print("pages to scan:", len(wanted))

    from rapidocr_onnxruntime import RapidOCR
    engine = RapidOCR()

    diagrams, tables, captions, formulas = [], [], [], []
    pdf_cache = {}

    for pid in wanted:
        path = os.path.join(args.images, pid + ".jpg")
        rec = by_pid.get(pid, {})
        if os.path.exists(path):
            img = Image.open(path).convert("RGB")
            box_scale = 1.0
        elif "pdf" in pid and pid in inv:
            meta = inv[pid]
            if meta["sha256"] not in pdf_cache:
                pdf_cache[meta["sha256"]] = find_pdf(meta["sha256"], args.roots)
            src = pdf_cache[meta["sha256"]]
            if not src:
                continue
            img = render_pdf(src, meta["page"], 200)
            # stored pdf boxes are at 300 dpi or in points; the visual pass only
            # needs a rough mask, so scale stored boxes when they overflow
            box_scale = None
        else:
            continue

        gray = np.asarray(img.convert("L"))
        h, w = gray.shape
        if box_scale is None:
            ys = [b["bbox"][3] for b in rec.get("lines", []) if "bbox" in b]
            oh = max(ys) if ys else h
            box_scale = h / oh if oh > 0 else 1.0
        lines = rec.get("lines", [])
        texts = [l.get("text", "") for l in lines]

        mask = ink_mask(gray)
        for l in lines:
            b = l.get("bbox")
            if not b:
                continue
            x0, y0, x1, y1 = [int(v * box_scale) for v in b]
            cv2.rectangle(mask, (max(0, x0 - 3), max(0, y0 - 3)), (min(w - 1, x1 + 3), min(h - 1, y1 + 3)), 0, -1)

        # diagram regions: large residual ink blocks
        closed = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
        n, _lab, stats, _ = cv2.connectedComponentsWithStats(closed, 8)
        page_has_hint = bool(DIAGRAM_HINT.search("\n".join(texts)))
        k = 0
        for i in range(1, n):
            x, y, ww, hh, area = stats[i]
            if hh < 0.06 * h or ww < 0.10 * w:
                continue
            if area < 0.004 * w * h:
                continue
            if ww * hh > 0.55 * w * h:
                continue
            if k >= args.max_visuals_per_page:
                break
            k += 1
            vid = "%s-D%02d" % (pid, k)
            pad = 6
            box = (max(0, x - pad), max(0, y - pad), min(w, x + ww + pad), min(h, y + hh + pad))
            crop = img.crop(box)
            cpath = os.path.join(args.out, "diagrams", vid + ".png")
            crop.save(cpath)
            reg = crop.convert("RGB")
            reg = reg.resize((int(reg.size[0] * args.region_ocr_scale), int(reg.size[1] * args.region_ocr_scale)), Image.LANCZOS)
            lpath = os.path.join(args.out, "label_crops", vid + ".png")
            reg.save(lpath)
            res = None
            if reg.size[0] * reg.size[1] <= args.max_region_px:
                res, _ = engine(np.array(reg))
            labels = []
            for item in (res or []):
                poly = item[0]
                xs = [float(p[0]) for p in poly]
                ys = [float(p[1]) for p in poly]
                labels.append({"text": str(item[1]), "score": round(float(item[2]), 3),
                               "bbox_in_crop": [int(min(xs) / args.region_ocr_scale), int(min(ys) / args.region_ocr_scale),
                                                int(max(xs) / args.region_ocr_scale), int(max(ys) / args.region_ocr_scale)]})
            diagrams.append({
                "visual_id": vid,
                "page_id": pid,
                "archive": rec.get("archive"),
                "file": rec.get("file"),
                "page": rec.get("page"),
                "bbox": [int(v) for v in box],
                "crop_path": os.path.relpath(cpath, os.path.dirname(args.out.rstrip("/"))),
                "label_candidates": labels,
                "diagram_hint_in_page_text": page_has_hint,
                "extraction_method": "residual ink block after masking OCR text lines",
                "status": "UNVERIFIED_EXTRACTION",
                "date": "2026-12-13",
            })

        # table regions: long horizontal and vertical rules
        horiz, vert = table_lines(gray)
        for (x, y, ww, hh) in grid_boxes(horiz, vert, w, h):
            k += 1
            vid = "%s-T%02d" % (pid, k)
            crop = img.crop((x, y, x + ww, y + hh))
            cpath = os.path.join(args.out, "tables", vid + ".png")
            crop.save(cpath)
            reg = crop.convert("RGB")
            reg = reg.resize((int(reg.size[0] * 1.2), int(reg.size[1] * 1.2)), Image.LANCZOS)
            res = None
            if reg.size[0] * reg.size[1] <= args.max_region_px:
                res, _ = engine(np.array(reg))
            cells = []
            for r in (res or []):
                xs = [float(p[0]) for p in r[0]]
                ys = [float(p[1]) for p in r[0]]
                cells.append({"text": str(r[1]), "score": round(float(r[2]), 3),
                              "bbox_in_table": [int(min(xs) / 1.2), int(min(ys) / 1.2),
                                                int(max(xs) / 1.2), int(max(ys) / 1.2)]})
            tables.append({
                "table_id": vid,
                "page_id": pid,
                "bbox": [int(x), int(y), int(ww), int(hh)],
                "crop_path": os.path.relpath(cpath, os.path.dirname(args.out.rstrip("/"))),
                "cells": cells,
                "row_estimate": None,
                "col_estimate": None,
                "extraction_method": "long-rule grid detection then cell OCR",
                "status": "UNVERIFIED_EXTRACTION" if cells else "NO_TEXT_RECOGNISED",
                "date": "2026-12-13",
            })

        for l in lines:
            t = (l.get("text") or "").strip()
            b = l.get("bbox")
            if not t or not b:
                continue
            if CAPTION_RE.search(t) and len(t) < 160:
                captions.append({
                    "caption_id": "%s-C%03d" % (pid, len(captions) % 1000),
                    "page_id": pid,
                    "text_candidate": t,
                    "bbox": b,
                    "engine_score": l.get("score"),
                    "status": "OCR_CANDIDATE",
                    "note": "caption keyword found in this OCR line; not checked against the page image",
                })
            m = FORMULA_RE.search(t)
            if m:
                formulas.append({
                    "formula_id": "%s-F%03d" % (pid, len(formulas) % 1000),
                    "page_id": pid,
                    "text_candidate": t[:200],
                    "matched": m.group(0),
                    "bbox": b,
                    "engine_score": l.get("score"),
                    "status": "OCR_CANDIDATE",
                    "note": "pattern match in OCR text only; symbol identities not verified",
                })

    for name, rows in (("diagram_inventory_session7", diagrams),
                       ("table_inventory_session7", tables),
                       ("caption_inventory_session7", captions),
                       ("formula_inventory_session7", formulas)):
        p = os.path.join(args.repo, "eval", name + ".jsonl")
        with open(p, "w") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(name, len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
