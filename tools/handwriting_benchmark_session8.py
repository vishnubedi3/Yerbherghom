#!/usr/bin/env python3
"""Session 8 CPU handwriting benchmark on source-verified line crops.

Reference lines: eval/handwriting_references_session8.json, read from the
preserved crops by one reviewer. Even that reference is not independent, so a
score below is a lower bound on the model's true error, not a verified result.

Measured per line:
  CER, WER, digit recall, unsupported-token rate, runtime

Unsupported-token rate is the share of output tokens that appear in neither the
reference nor within one edit of a reference token. This detects fluent output
that the pixels do not support.

Usage: python tools/handwriting_benchmark_session8.py --repo . \
    --model microsoft/trocr-small-handwritten --out eval/handwriting_benchmark_session8.json
"""
import argparse
import json
import os
import re
import sys
import time

import numpy as np
import torch
from PIL import Image
from rapidfuzz.distance import Levenshtein
from transformers import TrOCRProcessor, VisionEncoderDecoderModel

TOKEN = re.compile(r"[A-Za-z0-9']+")


def norm(t):
    return " ".join(TOKEN.findall(t.lower()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--refs", default="eval/handwriting_references_session8.json")
    ap.add_argument("--crops", default="../archive_recovery/audits/candidate_sheets_session7/crops")
    ap.add_argument("--model", default="microsoft/trocr-small-handwritten")
    ap.add_argument("--out", default="eval/handwriting_benchmark_session8.json")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    ref = json.load(open(os.path.join(args.repo, args.refs), encoding="utf-8"))
    lines = ref["lines"][: args.limit or None]
    t0 = time.time()
    proc = TrOCRProcessor.from_pretrained(args.model)
    model = VisionEncoderDecoderModel.from_pretrained(args.model)
    model.eval()
    load_s = time.time() - t0

    rows = []
    for item in lines:
        path = os.path.join(args.repo, args.crops, item["crop"])
        if not os.path.exists(path):
            rows.append({**item, "error": "crop missing"})
            continue
        image = Image.open(path).convert("RGB")
        t = time.time()
        with torch.no_grad():
            px = proc(images=image, return_tensors="pt").pixel_values
            ids = model.generate(px, max_new_tokens=32)
            hyp = proc.batch_decode(ids, skip_special_tokens=True)[0]
        elapsed = time.time() - t
        r, h = norm(item["reference"]), norm(hyp)
        ref_tokens, hyp_tokens = r.split(), h.split()
        unsupported = 0
        for tok in hyp_tokens:
            if tok in ref_tokens:
                continue
            if any(Levenshtein.distance(tok, x) <= 1 for x in ref_tokens):
                continue
            unsupported += 1
        ref_digits = [c for c in r if c.isdigit()]
        hyp_digits = [c for c in h if c.isdigit()]
        rows.append({
            **item, "hypothesis": hyp, "runtime_s": round(elapsed, 3),
            "cer": round(Levenshtein.distance(r, h) / max(1, len(r)), 4),
            "wer": round(Levenshtein.distance(ref_tokens, hyp_tokens) / max(1, len(ref_tokens)), 4),
            "digit_recall": round(len([d for d in ref_digits if d in hyp_digits]) / max(1, len(ref_digits)), 4),
            "unsupported_tokens": unsupported, "hyp_tokens": len(hyp_tokens),
            "unsupported_rate": round(unsupported / max(1, len(hyp_tokens)), 4),
            "exact": r == h,
        })

    scored = [r for r in rows if "cer" in r]
    summary = {
        "date": "2026-12-13", "session": 8,
        "model": args.model, "device": "cpu", "torch": torch.__version__,
        "model_load_s": round(load_s, 2),
        "lines": len(rows), "scored": len(scored),
        "reference_status": ref["review_status"],
        "reference_reviewer": ref["reviewer"],
        "reference_caveat": "the reference lines were read by the same agent, so this measures model output against a single reading, not against a verified truth",
        "cer_mean": round(sum(r["cer"] for r in scored) / max(1, len(scored)), 4),
        "wer_mean": round(sum(r["wer"] for r in scored) / max(1, len(scored)), 4),
        "digit_recall_mean": round(sum(r["digit_recall"] for r in scored) / max(1, len(scored)), 4),
        "unsupported_rate_mean": round(sum(r["unsupported_rate"] for r in scored) / max(1, len(scored)), 4),
        "exact_lines": sum(1 for r in scored if r["exact"]),
        "unsupported_lines": sum(1 for r in scored if r["unsupported_tokens"]),
        "runtime_s_total": round(sum(r["runtime_s"] for r in scored), 2),
        "full_page": "NOT SCORED: no reference transcription of a complete handwritten page exists, and the model takes line images",
        "rows": rows,
    }
    with open(os.path.join(args.repo, args.out), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, indent=1)[:2500])
    for r in rows:
        print(r["candidate_id"], "|", r.get("reference"), "->", r.get("hypothesis"),
              "cer", r.get("cer"), "unsup", r.get("unsupported_tokens"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
