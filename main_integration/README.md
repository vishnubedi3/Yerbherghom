# main_integration — Step 2 staging on branch `001`

Status (2026-12-28): **all 496 missing archive questions are staged under `Grade 9th/`.**
Branch `001` only. `main` is untouched at
`f34cfc3d2e37c0b73c74af0a822c41ce9ee048a4`. No archive file was changed.

## Counts

| Item | Count |
|---|---:|
| Missing archive records reviewed | 496 |
| Staged into existing main sets | 103 |
| Staged into new Assignment sets | 393 |
| **Staged question files under `main_integration/Grade 9th/`** | **496** |
| Figure image files staged beside their questions | 3 |
| **All staged files (496 question files + 3 figure images)** | **499** |
| Unplaced | 0 |
| Held back for duplicate review | 0 |
| **Total records accounted for** | **496** |

`496 question files = 496 records`. The 16 former unplaced records and the
14 former duplicate-review records are now placed in the same chapter tree.
The `UNPLACED/` folder is deleted.

Missing set = 381 `NO_MATCH` records + 115 `AMBIGUOUS` records that
`AMBIGUOUS_REVIEW.csv` marks `DISTINCT_QUESTION`.

### Counts by chapter

| Chapter | Existing set | New Assignment set | Total |
|---|---:|---:|---:|
| Atomic Foundations of Matter | 3 | 36 | 39 |
| Cell: The Building Block of Life | 4 | 18 | 22 |
| Describing Motion Around Us | 14 | 37 | 51 |
| Exploring Mixtures and their Separation | 2 | 95 | 97 |
| How Forces Affect Motion | 22 | 10 | 32 |
| Journey Inside the Atom | 3 | 39 | 42 |
| Patterns in Life: Diversity and Classification | 0 | 25 | 25 |
| Reproduction: How Life Continues | 39 | 78 | 117 |
| Tissues in Action | 16 | 19 | 35 |
| Work, Energy and Simple Machines | 0 | 21 | 21 |
| **Sound Waves: Characteristics and Applications** (new chapter) | 0 | 2 | 2 |
| **Light: Mirrors and Lenses** (new chapter) | 0 | 2 | 2 |
| **Health: The Ultimate Treasure** (new chapter) | 0 | 1 | 1 |
| **Logical Reasoning** (new chapter) | 0 | 10 | 10 |
| **Total** | **103** | **393** | **496** |

### New chapters (4)

The four topics that had no chapter in main now have a chapter folder under
`Grade 9th/`, named in the same style as the other chapters:

| New chapter | NCERT reference used | Records |
|---|---|---:|
| `Sound Waves: Characteristics and Applications` | Current NCERT *Exploration*, Grade 9, Chapter 10 "Sound Waves: Characteristics and Applications"; previous NCERT *Science*, Class IX, Chapter 12 "Sound". | 2 |
| `Light: Mirrors and Lenses` | Current NCERT *Curiosity*, Grade 8, Chapter 10 "Light: Mirrors and Lenses" (plane mirrors, laws of reflection); previous NCERT *Science*, Class X, Chapter 10 "Light – Reflection and Refraction". | 2 |
| `Health: The Ultimate Treasure` | Current NCERT *Curiosity*, Grade 8, Chapter 3 "Health: The Ultimate Treasure" (communicable diseases); previous NCERT *Science*, Class IX, Chapter 13 "Why Do We Fall Ill" (bacterial diseases, contaminated food and water). | 1 |
| `Logical Reasoning` | No NCERT Science chapter covers logical reasoning. The chapter is named after the SOF ISO Set-A Level-1 paper section `LOGICAL REASONING` (page 1, Q1-Q10). | 10 |

Every one of the 16 former unplaced records has the NCERT book, chapter and
topic written in the `ncert_reference` column of `MANIFEST.csv`.

- The two sound questions are together in
  `Sound Waves: Characteristics and Applications/Assignment One` (Q13, Q18).
