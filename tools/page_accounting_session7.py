#!/usr/bin/env python3
"""Build the page-level recovery record for session 7.

Merges:
  eval/page_classification.jsonl            (prior page classification)
  eval/verified_question_addresses_session7.jsonl (candidate verdicts)
  eval/diagram_inventory_session7.jsonl     (extracted diagram regions)
  eval/table_inventory_session7.jsonl       (extracted table regions)
  eval/caption_inventory_session7.jsonl
  eval/formula_inventory_session7.jsonl

A page is never marked VERIFIED here. The strongest text status is
PARTIALLY_RECOVERED, because visual and handwritten content on the page is not
checked to that level.

Usage: python tools/page_accounting_session7.py --repo .
"""
import argparse
import json
import os
import sys
from collections import Counter


def rows(path):
    if not os.path.exists(path):
        return []
    return [json.loads(l) for l in open(path) if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--out", default="eval/page_recovery_session7.jsonl")
    args = ap.parse_args()

    base = rows(os.path.join(args.repo, "eval/page_classification.jsonl"))
    cand = rows(os.path.join(args.repo, "eval/verified_question_addresses_session7.jsonl"))
    diag = rows(os.path.join(args.repo, "eval/diagram_inventory_session7.jsonl"))
    tbl = rows(os.path.join(args.repo, "eval/table_inventory_session7.jsonl"))
    cap = rows(os.path.join(args.repo, "eval/caption_inventory_session7.jsonl"))
    frm = rows(os.path.join(args.repo, "eval/formula_inventory_session7.jsonl"))

    def group(records, key="page_id"):
        g = {}
        for r in records:
            g.setdefault(r[key], []).append(r)
        return g

    cg, dg, tg, capg, fg = group(cand), group(diag), group(tbl), group(cap), group(frm)
    seen = {r["page_id"] for r in base}
    pages = list(base)
    for pid in set(list(cg) + list(dg)):
        if pid not in seen:
            pages.append({"page_id": pid, "archive": pid.split("-")[0], "file": None,
                          "text_chars": None, "content_type": None, "triage_status": "unknown"})

    out = []
    for p in pages:
        pid = p["page_id"]
        c = cg.get(pid, [])
        statuses = Counter(x["verification_status"] for x in c)
        classes = Counter(x["session7_classification"] for x in c)
        d, t, cp, f = dg.get(pid, []), tg.get(pid, []), capg.get(pid, []), fg.get(pid, [])
        if c and (statuses.get("PARTIALLY_VERIFIED") or statuses.get("VERIFIED_TRANSCRIPTION")):
            text_status = "PARTIALLY_RECOVERED"
        elif c:
            text_status = "OCR_CANDIDATE"
        elif p.get("text_chars"):
            text_status = "CLASSIFIED"
        else:
            text_status = "NOT_INSPECTED"
        rec = {
            "page_id": pid,
            "archive": p.get("archive"),
            "file": p.get("file"),
            "text_source": p.get("text_source"),
            "content_type": p.get("content_type"),
            "triage_status": p.get("triage_status"),
            "text_chars": p.get("text_chars"),
            "candidates": len(c),
            "candidates_partially_verified": statuses.get("PARTIALLY_VERIFIED", 0),
            "candidates_still_ocr_candidate": statuses.get("OCR_CANDIDATE", 0),
            "candidate_classes": dict(classes),
            "diagram_regions": len(d),
            "table_regions": len(t),
            "caption_candidates": len(cp),
            "formula_candidates": len(f),
            "text_status": text_status,
            "visual_status": "UNVERIFIED_EXTRACTION" if (d or t) else "NOT_INSPECTED",
            "handwriting_status": "NOT_ESTABLISHED",
            "page_status": text_status,
            "unresolved": [k for k, v in (("handwritten_regions", "NOT_ESTABLISHED"),
                                          ("diagram_labels", "UNVERIFIED_EXTRACTION" if d else None),
                                          ("table_cells", "UNVERIFIED_EXTRACTION" if t else None),
                                          ("formulas", "OCR_CANDIDATE" if f else None)) if v],
            "date": "2026-12-13",
            "note": "no page is VERIFIED: handwriting and visual content are not checked to that level",
        }
        out.append(rec)

    path = os.path.join(args.repo, args.out)
    with open(path, "w") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("pages:", len(out))
    print("status:", dict(Counter(r["page_status"] for r in out)))
    print("pages with candidates:", sum(1 for r in out if r["candidates"]))
    print("pages with diagrams:", sum(1 for r in out if r["diagram_regions"]))
    print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
