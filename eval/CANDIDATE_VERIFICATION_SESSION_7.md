# Candidate verification, session 7 — 2026-12-13

## What was checked

Every one of the 298 candidate records was checked against its source page.

Method:

1. Cut a crop from the preserved source page at the recorded `source_region_bbox`
   (`tools/build_candidate_sheets.py`). The crop is cut, never redrawn.
2. For the 137 candidates on PDF pages with no stored image, render the page at
   200 dpi from the original PDF found by sha256 (`tools/render_pdf_pages.py`).
   Stored PDF boxes are either in 300 dpi pixels or in points; the tool picks the
   scale whose implied font height is plausible.
3. Lay the crops on 15 contact sheets of 20 rows and read each row.
4. Record one verdict per record (`eval/candidate_verdicts_session7.json`) and
   write `eval/verified_question_addresses_session7.jsonl`.

Artefacts: `archive_recovery/audits/candidate_sheets_session7/` (sheets, crops,
page renders), `eval/candidate_sheet_index_session7.json` (sheet → candidate ids).

## Result

| Status | Count |
| --- | --- |
| `PARTIALLY_VERIFIED` | 264 |
| `OCR_CANDIDATE` (no change) | 34 |
| `VERIFIED_TRANSCRIPTION` | 0 |

| Classification | Count |
| --- | --- |
| confirmed_complete_question | 258 |
| ocr_digit_error | 14 |
| ordinary_numerical_content | 7 |
| incorrect_reading_order_association | 6 |
| subquestion | 6 |
| figure_or_table_number | 3 |
| uncertain | 2 |
| heading | 1 |
| page_number | 1 |

Candidates inspected: 298. Remaining unverified: 34 (the 14 digit errors, 6 wrong
associations, 7 numeric working lines, 2 uncertain, 1 heading, 1 page number,
3 table numbers — these keep `OCR_CANDIDATE` because their text is not a verified
question transcription).

## Digit errors found (14)

| Candidate | Page | Recorded | Visible in source |
| --- | --- | --- | --- |
| VQA-0056 | N1-img-e7121d2dae5e | 6 | 16 |
| VQA-0059 | N1-img-d179bd51bc05 | 1 | 17 |
| VQA-0061 | N1-img-d179bd51bc05 | 99 | 22 |
| VQA-0062 | N1-img-d179bd51bc05 | 98 | 23 |
| VQA-0063 | N1-img-d179bd51bc05 | 94 | 24 |
| VQA-0064 | N1-img-d179bd51bc05 | 95 | 25 |
| VQA-0067 | N1-pdf-5cd984e69b67-p004 | 16 | 15 |
| VQA-0145 | N1-pdf-cdbdacd99769-p011 | 99 | 09 |
| VQA-0155 | N1-img-27d3e8c02c8b | 2 | 12 |
| VQA-0156 | N1-img-30bb038fa958 | 3 | 13 |
| VQA-0178 | N1-img-a82a0f1c24ae | 77 | 15 |
| VQA-0180 | N1-img-a82a0f1c24ae | 0 | `o` (list marker) |
| VQA-0253 | N1-pdf-1a82a1fb5a81-p006 | 00 | 20 |
| VQA-0257 | N1-img-1dcbb0274019 | 1 | 11 |

All 14 are on handwriting pages or handwritten table cells, except VQA-0056 and
VQA-0155/0156 which are printed numbers merged with the line above.

## Wrong associations (6)

VQA-0118, 0147, 0151, 0159, 0183, 0185: the recorded number is not visible in the
recorded region (the crop holds only text, a subpart label, or a diagram
annotation). The number came from a different line.

## Non-question content (recorded, not deleted)

- heading: VQA-0049 (`42 Exploration | Grade 9`)
- page number: VQA-0187 (trailing `55`)
- ordinary numerical content: VQA-0184 (102 °C), 0220, 0294, 0295, 0296, 0297, 0298
  (worked calculations and chemical formulae)
- figure or table number: VQA-0186, 0219, 0233 (table cells)
- subquestion: VQA-0121, 0122, 0137 (roman i/ii), 0150, 0175, 0271

## Limits of this verification

- One reviewer only. This is a source check by the agent, not independent
  second-party review, so nothing is marked `VERIFIED_TRANSCRIPTION`.
- The crop shows one line. Wrapped continuation lines were read where the crop
  included them; a full-page transcription was not made for each of the 51 pages.
- Crops are cut at the recorded bbox, so a wrong bbox hides the true number. Six
  such cases were found and are recorded above.

## Files

- `eval/verified_question_addresses_session7.jsonl` — 298 records with
  `session7_classification`, `visible_number`, `session7_evidence`,
  `verification_method`, `reviewer`, `evidence_sheet`.
- `eval/candidate_verdicts_session7.json` — the verdicts and the default rule.
- The old `eval/verified_question_addresses_2026-12-13.jsonl` is unchanged.