- The two light questions are together in `Light: Mirrors and Lenses/Assignment One`
  (Q21, Q22).
- The diseases question is in `Health: The Ultimate Treasure/Assignment One` (Q44).
- The ten SOF logical-reasoning questions Q1-Q10 are together in
  `Logical Reasoning/Assignment One`.
- The isolated non-metals textbook question (`N1-img-2643cc5737f6-Q14`) is in
  `Exploring Mixtures and their Separation/Previous Year Chapter/Assignment One/Question 40.md`.
  That chapter already holds metals and non-metals questions (Previous Year
  Chapter/Assignment One Q13 and Assignment Two Q37-Q38). Evidence: previous
  NCERT *Science*, Class IX, Chapter 2 "Is Matter Around Us Pure?" (metals and
  non-metals); current NCERT *Curiosity*, Grade 7, Chapter 4 "The World of
  Metals and Non-metals" (properties of metals and non-metals); current Grade 9
  chapter successor: *Exploring Mixtures and their Separation*, Chapter 5.

## New Assignment sets naming

Every new set uses the chapter's Assignment naming style and continues after
the highest Assignment number already on main. The order of the new sets in
each chapter is unchanged. Old source-based set names are gone from the folder
tree. `NEW_SETS.md` lists all 33 new sets and the source each one came from.

| Chapter | New sets (files) |
|---|---|
| Atomic Foundations of Matter | Assignment Four (3), Assignment Five (4), Assignment Six (24), Assignment Seven (3), Assignment Eight (2) |
| Cell: The Building Block of Life | Assignment Five (3), Assignment Six (15) |
| Describing Motion Around Us | Assignment One (2), Assignment Two (35) |
| Exploring Mixtures and their Separation | Assignment Four (14), Assignment Five (52), Assignment Six (9), Assignment Seven (3), Assignment Eight (17) |
| How Forces Affect Motion | Assignment One (6), Assignment Two (4) |
| Journey Inside the Atom | Assignment Six (4), Assignment Seven (24), Assignment Eight (11) |
| Patterns in Life: Diversity and Classification | Assignment Seven (4), Assignment Eight (21) |
| Reproduction: How Life Continues | Assignment Five (42), Assignment Six (12), Assignment Seven (22), Assignment Eight (2) |
| Tissues in Action | Assignment Five (14), Assignment Six (5) |
| Work, Energy and Simple Machines | Assignment One (2), Assignment Two (19) |
| Sound Waves: Characteristics and Applications | Assignment One (2) |
| Light: Mirrors and Lenses | Assignment One (2) |
| Health: The Ultimate Treasure | Assignment One (1) |
| Logical Reasoning | Assignment One (10) |

Starting numbers come from main at `f34cfc3`:

- Atomic Foundations has Assignment One-Three → new sets start at Four.
- Cell has Assignment One-Four → starts at Five.
- Exploring Mixtures has Assignment One-Three → starts at Four.
- Journey has Assignment One-Five (including the `- Source Copy` sets) → starts at Six.
- Patterns has Assignment One-Three and Self Assignment One-Six → starts at Seven.
- Reproduction has Assignment One-Four → starts at Five.
- Tissues has Assignment One-Four → starts at Five.
- Describing Motion and How Forces have only an unnumbered
  `Important Questions Assignment`; Work Energy has none → their new sets start
  at Assignment One.

## Placement method

- The tool is `tools/stage_main_integration.py`; it can be re-run.
- Chapters use main's real folder names under `Grade 9th/`.
- A record goes into an existing set only when the source paper/sheet/page
  matches records already in that set, and numbering continues after the last
  main file in that set.
- Otherwise it goes into the next new Assignment set for the same chapter, or
  for the four new chapters, into their Assignment One.
- Each staged file is `Question NN.md`, with NN taken as the next free number
  in that set. No existing main file was overwritten.
- File body is prompt text only: no front matter, headings, source note,
  answers, solutions or marks. Options use the style of the target set.
