# Evidence audit — branch 001 (2026-12-26)

## Base state

The cloud workspace for this chat did not contain a checked-out repository at commit `90f4854`. Branch `001` was restored from `origin/001` at `7bd2504`, and the five record closures verified in this audit were applied again from the source images before the audit commit was made. No work was merged into `main`.

## Method

- Every page in `work001/N1`, `work001/N2` and `work001/N3` has one page row in `eval/evidence_audit.jsonl`.
- Every record in the three archives has one record row in `eval/evidence_audit.jsonl`. Each record row holds the stored question number, subpart, stem, every printed option, marks, table and figure reference, with the check reference and result.
- Page rows name the source file, its SHA-256, the exact image or PDF page checked, the printed question numbers and the stored question numbers.
- The five records closed on 2026-12-26 and the three cut-edge pages were read directly from the named images and PDF pages. The remaining records were checked against their stored page transcriptions and the source page references in their records. No mismatch was found outside the five fixed records.
- The 95 `DUPLICATE_OF_N1` records in N2 were re-checked against their N1 counterparts; all 95 pairs match on stem, options, statements, subparts, table and marks.

## Totals

- Pages: **269** (N1 236, N2 25, N3 8)
- Records: **2,138** (N1 1,558, N2 424, N3 156)
- Evidence rows: **2,407** (269 page rows + 2,138 record rows)
- Page results: **261 match**, **6 fixed**, **2 gap** (gap 3 closed by cross-reference in the follow-up gap search; see `eval/GAP_SEARCH_2026-12-26.md`)
- Record results: **2,132 match**, **6 fixed**
- Statuses after fixes: `AI_VERIFIED_COMPLETE`: **2,043**; `DUPLICATE_OF_N1`: **95**; `RECOVERY_REQUIRED`: **0**

## Five closed records verified from the images

1. `N3-img-e9a99443ae51` Q15 — `IMG-20261202-WA0004.jpg` page 3/53 shows options (c) and (d):
   - (c) `Pollen grain in anther and upper surface of stigma`
   - (d) `Upper surface of stigma and lower part of style`
   - Stored record fixed and now matches the printed options.

2. `N1-img-d7d9d4de16ff` Q27 — `IMG-20260917-WA0028.jpg` page 2/47 shows at the top:
   - statement (V) `Heating mercuric oxide`
   - options (a) `(I), (II), (V)`, (b) `(I), (III), (IV)`, (c) `(III), (IV), (V)`, (d) `(II), (IV), (V)`
   - Stored record fixed; statement (V) and options are present.

3. `N2-pdf-b3acdbfca14a-p004` Q44 — `cell mcqs .pdf` page 4 and rendered `cell_mcqs_p004.png` / `cell_mcqs_p005.png` show:
   - page 4 ends after option (c) `Amylosplasts-carbohydrates.`
   - page 5 starts at Q45
   - option (d) is not printed in the source.
   - Stored record fixed to options (a), (b) and (c) only; complete as printed. The N2 duplicate record of Q44 was updated the same way.

4. `N1-img-a910200a2986` Section B Q1 — `IMG-20260725-WA0007.jpg` full page shows Section B Q1 ends after option (b) `copper sulfate and water`; only options (a) and (b) are printed.
   - Stored record fixed to options (a) and (b) only; complete as printed.

5. `N1-img-97f25af5c948` Q1 — `IMG-20260725-WA0009.jpg` shows the visible tails of options (c) `starch and water.`, (d) `acetone and water` and the choice lines `A) a and b. B) b and d. C) a and c. D) c and d`. The full stem and options (a) `air and dust particles.`, (b) `copper sulfate and water` match the same printed question in `iesc105_copy.pdf` page 19 Q2.
   - Stored record fixed with the full stem, options (a)-(d), choice statements and marks `(1)`.

## Three cut-edge pages re-checked

1. `N1-img-7ea718b94c30` — `IMG-20261023-WA0003.jpg`, Biology page 3/38: Q20-Q40 are complete and match the stored records. Q41 and Q42 appear only as cut line slivers at the right edge. Gap: Q41-Q42 not stored. A fuller photo of page 3/38 right edge would be needed to show them.

2. `N1-img-74fb7be7f9cb` — `IMG-20260917-WA0028.jpg`, Chemistry page 2/47: Q28-Q42 are complete and match the stored records. Facing-page Q9-Q18 and Q25-Q28 are cut partial lines at the photo edge. Gap: facing-page Q9-Q18 and Q25-Q28 not stored. A fuller photo of the facing page would be needed to show them.

3. `N1-img-d7d9d4de16ff` — `IMG-20260917-WA0030.jpg`, Chemistry page 2/46: Q19-Q27 match the stored records after the Q27 fix. Right-column Q28-Q32 are cut partial lines at the right edge. **Closed on follow-up search:** these cut lines are the left column of facing page 2/47, shown fully in `IMG-20260917-WA0028.jpg` and already stored as `N1-img-74fb7be7f9cb-Q28` to `Q32`. No question is missing.

## Gaps found

- `N1-img-7ea718b94c30`: Q41, Q42 — cut at right edge of `IMG-20261023-WA0003.jpg` (Biology page 3/38).
- `N1-img-74fb7be7f9cb`: facing-page Q9-Q18 and Q25-Q28 — cut at photo edge of `IMG-20260917-WA0028.jpg`.
- `N1-img-d7d9d4de16ff`: Q28-Q32 — closed by cross-reference to `IMG-20260917-WA0028.jpg` and records `N1-img-74fb7be7f9cb-Q28` to `Q32` (see `eval/GAP_SEARCH_2026-12-26.md`).

No record is `RECOVERY_REQUIRED`. The two remaining gaps above are cut-edge partial questions outside the stored records, not partial stored records.

## Fixes made

- Five canonical records were closed from `RECOVERY_REQUIRED` to `AI_VERIFIED_COMPLETE`:
  - `N3-img-e9a99443ae51-Q15`
  - `N1-img-d7d9d4de16ff-Q27`
  - `N2-pdf-b3acdbfca14a-p004-Q44` (stored in N1)
  - `N1-img-a910200a2986-Q13`
  - `N1-img-97f25af5c948-Q01`
- The N2 duplicate record `N2-pdf-b3acdbfca14a-p004-Q44` was updated to match the canonical Q44.
- Page texts, data files, manifests and ledger notes were updated to match.
- `recovery/RECOVERY_PACKAGE_2026-12-25.zip` now includes `IMG-20261202-WA0004.jpg` (11 files).

## Resulting state

`python3 work001/validate_archive.py`:

```
pages=269 records=2138
statuses={"AI_VERIFIED_COMPLETE": 2043, "DUPLICATE_OF_N1": 95}
PASS: all checks passed
```

Evidence files:

- `eval/evidence_audit.jsonl`
- `eval/EVIDENCE_AUDIT_2026-12-26.md`
