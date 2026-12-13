# Archive-wide page accounting, session 8 — 2026-12-13

## The ledger

`eval/page_ledger_session8.jsonl` has **771 rows**, one per inventory page. The
session 7 accounting covered 276; this covers all of them.

Every row has: source file, sha256, page id, page number, page type, source pixel
availability, text-layer availability, OCR status, extraction status, page state,
verification status, known omissions with reasons, failure reason and next action.

Summary: `eval/page_ledger_reconciliation_session8.json`.

## Reconciliation of 771

| Item | Count |
| --- | --- |
| Inventory rows | 771 |
| Image page rows | 112 |
| PDF page rows | 659 |
| Unique PDF files in the inventory | 95 |
| PDF files on disk | 101 |
| Image rows with no source file | 0 |

The difference between 95 and 101 is six PDFs that exist in both `needed1` and
`needed2` with the same sha256. The difference between 112 image rows and 276
image files is that the extra files are duplicate copies or derived PNG renders;
they are not separate pages.

The earlier claim of 771 pages is correct, and it decomposes exactly as
112 + 659.

## Page state

| State | Count |
| --- | --- |
| PROCESSED | 708 |
| PARTIALLY_RECOVERED | 31 |
| REVIEW_REQUIRED | 24 |
| NOT_PROCESSED | 8 |
| SOURCE_UNAVAILABLE | 0 |
| UNREADABLE | 0 |

`PROCESSED` means text exists. It does **not** mean the page is verified: 708
pages have OCR or text-layer text but no page-level source check.

## Text availability

| Item | Count |
| --- | --- |
| Pages with a native text layer | 368 |
| PDF pages with no text layer | 291 |
| Image pages (no text layer possible) | 112 |
| PDF pages with usable reference text (at least 200 chars) | 340 |

## Verification

| Status | Count |
| --- | --- |
| `NOT_PROCESSED` | 495 |
| `OCR_CANDIDATE` | 245 |
| `PARTIALLY_VERIFIED` | 31 |
| `INDEPENDENTLY_REVIEWED` | 0 |
| `VERIFIED_TRANSCRIPTION` | 0 |

No page is marked complete. The 495 pages with `NOT_PROCESSED` as their
verification status are pages that have text but no extraction record: they are
the next archive-wide priority.

## Omissions

All 771 rows carry at least one omission with a reason. Typical reasons:

- no extraction record for the page;
- visual content never reviewed;
- PDF page has no text layer, so only OCR text exists;
- handwriting not established.

Check 16 of `tools/test_no_fabrication.py` fails on any omission without a
reason.

## Correction made during this session

The first ledger pass marked 68 image pages `SOURCE_UNAVAILABLE` because their
files are not in `archive_recovery/unresolved/images`. They are in the source
archive `ocr-work/src/needed1/` under their original names. Matching by sha256
and then by file name found them. Final count of pages without pixels: **0**.

This correction is kept in the report because it shows why a claim of "missing
source" must be checked against every archive location first.

## Next actions

1. The 495 pages without an extraction record: run text extraction and record a
   status for each.
2. The 24 `REVIEW_REQUIRED` pages: check their visual regions against the page.
3. Tissues and the other photographed worksheets: no route to verification
   without a human reviewer.
