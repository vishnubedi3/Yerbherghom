> **Snapshot note (2026-12-27).** This file describes the state on 2026-12-25 and is kept as a dated snapshot; its numbers are not rewritten. The current state is 2,140 records, 2,045 `AI_VERIFIED_COMPLETE`, 0 `RECOVERY_REQUIRED`, sealed on 2026-12-27. See [`SEAL_2026-12-27.md`](SEAL_2026-12-27.md) for the seal record and [`SEAL_ADDENDUM_2026-12-27.md`](SEAL_ADDENDUM_2026-12-27.md) for changes after the seal.

# Delivery state — branch 001 (2026-12-25)

## Archive contents

- Pages: **269**
- Records: **2,138**
- Status counts:
  - `AI_VERIFIED_COMPLETE`: **2,038**
  - `DUPLICATE_OF_N1`: **95**
  - `RECOVERY_REQUIRED`: **5**

The complete archive holds the 2,038 `AI_VERIFIED_COMPLETE` records. The 95 `DUPLICATE_OF_N1` records are duplicate copies recorded in N2 and are not counted as new questions. The 5 `RECOVERY_REQUIRED` records are kept outside the complete archive and are listed under Waiting below.

## How questions are stored

- Archives: `work001/N1/`, `work001/N2/` and `work001/N3/`.
- Each page has:
  - `data/<page_id>.json` — page metadata and question objects,
  - `pages/<page_id>.txt` — the page text record,
  - `records/<page_id>.jsonl` — one question record per JSON line.
- Each archive also has `manifest.json` with page counts and totals.
- The page ledger is `work001/ledger.jsonl` (812 page rows plus 1 history-correction row). Every source page has a ledger row and a state; page coverage is recorded in `eval/CLOSURE_VERIFICATION_2026-12-25.md`.
- Record fields include source file, source hash, page ID, question number, stem, statements, subparts, table, options, marks, figure reference, status and check metadata. There are no answer or worked-solution fields.
- Validation command: `python3 work001/validate_archive.py`
- Exact validator output:
  ```
  pages=269 records=2138
  statuses={"AI_VERIFIED_COMPLETE": 2038, "DUPLICATE_OF_N1": 95, "RECOVERY_REQUIRED": 5}
  PASS: all checks passed
  ```

## Quality samples

All sampled records were drawn at random. Defects found were fixed; rates below are the rates found when each sample was drawn.

| Sample | Seed | Records | Serious defects | Serious rate |
|---|---|---:|---:|---:|
| One | `20261223` | 200 | 2 | 1.00% |
| Two | `20261228` | 250 | 5 | 2.00% |
| Three | `20261229` | 300 | 2 | 0.67% |
| Four | `2026122504` | 400 | 0 | 0.00% |

Sample four: 0 serious defects in 400 records (exact 95% confidence interval 0.00% to 0.92%). Sample four also found 0 non-serious defects. The quality gate is met.

## Waiting — five blocked records (`RECOVERY_REQUIRED`)

These five records are **outside** the complete archive and wait for better images:

1. `N3-img-e9a99443ae51` Q15 — N3 Revision Exercise, page 3/54. Options (c) and (d) are cut off at the right edge. Needs a full-width photo showing all four options.
2. `N1-pdf-b3acdbfca14a-p004` Q44 — `cell mcqs .pdf`, page 4. Option (d) is not printed on page 4 or page 5. Needs another copy of the sheet that prints option (d).
3. `N1-img-d7d9d4de16ff` Q27 — Pradeep's Science: Chemistry, page 2/46. Options (a)-(d) are cut off below statement IV at the bottom edge. Needs a fuller photo of page 2/46.
4. `N1-img-a910200a2986` Section B Q1 — N1 `IMG-20260725-WA0005.jpg`. The photo cuts off after option (b); options (c) and (d) are missing. Needs a full-page photo.
5. `N1-img-97f25af5c948` Q1 — N1 `IMG-20260725-WA0009.jpg`. The top of the page is cut off; the stem, the question number and options (b) and (c) are missing. Needs a photo showing the top of the page.

## Three cut-edge pages

These are noted cut edges, not blocked records; they need fuller photos only if those questions are wanted:

1. Biology Q41-Q42 — `N1-img-7ea718b94c30` (Pradeep's Science: Biology 10, page 3/38; `IMG-20261023-WA0003.jpg`). Q41-Q42 are cut off at the right edge. Out of scope by owner decision (2026-12-26). Closed; no photo needed.
2. Chemistry facing pages Q9-Q18 and Q25-Q28 — `N1-img-74fb7be7f9cb` (Is Matter Around Us Pure?, page 2/47; `IMG-20260917-WA0028.jpg`). Those facing-page questions are cut off at the photo edge.
3. Chem 2/46 Q28-Q32 — `N1-img-d7d9d4de16ff` (Pradeep's Science: Chemistry, page 2/46; `IMG-20260917-WA0030.jpg`). Right-column Q28-Q32 are cut off at the right photo edge.

## Recovery package

`recovery/RECOVERY_PACKAGE_2026-12-26.zip`

The zip holds the original page images and a `README.txt` that names each file, record and missing part.

## Branch state

`main` is unchanged; nothing was pushed.
