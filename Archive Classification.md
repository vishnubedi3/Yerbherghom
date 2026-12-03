# Archive Classification and OCR Recovery

## Current repository inventory

**1,790 individual question Markdown files across ten represented chapters of the 2026–27 NCERT Grade 9 Science collection.** The repository does not yet contain question sets for every chapter in the 13-chapter textbook.

| NCERT chapter | Chapter title | Question files |
|---:|---|---:|
| 2 | Cell: The Building Block of Life | 335 |
| 3 | Tissues in Action | 279 |
| 4 | Describing Motion Around Us | 219 |
| 5 | Exploring Mixtures and their Separation | 153 |
| 6 | How Forces Affect Motion | 214 |
| 7 | Work, Energy and Simple Machines | 1 |
| 8 | Journey Inside the Atom | 177 |
| 9 | Atomic Foundations of Matter | 112 |
| 11 | Reproduction: How Life Continues | 210 |
| 12 | Patterns in Life: Diversity and Classification | 90 |
| | **Total** | **1,790** |

Every question is stored in its own `Question NN.md` file. The hierarchy is `Grade 9th / Chapter / Assignment / Question NN.md`. Assignment folders contain their individual question files only; assignment-level README indexes and link lists are not used.

## Source archive inventory

| Archive | PDFs | JPG images | WhatsApp chat export | Total entries |
|---|---:|---:|---:|---:|
| Needed | 87 | 98 | 1 | 186 |
| Needed 2 | 14 | 14 | 1 | 29 |
| **Combined** | **101** | **112** | **2** | **215** |

- [Needed — Google Drive](https://drive.google.com/file/d/1YnHiQJ9dj6mut0qKsFdQoO_aZ_AsirH_/view?usp=drivesdk)
- [Needed 2 — Google Drive](https://drive.google.com/file/d/1Ajtg3CTqtOpBag_VdyWonbUI8UwUn0r2/view?usp=drivesdk)

## Extraction and reconstruction performed

- Embedded PDF text was extracted directly where available.
- Scanned PDF pages and photographed worksheets were processed with OCR. OCR.space Engine 2, orientation detection, upscaling and word-coordinate overlays were used on selected source pages; a second OCR engine and local OCR were used for cross-checking.
- Printed and handwritten question-bearing pages were visually checked where the image quality allowed it.
- Question wording, answer options, internal choices, numerical values, tables, formula lists and subparts were retained where legible.
- Answer keys and worked solutions were not imported as question prompts.
- Separate source assignments and tests were kept in separate folders, even when they repeat a question. Duplicate scans of the same page were not imported twice.
- Assignment folders contain individual Markdown question files only.

## Newly reconstructed source sets

| Chapter | Recovered material |
|---|---|
| Cell: The Building Block of Life | A 50-question MCQ test, a 50-question Fundamental Unit of Life bank, 19 extra questions and a 21-question assignment |
| Tissues in Action | A 25-question tissue set and a 37-question assignment |
| Describing Motion Around Us | The Motion portion of a combined Motion and Force test |
| Exploring Mixtures and their Separation | A 22-question assignment and a 39-question earlier-edition worksheet |
| How Forces Affect Motion | The Force portion of the combined Motion and Force test |
| Work, Energy and Simple Machines | A photographed power numerical, filed under the current Chapter 7 title |
| Journey Inside the Atom | Source copies of Assignments 2–5, additional practice questions 26–45 and textbook isotope questions |
| Atomic Foundations of Matter | Assignments 2–3, three practice tests and 53 individual molecular-mass prompts |
| Reproduction: How Life Continues | An additional asexual-reproduction assignment, two tests and 40 textbook MCQs |
| Patterns in Life: Diversity and Classification | A 25-question additional assignment |

The combined Motion and Force test was split between its two chapter folders while preserving the original question numbers.

## Closure of previously flagged source checks

The previously flagged transcription checks have now been revisited against the original archive files:

- **Power numerical:** The handwritten pump page contains a worked solution. Its question prompt is already stored in `Grade 9th/Work, Energy and Simple Machines/Power Practice/Question 01.md`. The worked solution was intentionally excluded, as required for this question-only repository.
- **Apparent missing reproduction question 41:** The apparent “41” on `IMG-20261005-WA0033.jpg` was an OCR misread of a numbered figure legend. An enlarged crop confirms that the text is “1. Urine at the time of urination” and “2. Semen at the time of ejaculation”; it is not a truncated exercise question. Separately, `IMG-20261014-WA0000.jpg` contains the complete Question 41 and Questions 42–43 from “Assignment: Sexual Reproduction 2”. These match the existing `Assignment Three/Question 41.md`, `Question 42.md` and `Question 43.md` files.
- **Formula lists:** `IMG-20261112-WA0018.jpg` was compared with `Atomic Foundations of Matter/Practice Test One/Question 05.md`, which contains the full formula-mass list. `IMG-20261121-WA0005.jpg` was compared with `Practice Test Two/Question 05.md`, which contains the complete compound-naming list. The photographed prompts are already represented; no additional question files are needed.
- **July examination photographs:** The three July 25, 2026 PA-01 2026-27 Set B photographs (`IMG-20260725-WA0007.jpg`, `IMG-20260725-WA0009.jpg` and `IMG-20260725-WA0011.jpg`) were reprocessed with OCR.Space Engine 2 and visually checked against the originals. All 21 Biology, Chemistry and Physics section questions were already present. The check restored option A (“a and b”) in the Chemistry Tyndall-effect question and confirmed that the sugar-solution question states 75 g of water, not 15 g.
- **Referenced diagrams and graphs:** The question wording is recorded in the Markdown files. The original diagrams and graphs remain in the linked source archives for visual reference; they are source illustrations, not missing question text.

No question files were added or removed during this closure pass. The repository inventory remains 1,790 question files across ten chapters. The archive files remain the source of truth for visual material.

The earlier WhatsApp archive remains in Google Drive. Its question sets were catalogued before this recovery pass; the source archive itself was not copied into this repository.
