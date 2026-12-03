# Archive Classification and OCR Recovery

## Current repository inventory

**1,812 individual question Markdown files across ten represented chapters of the 2026–27 NCERT Grade 9 Science collection.** The repository does not yet contain question sets for every chapter in the 13-chapter textbook.

| NCERT chapter | Chapter title | Question files |
|---:|---|---:|
| 2 | Cell: The Building Block of Life | 336 |
| 3 | Tissues in Action | 279 |
| 4 | Describing Motion Around Us | 221 |
| 5 | Exploring Mixtures and their Separation | 154 |
| 6 | How Forces Affect Motion | 214 |
| 7 | Work, Energy and Simple Machines | 1 |
| 8 | Journey Inside the Atom | 178 |
| 9 | Atomic Foundations of Matter | 112 |
| 11 | Reproduction: How Life Continues | 212 |
| 12 | Patterns in Life: Diversity and Classification | 105 |
| | **Total** | **1,812** |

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
| Patterns in Life: Diversity and Classification | A 25-question additional assignment and a newly added 15-question Assignment Three |

The combined Motion and Force test was split between its two chapter folders while preserving the original question numbers.

## Full source-to-repository verification pass (2026-12-03)

Both archives were reopened and inventoried again. All 101 PDFs (700 pages) and 112 JPG images were processed. Pages with embedded text were extracted; scanned pages and photographs were OCR-processed. Three photographs returned no text in the first local OCR pass; the two distinct source images were reprocessed with OCR.Space Engine 2 and alternate segmentation. The two WhatsApp exports were inspected as source inventories, not copied into the question repository.

The following mismatches and omissions were corrected in the repository:

- **Cell:** Restored the missing plant-cell and animal-cell diagram subparts in `Extra Questions Set One/Question 09.md`; separated the two prompts previously combined in Question 16 and added Question 17. Corrected the incomplete Cell Test Two Questions 10–11 transcription.
- **Tissues:** Cross-checked the 25-question tissue set and the 50-question photographed assignment against their existing folders. The low-confidence item 38 in the photographed set was recovered with a second OCR engine and matched to the existing question; no new file was needed for it.
- **Motion:** Compared the class-notes MCQ, short-answer and numerical sections. Restored source wording/options in MCQs 28, 35 and 40; confirmed all 41 short-answer prompts; corrected the average-acceleration wording in the half-yearly numerical and added two missing numerical variants.
- **Mixtures:** Corrected the sugar-solution volume in Assignment Three Question 18 from 200 mL to the source value of 250 mL. Added the missing separating-funnel MCQ to the half-yearly set.
- **Journey Inside the Atom:** Restored the missing valency sub-item for atomic number 15 and added the missing question about atoms with the same number of nucleons. Corrected the half-yearly examination's mass number to 25.
- **Atomic Foundations of Matter:** Corrected the ester formula in Practice Test One Question 05 to match the repeated OCR reading of the original photograph.
- **Reproduction:** Expanded the asexual-reproduction assignment to preserve its omitted advantages, definitions, examples and question subparts; the set now contains 14 individual question files.
- **Diversity and Classification:** Added the complete 15-question “Diversity in the Living World” assignment as its own `Assignment Three` folder.
- **Half-yearly examination diagrams:** Extracted the original graph pages from the exam PDF into `Grade 9th/Assets/` and linked them from the corresponding Motion and Force questions, so the graph-dependent prompts are no longer text-only placeholders.
- **Previously flagged checks:** The pump numerical is present in `Work, Energy and Simple Machines/Power Practice/Question 01.md`; the apparent reproduction Question 41 on `IMG-20261005-WA0033.jpg` is a figure legend, while the actual Questions 41–43 are already present; the July PA-01 Set B questions and corrected options/values remain represented.

The updated main branch contains **1,812 individual question Markdown files across ten chapter folders**. The added graph assets are stored outside assignment folders, so each assignment folder continues to contain question files only.

## Scope and source boundaries

The archives also contain textbook/reference pages, explanatory notes, answer keys, diagrams and source material that is not an assignment or test question set. Those were not bulk-imported as new assignments. Some image-dependent prompts refer to diagrams that remain in the source archive; where a relevant half-yearly graph page was available, it has now been embedded as a repository asset. The repository still represents ten of the textbook's thirteen chapters, not a complete question bank for all thirteen chapters. A small number of source prompts were not copied because they fall outside safe content handling.

The earlier WhatsApp archive remains in Google Drive. Its question sets were catalogued before this recovery pass; the source archive itself was not copied into this repository.
