# main_integration — Step 2 staging on branch `001`

Status (2026-12-28): **all 496 missing archive questions are staged: 483 under `Grade 9th/` and 13 in the separate `SOF/` field.**
Branch `001` only. `main` is untouched at
`f34cfc3d2e37c0b73c74af0a822c41ce9ee048a4`. No archive file was changed.

## Counts

| Item | Count |
|---|---:|
| Missing archive records reviewed | 496 |
| Staged into existing main sets | 103 |
| Staged into new Assignment sets under `Grade 9th/` | 380 |
| **Staged question files under `main_integration/Grade 9th/`** | **483** |
| Figure image files staged beside their questions under `main_integration/Grade 9th/` | 4 |
| **All staged files under `main_integration/Grade 9th/` (483 + 4)** | **487** |
| **Staged question files in the `SOF/` field** | **13** |
| **Figure image files staged beside their questions in the `SOF/` field** | **11** |
| **All staged files in all (487 + 13 + 11)** | **511** |
| Unplaced | 0 |
| Held back for duplicate review | 0 |
| **Total records accounted for** | **496** |

`483 question files under Grade 9th/ + 13 question files in SOF/ = 496 records`.
The 16 former unplaced records are now placed: 1 in the Grade 9th tree, 2 in
the Sound Waves chapter and 13 in the separate `SOF/` field. The 14 former
duplicate-review records are placed in the same chapter tree. The `UNPLACED/`
folder is deleted.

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
| **Total** | **103** | **380** | **483** |

### New chapter (1) and the SOF field

Only one new chapter is added under `Grade 9th/`. It is a Grade 9 NCERT chapter
that is not yet in main:

| New chapter | NCERT reference used | Records |
|---|---|---:|
| `Sound Waves: Characteristics and Applications` | Current NCERT *Exploration*, Grade 9, Chapter 10 "Sound Waves: Characteristics and Applications"; previous NCERT *Science*, Class IX, Chapter 12 "Sound". | 2 |

No new chapter was made for the remaining unplaced questions:

- `Light: Mirrors and Lenses` is a Grade 8 NCERT *Curiosity* chapter, Chapter 10.
  This is a Grade 9 archive, so that chapter is not created here.
- `Health: The Ultimate Treasure` is a Grade 8 NCERT *Curiosity* chapter, Chapter 3.
  This is a Grade 9 archive, so that chapter is not created here.
- Logical Reasoning has no NCERT chapter.
- All 15 of these questions come from the SOF ISO Set-A Level-1 paper
  (record prefix `N1-pdf-133b1ba52438`). The two light questions (Q21, Q22),
  the diseases question (Q44) and the ten logical-reasoning questions (Q1-Q10)
  sit in the separate `SOF/` field at `SOF/Assignment One/`, ordered by SOF
  paper question number. `SOF/` is beside `Grade 9th/`, not under it, and is
  not a chapter.

Every one of the 16 former unplaced records has the NCERT book, chapter and
topic written in the `ncert_reference` column of `MANIFEST.csv`.

- The two sound questions are together in
  `Sound Waves: Characteristics and Applications/Assignment One` (Q13, Q18).
- The 13 SOF-field questions are in `SOF/Assignment One/` (Question 01-13).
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
tree. `NEW_SETS.md` lists all 30 new sets and the source each one came from.
The 13 SOF-field questions are listed there under a separate SOF field heading,
not as a chapter.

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
  for the new chapter, into its Assignment One. Questions that belong to no
  Grade 9 NCERT chapter go into the separate SOF field.
- Each staged file is `Question NN.md`, with NN taken as the next free number
  in that set. No existing main file was overwritten.
- File body is prompt text only: no front matter, headings, source note,
  answers, solutions or marks. Options use the style of the target set.
- Every row in `MANIFEST.csv` has: `record_id`, `sealed_page`, `chapter_path`,
  `set_path`, `new_file_name`, `evidence`, `placement`, `duplicate_check`,
  `duplicate_main_path`, `duplicate_note`, `ncert_reference`.

## Figure files

