#!/usr/bin/env python3
"""Classify every PDF page in the extracted archives as native-text or scanned.

Usage:
  python tools/pdf_page_analysis.py --work DIR [--min-chars 40]

Input: DIR/manifest.json from archive_manifest.py
Output: DIR/pdf_pages.json with one row per unique-PDF page, plus a summary.
Duplicated PDF contents (same sha256 in both archives) are counted once.
"""
import argparse
import collections
import json
import os

import pymupdf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--min-chars", type=int, default=40)
    args = ap.parse_args()

    manifest = json.load(open(os.path.join(args.work, "manifest.json")))
    roots = {"N1": os.path.join(args.work, "src", "needed1"),
             "N2": os.path.join(args.work, "src", "needed2")}
    rows, seen = [], set()
    for item in manifest["entries"]:
        if item["ext"] != ".pdf" or item["sha256"] in seen:
            continue
        seen.add(item["sha256"])
        path = os.path.join(roots[item["archive"]], item["rel"])
        doc = pymupdf.open(path)
        for pno in range(doc.page_count):
            page = doc[pno]
            text = page.get_text("text")
            compact = len("".join(text.split()))
            rows.append({
                "archive": item["archive"], "file": item["rel"],
                "sha256": item["sha256"], "page": pno + 1,
                "pages": doc.page_count,
                "native_chars": len(text.strip()),
                "native_chars_nospace": compact,
                "has_native": compact >= args.min_chars,
                "images": len(page.get_images(full=True)),
                "width": round(page.rect.width, 1),
                "height": round(page.rect.height, 1),
            })
        doc.close()
    summary = {
        "unique_pdfs": len(seen),
        "pages": len(rows),
        "native_pages": sum(1 for r in rows if r["has_native"]),
        "scanned_pages": sum(1 for r in rows if not r["has_native"]),
        "by_archive": dict(collections.Counter(r["archive"] for r in rows)),
    }
    json.dump({"summary": summary, "rows": rows},
              open(os.path.join(args.work, "pdf_pages.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
