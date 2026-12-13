# Independent transcription review, session 8 — 2026-12-13

## What was needed

Session 7 had one reviewer: the agent. One reviewer is not independent review.
This session had to find a genuinely independent derivation or reviewer.

## What was found

The archive PDFs carry their own text. 368 of the 659 PDF pages have a non-empty
text layer with embedded fonts, and 340 pages have at least 200 characters
(772,758 characters in total). That text is produced by the typesetting
program, not by an OCR engine and not by the agent reading a photograph.

This is an independent derivation for those pages:

- it comes from a different process than OCR;
- it is not typed by the reviewer;
- it can be compared character by character with any transcription of the page.

File: `eval/source_references_session8.jsonl`. Text: `archive_recovery/reference_session8/textlayer/`.

## What this does not give

1. **No second human reviewer.** `VERIFIED_TRANSCRIPTION` requires a named human
   reviewer with a date and an outcome. None exists. The count stays 0.
2. **No independent check of the photographed pages.** 112 image pages and 291
   scanned PDF pages have no text layer.
3. **The candidate pages are circular.** For the 9 candidate pages that do have a
   text layer, the stored text already is that text layer. A comparison would be
   the text against itself. 111 candidate records are marked
   `circular_same_derivation` and were **not** promoted.
4. **The text layer is not a check of legibility.** It shows what the file says,
   not that the printed page is readable or that the photograph is sharp.

## Method used for a reference page

1. Open the PDF by sha256, read only.
2. Extract the page text with `pymupdf get_text("text", sort=True)`.
3. Write it to a new file. Never overwrite the stored OCR.
4. Compare it with the rendered page. On
   `N1-pdf-0ac0cde4c22a-p001` the header, all ten questions, every marks value
   and the footer matched the render line for line.

## Tissues reference: outcome

The session 7 Tissues transcription stays at `SINGLE_REVIEWER_REFERENCE`. Its
independent review is **BLOCKED**: the page is a photograph, it has no text
layer, and no second reviewer is available. It is not promoted.

## Status of every group of records

| Group | Count | Status | Independent review |
| --- | --- | --- | --- |
| Candidates on text-layer pages (circular) | 111 | `PARTIALLY_VERIFIED` | not possible (same derivation) |
| Candidates on other pages | 187 | 34 `OCR_CANDIDATE`, 153 `PARTIALLY_VERIFIED` | not possible (no reference) |
| Candidate promoted to `INDEPENDENTLY_REVIEWED` | 0 | — | — |
| Candidate at `VERIFIED_TRANSCRIPTION` | 0 | — | no second human reviewer |

## Review package for a human

The material a reviewer needs is now in place:

- every candidate has a crop and a contact sheet (`archive_recovery/audits/candidate_sheets_session7/`);
- every visual region has a crop and its full page side by side
  (`archive_recovery/visual_review_session8/`);
- every reference line keeps its source page and line number
  (`eval/reference_session8/`);
- the status rules are machine-checked by
  `tools/validate_verification_session8.py`.

A human reviewer can work from these files without re-running anything. Until
that happens, no record rises above `PARTIALLY_VERIFIED`.
