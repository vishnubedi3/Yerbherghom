# Unresolved page triage — ranked, with what each page needs

276 unresolved pages: 53 typed or printed, 223 handwritten or degraded scans. The rank is a readiness score built from measured image numbers (ink, contrast, sharpness, pixel size) and the stored text, not from an OCR confidence claim.

## Groups

| Effort group | Pages | What it needs |
|---|---:|---|
| `vision_or_human_transcription` | 181 | Handwriting model or human transcription from the image. |
| `faint_page_needs_contrast_boost` | 39 | Enhance contrast, then OCR or transcribe the enhanced copy. |
| `render_300dpi_and_reocr` | 32 | Re-render at 300 dpi, then printed-text OCR with layout. |
| `manual_question_check` | 12 | A reader compares the image with the stored text. No machine work. |
| `check_crop_or_fragment` | 5 | Find the uncropped page before OCR is tried again. |
| `photo_reocr_with_preprocess` | 3 | Re-OCR the photograph after upscaling and deskew. No PDF render exists. |
| `poor_source_needs_better_copy` | 3 | A sharper original first. OCR on this copy will not help. |
| `verify_near_blank` | 1 | Look at the image. If it holds no content, close the page. |

| Page kind | Effort group | Pages |
|---|---|---:|
| typed | `check_crop_or_fragment` | 4 |
| typed | `manual_question_check` | 12 |
| typed | `photo_reocr_with_preprocess` | 3 |
| typed | `faint_page_needs_contrast_boost` | 2 |
| typed | `render_300dpi_and_reocr` | 32 |
| handwritten/degraded | `vision_or_human_transcription` | 181 |
| handwritten/degraded | `faint_page_needs_contrast_boost` | 37 |
| handwritten/degraded | `poor_source_needs_better_copy` | 3 |
| handwritten/degraded | `check_crop_or_fragment` | 1 |
| handwritten/degraded | `verify_near_blank` | 1 |

Median readiness score: typed 76.4, handwritten 43.4 (0-100, higher is easier).

## Easiest typed pages (all of them, easiest first)

| # | Page | File | Where | Score | Chars | Effort |
|---:|---|---|---|---:|---:|---|
| 1 | `N1-img-5323db589551` | IMG-20261128-WA0035.jpg | photo | 92.7 | 7 | `check_crop_or_fragment` |
| 2 | `N1-img-dc7c9ef9a6d4` | IMG-20261013-WA0002.jpg | photo | 90.3 | 1398 | `manual_question_check` |
| 3 | `N1-img-83951dd0e1ab` | IMG-20260924-WA0038.jpg | photo | 89.7 | 3272 | `manual_question_check` |
| 4 | `N1-img-be67538c1f7e` | IMG-20261001-WA0021.jpg | photo | 89.1 | 237 | `manual_question_check` |
| 5 | `N1-img-38dab2ec8ab8` | IMG-20260831-WA0001.jpg | photo | 88.8 | 1997 | `manual_question_check` |
| 6 | `N1-img-dc0770119964` | IMG-20260921-WA0012.jpg | photo | 88.6 | 185 | `photo_reocr_with_preprocess` |
| 7 | `N1-img-e7121d2dae5e` | IMG-20261128-WA0037.jpg | photo | 88.6 | 833 | `manual_question_check` |
| 8 | `N1-img-d179bd51bc05` | IMG-20261016-WA0020.jpg | photo | 88.3 | 986 | `manual_question_check` |
| 9 | `N1-pdf-4534eddcf49b-p007` | New Doc 10-17-2026 11.10.pdf | p. 7 | 88.1 | 465 | `manual_question_check` |
| 10 | `N1-img-200a6f5fb89d` | IMG-20260820-WA0000.jpg | photo | 88.0 | 59 | `check_crop_or_fragment` |
| 11 | `N1-img-8e8bfdd0199d` | IMG-20261128-WA0029.jpg | photo | 87.7 | 1187 | `manual_question_check` |
| 12 | `N1-img-9c4210224f41` | IMG-20261001-WA0022.jpg | photo | 87.6 | 400 | `manual_question_check` |
| 13 | `N1-pdf-cdbdacd99769-p001` | New Doc 06-25-2026 14.27.pdf | p. 1 | 87.6 | 404 | `manual_question_check` |
| 14 | `N1-img-5e194b0f754a` | IMG-20260921-WA0014.jpg | photo | 87.3 | 88 | `photo_reocr_with_preprocess` |
| 15 | `N1-img-2643cc5737f6` | IMG-20260921-WA0013.jpg | photo | 87.1 | 407 | `manual_question_check` |
| 16 | `N1-pdf-1a82a1fb5a81-p009` | New Doc 09-21-2026 19.12.pdf | p. 9 | 85.8 | 355 | `manual_question_check` |
| 17 | `N1-pdf-5cd984e69b67-p004` | New Doc 09-10-2026 16.14.pdf | p. 4 | 84.7 | 546 | `faint_page_needs_contrast_boost` |
| 18 | `N1-img-b9d2cf7f6cf9` | IMG-20261128-WA0030.jpg | photo | 83.0 | 72 | `check_crop_or_fragment` |
| 19 | `N1-img-b65b0fc368e9` | IMG-20261128-WA0032.jpg | photo | 82.2 | 25 | `check_crop_or_fragment` |
| 20 | `N1-pdf-67de09981d4a-p004` | New Doc 08-21-2026 15.44.pdf | p. 4 | 78.4 | 185 | `render_300dpi_and_reocr` |

