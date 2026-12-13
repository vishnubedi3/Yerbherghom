# Reference transcription expansion, session 8 — 2026-12-13

## Principle

A human typing from a photograph is a reading, not ground truth. A reference
built from the archive file's own text layer is stronger for printed pages: the
characters are the document's characters, not a reading of them. It still has no
second human review.

## Status vocabulary for references

| Status | Meaning |
| --- | --- |
| `SOURCE_DERIVED` | text copied from the archive file's text layer; independent of OCR |
| `SINGLE_REVIEWER_REFERENCE` | typed or read by one reviewer from pixels |
| `HUMAN_VERIFIED` | checked by a second human reviewer |

No reference in this project is `HUMAN_VERIFIED`.

## New references (8 pages, 241 lines)

| Type | Page | File | Lines |
| --- | --- | --- | --- |
| printed prose | `N1-pdf-1bcf5a296b5b-p001` | `iesc102 (1).pdf` | 16 |
| numbered worksheet | `N1-pdf-0ac0cde4c22a-p001` | `Self_Assignment_Three_Diversity_in_the_Living_World.pdf` | 17 |
| two-column worksheet | `N1-pdf-1bcf5a296b5b-p007` | `iesc102 (1).pdf` | 50 |
| mathematical | `N1-pdf-1bcf5a296b5b-p004` | `iesc102 (1).pdf` | 46 |
| diagram with caption | `N1-pdf-1bcf5a296b5b-p008` | `iesc102 (1).pdf` | 39 |
| table | `N1-pdf-d677b1e84ed8-p041` | `ch9.pdf` | 30 |
| figure page | `N1-pdf-8b9cb34460cc-p023` | `ch9.pdf` | 9 |
| other printed page | `N1-pdf-73708348c755-p024` | `New Doc 09-10-2026 16.14.pdf` | 34 |

Each line record keeps: page id, line number, exact text, line kind, the rule
that produced the kind, the question number when the line starts one, an empty
`uncertain_chars` list, and the review status.

The line kind is a rule result (`kind_source: rule`), not a reviewer decision.
A future reviewer can correct a kind without touching the text.

## Cheating check

Every reference line is checked to be present verbatim in the source text-layer
file by `tools/validate_verification_session8.py` and by check 18 of
`tools/test_no_fabrication.py`. A line that is not in the source fails the test.
That is the machine proof that no reference line was invented.

## Coverage against the requested document types

| Requested type | Reference |
| --- | --- |
| printed prose | yes |
| numbered worksheet | yes |
| multiple-column layout | yes (two-column worksheet) |
| wrapped questions and subquestions | partly (wrapped question text is present; subparts are in the worksheet pages) |
| tables | yes (one page; 8 confirmed table regions in the visual review) |
| mathematical expressions | yes |
| diagrams with labels | page with a diagram and caption; the labels themselves are **not** transcribed |
| handwritten material | **no source-backed reference page**; 12 handwritten lines only (see handwriting report) |

## What is blocked

- Handwritten reference pages: no independent reading exists. The 12 line
  references are single-reviewer and marked as such.
- Diagram labels: the one confirmed diagram (Bohr model, page
  `N1-img-28140db32eb9`) has labels too small to read with confidence in the
  available crop. They stay unresolved rather than guessed.
- Human verification: no reviewer.

## Reproduce

```
python tools/build_source_references.py --repo .
python tools/build_textlayer_references.py --repo .
```
