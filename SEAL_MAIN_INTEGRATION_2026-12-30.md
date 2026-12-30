# Seal — Main Integration

Date: 2026-12-30
Branch: `001`
Base: `main` at `f34cfc3d2e37c0b73c74af0a822c41ce9ee048a4` (unchanged, never merged)
Sealed staging commit on `001`: `d77c83d964ef243f81e8d2b0ff50e59ef2b6103e`
Seal file commit: the commit that adds this file on `001` (child of `d77c83d`).

This file formally seals the staged work under `main_integration/` on branch `001`.
`main` is not changed. No merge is done. History of `001` is not rewritten.

## What is delivered

The 496 sealed-archive Grade 9 questions that were missing from `main`
(`f34cfc3`) are staged under `main_integration/`:

- **496 recovered questions**: 483 question files in **11 chapters** under
  `main_integration/Grade 9th/`, and 13 question files in the separate
  `main_integration/SOF/` field (`SOF/Assignment One/`).
- **15 figure images**: 4 beside questions under `Grade 9th/` and 11 beside
  SOF questions in `SOF/Assignment One/`, cut from the source scans at full
  resolution with no redrawing and no retouching.
- **511 staged files** = 487 under `Grade 9th/` (483 questions + 4 figures)
  + 24 under `SOF/` (13 questions + 11 figures), plus `SOF/README.md`.
- **`main_integration/MANIFEST.csv`**: 496 rows, one per recovered question.
  Every row maps to exactly one staged question file, and every staged
  question file has one manifest row.
- Chapter distribution: one new Grade 9 NCERT chapter,
  `Sound Waves: Characteristics and Applications` (2 questions); 10 existing
  Grade 9 chapters (481 questions). No `UNPLACED/` folder remains.
- Staging documents: `README.md`, `NEW_SETS.md`, `MANIFEST.csv`,
  `REVIEW_DUPLICATES.csv`, `AMBIGUOUS_REVIEW.csv`, `archive_vs_main.csv`,
  and `SOF/README.md`.

## Owner rulings this work follows

- Stage the questions in the existing chapters under `Grade 9th/` with the
  next Assignment numbers. One new Grade 9 NCERT chapter only:
  `Sound Waves: Characteristics and Applications`.
- No new Grade 8 or Grade 10 chapters. The Grade 8 NCERT chapters
  `Light: Mirrors and Lenses` and `Health: The Ultimate Treasure` are not
  created.
- Questions that fit no Grade 9 NCERT chapter sit in the separate top-level
  `SOF/` field, not in a chapter. These are the 13 SOF ISO paper questions
  in `SOF/Assignment One/`.
- 30 new Assignment sets are added; each continues the chapter's existing
  Assignment numbering after the highest set already in `main`. Their source
  is listed in `NEW_SETS.md`.
- Look-alike duplicates are kept as separate question files by owner ruling
  (14 duplicate-review records placed; main's older copy also stays). Each
  row is marked `duplicate-review placed` in `MANIFEST.csv`.
- Biology 3/38 Q41-Q42 (`N1-img-7ea718b94c30`) are out of scope by owner
  decision (2026-12-26). No record is added for them.
- The 12 cut Chemistry facing-page questions (Q9, Q12-Q18, Q25-Q28 in
  `N1-img-74fb7be7f9cb`) stay open by owner ruling (2026-12-26 and
  2026-12-27). No record is added for them and no missing word was guessed.
- Question text of every staged question is a plain prompt, unchanged from
  the sealed archive. Nothing in the sealed archive, seal files or checksums
  was changed.

## Verified checks (run at `d77c83d`, 2026-12-30)

- `python3 work001/validate_archive.py`
  - `pages=269 records=2140`
  - `statuses={"AI_VERIFIED_COMPLETE": 2045, "DUPLICATE_OF_N1": 95}`
  - `PASS: all checks passed`
- `python3 tools/sealed_checksums.py --check`
  - `OK: 814 files match work001/SEALED_SHA256SUMS.txt`
- `python3 tools/check_staged_against_main.py`
  - `ref=f34cfc3 commit=f34cfc3d2e37c0b73c74af0a822c41ce9ee048a4 main_files=1942 staged_files=496`
  - `MATCHED(duplicate)=0 AMBIGUOUS(mid)=114 NO_MATCH=382`
  - `PASS: duplicate count is 0`
- Independent manifest and tree check:
  - `manifest rows: 496 unique paths: 496 paths with count != 1: 0 missing on disk: 0`
  - `staged question md: 496`, zero rows without a staged file, zero staged
    files without a row.
  - `Grade 9th total 487 md 483 png 4`, 11 chapters.
  - `SOF all 25 Assignment One 24 md 13 png 11`, plus `SOF/README.md`.
  - All 15 figure files sit beside a question that names a figure; the 7 SOF
    questions Q02, Q04, Q06, Q08, Q10, Q11 and Q12 each have their figures.
  - No `UNPLACED`, `Light`, `Health` or `Logical Reasoning` folder, and no
    `REVIEW_*` directory.
- Path collision check against `main` `f34cfc3`: all 511 staged paths checked;
  `collisions=0`; `main` still `f34cfc3d2e37c0b73c74af0a822c41ce9ee048a4`.

## Scope of this seal

This seal covers the staging on branch `001` under `main_integration/`.
The clean review branch `main-integration` (cut from `main` `f34cfc3`) carries
only the staged question and figure files with `main_integration/` stripped,
the count updates in the existing docs, and a copy of this seal. It does not
carry `001` history, scripts, tools, `work001/`, `eval/` or staging CSVs.