- Every row in `MANIFEST.csv` has: `record_id`, `sealed_page`, `chapter_path`,
  `set_path`, `new_file_name`, `evidence`, `placement`, `duplicate_check`,
  `duplicate_main_path`, `duplicate_note`, `ncert_reference`.

## Figure files

Three figures were cropped from the archive source images at full resolution
and saved beside their questions as `Question NN Figure.png`, matching main's
convention. The text `Figure: ...` line was replaced with a Markdown image
link in main's style.

| Question file | Figure file | Source |
|---|---|---|
| `Grade 9th/Reproduction: How Life Continues/Assignment Seven/Question 10.md` | `Question 10 Figure.png` | `archives/src/needed3/IMG-20261211-WA0003.jpg` (MTG page 144, Q25 diagram of reproductive parts with labels A-F and Embryo sac) |
| `Grade 9th/Reproduction: How Life Continues/Assignment Seven/Question 11.md` | `Question 11 Figure.png` | `archives/src/needed3/IMG-20261211-WA0003.jpg` (MTG page 144, Q26 seed diagram with labels A, B, C) |
| `Grade 9th/Reproduction: How Life Continues/Textbook Additional Questions/Question 64.md` | `Question 64 Figure.png` | `archives/src/needed3/IMG-20261202-WA0004.jpg` (Pradeep Biology page 3/53, Q19 seed diagram with labels A, B, C) |

The fourth figure question is
`Grade 9th/Exploring Mixtures and their Separation/Assignment Four/Question 14.md`
(Fig. 5.26 distillation apparatus and Table 5.5, record
`N1-pdf-1bcf5a296b5b-p022-Q15`). Its source is `iesc105_copy.pdf` page 22,
SHA-12 `1bcf5a296b5b`. That PDF is **not present in the workspace**
(`archives/src` does not contain it; the page ledger also records
`not present in archives/src`). No source page image exists here, so no image
file was created and the file keeps its text `Figure:` description.
Table 5.5 is already in the question as a Markdown table.

The duplicate-review record `N1-pdf-328598681de2-p005-Q39` also had a figure
line. It is now in `How Forces Affect Motion/Half-Yearly Examination Set One/Question 07.md`
and uses the same existing main asset link as main's Q05:
`![Acceleration-mass graph](../../Assets/Half-Yearly-Exam-Page-5.jpg)`.

## Duplicate-review records now placed (14)

All 14 records from `REVIEW_DUPLICATES.csv` are placed as separate question
files by owner ruling. Main still holds the older question, so both remain.
Each row is marked `duplicate_check = duplicate-review placed` in
`MANIFEST.csv`, keeps the main path and reason in `duplicate_main_path` and
`duplicate_note`, and has its new path in `REVIEW_DUPLICATES.csv`.

| Record id | New path |
|---|---|
| `N1-img-23b5db12e320-Q60` | `Grade 9th/Journey Inside the Atom/Assignment Eight/Question 01.md` |
| `N1-img-23b5db12e320-Q71` | `Grade 9th/Journey Inside the Atom/Textbook Questions/Higher Order Thinking Skills/Question 76.md` |
| `N1-img-51eb12d9be02-Q43` | `Grade 9th/Exploring Mixtures and their Separation/Assignment Five/Question 41.md` |
| `N1-img-a910200a2986-Q12` | `Grade 9th/Cell: The Building Block of Life/PA-01 2026-27 Set B/Question 09.md` |
| `N1-img-d24e07afc605-Q08` | `Grade 9th/Exploring Mixtures and their Separation/Assignment Five/Question 06.md` |
| `N1-pdf-328598681de2-p004-Q29` | `Grade 9th/Journey Inside the Atom/Half-Yearly Examination Set One/Question 06.md` |
| `N1-pdf-328598681de2-p005-Q39` | `Grade 9th/How Forces Affect Motion/Half-Yearly Examination Set One/Question 07.md` |
| `N1-pdf-d588c71178ea-p022-Q15` | `Grade 9th/Atomic Foundations of Matter/Textbook Questions and Activities/Exercise/Question 16.md` |
| `N1-pdf-e4836138d271-p001-Q22` | `Grade 9th/Tissues in Action/Assignment Three/Question 57.md` |
| `N2-pdf-d5a6f7def893-p021-Q02` | `Grade 9th/How Forces Affect Motion/Previous Year Chapter/Previous Year Questions/Question 08.md` |
| `N2-pdf-d5a6f7def893-p021-Q05` | `Grade 9th/How Forces Affect Motion/Previous Year Chapter/Previous Year Questions/Question 09.md` |
| `N2-pdf-d5a6f7def893-p021-Q15` | `Grade 9th/How Forces Affect Motion/Previous Year Chapter/Previous Year Questions/Question 11.md` |
| `N2-pdf-d5a6f7def893-p021-Q19` | `Grade 9th/How Forces Affect Motion/Previous Year Chapter/Previous Year Questions/Question 12.md` |
| `N3-img-56b3d5124c21-Q39` | `Grade 9th/Reproduction: How Life Continues/Assignment Five/Question 32.md` |

