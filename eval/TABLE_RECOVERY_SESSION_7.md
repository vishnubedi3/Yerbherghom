# Table recovery, session 7 — 2026-12-13

## Method

`tools/extract_visual_content.py` detects long horizontal and vertical rules with
morphological opening, joins them, and keeps connected rule grids wider than 25 %
and taller than 5 % of the page. Each grid is cropped, upscaled 1.2x, and OCRed;
each recognised string keeps its box inside the table crop.

Manifest: `eval/table_inventory_session7.jsonl`. Crops:
`archive_recovery/visuals_session7/tables/`.

## Result

| Item | Count |
| --- | --- |
| Table regions found | 15 |
| Pages with a table region | 12 |
| Cell strings recognised | 42 |
| Verified tables | 0 |
| Verified cells | 0 |

## Quality

The OCR of cells is weak on these photographs. Examples from the manifest:
`Iacreaseuirest` (Increase in fresh...), `Himbianl`, `Aall`, `mudeS`. The
recognised strings are raw engine output; they are not corrected, not merged and
not turned into prose.

Two regions are clear enough to name: `N1-img-38dab2ec8ab8-T04` (a nutrient
composition table with 10 recognised cell strings) and
`N1-img-883cf47417fa-T02` (a diagnostic kit label). The first is a real table; the
second is a product panel, not an educational table.

## Limits

- Row and column counts are not inferred. `row_estimate` and `col_estimate` are
  null, because guessing them from rule lines alone would be fabrication.
- Merged cells, header spans and handwritten entries are not handled.
- No table has been checked against its source by a reviewer.
