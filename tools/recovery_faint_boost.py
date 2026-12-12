#!/usr/bin/env python3
"""Test contrast enhancement on the faint unresolved pages.

Usage:
  python tools/recovery_faint_boost.py --work WORK --out OUT [--limit N]
                                       [--dpi 300] [--variants raw,clahe,...]

The triage step marked 39 pages as ``faint_page_needs_contrast_boost`` and gave
that advice without testing it. This tool does the test: it renders each page at
300 dpi and runs the same RapidOCR engine over several preprocessing variants,
then writes every variant's text. Nothing is thrown away, so a later reader can
compare the raw render with each enhanced copy.

Variants (all start from the 300 dpi render, so they differ only in processing):

  raw            control: grey render, no change
  clahe          local histogram equalisation (clip 2.0, 8x8 tiles)
  unsharp        light unsharp mask, no contrast change
  otsu           global Otsu threshold (binarise)
  sauvola        local Sauvola threshold (window 25, k 0.2)
  deskew_clahe   estimate skew, rotate back, then CLAHE

Each page/variant result is appended immediately, so a stopped run resumes and
skips the pages it already has.

Input:  OUT/unresolved/triage.jsonl, OUT/pages/page_inventory.jsonl
        WORK/src/{needed1,needed2}/<file>
Output: OUT/faint_boost/text/<page_id>__<variant>.txt
        OUT/faint_boost/images/<page_id>__<variant>.png   (kept for inspection)
        OUT/faint_boost/results.jsonl
        OUT/faint_boost/summary.json

What this measures: whether a variant produces more usable text than the raw
render on the same page. It does not measure accuracy. Mean OCR score is stored
for reference only and is never used to pick or praise a variant.
"""
import argparse
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recovery_questions import STRONG, WEAK_Q, WEAK_PAREN, ROMAN  # noqa: E402
from recovery_reocr_typed import rules_for, usability  # noqa: E402

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import pymupdf  # noqa: E402
from rapidocr_onnxruntime import RapidOCR  # noqa: E402

DEFAULT_EFFORT = "faint_page_needs_contrast_boost"
DEFAULT_VARIANTS = ["raw", "clahe", "unsharp", "otsu", "sauvola", "deskew_clahe"]


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def to_grey(bgr):
    if bgr.ndim == 2:
        return bgr
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)


