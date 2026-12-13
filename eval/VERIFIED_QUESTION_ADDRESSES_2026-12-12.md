# Verified question addresses — 2026-12-12

**Branch:** `001`. **Source:** `archive_recovery/readorder/verified_addresses.jsonl`
(249 candidates). **Manifest:** `eval/verified_question_addresses.jsonl`.

## 1. Summary

- Total candidates: 249 (137 OCR, 112 native text layer).
- Verified: 0. Unverified: 249.
- All records carry `verification_status = OCR_CANDIDATE`.
- No candidate promoted to `VERIFIED_TRANSCRIPTION`.

## 2. Classification of candidates (auto, pending human check)

| Auto classification | Count |
|---|---:|
| candidate_question_unverified | 229 |
| answer_option | 13 |
| page_number_or_heading | 5 |
| duplicate_occurrence | 1 |
| heading_or_section_number | 1 |

These are heuristic labels, not verified classifications.

## 3. Suspicious candidates (resolved 2026-12-13)

See `eval/SUSPICIOUS_CANDIDATES_RESOLUTION_2026-12-13.md`. All six were read
against their page images. The gaps come from the pairing tool and from OCR
digit errors, not from missing content. Status is unchanged: `OCR_CANDIDATE`.

1. `N1-img-d179bd51bc05` — numbers 94, 95, 99 are likely OCR noise.
2. `N1-img-3db5f48395a5` — number 0 artifact.
3. `N1-img-e7121d2dae5e` — duplicate number 2.
4. `N1-img-1dcbb0274019` — out-of-order number 1.
5. `N1-img-83951dd0e1ab` (tissues worksheet) — 43 of 3..50 present; 5 missing.
6. `N1-img-fabc195210a0` — 48 of 2..50 present; 1 missing.

## 4. Missing numbers inside numbered runs

- `N1-img-83951dd0e1ab`: 5 missing (of 3..50).
- `N1-img-fabc195210a0`: 1 missing (of 2..50).
- `N1-img-d179bd51bc05`: gaps 96, 97, 98 (likely OCR noise, not confirmed missing).

These are now explained: both pages show all numbers 1-50 in order. The tool
missed 4, 5, 16, 46, 47 and 29. Missing numbers are NOT renumbered or
fabricated. See `eval/SUSPICIOUS_CANDIDATES_RESOLUTION_2026-12-13.md`.

## 5. Reading-order caveats

The tool pairs isolated question numbers with nearby text lines using
same-height vertical alignment and horizontal proximity. This can mis-pair
in multi-column layouts, wrapped questions and subpart lists. Every candidate
must be checked against its source image before promotion.

## 6. Required verification

For each candidate: open the source image at `image_path`, locate the bbox
`source_region_bbox`, confirm the printed number and recovered text, then set
`verification_status` to one of the 12 allowed classifications with evidence.
