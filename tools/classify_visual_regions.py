#!/usr/bin/env python3
"""Add a cautious kind estimate to extracted visual regions.

The extraction step cuts every large block of ink that is not an OCR text line.
That includes worksheet frames, headers, and dense page photos. This tool labels
each region from evidence only:

  text_block     - the region OCR returned a lot of text (>= 40 chars), so it is
                   probably text, not a figure
  sparse_labels  - OCR returned 1-39 chars; could be a figure with a few labels
  no_text        - OCR returned nothing; possible unlabelled figure

No region is promoted to "diagram". Re-inspect each crop to decide.

Usage: python tools/classify_visual_regions.py --repo . --out ../archive_recovery/visuals_session7
"""
import argparse
import json
import os
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--manifest", default="eval/diagram_inventory_session7.jsonl")
    args = ap.parse_args()

    path = os.path.join(args.repo, args.manifest)
    rows = [json.loads(l) for l in open(path) if l.strip()]
    counts = {"text_block": 0, "sparse_labels": 0, "no_text": 0}
    out = []
    for r in rows:
        chars = sum(len(l["text"]) for l in r.get("label_candidates", []))
        if chars >= 40:
            kind = "text_block"
        elif chars > 0:
            kind = "sparse_labels"
        else:
            kind = "no_text"
        counts[kind] += 1
        r["label_char_count"] = chars
        r["region_kind_estimate"] = kind
        r["needs_visual_review"] = True
        out.append(r)
    with open(path, "w") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("regions:", len(out), counts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
