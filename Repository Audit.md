# Repository Audit — 2026-12-03

## Current Git inventory

The recursive Git tree for `main` was retrieved successfully and was not truncated.

- **1,812** individual question Markdown files.
- **10** chapter folders.
- **0** files under `Supplementary Original Practice`.
- The 100 assistant-authored supplementary questions were deleted in commit `4f5a143dccf47e7e6d060ee133649332b96ddfad`.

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

These checks concern the repository's existing files. They do not prove that every source-archive question is represented.

## Archive access and reconciliation status

The two exact Google Drive ZIPs were retrieved through the connected Drive account and both ZIP integrity tests passed. Their manifests contain:

| Archive | PDFs | JPGs | WhatsApp exports | Entries |
|---|---:|---:|---:|---:|
| Needed | 87 | 98 | 1 | 186 |
| Needed 2 | 14 | 14 | 1 | 29 |
| **Total** | **101** | **112** | **2** | **215** |

The archives were extracted in the remote processing workspace. PDF text extraction and OCR were attempted, but the remote runtime reset during the large OCR workflow and the temporary working files were lost. A complete persistent source-to-repository comparison has therefore **not** been completed. Do not treat the current question count as proof that all teacher messages, PDF pages, and image prompts have been recovered.

## Known item requiring source repair

`Tissues in Action/Half-Yearly Examination Set One/Question 09.md` refers to a figure that is not embedded in the file. The exact source page/figure must be located in the archive before this question can be marked complete. Do not invent the figure.

## Audit conclusion

The Git structure and deletion request are verified. The source archive bytes are accessible through Google Drive, so the chat upload failure is not a blocker. The outstanding work is to resume OCR and reconcile all 215 archive entries against the 1,812 repository question files, then recover any source-supported omissions without introducing assistant-authored questions.
