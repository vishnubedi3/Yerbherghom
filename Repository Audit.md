# Repository Audit — 2026-12-03

## Resulting inventory

The recursive Git tree is not truncated. It contains **1,912 individual question Markdown files** across all **13** chapters in the official 2026–27 NCERT *Exploration* contents list.

| Chapter | Question files | Coverage note |
|---|---:|---|
| 1. Exploration: Entering the World of Secondary Science | 25 | Supplementary original practice set |
| 2. Cell: The Building Block of Life | 336 | Existing source sets |
| 3. Tissues in Action | 279 | Existing source sets; one figure-dependent prompt needs its source figure |
| 4. Describing Motion Around Us | 221 | Existing source sets |
| 5. Exploring Mixtures and their Separation | 154 | Includes separately grouped previous-year material |
| 6. How Forces Affect Motion | 214 | Includes separately grouped previous-year questions |
| 7. Work, Energy, and Simple Machines | 26 | One existing question plus 25 supplementary original prompts |
| 8. Journey Inside the Atom | 178 | Existing source sets |
| 9. Atomic Foundations of Matter | 112 | Existing source sets |
| 10. Sound Waves: Characteristics and Applications | 25 | Supplementary original practice set |
| 11. Reproduction: How Life Continues | 212 | Existing source sets |
| 12. Patterns in Life: Diversity and Classification | 105 | Existing source sets |
| 13. Earth as a System: Energy, Matter, and Life | 25 | Supplementary original practice set |
| **Total** | **1,912** | **13/13 chapter folders represented** |

The three previously absent chapters now have separate folders and 25 original practice prompts each. Work, Energy and Simple Machines has been expanded from one question to 26. The new prompts are grouped under `Supplementary Original Practice` and are not presented as transcriptions from the teacher or source archives.

## Previous-year material reorganization

The following path-only moves were committed to `main`; all question blobs were preserved unchanged:

- 80 older-edition questions moved from `Exploring Mixtures and their Separation/Earlier Edition/` to `Exploring Mixtures and their Separation/Previous Year Chapter/`, retaining their Assignment One, Assignment Two, and Half-Yearly Examination Set One groupings.
- Seven previous-year questions and their folder README moved out of the nested Forces question-bank folder into `How Forces Affect Motion/Previous Year Chapter/`, with the seven questions grouped under `Previous Year Questions/`.
- The two old paths no longer exist in the recursive tree.

## Content-integrity checks

All **1,812 pre-existing question files** were retrieved by blob SHA and decoded successfully before the 100 new supplementary questions were added. The scan found:

- No empty question bodies and no blob retrieval or decoding failures.
- No `TODO`, `TBD`, or generic placeholder markers in the retrieved question bodies.
- One explicit figure-dependent placeholder: `Tissues in Action/Half-Yearly Examination Set One/Question 09.md`. The prompt refers to a figure that is not embedded in that file. The two currently stored half-yearly page images were OCR-checked; they contain Motion/Force material and do not supply this tissue figure. The missing figure cannot be reconstructed reliably from the text alone.
- 57 groups of exact repeated prompts (61 additional occurrences) across separate assignments, tests, or source copies. These were retained because they occur in distinct source sets; deleting them would silently alter those sets.
- The Forces MCQ folder contains 49 questions as stated in its own folder note. Its non-contiguous original numbering is intentional, not a missing-file error. The combined Motion and Force examination numbering is also split across the two corresponding chapter folders.

The 100 new supplementary prompts were created as original questions based on the NCERT chapter themes and official syllabus outcomes. They are not copied textbook questions and are not represented as teacher-source recoveries.

## Source-verification boundary

The previously recorded archive inventory is 101 PDFs, 112 JPG images, and two WhatsApp chat exports (215 entries across the two ZIP archives). The Drive download connector returned temporary archive links, but this run could not transfer the ZIP payloads into the OCR workspace. Therefore, this audit **does not claim a fresh page-by-page comparison of all archive PDFs/images or a complete extraction of both WhatsApp chat exports**. The current repository files have been audited, but the teacher-archive-to-repository reconciliation is not yet complete.

## Official curriculum reference

The chapter list and numbering follow the NCERT *Exploration* Grade 9 Science contents page (2026 first edition): https://ncert.nic.in/textbook/pdf/iesc1ps.pdf. The competency and content scope was cross-checked against the official Grade 9 syllabus: https://ncert.nic.in/pdf/announcement/Syllabus_Secondary_Stage_Phase_I_Grade_9_Part_2.pdf.
