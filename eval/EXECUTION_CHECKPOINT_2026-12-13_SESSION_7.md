# Execution checkpoint, session 7 — 2026-12-13

This file records what I found when I re-checked the reported `3c14532`
checkpoint. Nothing here is copied from the earlier reports.

## Repository

| Item | Reported | Found |
| --- | --- | --- |
| Local branch | `001` | `001` |
| Local head | `3c14532` | `3c14532` "Record the rebuilt environment and credential cleanup" |
| Remote `001` | `3c14532` | `3c14532` (`git ls-remote`) |
| Remote `main` | `172c072` | `172c072` |
| Worktree | clean | only untracked `.chunks/` and `eval/.parts/` (not committed) |

No branch was created. `main` was not changed.

## Environment

- venv present at the chat root; `cv2`, `numpy`, `pymupdf`, `rapidocr_onnxruntime`, `Pillow` import.
- `opencv-python-headless` in use; the GUI build still fails with `libxcb.so.1`.
- CPU only, 4 cores, 8 GB RAM. `torch 2.15.0+cpu` and `transformers 5.27.1` were added
  this session for the handwriting work.

## Tests re-run (this session)

| Command | Exit | Result |
| --- | --- | --- |
| `python tools/test_no_fabrication.py` | 0 | `PASS`, 249 addresses (2026-12-12), 298 addresses (2026-12-13), 276 pages |
| `python tools/test_readorder_regression.py` | 0 | 0 of 6 pages fail |

Six-page regression detail (unchanged from the reported values):

| Page | Expected | Found | Recall | Verdict |
| --- | --- | --- | --- | --- |
| N1-img-83951dd0e1ab (Tissues) | 50 | 48 | 0.96 | PASS_WITH_RECORDED_GAP |
| N1-img-fabc195210a0 (Journey) | 50 | 49 | 0.98 | PASS_WITH_RECORDED_GAP |
| N1-img-d179bd51bc05 | 25 | 6 | 0.12 | PASS_WITH_RECORDED_GAP |
| N1-img-3db5f48395a5 | 18 | 3 | 0.11 | PASS_WITH_RECORDED_GAP |
| N1-img-e7121d2dae5e | 12 | 8 | 0.50 | PASS_WITH_RECORDED_GAP |
| N1-img-1dcbb0274019 | 11 | 4 | 0.36 | PASS_WITH_RECORDED_GAP |

## Candidate manifest reconciled

`eval/verified_question_addresses_2026-12-13.jsonl`: 298 rows, 51 pages.

| Field | Count |
| --- | --- |
| `candidate_classification = requires_further_processing` | 291 |
| `ocr_digit_error` | 4 |
| `duplicate_occurrence` | 2 |
| `false_positive` | 1 |
| `verification_status = OCR_CANDIDATE` | 298 |

The arithmetic reconciles: 291 + 4 + 2 + 1 = 298, and each record has exactly one
classification value. `verification_status` is a separate field, so a record can be
`OCR_CANDIDATE` and still carry a classification; that is why 298 records are
candidates while only 291 await a page check.

## Fixture and results agree

`eval/fixtures/readorder_regression_2026-12-13.json` holds six pages, expected
numbering, and named detection gaps with reasons. `eval/readorder_regression_results_2026-12-13.json`
covers the same six pages, and no page has a `FAIL` verdict.

## Raw OCR outputs

`archive_recovery/reeval_2026-12-13/ocr/` holds 12 files (six pages, two variants:
raw and 2x upscale). They were read, not overwritten.

## What this checkpoint does not establish

- No candidate was verified at this point.
- Handwriting accuracy remains `NOT ESTABLISHED`.
- The 4 % CER/WER target is not met (see `eval/PRINTED_OCR_ACCURACY_SESSION_7.md`).
