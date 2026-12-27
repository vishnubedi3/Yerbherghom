# main_integration — Step 2 staging on branch `001`

Status (2026-12-27): **Step 2 staging is complete.** Branch `001` only.
`main` is untouched at `f34cfc3d2e37c0b73c74af0a822c41ce9ee048a4`.
No archive file was changed.

## Counts

| Item | Count |
|---|---:|
| Missing archive records reviewed | 496 |
| Staged into existing main sets | 92 |
| Staged into new sets inside existing chapters | 374 |
| **Placed staged files under `main_integration/Grade 9th/`** | **466** |
| Staged in `main_integration/UNPLACED/` (could not place) | 16 |
| **All staged files (placed + unplaced)** | **482** |
| Held in `REVIEW_DUPLICATES.csv` | 14 |
| **Total accounted for** | **496** |

`482 staged files + 14 duplicate-review rows = 496`.

Missing set = 381 `NO_MATCH` records + 115 `AMBIGUOUS` records that
`AMBIGUOUS_REVIEW.csv` marks `DISTINCT_QUESTION`.

### Counts by chapter

| Chapter | Existing set | New set | Unplaced |
|---|---:|---:|---:|
| Atomic Foundations of Matter | 2 | 36 | 0 |
| Cell: The Building Block of Life | 3 | 18 | 0 |
| Describing Motion Around Us | 14 | 37 | 0 |
| Exploring Mixtures and their Separation | 1 | 93 | 0 |
| How Forces Affect Motion | 17 | 10 | 0 |
| Journey Inside the Atom | 1 | 38 | 0 |
| Patterns in Life: Diversity and Classification | 0 | 25 | 0 |
| Reproduction: How Life Continues | 39 | 77 | 0 |
| Tissues in Action | 15 | 19 | 0 |
| Work, Energy and Simple Machines | 0 | 21 | 0 |
| Outside a chapter (`UNPLACED`) | 0 | 16 | 16 |
| **Total** | **92** | **374** | **16** |

## Placement method

- The tool is `tools/stage_main_integration.py`; it can be re-run.
- Chapters use main's real folder names under `Grade 9th/` (for example
  `Cell: The Building Block of Life`, `Tissues in Action`,
  `Work, Energy and Simple Machines`).