## Easiest handwritten or degraded pages (20 of 223)

| # | Page | File | Where | Score | Px | Contrast | Effort |
|---:|---|---|---|---:|---:|---:|---|
| 1 | `N1-pdf-109ab758b22f-p003` | New Doc 06-06-2026 13.45.pdf | p. 3 | 49.8 | 1240 | 39.8 | `vision_or_human_transcription` |
| 2 | `N1-img-fabc195210a0` | IMG-20260924-WA0001.jpg | photo | 49.0 | 1024 | 76.1 | `vision_or_human_transcription` |
| 3 | `N1-pdf-a0bfcff43228-p010` | New Doc 10-13-2026 17.19.pdf | p. 10 | 48.9 | 1240 | 75.4 | `vision_or_human_transcription` |
| 4 | `N1-pdf-2aced7b36186-p003` | New Doc 06-05-2026 11.53.pdf | p. 3 | 48.7 | 1240 | 49.2 | `vision_or_human_transcription` |
| 5 | `N1-pdf-e07467ffe677-p001` | New Doc 08-13-2026 16.00.pdf | p. 1 | 48.2 | 1240 | 54.2 | `vision_or_human_transcription` |
| 6 | `N1-pdf-15b590779ad6-p002` | New Doc 10-17-2026 12.16.pdf | p. 2 | 48.1 | 1240 | 52.0 | `vision_or_human_transcription` |
| 7 | `N1-pdf-196f0598ee48-p003` | New Doc 10-21-2026 15.36.pdf | p. 3 | 48.1 | 1240 | 42.5 | `vision_or_human_transcription` |
| 8 | `N1-pdf-31149c233bb5-p006` | Book 28 Jul 2026.pdf | p. 6 | 48.0 | 1119 | 52.4 | `vision_or_human_transcription` |
| 9 | `N1-pdf-64890f9b1649-p002` | New Doc 10-09-2026 15.19.pdf | p. 2 | 48.0 | 1240 | 42.3 | `vision_or_human_transcription` |
| 10 | `N1-pdf-636413600840-p004` | New Doc 10-21-2026 19.22.pdf | p. 4 | 47.9 | 1240 | 28.7 | `faint_page_needs_contrast_boost` |
| 11 | `N1-pdf-31149c233bb5-p001` | Book 28 Jul 2026.pdf | p. 1 | 47.6 | 1098 | 46.5 | `vision_or_human_transcription` |
| 12 | `N1-pdf-74ac58809af0-p001` | New Doc 06-13-2026 17.47.pdf | p. 1 | 47.6 | 1240 | 44.2 | `vision_or_human_transcription` |
| 13 | `N1-pdf-397ed7850644-p004` | New Doc 06-01-2026 19.14.pdf | p. 4 | 47.5 | 1240 | 64.2 | `vision_or_human_transcription` |
| 14 | `N1-pdf-4534eddcf49b-p006` | New Doc 10-17-2026 11.10.pdf | p. 6 | 47.5 | 1240 | 51.7 | `vision_or_human_transcription` |
| 15 | `N1-pdf-a0bfcff43228-p007` | New Doc 10-13-2026 17.19.pdf | p. 7 | 47.4 | 1240 | 47.5 | `vision_or_human_transcription` |
| 16 | `N1-img-883cf47417fa` | IMG-20260902-WA0001.jpg | photo | 47.3 | 921 | 51.9 | `vision_or_human_transcription` |
| 17 | `N1-pdf-80c88cd9188a-p005` | New Doc 07-12-2026 15.12.pdf | p. 5 | 47.0 | 1240 | 50.9 | `vision_or_human_transcription` |
| 18 | `N1-pdf-a0bfcff43228-p006` | New Doc 10-13-2026 17.19.pdf | p. 6 | 46.8 | 1240 | 42.3 | `vision_or_human_transcription` |
| 19 | `N1-pdf-afbb7071e72c-p001` | is matter around us pure .pdf | p. 1 | 46.8 | 1240 | 42.0 | `vision_or_human_transcription` |
| 20 | `N1-pdf-b130a9c9a083-p001` | New Doc 10-04-2026 13.51.pdf | p. 1 | 46.7 | 1240 | 37.5 | `vision_or_human_transcription` |

