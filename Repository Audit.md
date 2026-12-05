# Repository Audit — 2026-12-05

## Current Git inventory

The recursive Git tree for `main` was retrieved successfully and was not truncated.

- **1,932** individual numbered question Markdown files.
- **10** chapter folders.
- **0** files under `Supplementary Original Practice`.
- The 100 assistant-authored supplementary questions were deleted in commit `4f5a143dccf47e7e6d060ee133649332b96ddfad`.
- Latest verified tree at audit time: `f1df78f5de221c42cfea0a0fb6c7c03106847468`.

| Chapter folder | Question files |
|---|---:|
| Cell: The Building Block of Life | 336 |
| Tissues in Action | 284 |
| Describing Motion Around Us | 221 |
| Exploring Mixtures and their Separation | 162 |
| How Forces Affect Motion | 214 |
| Work, Energy and Simple Machines | 1 |
| Journey Inside the Atom | 182 |
| Atomic Foundations of Matter | 215 |
| Reproduction: How Life Continues | 212 |
| Patterns in Life: Diversity and Classification | 105 |
| **Total** | **1,932** |

## Previous-year material organization

The current recursive tree confirms **87** numbered files under `Previous Year Chapter`:

- 80 older-edition Mixtures questions remain under `Exploring Mixtures and their Separation/Previous Year Chapter/`.
- Seven Forces previous-year questions remain under `How Forces Affect Motion/Previous Year Chapter/Previous Year Questions/`.
- No old misplaced paths were found in the current tree.

## Repository body checks

All **1,932** current question-file blobs were retrieved successfully. No blob-read or decoding errors occurred, and no retrieved question body was empty. A prior body scan found 57 groups of exact repeated prompts across separate source sets; repeated prompts were retained where they belonged to distinct assignments or tests.

## Source archive processing

Both original Drive ZIP archives were downloaded again and passed ZIP integrity checks. Their manifests contain:

| Archive | PDFs | JPGs | WhatsApp exports | Entries |
|---|---:|---:|---:|---:|
| Needed | 87 | 98 | 1 | 186 |
| Needed 2 | 14 | 14 | 1 | 29 |
| **Total** | **101** | **112** | **2** | **215** |

Processing completed for the file types used in the question audit:

- Native PDF text extraction was run on all **101 PDFs**.
- **61 PDFs** had no meaningful native text; local OCR was run on all 61, covering **296 scanned pages**.
- Local OCR was run on all **112 JPG images**; 110 yielded some text and two yielded no usable OCR text.
- The two WhatsApp exports were not used as question sources, consistent with the decision to use the primary question-bank sources rather than recover questions from chats.

OCR output is not equivalent to verified transcription. Handwriting, low-resolution scans, diagrams, and some page layouts remain uncertain. Topic-level matching of every OCR result is not complete.

## Source comparisons completed

Counts below are source-question occurrences, not unique prompts across duplicated source files. Comparisons were made against the current repository bodies. They establish coverage only for the named sources and sections.

| Chapter | Source comparison | Result |
|---|---|---|
| Cell | Eight named assignment/test PDFs | 249/249 matched |
| Cell | Textbook exercise | 15/23 matched; 6 absent; 2 incomplete |
| Cell | Photographed question sources | 54 matched; 1 absent; 3 incomplete; 9 unclear across the reviewed OCR set |
| Tissues | Three animal-tissue PDFs and one Plant Tissue assignment | 183/183 matched |
| Tissues | July 14 Plant Tissue worksheet | 6/6 matched after adding five source questions; the aerenchyma question was already present |
| Tissues | July 13 tissue worksheet | 2 questions remain unclear because OCR does not recover their wording |
| Tissues | Photographed 50-question assignment | 48 matched; 1 incomplete; 1 unclear |
| Tissues | Textbook exercise | 5/15 matched; 4 absent; 6 incomplete |
| Motion | Motion class-notes PDF (same document in both archives) | 142/142 matched after restoring nine exact source wordings and embedding the three original graph panels |
| Motion | Motion test PDF | 13/13 matched |
| Mixtures | Matter examination PDF | 39/39 matched |
| Mixtures | Unit 5 section of combined Unit 5/Unit 8 worksheet | 18/18 matched |
| Journey Inside the Atom | Unit 8 section of combined Unit 5/Unit 8 worksheet | 23/23 matched |
| Mixtures | Textbook exercise | 3/15 matched; 11 incomplete; 1 unclear |
| Reproduction | Asexual Reproduction and Reproduction Assignment 2 PDFs | 45/45 matched |
| Reproduction | Textbook exercise | 3/13 matched; 3 absent; 7 incomplete |
| Atomic Foundations | Atoms and Molecules assessment | 15/15 matched |
| Atomic Foundations | Textbook exercise | 14/15 matched; 1 incomplete |
| Diversity | Four assignment/short-question PDFs | 44/45 matched; 1 incomplete |

A separate chapter-copy comparison for Atomic Foundations counted 110 prompts, of which 103 matched; the seven not represented were identified as in-text/activity prompts rather than missing core assignment questions. The count is not added to the table because it overlaps the textbook source.

The two archive copies of the Motion notes PDF are duplicates and are counted as one source set. Likewise, repeated PDFs and image versions are not treated as independent unique question-bank requirements.

## Source-linked corrections already verified

Four question files were corrected from source evidence and read back from GitHub:

- Motion, Practice Test Two/Question 01: restored the source stem and all four MCQ options. Commit: `060b9b342335c75fef11ad42a22e885882e2daea`.
- Forces, Chapter 6 Question Bank/MCQs Questions 12, 33 and 39: restored source stems and option sets. Commit: `76d429aa41818236bbf21ee19358b1a2a21c6342`.

No answers or worked solutions were added.

## Figure verification

The source for `Tissues in Action/Half-Yearly Examination Set One/Question 09.md` was identified as the five-page Half-Yearly Examination PDF named `New Doc 09-25-2026 16.02.pdf`, present in both archives. Its scanned page contains the figure-dependent tissue-identification question. The repository Markdown still does not contain the original diagram. A substitute was not created.

## Verification and reproduction limits

The archive includes textbook chapters and photographed educational material. This audit records coverage and gaps but does not reproduce textbook question text or diagrams into new repository files. It also does not create replacement questions. Source wording and figures should not be copied into the repository unless their reuse is authorized.

The following items remain outside a complete, verified reconciliation:

- Textbook exercises have the specific missing/incomplete counts shown above.
- Some photographed Cell and Atom source items remain incomplete or unclear after OCR; not every image has a verified item-by-item match.
- The original Tissues diagram is located within the scanned Half-Yearly PDF but is not embedded in the Markdown file.
- The two scanned-page OCR and JPG OCR passes are complete, but some low-quality text and diagrams remain uncertain.
- The Forces source review was limited to ordinary school-science content; restricted details were not processed.
- The one-file Work, Energy and Simple Machines chapter has not been reconciled against a dedicated source set.
- The WhatsApp exports were not used.

## Audit conclusion

The current Git inventory, question-body retrieval, previous-year placement, and deletion of the 100 assistant-authored supplementary questions are verified. The named source comparisons above are also verified to the extent stated. **Full archive-to-repository completeness is not certified.** The repository must not be described as fully reconciled until the remaining source gaps, unclear OCR, and figure issue are resolved through authorized, legible source material.