## Checks

- `python3 work001/validate_archive.py` → `pages=269 records=2140`,
  `statuses={"AI_VERIFIED_COMPLETE": 2045, "DUPLICATE_OF_N1": 95}`,
  `PASS: all checks passed`.
- `python3 tools/sealed_checksums.py --check` → `OK: 814 files match
  work001/SEALED_SHA256SUMS.txt`.
- `python3 tools/check_staged_against_main.py` → `ref=f34cfc3`,
  `main_files=1942 staged_files=496`,
  `MATCHED(duplicate)=0 AMBIGUOUS(mid)=114 NO_MATCH=382`,
  `PASS: duplicate count is 0`.
- Path collision check against main `f34cfc3`: all 499 staged paths
  (496 question files + 3 figure images) checked; **0 collisions**.

## Apply steps for the owner (when approved)

Do these on `main` only after review. Do not copy `MANIFEST.csv`,
`REVIEW_DUPLICATES.csv`, `NEW_SETS.md`, `README.md` or `tools/` into
`Grade 9th/`.

1. Start from current `main` (`f34cfc3` or later):
   ```bash
   git checkout main
   git pull --ff-only
   ```
2. Copy the staged chapter tree into main's `Grade 9th/` without deleting
   existing files:
   ```bash
   cp -R main_integration/"Grade 9th"/. "Grade 9th"/
   ```
   This adds the new `Question NN.md` files, the new Assignment set folders,
   the four new chapter folders, and the three `Question NN Figure.png` files.
   No main file is overwritten.
3. Check what will be committed:
   ```bash
   git status --short "Grade 9th"
   git diff --stat -- "Grade 9th"
   ```
4. Optional checks before committing:
   ```bash
   python3 work001/validate_archive.py
   python3 tools/sealed_checksums.py --check
   ```
5. Commit the applied files on main:
   ```bash
   git add "Grade 9th"
   git commit -m "Add 496 staged Grade 9 archive questions to existing and Assignment sets"
   ```

## Files

- `MANIFEST.csv` — 496 rows: record id, sealed page, chapter path, set path,
  new file name, evidence, placement, duplicate check, duplicate main path,
  duplicate note, NCERT reference.
- `REVIEW_DUPLICATES.csv` — the 14 reviewed records with main path, reason,
  new path and status `placed by owner ruling`.
- `NEW_SETS.md` — 33 new Assignment sets, their source names, evidence and
  record ids.
- `Grade 9th/` — 496 question files and 3 figure images at the relative paths
  they will have in main.
- `archive_vs_main.csv`, `AMBIGUOUS_REVIEW.csv` — Step 1 comparison and review.
- `tools/stage_main_integration.py` — repeatable staging tool.
- `tools/check_staged_against_main.py` — matcher check on staged files.
