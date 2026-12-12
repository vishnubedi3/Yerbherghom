# 300 dpi re-OCR of the 32 typed unresolved pages — 2026-12-12

**Question asked:** after a fresh 300 dpi render and OCR, how many of the 32
typed pages yield questions?

**Answer: none.** 5 pages produced a rule match (11 addresses), but every one of
those matches is a number from a graph axis or a numbered note, not a question.
Rectifying the counts: 0 real questions from 32 pages.

## What ran

- Tool: `tools/recovery_reocr_typed.py`, effort group `render_300dpi_and_reocr`
  from `unresolved/triage.jsonl` (32 pages).
- Render: each PDF page at 300 dpi with PyMuPDF (about 2480 × 3508 px).
- OCR: RapidOCR 1.4.4 (`rapidocr-onnxruntime`, ONNX CPU), default settings.
- Question rules: imported from `tools/recovery_questions.py`, so the rules are
  the same ones used for the whole archive.
- Time: 152.9 s for 32 pages, 4.8 s per page.

To install in this sandbox I also had to replace `opencv-python` with
`opencv-python-headless`, because the GUI build needs `libxcb.so.1`, which is
not present and cannot be installed without root.

## Measured result

| Measure | Value |
|---|---:|
| Pages processed | 32 |
| Pages with more text than before | 28 |
| Pages with at least one rule match | 5 |
| Rule match addresses | 11 |
| Median lowercase-word ratio of the new text | 0.327 |
| Pages with a rule match that is a real question | 0 |

The new text is longer, not better. Example from
`Class 9 - Physics - Motion - Class Notes.pdf` p. 12, the old text was 84
characters (a header only) and the new text is 440:

```
PHYSICS
MOTION
CLASS 9
Sample
Poblem
Sfuduy
Hhe
cmswerHheCOestuon
qaph
cnd
```

## The 11 matches, checked one by one

| Page | Match | What it really is |
|---|---|---|
| `N2-pdf-d5a6f7def893-p003` | `1.n` | Numbered note "1) Newton's first law of motion" |
| `N1-pdf-0f66406ea4b1-p007` | `26.7 km` | A value in a worked sum |
| `N1-pdf-0f66406ea4b1-p008` | `7.2`, `31.2+7.2+49.7`, `0.S2+0.24+0-71` | Lines of a calculation |
| `N1-pdf-0f66406ea4b1-p010` | `15.0`, `12.5-`, `10.0-`, `5.0`, `2.5` | Ticks on a velocity axis |
| `N2-pdf-d5a6f7def893-p009` | `6.67m` | A value in a worked sum |

The p. 10 page was opened and compared with its image. The five matches sit on
the axis of the v–t graph. They are not questions.

## Why the re-OCR could not work

I opened 5 of the 32 page images and compared them with the new text:

| Page | What the image shows |
|---|---|
| `Class 9 - Physics - Motion - Class Notes.pdf` p. 10 | Handwritten notes on ruled paper, printed header strip |
| `Chapter - 8 Force and Laws of Motion.pdf` p. 3 | Handwritten notes on ruled paper, printed header strip |
| `Chapter - 8 Force and Laws of Motion.pdf` p. 10 | Handwritten notes on ruled paper, printed header strip |
| `Science Advance level_Grade 9.pdf` p. 1 | Printed CBSE cover page, no questions |
| `Science Advance level_Grade 9.pdf` p. 3 | Printed committee list, no questions |

This is the mistake in the first triage: it called a page "typed" when its text
layer held a printed header. On the two notebook PDFs the header is a printed
strip ("PHYSICS | MOTION | CLASS 9" and "Prepared By:-Shwet Vashist Sir"), and
the content below it is handwriting. A text layer was never going to hold it,
and RapidOCR cannot read it.

The other 27 page images were not opened. Their new text has the same garbled
shape as the ones I did open, and 29 of the 32 pages come from the two notebook
PDFs.

## Correction to the page split

| Measure | Before the test | After the test |
|---|---:|---:|
| Typed or printed pages | 53 | 23 |
| Handwritten or degraded scans | 223 | 253 |

30 pages move from typed to handwritten: the 18 pages of
`Class 9 - Physics - Motion - Class Notes.pdf`, the 11 pages of
`Chapter - 8 Force and Laws of Motion.pdf`, and
`New Doc 08-21-2026 15.44.pdf` p. 4 (`N1-pdf-67de09981d4a-p004`, a photographed
notebook page). The remaining 2 pages are the printed front matter of
`Science Advance level_Grade 9.pdf`, which holds no questions.

The corrected action for those 30 pages is a handwriting model or a person, not
another OCR pass.

## What this does not show

- The text was not transcribed or checked by a person, so no CER or WER was
  measured on these pages.
- Only 5 of the 32 images were inspected. The rest are inferred from the text
  and their file, not from a page-by-page look.
- No rotation search was done. A page stored sideways would also read badly.

## Files

Output lives in the recovery directory, not in this repository:

```
archive_recovery/recovery_reocr/results.jsonl   32 rows, one per page
archive_recovery/recovery_reocr/summary.json
archive_recovery/recovery_reocr/text/            the new 300 dpi OCR text
```

Rebuild:

```bash
python tools/recovery_reocr_typed.py --work WORK --out RECOVERY
```
