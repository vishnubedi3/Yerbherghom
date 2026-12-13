# Missing number recovery, session 7 — 2026-12-13

Three question numbers were visible on the page but absent from the stored OCR:
Tissues 1, Tissues 4, Journey of an Atom 1.

## Cause

I cut the region around each number from the page image and compared it with the
stored OCR boxes.

- The number is printed in bold blue, at the same height as the question line, at
  the left edge of a two-column worksheet.
- The full-page OCR layout step groups boxes by row across the whole page width.
  The section header band (`Section A - Very Short Answer Questions (1-10)`) sits
  immediately above question 1, and the two columns share the same row band, so
  question 1 is merged into a header/row group and its number box is dropped.
- Question 4 is the first line of a wrapped pair. The wrap line sits below it, and
  the merged block that contains question 4 is returned without its leading number.
- The 2x full-page upscale from the previous session did not fix either case, so
  resolution alone is not the cause.

## Method that worked

`tools/line_reocr.py`:

1. Crop the left column (x 0.03–0.52 for Tissues, 0.02–0.53 for Journey).
2. Split the column into line bands with a horizontal ink projection.
3. Pad each band, upscale 2x with LANCZOS.
4. Run RapidOCR on the single line crop.

Stored OCR is untouched. This is a separate recognition pass on the original
pixels, and its raw output is kept.

## Result

| Case | Expected | Recovered text | Source bbox | Status |
| --- | --- | --- | --- | --- |
| Tissues Q1 | 1 | `1. What is a tissue?` | [30, 300, 532, 332] | OCR_CANDIDATE |
| Tissues Q4 | 4 | `4. Name the three types of meristematic tissues` + wrap `based on their position.` | [30, 391, 532, 447] | OCR_CANDIDATE |
| Journey Q1 | 1 | `1. What is an atom?` | [20, 329, 542, 360] | OCR_CANDIDATE |

All three numbers now exist as engine text from the original image. None is
inserted by hand, and none is marked verified.

Raw output:
`archive_recovery/reeval_2026-12-13/line_reocr/tissues_A_left.json`,
`journey_A_left.json`, `tissues_A_right.json`, `tissues_sectionA_rapidocr.json`.
Machine record: `eval/missing_number_recovery_session7.json`.

## Negative results

- Full-page 2x upscale: no change (previous session).
- TrOCR-small on the same line crops: no question numbers recovered
  (number recall 0.02 on the Tissues page).
- Right column banding: the right half of the Tissues page produced one merged
  band, so per-line recovery there failed. Not used in the result above.

## Limitation

Line re-OCR is not yet part of the main detection pipeline. The stored OCR and
the 298-record manifest are unchanged, so Tissues 1/4 and Journey 1 remain
recorded gaps in the six-page fixture. The fixture must not be edited to hide
this: the gaps stay, now with a recovery path and evidence beside them.
