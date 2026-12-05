# Photographed-page OCR experiment

**Status:** experimental; branch `001` only. No files or commits were written to `main`.

## Objective

Recover question text from the lowest-quality photographed pages in the two source archives while preserving the original wording, numbering, options, subparts, marks, and figure references. OCR output is evidence, not a verified transcription.

## Test method

- Local Tesseract baseline: English, page-segmentation mode 6.
- OCR.Space POST endpoint: English, Engine 1 and Engine 2, `scale=true`, `detectOrientation=true`, `isOverlayRequired=false`, `isTable=false`.
- Preprocessing trials: grayscale, 3×3 median filter, 1% autocontrast, 2× Lanczos enlargement, and overlapping vertical crops.
- Tested seven low-confidence photographs, including files for which the local Tesseract run returned zero or two words. Engine 1 and Engine 2 were compared on four samples.

## Results

### OCR engine comparison

Engine 1 and Engine 2 returned identical extracted text on all four direct comparisons. Engine 1 is therefore the default for this sample set; there is no demonstrated benefit from paying the complexity cost of Engine 2.

OCR.Space recovered substantial text from images that the local Tesseract baseline failed to read:

| Photograph | Tesseract baseline | OCR.Space Engine 1, full frame |
|---|---:|---:|
| `IMG-20260725-WA0012.jpg` | 0 words | 1,134 characters |
| `IMG-20260725-WA0013.jpg` | 2 words | 1,685 characters |
| `IMG-20260908-WA0005.jpg` | 0 words | 724 characters |

These counts measure extracted text volume, not transcription accuracy.

### Overlapping-crop test

Three vertical crops were tested: 0–60%, 20–80%, and 40–100% of page height. Each crop was mildly denoised, contrast-normalized, enlarged 2× with Lanczos, and submitted to OCR.Space Engine 1.

- `IMG-20260725-WA0012.jpg`: full-frame OCR returned about 1,116–1,134 characters. The bottom crop recovered additional text from question 7 that was clipped in the full-frame result.
- `IMG-20260725-WA0013.jpg`: full-frame OCR returned about 1,685 characters; the overlapping middle crop returned about 2,482 characters and exposed additional question blocks and options not present in the full-frame transcript.
- Other low-quality samples also showed lower-page question recovery in crop outputs, including later numbered questions and subparts.

Crop transcripts overlap and contain recognition errors. Character totals must not be added together as if they were unique text.

### Tesseract preprocessing

Median filtering plus autocontrast increased recognized word yield on four poor photographs. However, word yield and confidence did not reliably correspond to faithful transcription. Upscaling to 2× or 3× sometimes increased noise. Tesseract remains a secondary comparison, not the primary engine for these samples.

## Current recommended formulation

1. Keep the original image unchanged and retain its archive filename.
2. Run OCR.Space Engine 1 on the full image with English, automatic scaling, and orientation detection enabled.
3. Generate three overlapping vertical crops (0–60%, 20–80%, 40–100%). For each crop: grayscale → 3×3 median filter → 1% autocontrast → 2× Lanczos enlargement → JPEG quality 95.
4. Run OCR.Space Engine 1 with the same options on each crop.
5. Preserve every raw transcript with the image filename and crop coordinates. Reconcile overlapping lines by page position; do not discard differing readings silently.
6. If a language model is used to organize the OCR, require original question numbers, exact options/subparts, and explicit `[unclear]` markers. Do not allow it to fill missing words from subject knowledge. Its output remains a draft until checked against the photograph.
7. Only verified transcriptions may enter the question bank. Keep unresolved words visible rather than guessing.

## Branch 001 follow-up — blind-spot hardening

The segmented pipeline (`tools/segmented_ocr.py`) was hardened on branch `001`
to close the blind spots found in review:

- Full-image RapidOCR pass recovers lines Tesseract missed entirely (including
  zero-output Tesseract cases).
- Deskewing before OCR for tilted photographs.
- Tesseract runs with PSM 6 and PSM 11.
- Tesseract is optional; RapidOCR-only fallback when the binary is missing.
- Fuzzy consensus in candidate ranking.

Structural tests: `python -m unittest discover -s tools -v` (11 passing).
Synthetic end-to-end OCR exits 0 on a clean page even without Tesseract.

## Limitations and next validation

This formulation recovered substantially more text from the worst tested examples, including zero-output Tesseract cases. It has **not** yet been validated against every photograph or every page in the archives. The OCR service still confuses characters, clips lines at crop boundaries, and can omit or misread options. The next stage is to run this pipeline over all 112 photographs, compare overlapping transcripts, and visually verify uncertain question text before adding anything to the repository.
