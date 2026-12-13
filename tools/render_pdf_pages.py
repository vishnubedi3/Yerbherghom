#!/usr/bin/env python3
"""Render PDF pages to images for source checks.

The archive stores a page id, the original file name and the sha256 of the PDF,
but no raster image for most PDF pages. This tool finds each PDF by checksum
under the given roots, renders the requested page at a fixed DPI and writes
<out>/<page_id>.jpg. It never writes into the original archive.

Usage:
  python tools/render_pdf_pages.py --inventory ../archive_recovery/pages/page_inventory.jsonl \
      --page-ids VQA-0067,VQA-0117 --manifest eval/verified_question_addresses_2026-12-13.jsonl \
      --roots ../ocr-work/src --out ../archive_recovery/audits/candidate_sheets_session7/renders --dpi 200
"""
import argparse
import hashlib
import json
import os
import sys

import pymupdf


def index_pdfs(roots):
    found = {}
    for root in roots:
        for dirpath, _dirs, files in os.walk(root):
            for name in files:
                if name.lower().endswith(".pdf"):
                    p = os.path.join(dirpath, name)
                    try:
                        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
                    except OSError:
                        continue
                    found.setdefault(h, p)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inventory", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--page-ids", default="", help="comma separated candidate ids (VQA-) or page ids")
    ap.add_argument("--roots", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dpi", type=int, default=200)
    args = ap.parse_args()

    inv = {r["page_id"]: r for r in (json.loads(l) for l in open(args.inventory) if l.strip())}
    rows = [json.loads(l) for l in open(args.manifest) if l.strip()]
    wanted = {s.strip() for s in args.page_ids.split(",") if s.strip()}
    page_ids = []
    for w in wanted:
        if w.startswith("VQA-"):
            page_ids.extend(r["page_id"] for r in rows if r["candidate_id"] == w)
        elif w in inv:
            page_ids.append(w)
        else:
            page_ids.extend(r["page_id"] for r in rows if r["file"] == w)
    wanted_pages = sorted(set(page_ids))
    if not wanted_pages:
        print("no page ids selected")
        return 2

    pdfs = index_pdfs(args.roots)
    print("indexed pdfs:", len(pdfs))
    os.makedirs(args.out, exist_ok=True)
    done, failed = [], []
    for pid in wanted_pages:
        meta = inv.get(pid)
        if not meta or "pdf" not in pid:
            failed.append({"page_id": pid, "reason": "not a pdf page or not in inventory"})
            continue
        src = pdfs.get(meta["sha256"])
        if not src:
            failed.append({"page_id": pid, "reason": "pdf with sha256 not found", "file": meta["file"]})
            continue
        try:
            doc = pymupdf.open(src)
            page = doc.load_page(int(meta["page"]) - 1)
            pix = page.get_pixmap(dpi=args.dpi)
            dest = os.path.join(args.out, pid + ".jpg")
            pix.save(dest)
            done.append({"page_id": pid, "path": dest, "dpi": args.dpi, "px": [pix.width, pix.height], "source": src})
        except Exception as exc:  # noqa: BLE001
            failed.append({"page_id": pid, "reason": "render failed: %s" % exc})
    print("rendered: %d  failed: %d" % (len(done), len(failed)))
    for f in failed[:8]:
        print(json.dumps(f))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
