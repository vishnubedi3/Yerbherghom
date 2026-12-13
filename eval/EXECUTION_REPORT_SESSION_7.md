# Execution report, session 7 — 2026-12-13

Branch `001`, starting commit `3c14532`.

## Done this session

1. Re-checked the checkpoint: branch, head, remote head, worktree, tests, manifest
   arithmetic, fixture, raw OCR files. All match the report; see
   `eval/EXECUTION_CHECKPOINT_2026-12-13_SESSION_7.md`.
2. Verified all 298 candidates against their source page. 264 are
   `PARTIALLY_VERIFIED`; 34 stay `OCR_CANDIDATE`. 14 digit errors, 6 wrong
   associations, 1 heading, 1 page number, 3 table numbers and 7 numeric working
   lines are recorded with the visible number where one exists.
3. Recovered Tissues 1, Tissues 4 and Journey 1 as engine text from the original
   pixels with column-cropped line re-OCR at 2x.
4. Deployed two TrOCR models on CPU, measured them on the six pages, and recorded
   the negative result.
5. Built the first reference transcription (Tissues page, 50 questions) and
   measured CER/WER for four engine outputs.
6. Began visual extraction: 67 ink regions with crops and label text, 15 table
   regions, 5 caption candidates, 63 formula pattern matches.
7. Built page-level accounting for 276 pages.
8. Extended `tools/test_no_fabrication.py` with five new check groups (session 7
   manifest, reference transcription, visual manifests, page accounting, crop
   files). Both suites pass.

## Measured results

| Item | Result |
| --- | --- |
| Six-page regression | 0 of 6 fail |
| Candidates inspected | 298 of 298 |
| Candidates partially verified | 264 |
| Candidates still unverified | 34 |
| Verified transcriptions | 0 (single reviewer only) |
| Missing numbers recovered | 3 of 3 |
| Printed CER, best output (read order) | 12.4 % (alnum) |
| Printed WER, best output | 78.1 % |
| Handwriting CER/WER | NOT ESTABLISHED |
| TrOCR-small handwritten number recall | 0.00–0.09 |
| Diagram regions / verified diagrams | 67 / 0 |
| Tables / verified tables | 15 / 0 |
| Formulas / verified formulas | 63 / 0 |
| Page records | 276 |

## Not met

- 4 % CER/WER target. Best printed CER is 12.4 % on one page; WER needs a word
  de-spacing step that does not exist.
- Independent verification. One agent read every crop; nothing can be promoted to
  `VERIFIED_TRANSCRIPTION`.
- Handwriting recognition. No model installed or tried is usable on these photos.
- Diagram recovery. The region detector finds page areas, not figures.
- 495 inventory pages without a recovery record.

## New tools

| Tool | Purpose |
| --- | --- |
| `tools/build_candidate_sheets.py` | crop every candidate region onto numbered contact sheets |
| `tools/render_pdf_pages.py` | render PDF pages for source checks, found by sha256 |
| `tools/apply_session7_verification.py` | merge verdicts into the session 7 manifest |
| `tools/line_reocr.py` | column-cropped line re-OCR for numbers and handwriting |
| `tools/handwriting_benchmark.py` | line-level benchmark with number recall |
| `tools/extract_visual_content.py` | diagram / table / caption / formula candidates |
| `tools/classify_visual_regions.py` | evidence-based region kind estimate |
| `tools/measure_ocr_accuracy.py` | CER/WER against a reference transcription |
| `tools/page_accounting_session7.py` | page-level recovery record |

## Tests

| Command | Exit | Result |
| --- | --- | --- |
| `python tools/test_no_fabrication.py` | 0 | PASS |
| `python tools/test_readorder_regression.py` | 0 | 0 of 6 fail |

## Changes to existing files

- `tools/test_no_fabrication.py`: new checks 10–13.
- `eval/PROGRESS_LOG.md`: session 7 entry.
- No source archive file, no original OCR output, and no earlier manifest was
  modified.
