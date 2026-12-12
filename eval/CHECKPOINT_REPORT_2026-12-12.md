# Verified checkpoint report — 2026-12-12

**Branch:** `001`. **Commit:** `35d748d`. **main:** `172c072` (unchanged).

## 1. Repository verification

| Item | Result |
|---|---|
| Active branch | `001` (checked out at origin/001) |
| Remote head `origin/001` | `35d748d09f955eebd3308bc1dee89ba15364b367` |
| Remote head `origin/main` | `172c072ffac139939126bfb990cffefe9fea3a3c` |
| Worktree status | clean (no uncommitted changes) |
| Six reported files present | yes |
| Blob hashes match remote | yes (all six) |

File hashes verified:
- `tools/recovery_readorder.py` — `5501585...`
- `tools/recovery_faint_boost.py` — `d1a0ebd...`
- `eval/RECOVERY_READORDER_2026-12-12.md` — `a128748...`
- `eval/MANUAL_PAGE_CHECKS_2026-12-12.md` — `405fdc8...`
- `eval/RECOVERY_STATUS_2026-12-12.md` — `cec8113...`
- `eval/PROGRESS_LOG.md` — `d2cc7dc...`

## 2. Reproducibility verification

- `recovery_readorder.py` re-run on all 276 open pages: 26 pages yield 249
  addresses (137 OCR, 112 native). Matches stored summary exactly.
- `py_compile` passes on `recovery_readorder.py`, `recovery_faint_boost.py`,
  `recovery_verify_addresses.py`.

## 3. 249 candidate addresses

- Re-derived with bounding boxes into `eval/verified_question_addresses.jsonl`
  (249 records). Every record: `verification_status = OCR_CANDIDATE`.
- Verified: 0. Unverified: 249. No promotion to `VERIFIED_TRANSCRIPTION`.
- Manifest passes `tools/test_no_fabrication.py`.

## 4. Page classification

- `eval/page_classification.jsonl`: 276 rows, one per open page.
- Counts: printed_worksheet 15, handwritten_notebook 6, printed_prose 1,
  printed_prose_with_diagram 2, screenshot 1, faint_page 35,
  printed_header_over_handwriting 32, fragment_or_crop 5,
  photo_needs_preprocess 3, poor_source 3, near_blank 1,
  handwritten_or_degraded 172.

## 5. New files added this run

- `tools/recovery_verify_addresses.py`
- `tools/test_no_fabrication.py`
- `eval/verified_question_addresses.jsonl`
- `eval/VERIFIED_QUESTION_ADDRESSES_2026-12-12.md`
- `eval/page_classification.jsonl`
- `eval/DIAGRAM_RECOVERY_2026-12-12.md`
- `eval/HANDWRITING_OCR_RESEARCH_2026-12-12.md`
- `eval/CHECKPOINT_REPORT_2026-12-12.md`

## 6. Known limits (unchanged)

- CER 20.5% printed, 63.4% handwritten. Target 4% not met.
- No handwriting model run successfully on the 250 pages.
- Diagram labels, captions, tables, formulas unverified.
- No human verification performed.
