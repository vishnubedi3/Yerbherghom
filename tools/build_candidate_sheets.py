#!/usr/bin/env python3
"""Build labelled contact sheets of candidate number regions.

Each sheet shows a crop taken from the preserved source page image at the
candidate's recorded source_region_bbox, with the candidate id printed beside
it. The crops are cut, never redrawn: a reviewer can compare the digit and the
text in the crop with the recorded candidate.

Outputs:
  <out>/sheets/sheet_NN.jpg     (review artefact, outside the repo)
  <repo>/eval/candidate_sheet_index_session7.json  (sheet -> candidates)

Usage:
  python tools/build_candidate_sheets.py --manifest eval/verified_question_addresses_2026-12-13.jsonl \
      --images ../archive_recovery/unresolved/images --out ../archive_recovery/audits/candidate_sheets_session7 \
      --repo . --per-sheet 20
"""
import argparse
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

PAD = 4
SCALE = 3
MIN_CROP_H = 24
LABEL_W = 300


def load_font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def page_scale(page_id, rows, inv, page_dpi, ocr_dpi):
    """Return (sx, sy) from stored bbox space to the rendered image.

    PDF boxes come from either the 300 dpi OCR raster or the PDF text layer in
    points. Pick the hypothesis whose implied font height is plausible.
    """
    if "pdf" not in page_id or page_id not in inv:
        return 1.0, 1.0
    meta = inv[page_id]
    w_pt, h_pt = float(meta.get("width_pt") or 595), float(meta.get("height_pt") or 842)
    boxes = [r.get("source_region_bbox") for r in rows if r.get("source_region_bbox")]
    if not boxes:
        return page_dpi / 72.0, page_dpi / 72.0
    heights = sorted(max(1.0, float(b[3]) - float(b[1])) for b in boxes)
    med = heights[len(heights) // 2]
    as_points = (page_dpi / 72.0, med)
    as_raster = (page_dpi / ocr_dpi, med * 72.0 / ocr_dpi)
    ok_points = 5 <= as_points[1] <= 30
    ok_raster = 5 <= as_raster[1] <= 30
    if ok_points and not ok_raster:
        return as_points[0], as_points[0]
    if ok_raster and not ok_points:
        return as_raster[0], as_raster[0]
    # both plausible: the raster hypothesis needs a box that overflows the page
    overflows = any(float(b[2]) > w_pt * 1.02 or float(b[3]) > h_pt * 1.02 for b in boxes)
    return (as_raster[0], as_raster[0]) if (overflows or not ok_points) else (as_points[0], as_points[0])


def crop_for(page, bbox, scale=(1.0, 1.0)):
    if not bbox or len(bbox) != 4:
        return None, None
    sx, sy = scale
    x0, y0, x1, y1 = [int(round(float(v) * (sx if i % 2 == 0 else sy))) for i, v in enumerate(bbox)]
    w, h = page.size
    x0 = max(0, x0 - PAD)
    y0 = max(0, y0 - PAD)
    x1 = min(w, x1 + PAD)
    y1 = min(h, y1 + PAD)
    if x1 - x0 < 4 or y1 - y0 < 4:
        return None, None
    return page.crop((x0, y0, x1, y1)), [x0, y0, x1, y1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--images", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--per-sheet", type=int, default=20)
    ap.add_argument("--only", default="", help="comma separated candidate ids")
    ap.add_argument("--inventory", default="", help="page_inventory.jsonl for PDF page sizes")
    ap.add_argument("--page-dpi", type=float, default=200)
    ap.add_argument("--ocr-dpi", type=float, default=300)
    args = ap.parse_args()

    inv = {}
    if args.inventory and os.path.exists(args.inventory):
        inv = {r["page_id"]: r for r in (json.loads(l) for l in open(args.inventory) if l.strip())}

    only = {s.strip() for s in args.only.split(",") if s.strip()}
    rows = [json.loads(l) for l in open(args.manifest) if l.strip()]
    if only:
        rows = [r for r in rows if r["candidate_id"] in only]
    by_page = {}
    for r in rows:
        by_page.setdefault(r["page_id"], []).append(r)

    sheet_dir = os.path.join(args.out, "sheets")
    crop_dir = os.path.join(args.out, "crops")
    os.makedirs(sheet_dir, exist_ok=True)
    os.makedirs(crop_dir, exist_ok=True)

    font = load_font(15)
    page_cache = {}
    entries = []
    missing = []

    for row in rows:
        pid = row["page_id"]
        path = next((p for p in (os.path.join(args.images, pid + ext) for ext in (".jpg", ".png"))
                     if os.path.exists(p)), os.path.join(args.images, pid + ".jpg"))
        if pid not in page_cache:
            page_cache[pid] = Image.open(path).convert("L") if os.path.exists(path) else None
        page = page_cache[pid]
        if page is None:
            missing.append({"candidate_id": row["candidate_id"], "reason": "page image not found", "page_id": pid})
            continue
        scale_xy = page_scale(pid, by_page.get(pid, [row]), inv, args.page_dpi, args.ocr_dpi)
        crop, used = crop_for(page, row.get("source_region_bbox"), scale_xy)
        if crop is None:
            missing.append({"candidate_id": row["candidate_id"], "reason": "bbox unusable", "page_id": pid})
            continue
        scale = SCALE if crop.size[1] * SCALE <= 300 else max(1, 300 // max(1, crop.size[1]))
        crop = crop.resize((crop.size[0] * scale, crop.size[1] * scale), Image.LANCZOS)
        if crop.size[1] < MIN_CROP_H:
            f = MIN_CROP_H / crop.size[1]
            crop = crop.resize((int(crop.size[0] * f), MIN_CROP_H), Image.LANCZOS)
        cpath = os.path.join(crop_dir, row["candidate_id"] + ".png")
        crop.save(cpath)
        entries.append({
            "candidate_id": row["candidate_id"],
            "page_id": pid,
            "printed_number": row.get("printed_number"),
            "recovered_text": row.get("recovered_text"),
            "candidate_classification": row.get("candidate_classification"),
            "crop": os.path.relpath(cpath, args.out),
            "crop_used_bbox": used,
            "crop_h": crop.size[1],
        })

    index = []
    per = max(1, args.per_sheet)
    for start in range(0, len(entries), per):
        batch = entries[start:start + per]
        imgs = [Image.open(os.path.join(args.out, b["crop"])) for b in batch]
        W = LABEL_W + 12 + max(min(1600, im.size[0]) for im in imgs)
        heights = [max(34, im.size[1] + 8) for im in imgs]
        H = sum(heights) + 30
        sheet = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(sheet)
        n = start // per + 1
        d.text((6, 6), "sheet %02d  candidates %s..%s" % (n, batch[0]["candidate_id"], batch[-1]["candidate_id"]),
               fill="black", font=font)
        y = 26
        for b, h, im in zip(batch, heights, imgs):
            label = "%s n=%s" % (b["candidate_id"].replace("VQA-", ""), b["printed_number"])
            d.text((6, y + 4), label, fill="black", font=font)
            d.text((6, y + 20), (b["candidate_classification"] or "")[:22], fill="gray", font=font)
            sheet.paste(im.convert("RGB"), (LABEL_W, y))
            d.line([(0, y + h - 2), (W, y + h - 2)], fill=(200, 200, 200))
            y += h
        spath = os.path.join(sheet_dir, "sheet_%02d.jpg" % n)
        sheet.save(spath, quality=92)
        index.append({"sheet": os.path.relpath(spath, args.out), "candidates": [b["candidate_id"] for b in batch]})

    os.makedirs(os.path.join(args.repo, "eval"), exist_ok=True)
    out_json = os.path.join(args.repo, "eval", "candidate_sheet_index_session7.json")
    with open(out_json, "w") as fh:
        json.dump({"candidates": len(entries), "sheets": index, "missing": missing}, fh, indent=1)
    print("crops: %d  sheets: %d  missing: %d" % (len(entries), len(index), len(missing)))
    if missing:
        print(json.dumps(missing[:10], indent=1))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
