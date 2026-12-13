# Execution checkpoint, session 8 — 2026-12-13

The session 7 checkpoint was treated as a claim and re-checked before any write.

## Repository

| Item | Claimed | Found |
| --- | --- | --- |
| Branch | `001` | `001` |
| Local head | `57f598f` | `57f598fcec259d634f9e1e7d4aa7258a67ca9674` |
| Remote `001` | `57f598f` | `57f598fcec259d634f9e1e7d4aa7258a67ca9674` (`git ls-remote`) |
| Remote `main` | `172c072` | `172c072ffac139939126bfb990cffefe9fea3a3c` |
| Worktree | clean | only untracked `.chunks/` and `eval/.parts/` |

No branch was created. `main` was not changed.

## Tests re-run before any change

| Command | Exit | Result |
| --- | --- | --- |
| `python tools/test_no_fabrication.py` | 0 | PASS, 249 + 298 addresses, 276 pages |
| `python tools/test_readorder_regression.py` | 0 | `failed 0 of 6 pages` |

Regression detail was identical to session 7 (Tissues 48/50, Journey 49/50, four
handwritten pages 6/25, 3/18, 8/12, 4/11).

## JSON and JSONL validity

49 JSON/JSONL files under `eval/` were parsed. None failed.

## Candidate reconciliation

`eval/verified_question_addresses_session7.jsonl`: 298 rows.

| Status | Count |
| --- | --- |
| `PARTIALLY_VERIFIED` | 264 |
| `OCR_CANDIDATE` | 34 |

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

The two status counts sum to 298, and the nine classifications sum to 298. Each
record has exactly one of each.

## Reports inspected

`EXECUTION_REPORT_SESSION_7.md`, `CANDIDATE_VERIFICATION_SESSION_7.md`,
`PRINTED_OCR_ACCURACY_SESSION_7.md`, `EXECUTION_CHECKPOINT_2026-12-13_SESSION_7.md`.
Their numbers agree with the manifests re-read here.

## One new fact that the earlier reports did not record

The page inventory shows `text_source = native_text_layer` for 368 of the 659 PDF
pages. Those pages were never OCR'd; their stored text is the PDF's own typeset
text. Nine of the 51 candidate pages are such pages, and 111 candidate records
come from them. Comparing those candidates with the text layer is a comparison
of a text with itself, so it is not an independent check. This is recorded in
`eval/candidate_manifest_session8.jsonl` (`circular_same_derivation`).

## What this checkpoint does not establish

- Nothing was promoted to `VERIFIED_TRANSCRIPTION`.
- No human second reviewer exists.
- Handwriting remains unverified.
