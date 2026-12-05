# Low-quality photograph OCR benchmark

**Branch:** `001`  
**Main:** left untouched  
**Date:** 2026-12-05

## Decision

Use a raw-first, two-candidate workflow: OCR.Space Standard Engine 1 on the original photograph, then a separate mild-sharpened retry only when the first transcript is incomplete. Preserve both outputs and flag disagreements. Do not threshold every image or automatically pick the output with the most characters.

## Test matrix

| Photograph | Baseline Tesseract confidence | Baseline words | Raw OCR.Space chars | Sharpened chars | Threshold chars |
|---|---:|---:|---:|---:|---:|
| `IMG-20260708-WA0011.jpg` | 24.01 | 89 | 257 | 287 | 314 |
| `IMG-20260708-WA0010.jpg` | 26.87 | 77 | 1,059 | 995 | 701 |
| `IMG-20260626-WA0021.jpg` | 26.92 | 196 | 1,218 | 1,251 | 992 |
| `IMG-20260630-WA0005.jpg` | 27.47 | 157 | 1,163 | 1,106 | 605 |
| `IMG-20260702-WA0015.jpg` | 31.61 | 221 | 1,394 | 1,294 | — |
| `IMG-20260612-WA0003.jpg` | 34.30 | 145 | 160 | 239 | — |
| `worst_photo.jpg` | — | — | 1,116 | 1,130 | 1,107 |

The baseline Tesseract scores are its own engine heuristics. OCR.Space character counts are output lengths. Neither measure is a ground-truth accuracy score.

## Findings

- OCR.Space recovered coherent question-sheet text from photographs where the baseline Tesseract output was fragmented.
- Engine 1 and Engine 2 returned identical text on the three-image comparison.
- `scale=true` and `scale=false` returned identical text on that same comparison.
- Raw images were best on three of the five text-heavy photographs. Mild sharpening helped two, slightly, and was a useful retry on the weakest cell image.
- Hard thresholding was unstable: it sometimes increased text length while damaging continuity, and substantially reduced output on other pages.
- The spiral/answer-grid image remained unreadable as a question transcript under both raw and sharpened OCR.

## Recommended settings

- Primary: OCR.Space Standard Engine 1, English, automatic orientation on, automatic scaling off, original image.
- Retry: mild unsharp mask (radius 2, percent 200, threshold 2), same OCR settings.
- Secondary: Tesseract PSM 6 and 11 on raw/sharpened crops for difficult layout regions.
- Selection: retain both candidates; compare at question/line level; mark disagreements and missing regions for review. Never infer missing wording.

## What remains unproven

No manually transcribed gold set was available, so character error rate and exact question recall have not been measured. This benchmark identifies a stable practical formulation, not a guarantee that every low-quality photograph can be recovered. Clipped, obscured, or severely blurred content needs a better photograph or manual transcription.
