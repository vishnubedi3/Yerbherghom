# main_integration — archive questions compared with `main` at `f34cfc3`

Status (2026-12-27): **Step 1 is complete. Step 2 (staging) is not started.**

This folder holds the comparison between the sealed archive records (branch `001`)
and the question files on `main` at `f34cfc3`. No file in `main` was changed.
No staged question file exists yet.

## 1. The two sides

- `Grade 9th/` on `001` is **not** identical to `Grade 9th/` on `main` at
  `f34cfc3`.
  - File count under `Grade 9th/`: `main` = 1976 files, `001` = 1967 files
    (`git ls-tree -r main -- "Grade 9th" | wc -l`; same command for `HEAD`).
  - Tree hash: `main` = `8121328a4a61cb13705416022046535b1c17f47e`,
    `001` (`HEAD` = `5905723`) = `00c9f0bf9da1fc3b5d4343414e0bca850ef7fa37`
    (`git rev-parse main^{tree}`, `git rev-parse HEAD^{tree}`).
  - Question files (`Question <digits>.md`): `main` = **1,942**,
    `001` = 1,932 (`python3 tools/count_main_questions.py main` and `HEAD`).
    The 10-file difference is `Grade 9th/Patterns in Life: Diversity and
    Classification/Self Assignment Six/Question 01.md` to `Question 10.md`,
    which are on `main` (commits `28750ae` to `f34cfc3`) and not on `001`
    (`001` was branched from `172c072`). `001` has one extra file on `main`:
    `Grade 9th/Work, Energy and Simple Machines/README.md`.
- Main question file format (read from 12 files across all 10 chapter folders):
  - File name: `Question NN.md`, two digits, under
    `Grade 9th/<Chapter>/<Set>/` (some sets have one more subfolder, for
    example `Chapter 4 Question Bank/MCQs/` or
    `Textbook Questions and Activities/Exercise/`).
  - Body: plain prompt text only. No front matter, no YAML, no headings,
    no answer, no solution, no source note, no marks in most files.
  - Options: written inline after the stem or on separate lines, as
    `(a) ...` / `(b) ...`, or as `a. ...` / `b. ...` in some sources.
  - Subparts: `(i)`, `(ii)` or `(a)`, `(b)` inside the prompt. Tables, where
    present, are Markdown tables.
  - Figures: some files use a Markdown image link to a local file, for
    example `Tissues in Action/Half-Yearly Examination Set One/Question 09.md`
    links `Question%2009%20Figure.png`. Where no figure file exists, the
    file states that the figure is in the original paper.

## 2. Matcher

Tool: `tools/match_archive_to_main.py`.

- Main files are read with `git show f34cfc3:<path>`, never from the working
  tree.
- Records are the sealed `AI_VERIFIED_COMPLETE` records in
  `work001/N1/N2/N3/records/*.jsonl` (2,045 records; the 95
  `DUPLICATE_OF_N1` records are copies, not new questions).
- Normalisation (both sides): Unicode NFKC, lower case, unify dashes, quotes
  and middle dots, strip simple Markdown, keep word/number tokens, collapse
  repeated spaces.
- Scores: token-set F1 on stem + statements + subparts + table + options
  against the whole main file (`combined`), and token-set F1 on the stem
  alone (`stem`). Exact normalised stem equality is also checked.
- Rule: `HIGH = 0.85`, `MID = 0.55`.
  - `MATCHED`: exactly one main candidate at or above HIGH (or one
    exact-stem candidate, when it is the only high candidate).
  - `AMBIGUOUS`: two or more high candidates, or a best combined score from
    0.55 to below 0.85.
  - `NO_MATCH`: no candidate reaches 0.55.

Run:
`python3 tools/match_archive_to_main.py --ref f34cfc3`
writes `main_integration/archive_vs_main.csv` (2,140 rows for all sealed
records with status `AI_VERIFIED_COMPLETE`, one row per record; the 95
`DUPLICATE_OF_N1` ids repeat the N1 record id).

## 3. Counts on the 2,045 `AI_VERIFIED_COMPLETE` records

| Class | Count |
|---|---:|
| MATCHED | 1,058 |
| AMBIGUOUS | 606 |
| NO_MATCH | 381 |
| **Total** | **2,045** |

All 606 AMBIGUOUS records were checked by reading the record, the best main
candidate, and checking whether any high candidate contains the full record
text. The result is in `main_integration/AMBIGUOUS_REVIEW.csv`:

| Review decision | Count |
|---|---:|
| PRESENT_IN_MAIN (same question already in main, wording/format differs, or record text is contained in a main file) | 491 |
| DISTINCT_QUESTION (read both sides; different question, values or options; not in main) | 115 |

So the missing set is **381 `NO_MATCH` + 115 reviewed `DISTINCT_QUESTION` =
496 records**. No borderline record was counted as missing on the threshold
alone without this review.

## 4. What is left (Step 2 not started)

- Stage the 496 missing questions in main's plain-text format under
  `main_integration/Grade 9th/<Chapter>/<Set>/` where the place can be shown
  from evidence; otherwise under `main_integration/UNPLACED/` with the reason.
- Write `main_integration/MANIFEST.csv` with one row per staged file.
- Re-run the matcher on the staged text against `main` to prove no duplicate.
- Update this README with staging counts and the apply steps for the owner.

Placement evidence already collected for the pending work: main folders map
to archive sources by identical matched records (for example
`1785577608795_ANIMAL TISSUE.pdf` to `Tissues in Action/Assignment Three`,
`Class 9 - Physics - Motion - Class Notes.pdf` to
`Describing Motion Around Us/Chapter 4 Question Bank/` by page,
`Chapter - 8  Force and Laws of Motion.pdf` to
`How Forces Affect Motion/Chapter 6 Question Bank/` by page, `ch9.pdf` to
`Atomic Foundations of Matter/Textbook Questions and Activities/`, and the
Pradeep Biology pages to `Reproduction: How Life Continues/Textbook Additional
Questions`). Sources with no main folder in evidence (`SOF ISO.pdf`, `Science
Advance level_Grade 9.pdf`, Pradeep Chemistry pages 2/45–2/48, and several N3
pages) are candidates for `UNPLACED`.

## 5. Files

- `archive_vs_main.csv` — per-record comparison table.
- `AMBIGUOUS_REVIEW.csv` — review decision for each of the 606 AMBIGUOUS
  records.
- `README.md` — this file.
