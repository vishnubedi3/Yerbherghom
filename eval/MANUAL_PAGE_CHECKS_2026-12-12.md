# Manual check of the 12 `manual_question_check` pages

**Date:** 2026-12-12. **Branch:** `001`.

The triage listed 12 typed pages that needed "a reader compares the image with
the stored text". This note closes that queue entry: it says what each page is
and what it needs next.

Evidence used: the page image of all 12 in one contact sheet, the stored OCR
text, and a full-size view of `N1-pdf-cdbdacd99769-p001` and
`N1-img-2643cc5737f6`. The other ten were seen at contact-sheet size only, which
is enough to tell a printed worksheet from a notebook page, but not enough to
transcribe them.

## 1. What the 12 pages are

| # | Page | What the image shows | Question numbering | Needs |
|---|---|---|---:|---|
| 1 | `N1-img-dc7c9ef9a6d4` | Printed textbook page, vegetative propagation, with the edge of a handwritten page above it | none | Close as prose. The handwritten strip belongs to another page. |
| 2 | `N1-img-83951dd0e1ab` | Printed `RUDRAKSHA ACADEMY` tissues worksheet, `Total Questions: 50`, sections A-E | 43 recovered | Check 43 addresses against the paper; find the 5 missing numbers. |
| 3 | `N1-img-be67538c1f7e` | Printed textbook page with a labelled flower diagram (`Anther`, `Sepal`, `Receptacle`, `Pedicel`, `Stamen`) | none | Close as prose; diagram labels are recoverable. |
| 4 | `N1-img-38dab2ec8ab8` | Printed textbook page (`Bridging Science`, carrot root cross-section) | none | Close as prose; one diagram. |
| 5 | `N1-img-e7121d2dae5e` | Handwritten notebook page, asexual reproduction Q&A | 6 addresses | Handwriting transcription. |
| 6 | `N1-img-d179bd51bc05` | Handwritten notebook page, reproduction Q&A | 5 addresses | Handwriting transcription. |
| 7 | `N1-pdf-4534eddcf49b-p007` | Handwritten notebook answers (`Budding`, `Fragmentation`, ...) | 1 address | Handwriting transcription. |
| 8 | `N1-img-8e8bfdd0199d` | Handwritten notebook page | 1 address | Handwriting transcription. |
| 9 | `N1-img-9c4210224f41` | Telephone screenshot of a search result about Hibiscus pollination | none | Close. Not an assignment page. |
| 10 | `N1-pdf-cdbdacd99769-p001` | Handwritten notebook page: matter Q&A with a small `matter -> pure / impure` tree | 3 questions visible | Handwriting transcription. Triage had called it typed. |
| 11 | `N1-img-2643cc5737f6` | Printed question 14 with parts (a)-(f), photographed small | 7 items, see section 2 | Re-OCR at a larger scale, then check against the text below. |
| 12 | `N1-pdf-1a82a1fb5a81-p009` | Handwritten notebook page (Newton's laws, worked sums) | 0 | Handwriting transcription. |

So the 12 are: 2 printed worksheets (2 and 11), 4 printed prose pages (1, 3, 4,
and - with reservations - 9 is a screenshot), and 6 handwritten notebook pages
(5, 6, 7, 8, 10, 12). The triage kind "typed_or_printed_page" was wrong for
page 10.

## 2. Verified transcription of page 11

`N1-img-2643cc5737f6`. The image is legible, so the text was read from the
pixels rather than taken from OCR. The line above question 14 ends
`...CO3 (acidic solution)` and is cut off at the top edge; it is not
transcribed further.

```
14. Non-metals are usually poor conductors of heat and
    electricity. They are non-lustrous, non-sonorous,
    non-malleable and are coloured.
    (a) Name a lustrous non-metal.
    (b) Name a non-metal which exists as a liquid at
        room temperature.
    (c) The allotropic form of a non-metal is a good
        conductor of electricity. Name the allotrope.
    (d) Name a non-metal which is known to form the
        largest number of compounds.
    (e) Name a non-metal other than carbon which shows
        allotropy.
    (f) Name a non-metal which is required for
        combustion.
```

Status: read by one reader (the agent) from the page image. It is not
independently double-read, so it is a reference draft, not gold truth. It sits
outside `eval/VERIFIED_GROUND_TRUTH/` until a second reader confirms it.

The engine read only one numbered line from this page. The cause is visible: the
print is small in a telephone photograph, and the page is rotated. A 2x upscale
with contrast enhancement is the next test (see section 3).

## 3. Next action for page 11

`tools/recovery_faint_boost.py --effort manual_question_check` runs six
preprocessing variants over these 12 pages at 300 dpi and stores each variant's
text and image. Page 11 is the only one of the 12 where more text could change
the outcome; the other printed pages have no questions, and the handwritten ones
need a handwriting model.

## 4. Effect on the open queue

| Group | Before | After this note |
|---|---:|---:|
| `manual_question_check` | 12 | 0 |
| Closed as prose or screenshot, no question | 0 | 5 |
| Handwriting, escalated | 0 | 6 |
| Printed with sub-questions, needs better OCR | 0 | 1 |

The 12 pages are not deleted from the archive record. Each one keeps its page
image, its stored text and this note.
