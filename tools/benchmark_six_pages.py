#!/usr/bin/env python3
"""Re-OCR the six inspected pages and score number detection against the fixture.

Run (inside a Python environment with rapidocr-onnxruntime, opencv and numpy):

  python tools/benchmark_six_pages.py [--variants raw,upscale2]

For each page and each image variant it runs RapidOCR, stores the raw engine
output (never overwritten), rebuilds reading order with the same pipeline as
the production tools, and scores:

  number recall      expected numbers that the pipeline emitted
  number precision   emitted numbers that are not on the page
  order breaks       emitted numbers that go backwards (only when recall >= .8)

Ground truth is the manual page inspection of 2026-12-13
(`eval/fixtures/readorder_regression_2026-12-13.json`). A negative result is a
result: it shows which handwriting pages a printed-text engine cannot read.

Output: archive_recovery/reeval_2026-12-13/ocr/<page>.<variant>.json (raw)
        eval/handwriting_digit_benchmark_2026-12-13.json (scores)
"""
import argparse
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from reading_order import reading_order  # noqa: E402
from recovery_questions import rules_for  # noqa: E402

CHAT_ROOT = os.path.dirname(ROOT)
FIXTURE = os.path.join(ROOT, "eval", "fixtures",
                       "readorder_regression_2026-12-13.json")
IMG_DIR = os.path.join(CHAT_ROOT, "archive_recovery", "unresolved", "images")
RAW_DIR = os.path.join(CHAT_ROOT, "archive_recovery", "reeval_2026-12-13", "ocr")
OUT = os.path.join(ROOT, "eval", "handwriting_digit_benchmark_2026-12-13.json")


def load_image(path, variant):
    import cv2
    img = cv2.imread(path)
    if img is None:
        raise SystemExit("cannot read image: %s" % path)
    if variant == "upscale2":
        img = cv2.resize(img, None, fx=2.0, fy=2.0,
                         interpolation=cv2.INTER_CUBIC)
    return img


def run_engine(engine, image):
    res, _ = engine(image)
    lines = []
    for box, text, score in (res or []):
        xs = [p[0] for p in box]
        ys = [p[1] for p in box]
        lines.append({"text": text, "score": round(float(score), 4),
                      "bbox": [min(xs), min(ys), max(xs), max(ys)]})
    return lines


def numbers_found(lines):
    ordered, ncols = reading_order(lines)
    text = "\n".join(t for t, _ in ordered)
    found = []
    for line, rule, raw in rules_for(text):
        try:
            found.append(int(raw))
        except ValueError:
            continue
    return found, ncols, len(ordered)


def score(page, lines):
    found, ncols, rows = numbers_found(lines)
    expected = set(page["expected_numbers"])
    misreads = set(page.get("known_digit_misreads", []))
    allowed_dup = set(page.get("allowed_duplicates", []))
    hits = expected & set(found)
    extras = sorted(set(found) - expected - misreads)
    recall = len(hits) / len(expected) if expected else None
    seq = [n for n in found if n in expected and n not in misreads]
    breaks = []
    if recall and recall >= 0.8:
        breaks = [[a, b] for a, b in zip(seq, seq[1:]) if b < a]
    dups = sorted({n for n in found if found.count(n) > 1} - allowed_dup)
    return {
        "page_id": page["page_id"],
        "expected": len(expected),
        "found": len(found),
        "hits": len(hits),
        "recall": round(recall, 4) if recall is not None else None,
        "extras": extras,
        "duplicates": dups,
        "order_breaks": breaks,
        "columns": ncols,
        "rows": rows,
        "found_numbers": found,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variants", default="raw,upscale2")
    args = ap.parse_args()
    variants = [v.strip() for v in args.variants.split(",") if v.strip()]
    fixture = json.load(open(FIXTURE, encoding="utf-8"))
    os.makedirs(RAW_DIR, exist_ok=True)

    from rapidocr_onnxruntime import RapidOCR
    engine = RapidOCR()
    report = {"fixture": os.path.relpath(FIXTURE, ROOT),
              "engine": "rapidocr-onnxruntime (RapidOCR) CPU",
              "raw_output": os.path.relpath(RAW_DIR, ROOT),
              "ground_truth": ("manual image inspection 2026-12-13; single "
                               "reviewer, not independent"),
              "variants": {}}
    for variant in variants:
        per_page, started = [], time.time()
        for page in fixture["pages"]:
            img_path = os.path.join(IMG_DIR, page["page_id"] + ".jpg")
            t0 = time.time()
            lines = run_engine(engine, load_image(img_path, variant))
            raw_path = os.path.join(RAW_DIR, "%s.%s.json"
                                    % (page["page_id"], variant))
            with open(raw_path, "w", encoding="utf-8") as fh:
                json.dump({"page_id": page["page_id"], "variant": variant,
                           "engine": "rapidocr-onnxruntime", "lines": lines}, fh)
            s = score(page, lines)
            s["seconds"] = round(time.time() - t0, 2)
            per_page.append(s)
        totals = {
            "pages": len(per_page),
            "expected_total": sum(p["expected"] for p in per_page),
            "hits_total": sum(p["hits"] for p in per_page),
            "seconds_total": round(time.time() - started, 1),
            "micro_recall": round(sum(p["hits"] for p in per_page)
                                  / sum(p["expected"] for p in per_page), 4),
            "pages_with_extras": sum(1 for p in per_page if p["extras"]),
        }
        report["variants"][variant] = {"totals": totals, "pages": per_page}
        print("%-10s micro_recall %.3f  (%d/%d)  %.1fs  pages_with_extras %d"
              % (variant, totals["micro_recall"], totals["hits_total"],
                 totals["expected_total"], totals["seconds_total"],
                 totals["pages_with_extras"]))
        for p in per_page:
            print("  %-24s recall %.2f  found %2d  extras %s  dups %s"
                  % (p["page_id"], p["recall"], p["found"], p["extras"],
                     p["duplicates"]))

    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1)
    print("results: %s" % os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    sys.exit(main())
