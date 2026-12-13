#!/usr/bin/env python3
"""Lay out every session 7 visual region beside its source page for review.

Each row shows the extracted crop and a thumbnail of the complete page with the
region outlined in red. The crop is never redrawn; the thumbnail is a scaled copy
of the preserved page. This is the evidence sheet used for
eval/VISUAL_REGION_CLASSIFICATION_SESSION_8.md.

Usage: python tools/build_visual_review_sheets.py --repo . --per-sheet 12
"""
import argparse
import json
import os
import sys

from PIL import Image, ImageDraw

TYPE_DIRS = ["diagrams", "tables", "label_crops"]


def page_image(repo, archive, page_id, file):
    roots = [os.path.join(repo, "..", "archive_recovery", "unresolved", "images")]
    if file:
        roots.append(os.path.join(repo, "..", "ocr-work", "src", "needed1"))
        roots.append(os.path.join(repo, "..", "ocr-work", "src", "needed2"))
    for root in roots:
        for name in (page_id + ".jpg", page_id + ".png", page_id + ".jpeg",
                     os.path.basename(file) if file else None):
            if not name:
                continue
            path = os.path.join(root, name)
            if os.path.exists(path):
                return path
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--out", default="../archive_recovery/visual_review_session8")
    ap.add_argument("--per-sheet", type=int, default=12)
    args = ap.parse_args()

    base = os.path.join(args.repo, "..", "archive_recovery")
    regions = []
    for inv in ("diagram_inventory_session7.jsonl", "table_inventory_session7.jsonl",
                "caption_inventory_session7.jsonl"):
        path = os.path.join(args.repo, "eval", inv)
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            r["_inventory"] = inv
            regions.append(r)
    regions.sort(key=lambda r: r.get("visual_id") or r.get("table_id") or r.get("caption_id"))
    print("regions:", len(regions))

    outdir = os.path.join(args.repo, args.out)
    os.makedirs(outdir, exist_ok=True)
    row_h, pad, crop_w, thumb_w = 240, 8, 460, 380
    index = []
    for s in range(0, len(regions), args.per_sheet):
        chunk = regions[s:s + args.per_sheet]
        sheet = Image.new("RGB", (pad + crop_w + pad + thumb_w + pad, (row_h + pad) * len(chunk) + pad), "white")
        draw = ImageDraw.Draw(sheet)
        for i, r in enumerate(chunk):
            y = pad + i * (row_h + pad)
            crop_rel = r.get("crop_path")
            crop_path = os.path.join(base, crop_rel) if crop_rel else None
            if crop_path and os.path.exists(crop_path):
                im = Image.open(crop_path).convert("RGB")
                im.thumbnail((crop_w, row_h))
                sheet.paste(im, (pad, y + (row_h - im.height) // 2))
            pid = r.get("page_id")
            pimg = page_image(args.repo, r.get("archive"), pid, r.get("file"))
            if pimg:
                page = Image.open(pimg).convert("RGB")
                scale = row_h / page.height
                page = page.resize((max(1, int(page.width * scale)), row_h))
                page = page.crop((0, 0, min(thumb_w, page.width), row_h))
                x0 = pad + crop_w + pad
                sheet.paste(page, (x0, y))
                box = r.get("bbox")
                if box:
                    pw = Image.open(pimg).width
                    sx = page.width / pw
                    bx = [int(box[0] * sx), int(box[1] * scale), int(box[2] * sx), int(box[3] * scale)]
                    x1, y1 = x0 + max(bx[0], 0), y + max(bx[1], 0)
                    x2, y2 = x0 + min(bx[2], thumb_w - 1), y + min(bx[3], row_h - 1)
                    if x2 > x1 and y2 > y1:
                        draw.rectangle([x1, y1, x2, y2], outline="red", width=3)
            rid = r.get("visual_id") or r.get("table_id") or r.get("caption_id")
            draw.text((pad + 4, y + 4), "%s  %s" % (rid, pid), fill="black")
        path = os.path.join(outdir, "sheet_%02d.jpg" % (s // args.per_sheet + 1))
        sheet.save(path, quality=80)
        index.append({"sheet": os.path.relpath(path, os.path.join(args.repo, "..")),
                      "ids": [(r.get("visual_id") or r.get("table_id") or r.get("caption_id"),
                               r.get("page_id")) for r in chunk]})
        print("wrote", path)
    with open(os.path.join(args.repo, "eval", "visual_review_sheet_index_session8.json"), "w") as fh:
        json.dump(index, fh, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
