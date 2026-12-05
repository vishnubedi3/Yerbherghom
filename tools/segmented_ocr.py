#!/usr/bin/env python3
"""Three-stage, confidence-gated OCR for scanned school worksheets.

Stages
------
1. Tesseract line OCR. Lines scoring >= 60/100 are retained provisionally.
2. RapidOCR retries lines below 60. Scores >= 90/100 are promoted.
3. Remaining lines are retried with available independent engines (PaddleOCR,
   EasyOCR, and multiple Tesseract image variants). The best candidate and all
   engine evidence are preserved; unresolved text is flagged, never fabricated.

Blind-spot mitigations added on branch 001
------------------------------------------
* Tesseract is now optional: if the binary is missing the pipeline falls back
  to a full-image RapidOCR pass instead of failing the whole input.
* A full-image RapidOCR pass runs on every page to recover lines that Tesseract
  missed entirely (including the zero-output Tesseract cases).
* Deskewing is applied before OCR to correct photographed-page tilt.
* Tesseract is run with both PSM 6 and PSM 11 and the results are merged.
* Consensus ranking now rewards fuzzy agreement, not only byte-identical text.

Confidence values are engine-reported heuristics, not calibrated probabilities
of correctness. A 90 score does NOT prove 90% transcription accuracy.

Examples
--------
python tools/segmented_ocr.py scan.jpg --output scan_ocr.json
python tools/segmented_ocr.py scans/ --output scans_ocr.json
python tools/segmented_ocr.py archive.pdf --dpi 300 --output archive_ocr.json
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import traceback
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

import cv2
import numpy as np
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

STAGE1_THRESHOLD = 60.0
STAGE2_THRESHOLD = 90.0
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".webp"}
PDF_SUFFIXES = {".pdf"}


def tesseract_available() -> bool:
    """Return True when the tesseract binary can be invoked."""
    return shutil.which("tesseract") is not None


def deskew_image(image: Image.Image) -> Image.Image:
    """Correct small skew in photographed pages using a projection/min-area method.

    Returns the original image unchanged when skew is negligible, extreme, or
    cannot be estimated reliably.
    """
    try:
        rgb = np.asarray(image.convert("RGB"))
        gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        thr = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
        coords = np.column_stack(np.where(thr > 0))
        if coords.shape[0] < 100:
            return image
        rect = cv2.minAreaRect(coords)
        angle = rect[-1]
        if angle < -45:
            angle = 90 + angle
        if abs(angle) < 0.5 or abs(angle) > 15:
            return image
        (h, w) = gray.shape[:2]
        center = (w // 2, h // 2)
        matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(
            rgb, matrix, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE
        )
        return Image.fromarray(rotated)
    except Exception:
        return image


def image_variants(image: Image.Image) -> dict[str, Image.Image]:
    """Create reproducible, non-destructive variants for OCR retries."""
    rgb = image.convert("RGB")
    gray = cv2.cvtColor(np.asarray(rgb), cv2.COLOR_RGB2GRAY)
    # Upscale small scans before thresholding.
    scale = max(1.0, min(2.5, 1800 / max(gray.shape)))
    if scale > 1:
        gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(gray)
    denoised = cv2.fastNlMeansDenoising(clahe, None, 10, 7, 21)
    adaptive = cv2.adaptiveThreshold(
        denoised, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 11
    )
    pil_gray = Image.fromarray(gray)
    # scikit-image is an additional optional preprocessing path.
    try:
        from skimage.filters import threshold_sauvola
        threshold = threshold_sauvola(gray, window_size=31)
        sauvola = ((gray > threshold) * 255).astype("uint8")
    except Exception:
        sauvola = adaptive
    return {
        "original": rgb,
        "deskewed": deskew_image(rgb),
        "clahe": Image.fromarray(clahe),
        "denoised": Image.fromarray(denoised),
        "adaptive": Image.fromarray(adaptive),
        "sauvola": Image.fromarray(sauvola),
        "sharpened": pil_gray.filter(ImageFilter.UnsharpMask(radius=2, percent=180, threshold=3)),
        "contrast": ImageOps.autocontrast(pil_gray),
    }


def _group_tesseract_lines(data: dict[str, list]) -> list[dict[str, Any]]:
    groups: dict[tuple, list] = defaultdict(list)
    n = len(data.get("text", []))
    for i in range(n):
        text = str(data["text"][i]).strip()
        try:
            conf = float(data["conf"][i])
        except (ValueError, TypeError):
            conf = -1
        if not text or conf < 0:
            continue
        key = (data["page_num"][i], data["block_num"][i],
               data["par_num"][i], data["line_num"][i])
        groups[key].append((text, conf, int(data["left"][i]), int(data["top"][i]),
                            int(data["width"][i]), int(data["height"][i])))
    lines = []
    for words in groups.values():
        x0 = min(w[2] for w in words); y0 = min(w[3] for w in words)
        x1 = max(w[2] + w[4] for w in words); y1 = max(w[3] + w[5] for w in words)
        lines.append({
            "text": " ".join(w[0] for w in words),
            "confidence": float(np.mean([w[1] for w in words])),
            "bbox": [x0, y0, x1, y1],
        })
    return sorted(lines, key=lambda x: (x["bbox"][1], x["bbox"][0]))


def tesseract_lines(image: Image.Image, psm: int = 6) -> list[dict[str, Any]]:
    if not tesseract_available():
        return []
    data = pytesseract.image_to_data(
        image, config=f"--oem 1 --psm {psm}", output_type=pytesseract.Output.DICT
    )
    return [dict(line, engine="tesseract") for line in _group_tesseract_lines(data)]


def _rapid_engine():
    from rapidocr_onnxruntime import RapidOCR
    return RapidOCR()


def _rapid_read(engine, image: Image.Image) -> list[dict[str, Any]]:
    result, _ = engine(np.asarray(image.convert("RGB")))
    out = []
    for item in result or []:
        box, text, score = item[0], str(item[1]), float(item[2])
        xs = [p[0] for p in box]; ys = [p[1] for p in box]
        out.append({"text": text, "engine": "rapidocr", "confidence": score * 100,
                    "bbox": [int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys))]})
    return out


def _paddle_engine():
    from paddleocr import PaddleOCR
    return PaddleOCR(use_angle_cls=True, lang="en", show_log=False)


def _paddle_read(engine, image: Image.Image) -> list[dict[str, Any]]:
    result = engine.ocr(np.asarray(image.convert("RGB")), cls=True)
    out = []
    for page in result or []:
        for item in page or []:
            box, pair = item
            xs = [p[0] for p in box]; ys = [p[1] for p in box]
            out.append({"text": str(pair[0]), "confidence": float(pair[1]) * 100,
                        "bbox": [int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys))]})
    return out


def _easy_engine():
    import easyocr
    return easyocr.Reader(["en"], gpu=False, verbose=False)


def _easy_read(engine, image: Image.Image) -> list[dict[str, Any]]:
    result = engine.readtext(np.asarray(image.convert("RGB")), detail=1, paragraph=False)
    out = []
    for box, text, score in result:
        xs = [p[0] for p in box]; ys = [p[1] for p in box]
        out.append({"text": str(text), "confidence": float(score) * 100,
                    "bbox": [int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys))]})
    return out


def crop_line(image: Image.Image, bbox: list[int], pad: int = 14) -> Image.Image:
    x0, y0, x1, y1 = bbox
    return image.crop((max(0, x0 - pad), max(0, y0 - pad),
                       min(image.width, x1 + pad), min(image.height, y1 + pad)))


def _bbox_iou(a, b) -> float:
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    ix0, iy0 = max(ax0, bx0), max(ay0, by0)
    ix1, iy1 = min(ax1, bx1), min(ay1, by1)
    iw, ih = max(0, ix1 - ix0), max(0, iy1 - iy0)
    inter = iw * ih
    area_a = max(1, (ax1 - ax0) * (ay1 - ay0))
    area_b = max(1, (bx1 - bx0) * (by1 - by0))
    return inter / float(area_a + area_b - inter + 1e-9)


def _merge_seed_lines(tess_lines: list[dict], rapid_lines: list[dict]) -> list[dict]:
    """Merge Tesseract and full-image RapidOCR seeds, dropping near-duplicates."""
    seeds = list(tess_lines)
    for r in rapid_lines:
        # Check against existing seeds; skip if overlapping.
        dup = False
        for s in seeds:
            if _bbox_iou(s["bbox"], r["bbox"]) > 0.35:
                # keep the higher-confidence one
                if r["confidence"] > s["confidence"]:
                    s["text"] = r["text"]
                    s["confidence"] = r["confidence"]
                    s["engine"] = r["engine"]
                    s["bbox"] = r["bbox"]
                dup = True
                break
        if not dup:
            seeds.append(dict(r))
    # Sort by vertical position.
    seeds.sort(key=lambda x: (x["bbox"][1], x["bbox"][0]))
    return seeds


def _normalize_text(text: str) -> str:
    return re.sub(r"\W+", "", text).casefold()


def _best_candidate(candidates: list[dict[str, Any]]) -> dict[str, Any] | None:
    usable = [x for x in candidates if x.get("text", "").strip()]
    if not usable:
        return None
    # Reward independent agreement without allowing a weak engine to dominate.
    for item in usable:
        norm = _normalize_text(item["text"])
        exact = 0
        fuzzy = 0.0
        for other in usable:
            if other is item:
                continue
            onorm = _normalize_text(other["text"])
            if not onorm or not norm:
                continue
            if onorm == norm:
                exact += 1
            else:
                fuzzy = max(fuzzy, SequenceMatcher(None, norm, onorm).ratio())
        item["agreement"] = exact
        item["fuzzy_agreement"] = fuzzy
        item["rank"] = item["confidence"] + min(12, exact * 10) + int(fuzzy * 6)
    return max(usable, key=lambda x: x["rank"])


def process_image(image: Image.Image, source: str, page: int = 1,
                  enable_paddle: bool = False, enable_easy: bool = False) -> dict[str, Any]:
    image = deskew_image(image)
    variants = image_variants(image)
    base = variants["clahe"]
    deskewed_rgb = variants["deskewed"]

    # Tesseract seeds: PSM 6 and PSM 11 on the clahe variant.
    tess_seeds: list[dict] = []
    if tesseract_available():
        for psm in (6, 11):
            for line in tesseract_lines(base, psm=psm):
                # dedup by IoU
                if any(_bbox_iou(line["bbox"], s["bbox"]) > 0.5 for s in tess_seeds):
                    continue
                tess_seeds.append(line)

    # Full-image RapidOCR pass (recovers lines Tesseract missed / zero-output cases).
    rapid_full: list[dict] = []
    rapid_engine = None
    try:
        rapid_engine = _rapid_engine()
        for cand_img in (image, base, deskewed_rgb):
            for r in _rapid_read(rapid_engine, cand_img):
                if not any(_bbox_iou(r["bbox"], x["bbox"]) > 0.5 for x in rapid_full):
                    rapid_full.append(r)
    except Exception:
        rapid_full = []

    seeds = _merge_seed_lines(tess_seeds, rapid_full)

    # If everything failed (no seeds), run RapidOCR on the whole image as a last
    # resort and treat each result as a seed.
    if not seeds and rapid_full:
        seeds = list(rapid_full)
    if not seeds:
        # Last resort: try RapidOCR lazily.
        try:
            if rapid_engine is None:
                rapid_engine = _rapid_engine()
            seeds = _rapid_read(rapid_engine, image)
        except Exception:
            seeds = []

    output_lines = []
    rapid = rapid_engine
    paddle = None
    easy = None

    for idx, first in enumerate(seeds, start=1):
        record = {"line": idx, "bbox": first["bbox"], "stage1": first,
                  "stage2": None, "stage3": [], "status": None}
        if first["confidence"] >= STAGE1_THRESHOLD:
            record["status"] = "stage1_pass"
            record["final"] = first
            output_lines.append(record)
            continue

        crop = crop_line(base, first["bbox"])
        stage2_candidates = []
        try:
            if rapid is None:
                rapid = _rapid_engine()
            stage2_candidates = _rapid_read(rapid, crop)
        except Exception as exc:
            record["stage2_error"] = f"{type(exc).__name__}: {exc}"
        best2 = _best_candidate(stage2_candidates)
        record["stage2"] = best2
        if best2 and best2["confidence"] >= STAGE2_THRESHOLD:
            record["status"] = "stage2_pass"
            record["final"] = best2
            output_lines.append(record)
            continue

        # Hard cases: multiple independent OCR engines plus preprocessing variants.
        candidates = list(stage2_candidates)
        for variant_name in ("denoised", "adaptive", "sauvola", "sharpened", "contrast"):
            try:
                v = crop_line(variants[variant_name], first["bbox"])
                for retry in tesseract_lines(v, psm=11):
                    retry["engine"] = f"tesseract_{variant_name}"
                    candidates.append(retry)
            except Exception as exc:
                record.setdefault("stage3_errors", []).append(str(exc))
        if enable_paddle:
            try:
                if paddle is None:
                    paddle = _paddle_engine()
                for item in _paddle_read(paddle, crop):
                    item["engine"] = "paddleocr"; candidates.append(item)
            except Exception as exc:
                record.setdefault("stage3_errors", []).append(f"PaddleOCR: {exc}")
        if enable_easy:
            try:
                if easy is None:
                    easy = _easy_engine()
                for item in _easy_read(easy, crop):
                    item["engine"] = "easyocr"; candidates.append(item)
            except Exception as exc:
                record.setdefault("stage3_errors", []).append(f"EasyOCR: {exc}")

        best3 = _best_candidate(candidates)
        record["stage3"] = candidates
        record["final"] = best3 or first
        record["status"] = (
            "stage3_recovered" if best3 and best3["confidence"] >= STAGE2_THRESHOLD
            else "needs_review"
        )
        output_lines.append(record)

    text = "\n".join(x.get("final", {}).get("text", "") for x in output_lines)
    return {
        "source": source, "page": page, "image_size": list(image.size),
        "thresholds": {"stage1": STAGE1_THRESHOLD, "stage2": STAGE2_THRESHOLD},
        "line_count": len(output_lines), "text": text, "lines": output_lines,
        "summary": {
            "stage1_pass": sum(x["status"] == "stage1_pass" for x in output_lines),
            "stage2_pass": sum(x["status"] == "stage2_pass" for x in output_lines),
            "stage3_recovered": sum(x["status"] == "stage3_recovered" for x in output_lines),
            "needs_review": sum(x["status"] == "needs_review" for x in output_lines),
        },
    }


def load_pages(path: Path, dpi: int) -> list[Image.Image]:
    if path.suffix.lower() in IMAGE_SUFFIXES:
        return [Image.open(path).convert("RGB")]
    if path.suffix.lower() in PDF_SUFFIXES:
        try:
            import pymupdf
            doc = pymupdf.open(path)
            pages = []
            for page in doc:
                pix = page.get_pixmap(matrix=pymupdf.Matrix(dpi / 72, dpi / 72), alpha=False)
                pages.append(Image.frombytes("RGB", [pix.width, pix.height], pix.samples))
            doc.close()
            return pages
        except ImportError as exc:
            raise RuntimeError("PDF input requires PyMuPDF: pip install pymupdf") from exc
    raise ValueError(f"Unsupported input type: {path.suffix}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--dpi", type=int, default=300)
    parser.add_argument("--paddle", action="store_true", help="Enable optional PaddleOCR final-stage engine.")
    parser.add_argument("--easyocr", action="store_true", help="Enable optional EasyOCR final-stage engine.")
    args = parser.parse_args()
    paths = sorted(args.input.rglob("*")) if args.input.is_dir() else [args.input]
    paths = [p for p in paths if p.is_file() and p.suffix.lower() in IMAGE_SUFFIXES | PDF_SUFFIXES]
    report = {"pipeline": "three-stage-segmented-ocr", "engine_order": [
        "Tesseract", "RapidOCR", "PaddleOCR/EasyOCR + Tesseract variants"
    ], "inputs": [], "errors": []}
    for path in paths:
        try:
            pages = load_pages(path, args.dpi)
            for page_no, page in enumerate(pages, start=1):
                report["inputs"].append(process_image(
                    page, str(path), page_no, args.paddle, args.easyocr
                ))
        except Exception as exc:
            report["errors"].append({"source": str(path),
                                     "error": f"{type(exc).__name__}: {exc}"})
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 1 if report["errors"] or not report["inputs"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
