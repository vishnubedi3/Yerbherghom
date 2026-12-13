# Suspicious candidates and missing numbers — resolution by image inspection

**Branch:** `001`. **Date:** 2026-12-13. **Method:** direct reading of the
preserved page images under `archive_recovery/unresolved/images/`.

This report resolves section 3 and section 4 of
`eval/VERIFIED_QUESTION_ADDRESSES_2026-12-12.md`. It does not change any
`verification_status`. All 249 addresses stay `OCR_CANDIDATE`, because this is
a reading by one agent and not an independent check. The finding is that the
gaps come from the pairing tool and from OCR digit errors, not from missing
content on the page.

## 1. Numbered runs with "missing" numbers

### `N1-img-83951dd0e1ab` — Tissues worksheet (Rudraksha Academy, 50 questions)

The page shows a two-column printed worksheet. **All numbers 1–50 are present
and in order**, in five sections (1–10, 11–20, 21–30, 31–40, 41–50). The tool
emitted 43 numbers. The 5 that it missed are **4, 5, 16, 46, 47**. They are
visible on the page:
- 4 and 5: bottom of Section A, left column (wrapped text lines).
- 16: top of Section B, right column (next to a section divider).
- 46 and 47: top of Section E, right column (wrapped text lines).

Cause: the pairing step did not match a number whose text wrapped to a second
line or sat next to a section divider. This is a tool gap, not a missing
question. No number is fabricated or renumbered.

### `N1-img-fabc195210a0` — Journey of an Atom worksheet (50 questions)

The page shows the same two-column layout. **All numbers 1–50 are present and
in order.** The tool emitted 48. The 1 that it missed is **29** ("Explain why
an atom is electrically neutral"), in Section C, right column. Cause: same
pairing gap.

## 2. Suspicious candidates

### `N1-img-d179bd51bc05`
Handwritten spiral notebook, questions **1–25** in order. The tool emitted
`20, 99, 8, 94, 95`. The values 99, 94, 95 and 8 are **OCR misreads of
handwritten digits**, not real question numbers. The page holds items 1–25
only (item 25 = "Describe the role of placenta?").

### `N1-img-3db5f48395a5`
Handwritten spiral notebook, questions **Q1–Q18** in order (matter around us
pure). The single candidate `0` with text "Aelosot" is a **false detection**;
there is no question 0 on the page.

### `N1-img-e7121d2dae5e`
Handwritten spiral notebook, questions **1–12** in order (Asexual
Reproduction). The tool emitted `3, 5, 6, 2, 2, 12`. The **duplicate 2 is the
subpart label** of question 8 (it reads "8.(ii)"), not a second question 2.

### `N1-img-1dcbb0274019`
Handwritten "Scientists" list, questions **1–11** in order. The tool emitted
`5, 6, 7, 1`. Item 1 was detected but ordered last. Numbers 2, 3, 4, 8, 9, 10,
11 were not detected. Cause: faint handwriting on the left margin.

## 3. What this means for the candidate set

- No content is missing from these six pages. The numbering is complete on
  every one.
- The 249-address candidate set **under-counts** these six pages. A correct
  count would include the missed numbers (4, 5, 16, 29, 46, 47 and the
  handwriting items), but they are not added here, because the pairing rule
  did not place them and this report does not fabricate text to fill a gap.
- The remaining risk is the pairing accuracy, not page content. A reader must
  still check each address against its image before it enters a chapter.

## 4. Evidence

Each observation is stored in `eval/manual_observations_2026-12-13.jsonl` with
the page id, image path and the numbers seen.