- A record goes into an existing set only when the source paper/sheet/page
  matches records already in that set. For example:
  - `1785577608795_ANIMAL TISSUE.pdf` → `Tissues in Action/Assignment Three`
    (29 of 48 page records already match there).
  - `Class 9 - Physics - Motion - Class Notes.pdf` → `Describing Motion Around
    Us/Chapter 4 Question Bank/` by page section (MCQs, Short Answer, Numericals).
  - `Chapter - 8  Force and Laws of Motion.pdf` → `How Forces Affect Motion/Chapter
    6 Question Bank/` by page section (MCQs, Assertion Reason, Theory,
    Numericals, Additional Numericals), and page 21 PYQs → `Previous Year
    Questions`.
  - `ch9.pdf` → `Atomic Foundations of Matter/Textbook Questions and
    Activities/` (Don't Miss Out, Activity 9.2); pages 39-42 are the missing
    Activity 9.3 and Activity 9.4 sets.
  - `New Doc 09-25-2026 16.02.pdf` page 1 → `Tissues/Half-Yearly Examination
    Set One`; page 3 → `Exploring Mixtures/Half-Yearly Examination Set One`.
- Each placed file is `Question NN.md`, with NN taken as the next free number
  in that set. No existing file was overwritten.
- File body is prompt text only: no front matter, headings, source note,
  answers, solutions or marks. Options use the style of the target set
  (inline `(a) ... (b) ...` where that set uses inline options; separate lines
  otherwise). Tables are Markdown tables. The separate `marks` field and
  trailing mark labels in subparts are not written.
- New sets are listed in `main_integration/NEW_SETS.md`, with their chapter,
  why no existing set fits, and all record ids.
- Every row in `MANIFEST.csv` has: `record_id`, `sealed_page`, `chapter_path`,
  `set_path`, `new_file_name`, `evidence`, `placement`, `duplicate_check`,
  `duplicate_main_path`.

## New sets

These sets are new folders inside existing chapters. Full evidence and record
ids are in `NEW_SETS.md`.

| New set | Chapter(s) | Files |
|---|---|---:|
| `Science at Advanced Level` | Describing Motion (35), Journey Inside the Atom (24), Atomic Foundations (24), Patterns in Life (21), Work Energy (19), Exploring Mixtures (17), Cell (15), How Forces (4) | 159 |
| `SOF ISO Set-A Level-1` | How Forces (6), Tissues (5), Journey (4), Atomic (4), Patterns (4), Cell (3), Exploring Mixtures (3), Describing Motion (2), Reproduction (2), Work Energy (2) | 35 |
| `Pradeep Textbook MCQs` | Exploring Mixtures and their Separation | 50 |
| `Assignment Five - Reproduction MCQs` | Reproduction: How Life Continues | 41 |
| `MTG Question Bank` | Reproduction: How Life Continues | 22 |
| `Problems for Practice` | Exploring Mixtures and their Separation | 9 |
| `End-of-Chapter Questions` | Tissues (14), Exploring Mixtures (14), Reproduction (12) | 40 |
| `Textbook Questions/Multiple Choice Questions` | Journey Inside the Atom | 10 |
| `Textbook Questions and Activities/Activities/Activity 9.3` | Atomic Foundations of Matter | 3 |
| `Practice Exercise 3A` | Atomic Foundations of Matter | 3 |
| `Textbook Questions and Activities/Activities/Activity 9.4` | Atomic Foundations of Matter | 2 |
| **Total in new sets** | | **374** |

## Duplicate guard and matcher

- Before writing a file, the tool takes the first six distinctive words of the
  prompt (stop words removed), searches that phrase as a token sequence in
  every main question file at `f34cfc3`, and records the result in
  `MANIFEST.csv` (`clean` or a possible duplicate with the main path).
- Any hit goes to `REVIEW_DUPLICATES.csv` and is not placed. Seven reworded
  duplicates found by reading both sides are also held (see that file).
- 14 records are held. Most are exact/reworded duplicates; one
  (`N1-img-23b5db12e320-Q60`) is held because its six-word phrase occurs in
  main even though it is a different MCQ.
- Matcher re-run command:
  `python3 tools/check_staged_against_main.py`
  Result: `ref=f34cfc3 ... main_files=1942 staged_files=482`,
  `MATCHED(duplicate)=0 AMBIGUOUS(mid)=108 NO_MATCH=374`,
  `PASS: duplicate count is 0`.
- The 108 mid-score matches are same-topic questions (similar wording, values
  or options); none reaches the matcher's HIGH threshold and none is an exact
  duplicate.

## Unplaced records (16)

These files are staged under `main_integration/UNPLACED/` and are not copied to
main. They are listed in `MANIFEST.csv` with `placement = unplaced`.

- 10 SOF ISO logical-reasoning questions (Q1-Q10): main has no logical
  reasoning chapter.
- 4 SOF ISO sound/light questions (Q13, Q18 sound; Q21, Q22 light): main has no
  sound or light chapter.
- 1 SOF ISO diseases question (Q44): no main chapter covers diseases/health.
- 1 isolated textbook non-metals question (`N1-img-2643cc5737f6-Q14`): no
  source-matching set exists, and a one-question new set is not allowed.

## Judgement calls

- **Pradeep Biology pages 3/53-3/54** (`N3-img-3d036b9c7cbc`,
  `N3-img-e9a99443ae51`, `N3-img-aa9b4978c42c`, 39 records) are placed in the
  existing `Reproduction: How Life Continues/Textbook Additional Questions`
  set. They are from the same book and chapter as the pages 3/37-3/38 that
  already fill that set; the page range differs.
- **Science at Advanced Level** (159 records) is split by page topic into the
  matching existing chapters, each with a new `Science at Advanced Level` set.
  Page assignments: units/motion/gravity → Describing Motion; pseudo force →
  How Forces; torque/gears/pulleys/energy → Work Energy; atomic models/spectra
  → Journey Inside the Atom; bonding/metallic bonding → Atomic Foundations;
  distillation/chromatography → Exploring Mixtures; microscopes/cells → Cell;
  biotechnology/microbes → Patterns in Life.
- **SOF ISO Set-A Level-1** is split by question topic into chapters; the
  non-chapter questions are unplaced (above).
- **Pradeep Chemistry pages 2/45-2/48** (50 staged records; 2 page records are
  duplicate-review) go to a new `Pradeep Textbook MCQs` set in Exploring
  Mixtures. No existing set comes from this source.
- **How Forces page 21 Q12** is placed in existing `Previous Year Chapter/
  Previous Year Questions`: the page is the PYQ page and 8 page records already
  match there. Its four page companions are held as duplicates.
- **New Doc page 4 Q29 and page 5 Q39** are held as reworded duplicates of
  `Journey.../Half-Yearly Examination Set One/Question 05.md` and
  `How Forces.../Half-Yearly Examination Set One/Question 05.md`.
- **Figures:** the 4 staged records with a `figure_reference` carry only a text
  description in the sealed archive; no figure image file exists in the
  archive or repository. Their files show `Figure: <sealed description>` and do
  not use a broken Markdown image link. The owner should add the image file and
  link if the figure is needed.
- **Marks:** the sealed `marks` field and trailing mark values in subparts are
  not copied, following the "no marks" rule.

## Apply steps for the owner (when approved)

Do these on `main` only after review. Do not copy `UNPLACED/`,
`MANIFEST.csv`, `REVIEW_DUPLICATES.csv`, `NEW_SETS.md`, `README.md` or `tools/`
into `Grade 9th/`.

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
   This adds only new `Question NN.md` files under existing chapter folders and
   the new sets listed in `NEW_SETS.md`. No file is overwritten.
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
   git commit -m "Add 466 staged Grade 9 archive questions to existing and new sets"
   ```
6. Review the 14 rows in `REVIEW_DUPLICATES.csv` separately. Copy none of them
   unless the owner decides one is distinct and gives it a place.

## Files

- `MANIFEST.csv` — 482 rows: record id, sealed page, chapter path, set path,
  new file name, evidence, placement, duplicate check.
- `REVIEW_DUPLICATES.csv` — 14 held records with main path and reason.
- `NEW_SETS.md` — 29 new set folders, their chapters, evidence and record ids.
- `Grade 9th/` — 466 placed files at the relative paths they will have in main.
- `UNPLACED/` — 16 records that could not be placed, with reason in MANIFEST.
- `archive_vs_main.csv`, `AMBIGUOUS_REVIEW.csv` — Step 1 comparison and review.
- `tools/stage_main_integration.py` — repeatable staging tool.
- `tools/check_staged_against_main.py` — matcher check on staged files.
