# Archive Classification and OCR Recovery

## Current repository inventory

**1197 individual question Markdown files across nine NCERT Grade 9 Science chapters.**

| NCERT chapter | Chapter title | Question files |
|---:|---|---:|
| 2 | Cell: The Building Block of Life | 196 |
| 3 | Tissues in Action | 217 |
| 4 | Describing Motion Around Us | 212 |
| 5 | Exploring Mixtures and their Separation | 92 |
| 6 | How Forces Affect Motion | 206 |
| 8 | Journey Inside the Atom | 75 |
| 9 | Atomic Foundations of Matter | 16 |
| 11 | Reproduction: How Life Continues | 118 |
| 12 | Patterns in Life: Diversity and Classification | 65 |
| | **Total** | **1197** |

Every question is stored in its own `Question NN.md` file. The hierarchy is `Grade 9th / Chapter / Assignment / Question NN.md`. Assignment folders contain only their individual question files; assignment-level README indexes and link lists are not used.

## Needed 2 archive

Source archive: [Needed 2 — Google Drive](https://drive.google.com/file/d/1Ajtg3CTqtOpBag_VdyWonbUI8UwUn0r2/view?usp=drivesdk)

The ZIP contains 29 entries: 14 PDFs, 14 image attachments and one WhatsApp chat export. Nine PDFs contained extractable text. Five scanned PDFs contained 23 pages without an embedded text layer.

### OCR and extraction performed

- OCR.space processed all 14 original images, with word-level text overlays and orientation/scale handling.
- OCR.space processed all 23 scanned PDF pages individually.
- A second OCR engine was used to cross-check the PA-01 examination pages and the two photographed Chemistry worksheets.
- Embedded PDF text was extracted directly where available.
- Question wording, options, internal choices, numerical data and subparts were retained where legible.
- Answer keys and worked solutions were not imported as questions.

### Newly recovered question sets

| Source | New question files |
|---|---:|
| Cell MCQs | 45 |
| Cell Questions Set Two | 19 |
| Cell Test One | 14 |
| Cell Test Two | 15 |
| Plant Tissue Assignment Questions Set One | 73 |
| PA-01 2026–27, Set B | 22 |
| Important Questions Assignment — Motion and Force | 30 |
| Additional photographed Chemistry worksheet | 18 |
| Missing half-yearly examination questions | 15 |
| **Total new question files** | **251** |

The PA-01 paper is split by subject chapter: Biology under Cell, Chemistry under Mixtures, and Physics under Motion. The 30-question Motion and Force assignment is split into its two chapter folders. The half-yearly paper was reconciled against existing question files; existing prompts were retained rather than duplicated. Two existing transcriptions were corrected against the original scan.

### Source classification and exclusions

- Two PA-01 photographs were duplicate scans of pages already represented in the same three-page paper; only one copy of each page was used.
- The textbook contents photograph, examination date sheet and comparison-table photograph were not question sets.
- Handwritten solution/answer pages were OCR-checked but were not imported as question prompts.
- A low-legibility handwritten calculation image did not provide a reliably recoverable standalone question and was not reconstructed.
- Repeated source questions were retained only where they belonged to distinct original test or assignment sets; duplicate scans were not imported twice.

### OCR limitations still marked in the question files

OCR did not reliably recover every symbol or diagram. Rather than inventing content, the affected Markdown files explicitly flag:
- the unclear multiple-choice options in PA-01 Physics Question 1 and one PA-01 Chemistry option;
- the unclear mass value in one photographed Chemistry prompt;
- a partially visible subpart in the Chemistry worksheet;
- figures/graphs referred to by the half-yearly examination's Biology and Physics questions.

Those prompts are preserved, but the referenced visual itself is not embedded in the Markdown file. The original archive remains the authority for those figures and uncertain fragments.

## Earlier archive

The earlier WhatsApp archive remains in Google Drive. Its question sets were catalogued before the Needed 2 recovery. The source archive itself was not copied into this repository.
