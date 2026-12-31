# Archive Classification and Recovery Record

## Source inventory

| Drive archive | PDFs | JPG images | WhatsApp chat exports | Total entries |
|---|---:|---:|---:|---:|
| Needed | 87 | 98 | 1 | 186 |
| Needed 2 | 14 | 14 | 1 | 29 |
| **Total** | **101** | **112** | **2** | **215** |

Drive source links:
- [Needed](https://drive.google.com/file/d/1YnHiQJ9dj6mut0qKsFdQoO_aZ_AsirH_/view?usp=drivesdk)
- [Needed 2](https://drive.google.com/file/d/1Ajtg3CTqtOpBag_VdyWonbUI8UwUn0r2/view?usp=drivesdk)

Both archives were downloaded again and passed ZIP integrity checks. Native text was extracted from all 101 PDFs. Local OCR was run on all 61 scan-only PDFs (296 pages) and all 112 JPG images; 110 JPGs yielded some OCR text and two did not. OCR output still requires caution where handwriting, diagrams, or page quality reduce legibility. The WhatsApp exports were not used as question sources.

## Current repository

The current `main` tree contains **2,445 numbered question Markdown files across 11 chapter folders**. The separate `SOF/` field holds **13 numbered question Markdown files** in `SOF/Assignment One/`; it is not a chapter. No files remain under `Supplementary Original Practice`. The 100 assistant-authored supplementary questions remain deleted.

Current chapter counts and source-verification results are recorded in [Repository Audit.md](Repository%20Audit.md).

## Recovery and classification rules

- Keep teacher/school assignments, examination sets, self assignments, and previous-year material in separate folders.
- Keep one question prompt per `Question NN.md` file.
- Preserve source wording, options, numerical values, tables, subparts, and figure references where legible and authorized for reuse.
- Do not import answer keys or worked solutions as question prompts.
- Keep repeated prompts in separate folders when they occur in distinct source assignments or tests.
- Do not create substitute questions to fill chapter gaps.
- Do not replace missing source figures with unrelated or invented diagrams.

## Verified source coverage

Named source comparisons have been completed for selected Cell, Tissues, Motion, Mixtures, Journey Inside the Atom, Reproduction, Atomic Foundations, and Diversity documents. The per-source counts and remaining gaps are listed in [Repository Audit.md](Repository%20Audit.md). The figures are source-question occurrences, not unique prompts across duplicate archive copies.

Four source-backed corrections were committed and read back from GitHub:
- Motion, Practice Test Two/Question 01.
- Forces, Chapter 6 Question Bank/MCQs Questions 12, 33 and 39.

## Figure status

The source for the figure-dependent Tissues Half-Yearly Examination question is the scanned PDF `New Doc 09-25-2026 16.02.pdf` in the Needed archive. The original question 14 figure panel was extracted from page 2 and embedded as `Tissues in Action/Half-Yearly Examination Set One/Question 09 Figure.png`; the Markdown question links to that image.

The three graph figures from the Motion class-notes PDF are also embedded and linked in their matching Motion numerical questions: passenger lift (Question 32), speed-time graph (Question 47), and cyclist velocity-time graph (Question 50).

## Processing boundary

This archive contains textbook chapters and photographed educational material. The audit records coverage and missing/incomplete counts without reproducing textbook question text or diagrams into new repository files. The Force source review was limited to ordinary school-science content; restricted details were not processed.

Full archive-to-repository completeness is not certified. Some OCR results remain unclear, some source exercises are only partially represented, and the dedicated Work/Energy source comparison and some OCR-dependent source comparisons remain incomplete.
