# Repository Audit — 2026-12-04

## Current Git inventory

The recursive Git tree for `main` was retrieved successfully and was not truncated.

- **1,812** individual numbered question Markdown files.
- **10** chapter folders.
- **0** files under `Supplementary Original Practice`.
- The 100 assistant-authored supplementary questions were deleted in commit `4f5a143dccf47e7e6d060ee133649332b96ddfad`.
- Current verified `main` HEAD: `76d429aa41818236bbf21ee19358b1a2a21c6342`.

| Chapter folder | Question files |
|---|---:|
| Cell: The Building Block of Life | 336 |
| Tissues in Action | 279 |
| Describing Motion Around Us | 221 |
| Exploring Mixtures and their Separation | 154 |
| How Forces Affect Motion | 214 |
| Work, Energy and Simple Machines | 1 |
| Journey Inside the Atom | 178 |
| Atomic Foundations of Matter | 112 |
| Reproduction: How Life Continues | 212 |
| Patterns in Life: Diversity and Classification | 105 |
| **Total** | **1,812** |

## Previous-year material organization

The path-only reorganization preserved the existing blobs:

- 80 older-edition Mixtures questions are under `Exploring Mixtures and their Separation/Previous Year Chapter/`, retaining their assignment/examination groupings.
- Seven Forces previous-year questions are under `How Forces Affect Motion/Previous Year Chapter/Previous Year Questions/`.
- The old misplaced paths were removed from the recursive tree.

## Existing content checks

A prior retrieval of all 1,812 question-file bodies completed without blob-read or decoding errors. That scan found no empty bodies, no generic TODO/TBD markers, 57 groups of exact repeated prompts across separate source sets, and one figure-dependent prompt in `Tissues in Action/Half-Yearly Examination Set One/Question 09.md` whose referenced figure is not present in the Markdown file. Repeated prompts were retained where they belonged to distinct assignments or tests.

## Verified source matches

The following named source documents were compared against the complete question-file bodies in their corresponding chapter folders. Counts below refer to source-question occurrences, not unique prompts across all archives.

- **Cell:** 249 questions across eight named PDFs matched the existing Cell files. A further 19-question `Cell_Questions_-2.pdf` set in Needed 2 matched the Cell Questions Set Two folder. Duplicate Cell MCQ and assignment PDFs in Needed 2 were checked against the same existing destinations.
- **Reproduction:** 45 questions across the Asexual Reproduction and Reproduction Assignment 2 PDFs matched existing files.
- **Tissues:** 135 questions across three named tissue PDFs matched existing files.
- **Plant Tissue:** 73 questions in `PLANT TISSUE_260721_181554.pdf` matched the Assignment Questions Set One folder.
- **Motion test:** all 13 questions in `Class_9_Physics_Motion_Test_260822_180632.pdf` are represented after restoring the original wording and all four options in Practice Test Two/Question 01.

These checks establish coverage for the listed documents only. They do not establish that every question in every archive entry is represented.

## Source-linked repairs

The following source-supported corrections were committed and read back from GitHub:

- Motion, Practice Test Two/Question 01: restored the source stem and all four MCQ options. Commit: `060b9b342335c75fef11ad42a22e885882e2daea`.
- Forces, Chapter 6 Question Bank/MCQs Questions 12, 33 and 39: restored the source stems and option sets. Commit: `76d429aa41818236bbf21ee19358b1a2a21c6342`.

No answers or worked solutions were added.

## Archive access and verification boundary

The two exact Google Drive ZIPs were retrieved through the connected Drive account and both ZIP integrity tests passed. Their manifests contain:

| Archive | PDFs | JPGs | WhatsApp exports | Entries |
|---|---:|---:|---:|---:|
| Needed | 87 | 98 | 1 | 186 |
| Needed 2 | 14 | 14 | 1 | 29 |
| **Total** | **101** | **112** | **2** | **215** |

Native PDF text was extracted from all 87 PDFs in Needed and all 14 PDFs in Needed 2. In Needed, 56 PDFs were scan-only at the native-text layer; in Needed 2, five were scan-only. OCR was sampled and applied to part of the image set, but the OCR service rate-limited further requests and local OCR was not reliable enough to certify all handwritten pages, diagrams, and figures. The two WhatsApp exports were not used as question sources.

Some source material was not eligible for further item-level processing in this context. The related source documents therefore cannot be certified as fully reconciled. No unsupported questions were added.

## Source-linked figure status

`Tissues in Action/Half-Yearly Examination Set One/Question 09.md` still refers to a figure that is not embedded in the file. The candidate image embedded in the Plant Tissue PDF was checked and proved to be an academy logo, not the required diagram. No substitute image was added.

## Audit conclusion

The Git structure, numbered question-file count, previous-year placement, and deletion request are verified. The named source sets listed above have been matched, and four question files were corrected from source evidence. Full archive-to-repository completeness is **not certified**: scan-only documents and images remain only partially checked, the Tissues figure is not recovered, and some source material could not be processed in this context. The repository must not be described as fully reconciled until those verification limits are resolved through eligible source material.
