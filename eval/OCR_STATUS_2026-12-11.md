# OCR status - 2026-12-11 (branch 001)

**Acceptance target:** CER <= 4 %, WER <= 4 %. **Result: NOT MET.**

## Archives

Both archives were downloaded again and hash-verified; both match the recorded
SHA-256 values and pass ZIP integrity tests.

- 215 entries: 101 PDF, 112 JPEG, 2 text exports.
- 95 unique PDFs, 104 unique photographs, 14 duplicate groups (cross-archive).
- 659 PDF pages: 368 with a native text layer, 291 needing OCR.

## OCR pass

RapidOCR (CPU) on 395 items (291 scanned pages + 104 photographs):
all processed, 0 empty, 0 errors. 147,031 characters from scanned pages and
114,355 characters from photographs.

## Measured accuracy (agent-verified references)

| Page | CER | WER |
|---|---:|---:|
| Printed textbook page IMG-20260818-WA0002 | 20.5 % | 24.0 % |
| Handwritten worksheet IMG-20261121-WA0005 | 63.4 % | 88.5 % |

Upscaling, sharpening and CLAHE made the printed page worse (18.4 % raw CER vs
24-28 % after preprocessing), so preprocessing stays off by default.

## Repository

Branch 001 now holds 1,932 question files, equal to main, after reproducing the
120 source-backed additions and 13 source figures. 104 of 113 checkable
additions (92.0 %) match the recovered source text.

Full report and resume log are prepared; they need a push credential to land on
the remote branch.
