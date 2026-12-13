# Visual region classification, session 8 — 2026-12-13

## Method

All 87 session 7 visual regions (67 diagram, 15 table, 5 caption candidates) were
laid out beside their complete source page, with the region outlined in red. The
sheets are in `archive_recovery/visual_review_session8/` (8 sheets plus one sheet
for the regions that needed a closer look). Each region was then given one kind.

The crop is never redrawn; the page thumbnail is a scaled copy of the preserved
page. Detector output is not treated as recovered content.

## Result

| Kind | Count |
| --- | --- |
| handwriting | 22 |
| ordinary text region | 21 |
| photograph or screenshot | 20 |
| decorative or page-layout element | 13 |
| table | 8 |
| confirmed diagram or figure | **1** |
| uncertain | 2 |

File: `eval/visual_regions_session8.jsonl`.

## The one confirmed diagram

`N1-img-28140db32eb9-D01`: a printed Bohr model of an atom, with orbits and
particles. The detector had labelled it "sparse_labels" from a single OCR
character. It is a real diagram.

Its labels are **not transcribed**. The label text is too small to read with
confidence in the available crop, and a guessed label would be fabrication.

## Tables

Eight regions are real tables: two textbook tables on
`N1-img-38dab2ec8ab8`, the Tissues worksheet header block
(`N1-img-83951dd0e1ab-T02`), two timetable regions on `N1-img-b8101ac76b2c`,
a school-app table, and one more on `N1-img-38dab2ec8ab8-T04`.

Row and column relationships are **not yet extracted**. The earlier table
inventory recorded bboxes only. No cell text is claimed here.

## What the detector got wrong

| Detector label | Regions | What they are |
| --- | --- | --- |
| diagram | 67 | only 1 is a diagram; 22 handwriting, 21 text, 20 photos, 13 layout, 8 tables, 2 uncertain |
| table | 15 | 8 are tables; the rest are photos, text or handwriting |
| caption | 5 | none is a usable caption; 2 are unreadable strips |

The diagram detector finds large ink areas, not figures. This confirms the
session 7 warning.

## Uncertainty kept open

Two regions stay `uncertain`:

- `N1-img-28140db32eb9-C000`, `-C001`: caption lines under the atom diagram. The
  text is not legible.

No uncertain region carries transcribed labels. Check 17 of
`tools/test_no_fabrication.py` enforces that.

## Not done

- Label transcription for any diagram.
- Table cell extraction and row/column relationships.
- Formula structure. The 63 formula candidates were not classified as formulas;
  they are pattern matches from session 7 and remain unverified.
- Caption-to-figure links: no caption text was legible, so no link is claimed.

## Review status

`SINGLE_REVIEWER_VISUAL`. The agent compared each crop with its source page. No
second reviewer. Nothing here is `VERIFIED_TRANSCRIPTION`.
