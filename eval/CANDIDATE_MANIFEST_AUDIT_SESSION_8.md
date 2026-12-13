# Candidate manifest audit, session 8 — 2026-12-13

## What was checked

All 298 session 7 candidate records were re-read and copied into a session 8
manifest with the fields the directive requires. The session 7 file was not
changed.

File: `eval/candidate_manifest_session8.jsonl`.
Summary: `eval/candidate_manifest_audit_session8.json`.

## Record structure

Every record keeps:

| Field | Content |
| --- | --- |
| `original_detected_value` | the value the OCR/detector emitted |
| `source_visible_value` | the value seen on the source, or null |
| `candidate_type` | question, number misread, wrong association, subquestion, table value, working, heading, page number, uncertain |
| `page_id`, `source_region_bbox` | where it came from |
| `verification_status` | session 8 vocabulary |
| `reviewer_evidence`, `evidence_path` | the sheet and the note |
| `correction_history` | append-only, each entry keeps the old value and its evidence |
| `reason` | why it is not a verified question |
| `independent_check` | the text-layer comparison, with circularity flagged |

## Result

| Status | Count |
| --- | --- |
| `PARTIALLY_VERIFIED` | 264 |
| `OCR_CANDIDATE` | 34 |
| `INDEPENDENTLY_REVIEWED` | 0 |
| `VERIFIED_TRANSCRIPTION` | 0 |

| Candidate type | Count |
| --- | --- |
| question | 258 |
| question number misread | 14 |
| number from another line | 6 |
| subquestion | 6 |
| mathematical working | 7 |
| table or figure value | 3 |
| heading | 1 |
| page number | 1 |
| uncertain | 2 |

Corrections recorded: 20 (14 number misreads plus 6 wrong associations). Each
correction keeps the original OCR value, the source-visible value, the reason and
the evidence sheet.

## The circular check

Nine candidate pages have a PDF text layer, and 111 candidate records sit on
them. For those pages the stored text *is* the text layer. Comparing the
candidate with the layer would be comparing the text with itself. All 111 are
marked `circular_same_derivation: true` and none was promoted.

This also corrects a possible misreading of session 7: those 111 records were
never OCR output. Their text is exact because it is the file's own text, not
because OCR was accurate.

## Classification discipline

The manifest keeps separate:

- question numbers (258);
- misread numbers, where the source shows a different number (14);
- numbers taken from another line (6);
- subparts, table values and working (6 + 3 + 7);
- heading and page number (2);
- uncertain (2).

No visible number was converted into a question because it looked like the next
one in the sequence. The six wrong associations keep `source_visible_value:
null` and their reason.

## Promotion rule

`eval/verification_status_schema_session8.json` defines the statuses and what
each promotion needs. `tools/validate_verification_session8.py` enforces it and
rejects deliberately bad records: model-agreement promotion, an agent named as
second reviewer, an UNREADABLE record carrying text, and a correction without a
reason or without the original value.

## What is not resolved

- 34 records still need a human reading of their crop: 14 misread numbers,
  6 wrong associations, 7 working lines, 3 table values, 2 uncertain, 1 heading,
  1 page number.
- The 6 wrong associations need a fresh line cut at the correct bbox. The new cut
  was not made in this session.
- No record can pass `INDEPENDENTLY_REVIEWED` for the photographed pages.
