#!/usr/bin/env python3
"""Record the session 8 source-page classification of every session 7 visual region.

The kinds come from looking at each region beside its complete source page on
the sheets in archive_recovery/visual_review_session8. Detector output is not
recovered content: a region is only a figure when the page shows a figure.

Kinds:
  confirmed_diagram_or_figure
  table
  photograph_or_screenshot
  decorative_or_layout
  handwriting
  ordinary_text_region
  uncertain

Usage: python tools/classify_visual_regions_session8.py --repo .
"""
import argparse
import json
import os
import sys

# visual_id: (kind, note)
KINDS = {
    "N1-img-bd9c983d01b4-D01": ("handwriting", "handwritten page edge, no figure"),
    "N1-img-27d3e8c02c8b-D01": ("handwriting", "handwritten page block, no figure"),
    "N1-img-3db5f48395a5-D01": ("handwriting", "handwritten page, no printed figure"),
    "N1-img-3db5f48395a5-D02": ("handwriting", "handwritten page, no printed figure"),
    "N1-img-3db5f48395a5-D03": ("handwriting", "handwritten page, no printed figure"),
    "N1-img-d68eb65468d3-D01": ("decorative_or_layout", "white flower decoration in the photograph"),
    "N1-img-d68eb65468d3-D02": ("handwriting", "handwritten page block"),
    "N1-img-d68eb65468d3-D03": ("handwriting", "handwritten page block"),
    "N1-img-561fa5e46d16-D01": ("handwriting", "handwritten page"),
    "N1-img-561fa5e46d16-D02": ("handwriting", "handwritten page"),
    "N1-img-28140db32eb9-D01": ("confirmed_diagram_or_figure", "printed Bohr model of an atom with labelled orbits and particles"),
    "N1-img-200a6f5fb89d-D01": ("decorative_or_layout", "narrow text sliver at the page edge"),
    "N1-img-200a6f5fb89d-D02": ("ordinary_text_region", "rotated printed text, no figure"),
    "N1-img-200a6f5fb89d-D03": ("ordinary_text_region", "rotated printed text, no figure"),
    "N1-img-cb21e7bd2ed1-D01": ("photograph_or_screenshot", "photograph of a book cover"),
    "N1-img-cb21e7bd2ed1-D02": ("ordinary_text_region", "printed contents list"),
    "N1-img-cb21e7bd2ed1-D03": ("ordinary_text_region", "printed syllabus paragraph"),
    "N1-img-8b00bfea0e6d-D01": ("photograph_or_screenshot", "photograph of a textbook page"),
    "N1-img-8b00bfea0e6d-D02": ("ordinary_text_region", "printed text block"),
    "N1-img-8b00bfea0e6d-D03": ("photograph_or_screenshot", "small printed product photograph in a book"),
    "N1-img-38dab2ec8ab8-D01": ("photograph_or_screenshot", "photograph of a textbook page"),
    "N1-img-38dab2ec8ab8-D02": ("table", "table 3.6 in the textbook"),
    "N1-img-38dab2ec8ab8-D03": ("table", "table with conditions and nutrient medium"),
    "N1-img-883cf47417fa-D01": ("photograph_or_screenshot", "photograph of culture plates"),
    "N1-img-7b2b14b74bd5-D01": ("handwriting", "handwritten page"),
    "N1-img-7b2b14b74bd5-D02": ("handwriting", "handwritten page"),
    "N1-img-2643cc5737f6-D01": ("ordinary_text_region", "printed paragraph"),
    "N1-img-5e194b0f754a-D01": ("ordinary_text_region", "printed text fragment"),
    "N1-img-5e194b0f754a-D02": ("ordinary_text_region", "printed text fragment"),
    "N1-img-bd224f93658e-D01": ("ordinary_text_region", "printed worked example"),
    "N1-img-bd224f93658e-D02": ("decorative_or_layout", "dark page margin"),
    "N1-img-bd224f93658e-D03": ("handwriting", "handwritten notebook page"),
    "N1-img-fabc195210a0-D01": ("decorative_or_layout", "academy logo"),
    "N1-img-fabc195210a0-D02": ("ordinary_text_region", "printed assignment header"),
    "N1-img-83951dd0e1ab-D01": ("ordinary_text_region", "printed assignment header"),
    "N1-img-cd86d9bb8961-D01": ("photograph_or_screenshot", "phone screenshot"),
    "N1-img-cd86d9bb8961-D02": ("photograph_or_screenshot", "phone screenshot"),
    "N1-img-cd86d9bb8961-D03": ("photograph_or_screenshot", "phone screenshot"),
    "N1-img-be67538c1f7e-D01": ("decorative_or_layout", "dark page margin"),
    "N1-img-be67538c1f7e-D02": ("decorative_or_layout", "dark page margin"),
    "N1-img-be67538c1f7e-D03": ("photograph_or_screenshot", "photograph of a book page"),
    "N1-img-9c4210224f41-D01": ("photograph_or_screenshot", "browser screenshot"),
    "N1-img-9c4210224f41-D02": ("photograph_or_screenshot", "browser screenshot"),
    "N1-img-dc7c9ef9a6d4-D01": ("decorative_or_layout", "dark object at the page edge"),
    "N1-img-dc7c9ef9a6d4-D02": ("decorative_or_layout", "dark object at the page edge"),
    "N1-img-dc7c9ef9a6d4-D03": ("photograph_or_screenshot", "photograph of a plant in a book"),
    "N1-img-d179bd51bc05-D01": ("handwriting", "handwritten page"),
    "N1-img-d179bd51bc05-D02": ("handwriting", "handwritten column"),
    "N1-img-30bb038fa958-D01": ("handwriting", "handwritten page"),
    "N1-img-c745cdedb23d-D01": ("decorative_or_layout", "page margin and table edge"),
    "N1-img-b8101ac76b2c-D01": ("table", "school timetable"),
    "N1-img-b8101ac76b2c-D02": ("table", "school timetable"),
    "N1-img-d468b8d7e5fc-D01": ("photograph_or_screenshot", "phone screenshot"),
    "N1-img-d468b8d7e5fc-D02": ("photograph_or_screenshot", "phone screenshot"),
    "N1-img-d468b8d7e5fc-D03": ("photograph_or_screenshot", "phone screenshot"),
    "N1-img-2ae066b2e8cf-D01": ("handwriting", "handwritten page"),
    "N1-img-8e8bfdd0199d-D01": ("handwriting", "handwritten page"),
    "N1-img-8e8bfdd0199d-D02": ("handwriting", "handwritten page"),
    "N1-img-b9d2cf7f6cf9-D01": ("ordinary_text_region", "printed worked-example heading"),
    "N1-img-a9a2b32a67f2-D01": ("photograph_or_screenshot", "phone app screenshot"),
    "N1-img-a9a2b32a67f2-D02": ("ordinary_text_region", "printed worked example"),
    "N1-img-a9a2b32a67f2-D03": ("ordinary_text_region", "printed heading"),
    "N1-img-e7121d2dae5e-D01": ("decorative_or_layout", "checkered cloth background"),
    "N1-img-e7121d2dae5e-D02": ("decorative_or_layout", "checkered cloth background"),
    "N2-img-c936455aaea2-D01": ("decorative_or_layout", "book illustration"),
    "N2-img-c936455aaea2-D02": ("decorative_or_layout", "clipboard illustration"),
    "N2-img-c936455aaea2-D03": ("ordinary_text_region", "printed worksheet with a small diagram strip"),
    "N2-img-c936455aaea2-D04": ("ordinary_text_region", "printed worksheet"),
    "N2-img-c936455aaea2-D05": ("ordinary_text_region", "printed worksheet"),
    "N2-img-c936455aaea2-D06": ("ordinary_text_region", "printed worksheet"),
    "N1-img-38dab2ec8ab8-T04": ("table", "table with conditions and observations"),
    "N1-img-883cf47417fa-T02": ("photograph_or_screenshot", "plate photograph, no table grid"),
    "N1-img-7b2b14b74bd5-T03": ("handwriting", "detector called it a table; the page shows handwriting"),
    "N1-img-576537165398-T01": ("handwriting", "handwritten chemistry working"),
    "N1-img-bd224f93658e-T04": ("ordinary_text_region", "printed worked example, no table grid"),
    "N1-img-fabc195210a0-T03": ("ordinary_text_region", "printed question block, no table grid"),
    "N1-img-83951dd0e1ab-T02": ("table", "header block of the Tissues worksheet"),
    "N1-img-a392052e667c-T01": ("table", "school app table"),
    "N1-img-b8101ac76b2c-T03": ("table", "school timetable"),
    "N1-img-d468b8d7e5fc-T04": ("photograph_or_screenshot", "phone screenshot, no table grid"),
    "N1-img-d468b8d7e5fc-T05": ("photograph_or_screenshot", "phone screenshot, no table grid"),
    "N1-img-d468b8d7e5fc-T06": ("photograph_or_screenshot", "phone screenshot, no table grid"),
    "N1-img-2ae066b2e8cf-T02": ("handwriting", "handwritten page, no table grid"),
    "N2-img-c936455aaea2-T04": ("ordinary_text_region", "printed worksheet, no table grid"),
    "N2-img-c936455aaea2-T05": ("ordinary_text_region", "printed worksheet, no table grid"),
    "N1-img-28140db32eb9-C000": ("uncertain", "caption candidate near the atom diagram; text not legible"),
    "N1-img-28140db32eb9-C001": ("uncertain", "caption candidate near the atom diagram; text not legible"),
    "N1-img-38dab2ec8ab8-C002": ("ordinary_text_region", "printed table caption text"),
    "N1-img-fabc195210a0-C003": ("ordinary_text_region", "printed question block"),
    "N1-img-8e8bfdd0199d-C004": ("handwriting", "handwritten line at the page foot"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--out", default="eval/visual_regions_session8.jsonl")
    ap.add_argument("--summary", default="eval/visual_regions_summary_session8.json")
    args = ap.parse_args()

    regions = []
    for f in ("diagram_inventory_session7.jsonl", "table_inventory_session7.jsonl",
              "caption_inventory_session7.jsonl"):
        for line in open(os.path.join(args.repo, "eval", f), encoding="utf-8"):
            r = json.loads(line)
            rid = r.get("visual_id") or r.get("table_id") or r.get("caption_id")
            regions.append((f, rid, r))
    missing = [rid for _, rid, _ in regions if rid not in KINDS]
    if missing:
        print("UNCLASSIFIED:", missing)
        return 1

    out = []
    for f, rid, r in regions:
        kind, note = KINDS[rid]
        out.append({
            "region_id": rid, "page_id": r.get("page_id"), "archive": r.get("archive"),
            "file": r.get("file"), "bbox": r.get("bbox"),
            "crop_path": r.get("crop_path"),
            "source_inventory": f,
            "detector_kind": r.get("region_kind_estimate") or r.get("table_hint") or "caption_candidate",
            "region_kind": kind,
            "review_note": note,
            "transcribed_labels": [],
            "label_status": "NOT_TRANSCRIBED",
            "review_status": "SINGLE_REVIEWER_VISUAL",
            "reviewer": "agent, comparing the crop with the complete source page on archive_recovery/visual_review_session8 sheets",
            "review_date": "2026-12-13",
        })
    with open(os.path.join(args.repo, args.out), "w", encoding="utf-8") as fh:
        for rec in out:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    counts = {}
    for rec in out:
        counts[rec["region_kind"]] = counts.get(rec["region_kind"], 0) + 1
    summary = {"date": "2026-12-13", "session": 8, "regions": len(out),
               "counts": counts,
               "confirmed_diagrams": counts.get("confirmed_diagram_or_figure", 0),
               "confirmed_tables": counts.get("table", 0),
               "rule": "detector output is not recovered content; only source-confirmed figures count",
               "labels": "no label was transcribed in this pass; labels stay unresolved"}
    with open(os.path.join(args.repo, args.summary), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
