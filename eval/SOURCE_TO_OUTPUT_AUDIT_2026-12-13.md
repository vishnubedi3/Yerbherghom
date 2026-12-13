# Source-to-output audit — 2026-12-13

**Branch:** `001`. **Scope:** compare what the archive holds with what the
repository claims to have recovered. The audit does not reuse the pipeline's
own completion flags; it uses the stored inventories and file counts, and it
marks a count `NOT ESTABLISHED` when no reliable independent count exists.

## 1. Reconciliation table

| Category | Identified | Candidate | Recovered | Verified | Partial | Unresolved |
|---|---:|---:|---:|---:|---:|---:|
| Source entries | 215 | — | — | 215 checked (hash/size) | 0 | 0 |
| Pages | 771 | 771 with text or reason | 771 | 0 independently verified | — | 276 open pages |
| Assignments | 101 | 101 | 0 | 0 | 0 | 101 |
| Questions | NOT ESTABLISHED | 2,664 (session 2) + 298 numbered addresses | 0 | 0 | 0 | all |
| Subquestions | NOT ESTABLISHED | 723 | 0 | 0 | 0 | all |
| Diagrams / visual elements | NOT ESTABLISHED | 1,919 | 1,919 extracted images | 0 | 0 | labels and captions |
| Diagram labels | NOT ESTABLISHED | 0 | 0 | 0 | 0 | all |
| Tables | 74 | 74 | 74 (text layer) | 0 | 0 | cells unverified |
| Table cells | NOT ESTABLISHED | extracted per table | 0 | 0 | 0 | all |
| Mathematical expressions | NOT ESTABLISHED | 593 equation lines | 0 | 0 | 0 | all |
| Captions | NOT ESTABLISHED | 0 | 0 | 0 | 0 | all |

`NOT ESTABLISHED` means: the archive has no independent count. The candidate
figure comes from a heuristic pass over OCR or text-layer text and can miss
content. Do not present it as a total.

## 2. Checks that passed

- All 215 archive entries were verified against their recorded SHA-256 and
  size in session 1; ZIP integrity tests pass.
- Every one of the 771 page records has text or a recorded reason
  (`eval/RECOVERY_STATUS_2026-12-12.md`).
- 298 numbered addresses carry page, image path, bounding box, text source,
  engine and rule.
- No candidate is tagged `VERIFIED_TRANSCRIPTION`.
- No original archive file, image or raw OCR output was overwritten in this
  session. New OCR output went to a new directory
  (`archive_recovery/reeval_2026-12-13/`).
- `tools/test_no_fabrication.py` passes (see section 4).

## 3. Discrepancies found and their state

| Item | Discrepancy | State |
|---|---|---|
| Printed worksheets, numbered runs | The 2026-12-12 tool under-counted (43 and 48 of 50) | Fixed for the ones the OCR engine read: 48 and 49. Numbers 1 and 4 (Tissues) and 1 (Journey) are absent from the stored OCR and stay unresolved |
| Handwritten pages, numbered runs | 6 of 25, 3 of 18, 8 of 12, 4 of 11 detected | Unresolved. Recorded per number in the regression fixture |
| Digits 94, 95, 99 on `N1-img-d179bd51bc05` | Not question numbers | Classified `ocr_digit_error` |
| Digit 0 on `N1-img-3db5f48395a5` | No question 0 on the page | Classified `false_positive` |
| Duplicate 2 and 6 on `N1-img-e7121d2dae5e` | Subpart label / repeat, not a second question | Classified `duplicate_occurrence` |
| Diagram labels, captions, table cells, formulas | No independent recovery | Unresolved; no count claimed |

## 4. Integrity test run

`python3 tools/test_no_fabrication.py` — PASS:
249 candidates (2026-12-12) + 298 candidates (2026-12-13), 276 page records,
every candidate `OCR_CANDIDATE`, every non-default classification carries its
evidence record, the six-page fixture and results file agree, and every
recorded detection gap has a reason.

## 5. What this audit cannot say

- It cannot say how many questions the archive holds. No independent count
  exists.
- It cannot say that any recovered text matches the source word for word. No
  verified transcription exists.
- It cannot say the archive is complete. 276 pages remain open, and most of
  them are handwritten.
