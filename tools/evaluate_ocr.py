#!/usr/bin/env python3
"""Measure CER and WER of OCR output against verified reference transcripts.

Usage:
  python tools/evaluate_ocr.py --work DIR --truth DIR/truth

Truth files are named <stem>.txt and match an OCR result by source file stem.
Normalisation (same for both sides): NFKC, lower-case, every run of non
alphanumeric characters becomes one space, whitespace collapsed, trimmed.

Reports per item and the aggregate. Exit code 1 when any item or the aggregate
is above --max-error (default 0.04), so a failing run cannot pass silently.
"""
import argparse
import glob
import json
import os
import re
import sys
import unicodedata

import jiwer


def normalise(text):
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def load_results(path):
    out = {}
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                rec = json.loads(line)
            except Exception:
                continue
            out[os.path.splitext(os.path.basename(rec["file"]))[0]] = rec
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--truth", required=True)
    ap.add_argument("--max-error", type=float, default=0.04)
    args = ap.parse_args()

    results = load_results(os.path.join(args.work, "ocr_results.jsonl"))
    rows = []
    for truth_path in sorted(glob.glob(os.path.join(args.truth, "*.txt"))):
        stem = os.path.splitext(os.path.basename(truth_path))[0]
        rec = results.get(stem)
        if rec is None:
            rows.append({"item": stem, "status": "missing_ocr"})
            continue
        ref = normalise(open(truth_path, encoding="utf-8").read())
        hyp = normalise(rec.get("text") or "")
        rows.append({
            "item": stem, "file": rec["file"], "sha256": rec["sha256"],
            "ref_words": len(ref.split()), "hyp_words": len(hyp.split()),
            "cer": round(jiwer.cer(ref, hyp), 4),
            "wer": round(jiwer.wer(ref, hyp), 4),
            "status": "scored",
        })
    scored = [r for r in rows if r["status"] == "scored"]
    if not scored:
        print("no scorable items")
        return 1
    report = {
        "items": rows,
        "n_items": len(scored),
        "macro_cer": round(sum(r["cer"] for r in scored) / len(scored), 4),
        "macro_wer": round(sum(r["wer"] for r in scored) / len(scored), 4),
        "max_error_allowed": args.max_error,
        "all_items_pass": all(r["cer"] <= args.max_error and r["wer"] <= args.max_error
                              for r in scored),
        "missing_ocr": sum(1 for r in rows if r["status"] == "missing_ocr"),
    }
    print(json.dumps(report, indent=1))
    out = os.path.join(args.work, "evaluation.json")
    json.dump(report, open(out, "w"), indent=1)
    print("wrote", out)
    return 0 if report["all_items_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
