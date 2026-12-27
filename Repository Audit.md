# Repository Audit — 2026-12-03 (question counts updated 2026-12-27)

> **Question-count correction (2026-12-27).** This file first recorded 1,812 question Markdown files. That is the count on `main` at commit `5aaaf4d` (2026-12-03), verified on 2026-12-27 with `python3 tools/count_main_questions.py 5aaaf4d`. The current count on `main` at `f34cfc3`, run on 2026-12-27 with `python3 tools/count_main_questions.py main`, is **1,942**. The table below is updated to the 2026-12-27 count; the other findings in this file are from 2026-12-03 and are kept as written.

## Current Git inventory

The recursive Git tree for `main` at `f34cfc3` was counted on 2026-12-27 with `python3 tools/count_main_questions.py main`.

- **1,942** individual question Markdown files (2026-12-27; the 2026-12-03 count at `5aaaf4d` was 1,812).
- **10** chapter folders.
- **0** files under `Supplementary Original Practice`.
- The 100 assistant-authored supplementary questions were deleted in commit `4f5a143dccf47e7e6d060ee133649332b96ddfad`.

| Chapter folder | Question files (2026-12-27) | At 2026-12-03 (`5aaaf4d`) |
|---|---:|---:|
| Cell: The Building Block of Life | 336 | 336 |
| Tissues in Action | 284 | 279 |
| Describing Motion Around Us | 221 | 221 |
| Exploring Mixtures and their Separation | 162 | 154 |
| How Forces Affect Motion | 214 | 214 |
| Work, Energy and Simple Machines | 1 | 1 |
| Journey Inside the Atom | 182 | 178 |
| Atomic Foundations of Matter | 215 | 112 |
| Reproduction: How Life Continues | 212 | 212 |
| Patterns in Life: Diversity and Classification | 115 | 105 |
| **Total** | **1,942** | **1,812** |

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

The Git structure and deletion request are verified. The source archive bytes are accessible through Google Drive, so the chat upload failure is not a blocker. The outstanding work is to resume OCR and reconcile all 215 archive entries against the repository question files (1,812 at this audit; 1,942 on 2026-12-27), then recover any source-supported omissions without introducing assistant-authored questions.