Fifteen figures were cropped from the source pages at full resolution with no
redrawing and no retouching, and saved beside their questions as
`Question NN Figure.png` (or `Question NN Figure 1.png`, `Question NN Figure 2.png`
when one image cannot hold all parts cleanly). Printed letters and labels stay
inside each crop, matching main's convention. For the Grade 9th figures, the
text `Figure: ...` line was replaced with a Markdown image link in main's style.

| Question file | Figure file | Source |
|---|---|---|
| `Grade 9th/Reproduction: How Life Continues/Assignment Seven/Question 10.md` | `Question 10 Figure.png` | `archives/src/needed3/IMG-20261211-WA0003.jpg` (MTG page 144, Q25 diagram of reproductive parts with labels A-F and Embryo sac) |
| `Grade 9th/Reproduction: How Life Continues/Assignment Seven/Question 11.md` | `Question 11 Figure.png` | `archives/src/needed3/IMG-20261211-WA0003.jpg` (MTG page 144, Q26 seed diagram with labels A, B, C) |
| `Grade 9th/Reproduction: How Life Continues/Textbook Additional Questions/Question 64.md` | `Question 64 Figure.png` | `archives/src/needed3/IMG-20261202-WA0004.jpg` (Pradeep Biology page 3/53, Q19 seed diagram with labels A, B, C) |
| `Grade 9th/Exploring Mixtures and their Separation/Assignment Four/Question 14.md` | `Question 14 Figure.png` | `iesc105.pdf` page 22 (printed p. 93), Fig. 5.26 distillation apparatus with labels S, A, B, C; downloaded from ncert.nic.in because `archives/src` does not hold the PDF |

### SOF field figures (11)

Seven SOF questions name or show a printed figure. The figures were cut from
the original scan pages of the SOF ISO paper (`N1-pdf-133b1ba52438` p001 and
p003). Question text is unchanged; the existing `[figure]` markers and the
"given figure" wording show where the figures belong. Q03 and Q13 keep their
tables and boxes as text and have no figure file.

| Question file | Figure file(s) | Source |
|---|---|---|
| `SOF/Assignment One/Question 02.md` | `Question 02 Figure 1.png` (given figure), `Question 02 Figure 2.png` (options A-D) | p001, Q2 |
| `SOF/Assignment One/Question 04.md` | `Question 04 Figure.png` | p001, Q4 |
| `SOF/Assignment One/Question 06.md` | `Question 06 Figure 1.png` (three dice), `Question 06 Figure 2.png` (options A, B), `Question 06 Figure 3.png` (options C, D) | p001, Q6 |
| `SOF/Assignment One/Question 08.md` | `Question 08 Figure.png` (given figure and options A-D) | p001, Q8 |
| `SOF/Assignment One/Question 10.md` | `Question 10 Figure 1.png` (given figure matrix), `Question 10 Figure 2.png` (options A-D) | p001, Q10 |
| `SOF/Assignment One/Question 11.md` | `Question 11 Figure.png` | p003, Q21 |
| `SOF/Assignment One/Question 12.md` | `Question 12 Figure.png` | p003, Q22 |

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
- Path collision check against main `f34cfc3`: all 487 staged paths under
  `main_integration/Grade 9th/` (483 question files + 4 figure images), all
  13 `SOF/` question paths and all 11 `SOF/` figure image paths checked;
  **0 collisions**. No staged path under `Grade 9th/` or `UNPLACED/` exists on
  main, and main is still `f34cfc3`.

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
   the one new chapter folder, and the four Grade 9th `Question NN Figure.png`
   files. No main file is overwritten. The `SOF/` field is separate and is not
   copied into `Grade 9th/`; it holds 13 question files and 11 figure images.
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
- `NEW_SETS.md` — 30 new Assignment sets, their source names, evidence and
  record ids, plus the SOF field.
- `Grade 9th/` — 483 question files and 4 figure images at the relative paths
  they will have in main.
- `SOF/` — separate SOF field: 13 SOF ISO paper questions that belong to no
  Grade 9 NCERT chapter, in `SOF/Assignment One/`, with 11 figure images beside
  them, plus `SOF/README.md`.
- `archive_vs_main.csv`, `AMBIGUOUS_REVIEW.csv` — Step 1 comparison and review.
- `tools/stage_main_integration.py` — repeatable staging tool.
- `tools/check_staged_against_main.py` — matcher check on staged files.