## Needs a better copy first (3)

| Page | File | Where | Score | Px | Contrast | Sharpness |
|---|---|---|---:|---:|---:|---:|
| `N1-pdf-23da10f7fc18-p007` | Is matter around us pure notes.pdf | p. 7 | 43.2 | 1241 | 24.1 | 325.2 |
| `N1-img-d468b8d7e5fc` | IMG-20261116-WA0045.jpg | photo | 41.0 | 540 | 89.4 | 1423.7 |
| `N1-img-a192f56ac421` | IMG-20261110-WA0022.jpg | photo | 38.6 | 348 | 57.8 | 1594.0 |

## Almost no ink, check first (1)

- `N1-pdf-0eb9edd21b0b-p018` — New Doc 08-13-2026 19.16.pdf p. 18, 0.0035 ink fraction

## Files that hold the open pages

The same page set seen by file, so one PDF can be worked through in one sitting.

| Archive | File | Unresolved pages |
|---|---|---:|
| N1 | Class 9 - Physics - Motion - Class Notes.pdf | 18 |
| N1 | New Doc 08-13-2026 19.16.pdf | 14 |
| N2 | Chapter - 8  Force and Laws of Motion.pdf | 11 |
| N1 | New Doc 06-25-2026 14.27.pdf | 10 |
| N1 | New Doc 09-21-2026 19.12.pdf | 7 |
| N1 | New Doc 10-13-2026 17.19.pdf | 7 |
| N1 | New Doc 10-09-2026 15.22.pdf | 6 |
| N1 | Is matter around us pure notes.pdf | 6 |
| N1 | New Doc 09-10-2026 16.14.pdf | 5 |
| N1 | Science Advance level_Grade 9.pdf | 5 |
| N1 | New Doc 11-06-2026 10.47.pdf | 5 |
| N1 | New Doc 11-26-2026 21.17.pdf | 5 |
| N2 | New Doc 07-24-2026 10.19.pdf | 5 |
| N1 | cell mcqs .pdf | 5 |
| N1 | New Doc 10-17-2026 11.10.pdf | 4 |

## Limits

- The score orders the work. It does not show that a page will be read.
- Contrast and sharpness come from the 150 dpi render or the stored photo, not from the paper original.
- A high score on a handwritten page still needs a handwriting model or a person. No engine in this sandbox did that.

---

## Where this data lives

The 276 page images, `triage.jsonl` and `triage.csv` are in the recovery output
at `archive_recovery/unresolved/`, which is 694 MB in total and stays outside
this repository.

Rebuild:

```bash
python tools/recovery_unresolved.py --work WORK --out RECOVERY
python tools/recovery_triage.py --out RECOVERY --md RECOVERY/unresolved/UNRESOLVED_TRIAGE.md
```

## Correction added after the 300 dpi test

The 32 pages in `render_300dpi_and_reocr` were re-rendered at 300 dpi and read
again. Result: 0 questions. 30 of them are handwritten notes under a printed
header strip, so the typed count in this page falls from 53 to 23 and the
handwritten count rises from 223 to 253. See
`eval/RECOVERY_REOCR_2026-12-12.md`.
