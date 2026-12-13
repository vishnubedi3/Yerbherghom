# Execution checkpoint — verified state at the start of session 6

**Date:** 2026-12-13. **Branch:** `001`. **Method:** commands run in the
repository worktree; no value is copied from an earlier report without a
check.

## 1. Repository

| Item | Verified value |
|---|---|
| Local branch | `001`, tracking `origin/001` |
| Local head | `de31262` — "Resolve suspicious candidates and missing numbers by image inspection" |
| Remote `001` | `de31262359f3e830c92aef8a8f5aa902f0008674` (same commit) |
| Remote `main` | `172c072ffac139939126bfb990cffefe9fea3a3c` (read-only) |
| Worktree | clean except two untracked directories: `.chunks/`, `eval/.parts/` |
| Later commits on `001` | none |

`git show --stat origin/001` lists exactly the four reported files:
`eval/PROGRESS_LOG.md`, `eval/SUSPICIOUS_CANDIDATES_RESOLUTION_2026-12-13.md`,
`eval/VERIFIED_QUESTION_ADDRESSES_2026-12-12.md`,
`eval/manual_observations_2026-12-13.jsonl` (120 insertions, 3 deletions).

## 2. Manual evidence file

`eval/manual_observations_2026-12-13.jsonl` parses as JSON lines: 6 records,
6 distinct `page_id` values, all six source images exist under
`archive_recovery/unresolved/images/`. All six records carry
`verification_status = OCR_CANDIDATE` and `reviewer = agent-single`.

## 3. Environment

- `python3` 3.12.3. A new virtual environment was created at the chat root
  (`.venv`) with `numpy`, `opencv-python-headless`, `PyMuPDF` and
  `rapidocr-onnxruntime`. The GUI `opencv-python` wheel was removed because it
  needs `libxcb.so.1`, which this sandbox does not have. RapidOCR then runs on
  CPU (3.4 s per page image).
- `tools/test_no_fabrication.py` needs only the standard library. It ran and
  passed before any change in this session.

## 4. Files inspected

- `eval/SUSPICIOUS_CANDIDATES_RESOLUTION_2026-12-13.md` — consistent with the
  six JSONL records.
- `eval/VERIFIED_QUESTION_ADDRESSES_2026-12-12.md` — sections 3 and 4 point to
  the resolution report; consistent.
- `tools/recovery_readorder.py`, `tools/recovery_verify_addresses.py`,
  `tools/recovery_questions.py`, `tools/recovery_reocr_typed.py`,
  `tools/test_no_fabrication.py`.
- `eval/page_classification.jsonl` — 276 rows, one per open page.

## 5. Condition of the automation before this session

The six-page findings were not represented in any automated test. The two
read-order tools held two copies of the same clustering and pairing code, so
the two copies could drift apart. Neither tool had a wrapped-text pairing step,
and both used x-interval clustering, which merged the two columns of a
worksheet whenever one wide box (header, section divider) crossed both.

## 6. Reported state of the candidate set

`eval/verified_question_addresses.jsonl` (2026-12-12): 249 candidates on 26
pages (137 from OCR, 112 from native text). All `OCR_CANDIDATE`; 0 verified.
This session supersedes that set with `eval/verified_question_addresses_2026-12-13.jsonl`
(see `eval/VERIFIED_QUESTION_ADDRESSES_2026-12-13.md`). The 2026-12-12 file is
kept unchanged for history.

## 7. Limits of this checkpoint

- The six pages were inspected by one agent. No independent reviewer checked
  them, so nothing was promoted to `VERIFIED_TRANSCRIPTION`.
- The other 270 open pages were not re-inspected in this session.