def apply_variant(name, bgr):
    """Return the processed image for one variant name."""
    grey = to_grey(bgr)
    if name == "raw":
        return grey
    if name == "clahe":
        return cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(grey)
    if name == "unsharp":
        blur = cv2.GaussianBlur(grey, (0, 0), 1.2)
        return cv2.addWeighted(grey, 1.6, blur, -0.6, 0)
    if name == "otsu":
        _, out = cv2.threshold(grey, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        return out
    if name == "sauvola":
        return sauvola(grey)
    if name == "deskew_clahe":
        return cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(deskew(grey))
    raise ValueError("unknown variant %s" % name)


def sauvola(grey, window=25, k=0.2, r=128.0):
    """Local threshold using the integral-image mean and standard deviation."""
    f = grey.astype(np.float32)
    win = (window, window)
    mean = cv2.boxFilter(f, -1, win, normalize=True, borderType=cv2.BORDER_REPLICATE)
    sq = cv2.boxFilter(f * f, -1, win, normalize=True, borderType=cv2.BORDER_REPLICATE)
    std = np.sqrt(np.maximum(sq - mean * mean, 0))
    thresh = mean * (1.0 + k * (std / r - 1.0))
    out = np.where(f > thresh, 255, 0).astype(np.uint8)
    return out


def deskew(grey):
    """Rotate the page so the dominant ink direction is horizontal."""
    inv = cv2.threshold(grey, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
    coords = cv2.findNonZero(inv)
    if coords is None or len(coords) < 50:
        return grey
    angle = cv2.minAreaRect(coords)[-1]
    if angle < -45:
        angle = 90 + angle
    elif angle > 45:
        angle = angle - 90
    if abs(angle) < 0.2 or abs(angle) > 15:
        return grey
    h, w = grey.shape[:2]
    m = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1.0)
    return cv2.warpAffine(grey, m, (w, h), flags=cv2.INTER_CUBIC,
                          borderMode=cv2.BORDER_REPLICATE)


def render_page(row, page, roots, dpi, photo_cache):
    """Return a BGR image for one inventory row (PDF page or photograph)."""
    path = os.path.join(roots[row["archive"]], row["file"])
    if row["medium"] == "pdf_page":
        with pymupdf.open(path) as doc:
            pix = doc[page["page"] - 1].get_pixmap(dpi=dpi)
            arr = np.frombuffer(pix.samples, dtype=np.uint8)
            arr = arr.reshape(pix.height, pix.width, pix.n)
            if pix.n >= 3:
                return cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)
            return cv2.cvtColor(arr, cv2.COLOR_GRAY2BGR)
    img = photo_cache.get(path)
    if img is None:
        img = cv2.imread(path, cv2.IMREAD_COLOR)
        photo_cache[path] = img
    if img is None:
        raise RuntimeError("cannot read image %s" % path)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--effort", default=DEFAULT_EFFORT)
    ap.add_argument("--variants", default=",".join(DEFAULT_VARIANTS))
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    work = os.path.abspath(args.work)
    out = os.path.abspath(args.out)
    src = os.path.join(os.path.dirname(work), "src")
    roots = {"N1": os.path.join(src, "needed1"), "N2": os.path.join(src, "needed2")}
    variants = [v.strip() for v in args.variants.split(",") if v.strip()]

    res_dir = os.path.join(out, "faint_boost")
    text_dir = os.path.join(res_dir, "text")
    img_dir = os.path.join(res_dir, "images")
    os.makedirs(text_dir, exist_ok=True)
    os.makedirs(img_dir, exist_ok=True)
    results_path = os.path.join(res_dir, "results.jsonl")

    triage = load_jsonl(os.path.join(out, "unresolved", "triage.jsonl"))
    targets = [r for r in triage if r["effort"] == args.effort]
    if not targets:
        print("no pages match effort %s" % args.effort, file=sys.stderr)
        return 1
    pages = {p["page_id"]: p for p in
             load_jsonl(os.path.join(out, "pages", "page_inventory.jsonl"))
             if p.get("page_id")}
    done = {(r["page_id"], r["variant"]) for r in load_jsonl(results_path)}

    todo = []
    for t in targets:
        for v in variants:
            if (t["page_id"], v) not in done:
                todo.append((t, v))
    if args.limit:
        todo = todo[:args.limit]
    print("pages %d, variants %d, runs this session %d"
          % (len(targets), len(variants), len(todo)), flush=True)

    engine = None
    photo_cache = {}
    started = time.time()
    for i, (row, variant) in enumerate(todo, 1):
        page = pages.get(row["page_id"], {})
        t0 = time.time()
        try:
            bgr = render_page(row, page, roots, args.dpi, photo_cache)
            processed = apply_variant(variant, bgr)
        except Exception as exc:  # one bad page must not stop the batch
            rec = {"page_id": row["page_id"], "variant": variant,
                   "error": "%s: %s" % (type(exc).__name__, exc)}
            with open(results_path, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print("  ERROR %s %s: %s" % (row["page_id"], variant, rec["error"]),
                  flush=True)
            continue
        cv2.imwrite(os.path.join(img_dir, "%s__%s.png" % (row["page_id"], variant)),
                    processed)
        if engine is None:
            engine = RapidOCR()
        ocr, _ = engine(processed)
        lines = [{"text": t, "score": round(float(s), 4), "bbox": b}
                 for b, t, s in (ocr or [])]
        text = "\n".join(l["text"] for l in lines)
        open(os.path.join(text_dir, "%s__%s.txt" % (row["page_id"], variant)),
             "w", encoding="utf-8").write(text)
        found = rules_for(text)
        rec = {
            "page_id": row["page_id"], "archive": row["archive"],
            "file": row["file"], "page": page.get("page"),
            "medium": row["medium"], "variant": variant, "dpi": args.dpi,
            "old_text_chars": row["text_chars"],
            "new_text_chars": len(text), "new_lines": len(lines),
            "new_usability": usability(text),
            "new_mean_score": (round(sum(l["score"] for l in lines) / len(lines), 3)
                               if lines else None),
            "question_candidates": len(found),
            "questions": [{"text": l[:200], "rule": r, "printed_number": n}
                          for l, r, n in found[:40]],
            "elapsed_s": round(time.time() - t0, 1),
            "verification": "unverified_rules_over_new_ocr",
        }
        with open(results_path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print("%3d/%d %s %-12s chars %d->%d q=%d (%.1fs)"
              % (i, len(todo), row["page_id"], variant, row["text_chars"],
                 len(text), len(found), rec["elapsed_s"]), flush=True)

    rows = [r for r in load_jsonl(results_path) if "error" not in r]
    by_page = {}
    for r in rows:
        by_page.setdefault(r["page_id"], []).append(r)
    best = {}
    for pid, rs in by_page.items():
        raw = next((r for r in rs if r["variant"] == "raw"), None)
        # Rank by readable text first, then by text length. Never by score.
        pick = max(rs, key=lambda r: (r["new_usability"], r["new_text_chars"]))
        best[pid] = {
            "variant": pick["variant"],
            "new_text_chars": pick["new_text_chars"],
            "new_usability": pick["new_usability"],
            "raw_text_chars": raw["new_text_chars"] if raw else None,
            "gain_chars": (pick["new_text_chars"] - raw["new_text_chars"])
                          if raw else None,
            "question_candidates": sum(r["question_candidates"] for r in rs),
        }
    summary = {
        "pages": len(targets),
        "variants": variants,
        "runs_done": len(rows),
        "errors": sum(1 for r in load_jsonl(results_path) if "error" in r),
        "pages_improved_over_raw": sum(1 for b in best.values()
                                      if b["gain_chars"] and b["gain_chars"] > 0),
        "pages_with_questions": sum(1 for b in best.values()
                                    if b["question_candidates"]),
        "question_candidates": sum(b["question_candidates"] for b in best.values()),
        "variant_wins": dict(sorted(
            ((v, sum(1 for b in best.values() if b["variant"] == v))
             for v in variants))),
        "dpi": args.dpi,
        "elapsed_s_this_session": round(time.time() - started, 1),
    }
    json.dump({"summary": summary, "best_by_page": best},
              open(os.path.join(res_dir, "summary.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
