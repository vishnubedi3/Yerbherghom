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

Both archives were downloaded through the connected Google Drive account and passed ZIP integrity checks. Their entries were extracted in the remote processing workspace. The archive files are accessible even though the chat attachment uploader failed.

## Repository question bank

The current `main` branch contains **1,812 individual numbered question Markdown files across 10 chapter folders**. No assistant-authored supplementary questions remain. See [Repository Audit.md](Repository%20Audit.md) for current chapter counts and source-verification boundaries.

## Recovery and classification rules

- Keep teacher/school assignments, examination sets, self assignments, and previous-year material in separate folders.
- Keep one question prompt per `Question NN.md` file.
- Preserve source wording, options, numerical values, tables, subparts, and figure references where legible.
- Do not import answer keys or worked solutions as question prompts.
- Keep repeated prompts in separate folders when they occur in distinct source assignments or tests.
- Do not create substitute questions to fill chapter gaps. Add only material supported by the source archives or explicit user-provided content.
- Do not replace missing source figures with unrelated or invented diagrams.

## Verified source coverage

Named source documents from Cell, Reproduction, Tissues, Plant Tissue, and the Motion test were compared with the corresponding repository folders. The specific document counts and verified results are recorded in [Repository Audit.md](Repository%20Audit.md).

Four existing question files were corrected to match source wording/options:
- Motion, Practice Test Two/Question 01.
- Forces, Chapter 6 Question Bank/MCQs Questions 12, 33 and 39.

## Processing boundary

Native text was extracted from all 101 PDFs. Some PDFs contain only scanned pages, and the archive contains 112 JPG images. OCR was applied to part of the image set, but rate limits and low-confidence local OCR prevented a complete review of all handwritten pages and diagrams. The WhatsApp exports were not used as question sources.

Some source material could not be processed further in this context. The source archive is therefore only partially reconciled with the repository; do not infer full completeness from the 1,812-file inventory.

The figure referenced by `Tissues in Action/Half-Yearly Examination Set One/Question 09.md` has not been recovered. A candidate image in the Plant Tissue PDF was checked and found to be an academy logo, not the required figure.
