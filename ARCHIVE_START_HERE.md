# Archive — start here

This repository holds a Grade 9 Science question bank. The current `main` tree stores numbered question Markdown files under `Grade 9th/`. Branch `001` adds the sealed source archive under `work001/`, built from the Drive source PDFs and photos.

## What the sealed archive holds

- **269 pages** in three archives: N1 (236 pages), N2 (25 pages), N3 (8 pages).
- **2,140 records** in total.
- **2,045 `AI_VERIFIED_COMPLETE` records** — this is the complete archive.
- **95 `DUPLICATE_OF_N1` records** — copies in N2 of N1 records; they are not new questions.

Every page has three files in `work001/<archive>/`:

| Path | What it holds |
|---|---|
| `records/<page_id>.jsonl` | One question record per JSON line: source file, source hash, page id, question number, stem, statements, subparts, table, options, marks, figure reference, status and check metadata. |
| `data/<page_id>.json` | Page metadata and the question objects for that page. |
| `pages/<page_id>.txt` | The page record as readable text, with page notes. |

Each archive also has `manifest.json` (page list and totals). The page ledger is `work001/ledger.jsonl` (812 page rows plus 1 history-correction row).

## Open one question

1. Find the page id in [`work001/INDEX.md`](work001/INDEX.md). The index lists every page with its archive, source file, printed page label, record count and status counts.
2. Open `work001/<archive>/records/<page_id>.jsonl` and read the record with the wanted question number. For example, page `N1-img-d24e07afc605` is in [`work001/N1/records/N1-img-d24e07afc605.jsonl`](work001/N1/records/N1-img-d24e07afc605.jsonl).
3. Open `work001/<archive>/data/<page_id>.json` for the page metadata and the same question objects, or `work001/<archive>/pages/<page_id>.txt` for the readable page text.

There are no answer or worked-solution fields in the archive records.

## Counts and totals

Exact per-archive and per-page counts are in [`work001/INDEX.md`](work001/INDEX.md), generated from the record files by `tools/build_archive_index.py`. The validator counts at the seal are in [`SEAL_2026-12-27.md`](SEAL_2026-12-27.md).

## The seal

- Seal record: [`SEAL_2026-12-27.md`](SEAL_2026-12-27.md). The owner, Vishnu Bedi, ordered the seal on 2026-12-27.
- File hashes: [`work001/SEALED_SHA256SUMS.txt`](work001/SEALED_SHA256SUMS.txt), written by `tools/sealed_checksums.py`.
- Check the seal:
  - `python3 work001/validate_archive.py`
  - `python3 tools/sealed_checksums.py --check`
  - `python3 tools/build_archive_index.py` rebuilds the index.
- Records are frozen after the seal commit. Any later change needs a new dated seal note that says what changed and why.

## Audit trail

- [`eval/EVIDENCE_AUDIT_2026-12-26.md`](eval/EVIDENCE_AUDIT_2026-12-26.md) — page and record evidence rows; five record closures.
- [`eval/QUALITY_AUDIT.md`](eval/QUALITY_AUDIT.md) — random samples one to four, word-for-word passes, defects fixed.
- [`eval/GAP_SEARCH_2026-12-26.md`](eval/GAP_SEARCH_2026-12-26.md) — the three gap checks and owner rulings.
- [`eval/FACING_PAGE_RECOVERY_2026-12-26.md`](eval/FACING_PAGE_RECOVERY_2026-12-26.md) — the Chemistry facing-page recovery check and the aligned composite reading.
- [`eval/CLOSURE_VERIFICATION_2026-12-25.md`](eval/CLOSURE_VERIFICATION_2026-12-25.md) — page coverage and the 95 duplicate pairs.
- [`work001/ledger.jsonl`](work001/ledger.jsonl) — page ledger with states and notes.
- [`DELIVERY.md`](DELIVERY.md) — delivery snapshot of 2026-12-25. Its counts are older than the seal; use the seal record for current numbers.

## What stays out

- **95 `DUPLICATE_OF_N1` records** in N2 are copies, not new questions.
- **Biology page 3/38 Q41-Q42** (`N1-img-7ea718b94c30`): out of scope by owner ruling of 2026-12-26; no records.
- **Chemistry facing-page Q9, Q12-Q18 and Q25-Q28**: cut short-answer questions facing pages 2/46 and 2/47, never fully in any photo; left open by the owner's ruling of 2026-12-27. Q10 and Q11 were recovered on 2026-12-27. These are not the MCQ records on pages 2/45-2/48, which are complete.
- **Chemistry 2/46 Q28-Q32 cut edge**: closed by cross-reference to the full records on page 2/47; no duplicate records were added to page 2/46.
- **Blocked records:** none remain blocked; the validator shows no `RECOVERY_REQUIRED` records. The five records that were blocked at 2026-12-25 closed on 2026-12-26 and are listed in the seal record.

Details and dates are in [`SEAL_2026-12-27.md`](SEAL_2026-12-27.md).
