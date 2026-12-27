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

The current `main` branch at `f34cfc3` contains **1,942 individual question Markdown files across 10 chapter folders** (counted 2026-12-27 with `python3 tools/count_main_questions.py main`). No assistant-authored supplementary questions remain. See [`Repository Audit.md`](Repository%20Audit.md) for current chapter counts and the precise source-reconciliation status.

The earlier figure of **1,812** in this file was the count on `main` at commit `5aaaf4d` (2026-12-03), verified on 2026-12-27 with `python3 tools/count_main_questions.py 5aaaf4d`; it is not the current count.

## Recovery and classification rules

- Keep teacher/school assignments, examination sets, self assignments, and previous-year material in separate folders.
- Keep one question prompt per `Question NN.md` file.
- Preserve source wording, options, numerical values, tables, subparts, and figure references where legible.
- Do not import answer keys or worked solutions as question prompts.
- Keep repeated prompts in separate folders when they occur in distinct source assignments or tests.
- Do not create substitute questions to fill chapter gaps. Add only material supported by the source archives or explicit user-provided content.
- Mark figure-dependent prompts clearly when the source figure is not yet located; never invent a diagram.

## Processing status

PDF text extraction and OCR of the source scans/images were attempted in the remote workspace. A runtime reset interrupted the large batch and cleared temporary working files before a durable source-to-repository comparison was completed. The ZIPs can be fetched again directly from Drive; the failed chat upload is not required. The archive-to-repository reconciliation remains pending.
