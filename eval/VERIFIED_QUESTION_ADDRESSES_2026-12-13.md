# Question-address candidates — 2026-12-13

**Branch:** `001`. **Manifest:** `eval/verified_question_addresses_2026-12-13.jsonl`
(298 records). **Builder:** `tools/recovery_verify_addresses.py`, then
`tools/apply_manual_evidence.py`. **Supersedes:**
`eval/verified_question_addresses.jsonl` (249 records, kept unchanged).

## 1. What "verified" means here

Nothing. Every record carries `verification_status = OCR_CANDIDATE`. The word
`verified` in the filename is the tool's historical name, not a claim. A
record becomes `VERIFIED_TRANSCRIPTION` only after a check of the number and
its text against the source page, with the evidence recorded. That has not
happened for any of the 298 records.

## 2. Counts

| Item | 2026-12-12 | 2026-12-13 |
|---|---:|---:|
| Candidates | 249 | 298 |
| Pages with at least one candidate | 26 | 51 |
| From stored OCR | 137 | 187 |
| From native PDF text layer | 112 | 111 |
| Verified transcriptions | 0 | 0 |

By rule: `number_dot` 246, `paired_number_space` 45, `paren_number` 4, `roman`
3. The 45 `paired_number_space` records are rows where a number box was
paired with its question text and the OCR lost the dot; the rule is
`MERGED_NUMBER` in `tools/recovery_questions.py`.

By candidate classification:

| Classification | Count | Basis |
|---|---:|---|
| `requires_further_processing` | 291 | no check against the page |
| `ocr_digit_error` | 4 | page image shows 1-25 on `N1-img-d179bd51bc05`; 99, 94, 95, 8 are digit misreads |
| `false_positive` | 1 | page image has no question 0 on `N1-img-3db5f48395a5` |
| `duplicate_occurrence` | 2 | second `2` and second `6` on `N1-img-e7121d2dae5e`; page evidence shows a subpart label/repeat |

The classification does not change `verification_status`. A rejected
candidate stays in the manifest so the evidence trail is complete; it is not
deleted.

## 3. What changed in this manifest

- Reading order is rebuilt by the fixed pipeline (`tools/reading_order.py`).
  The old set gave 43 and 48 numbers on the two printed worksheets; the new
  set gives 48 and 49. The printed pages now read in strict ascending order.
- Records add `content_type` (from `eval/page_classification.jsonl`),
  `candidate_classification`, `classification_evidence`, `evidence_record` and
  `evidence_date`.
- All records keep page, file, page number, image path, text source, OCR
  engine, column count, bounding box, printed number, rule and recovered text.

## 4. Missing numbers that the pipeline cannot supply

The manual inspection found complete numbering on all six inspected pages.
The stored OCR output does not contain every number. The missing ones are
recorded with their reason in
`eval/fixtures/readorder_regression_2026-12-13.json`
(`known_detection_gaps`):

- Tissues worksheet: 1, 4.
- Journey of an Atom: 1.
- Handwritten pages: 22, 16, 6 and 7 numbers respectively.

No number is invented to fill a gap, and no text is added.

## 5. What a reviewer must do next

For each of the 291 `requires_further_processing` records:

1. Open `image_path` and locate `source_region_bbox`.
2. Confirm the printed number.
3. Confirm the text, including wrapped lines and subparts.
4. Record the outcome and the evidence.
5. Change `verification_status` only when the evidence supports it.

Until then the archive does not contain verified question addresses. The
figure 298 is a count of candidates, not of verified questions.
