# Archive recovery and OCR report — 2026-12-11

**Branch:** `001` (only branch written to)
**Acceptance target:** CER ≤ 4 %, WER ≤ 4 %
**Result: NOT MET.** Best measured printed-page CER is 20.5 %. Handwritten
page CER is 63.4 %. No claim of 96 % accuracy is made.

## 1. Source archives

Both archives were downloaded again from the connected Google Drive account,
hashed, and extracted read-only. The recorded hashes and sizes match exactly.

| Archive | Drive ID | Size (bytes) | SHA-256 | Integrity |
|---|---|---:|---|---|
| WhatsApp Chat with Needed | `1YnHiQJ9dj6mut0qKsFdQoO_aZ_AsirH_` | 286,251,899 | `89496cc1…6d4d33e` | ZIP test passed, hash matches recorded value |
| Document from Needed 2 | `1Ajtg3CTqtOpBag_VdyWonbUI8UwUn0r2` | 35,917,618 | `096e901e…44a9e45` | ZIP test passed, hash matches recorded value |

Refreshed inventory (`tools/archive_manifest.py`):

| Measure | Value |
|---|---:|
| Extracted entries | 215 |
| PDFs / JPEGs / text exports | 101 / 112 / 2 |
| Unique contents | 201 |
| Duplicate groups | 14 (6 PDF groups, 8 photo pairs, all cross-archive) |
| Unique PDF contents | 95 |
| Unique photographs | 104 |

This confirms the historical counts (186 + 29 = 215 entries, 95 unique PDFs,
104 unique photos). Duplicates are preserved but counted once in evaluation.

## 2. Page classification

`tools/pdf_page_analysis.py` over the 95 unique PDFs:

- 659 pages in total.
- 368 pages with a native text layer (≥ 40 non-space characters).
- 291 pages without one, which need image OCR.
- 624,833 characters of native text available without OCR.

The earlier audit reported 700 pages and 404 native pages. That figure counted
all 101 PDF files, including the six byte-identical duplicates. The refreshed
numbers above exclude duplicates.

## 3. OCR runs

Engine: RapidOCR (`rapidocr-onnxruntime`, ONNX Runtime CPU), 300 dpi rendering
for scanned PDF pages, no preprocessing. 2 vCPU, 4 GB RAM, no GPU. Tesseract is
not installed and could not be installed (no root).

- 291 scanned pages + 104 photographs = 395 items.
- **395 of 395 processed, 0 empty results, 0 errors.**
- Scanned pages: 147,031 characters, mean 6.5 s per page.
- Photographs: 114,355 characters, mean 5.8 s per image.
- Results are stored per item in `ocr_results.jsonl` with source hash, file,
  page, engine, settings, runtime and per-line confidence. A failed item is
  recorded with its traceback and is retried by re-running the same command.

## 4. Measured accuracy (agent-verified references)

| Reference | Source | Ref words | CER | WER |
|---|---|---:|---:|---:|
| `IMG-20260818-WA0002.jpg` (printed textbook page) | N1 | 462 | **20.5 %** | 24.0 % |
| `IMG-20261121-WA0005.jpg` (handwritten worksheet) | N1 | 244 | **63.4 %** | 88.5 % |

Both items fail the 4 % target. The printed page loses about 15 % of its words
and misreads characters; the handwritten page is mostly unrecovered.

### Preprocessing experiment (same printed page)

| Configuration | CER | WER |
|---|---:|---:|
| Raw image | **18.4 %** | 18.6 % |
| Grayscale + 2× Lanczos | 27.7 % | 29.0 % |
| Grayscale + 2× + unsharp mask | 28.2 % | 29.2 % |
| Grayscale + 2× + CLAHE | 24.4 % | 26.0 % |

Upscaling and contrast work made this page **worse**. Aggressive preprocessing
is therefore not enabled by default.

### Reading-order finding

On textbook spreads, identical content can score 46 % CER while both texts
contain exactly the same 3,094 normalised characters. Page furniture (sidebar
text, figure captions, page numbers) is read by OCR in image order but sits in
a different position in the PDF text layer. Native-page CER is therefore an
order-sensitive measure, not a recognition measure, and is reported separately
from the verified photograph references above.

## 5. Why 4 % was not reached

- The local CPU engine is a lightweight detector + recogniser. It drops small
  print and whole lines on dense sheets, which dominates the error budget.
- Handwriting needs a different model family; RapidOCR has no handwriting
  support.
- The stronger candidates (PaddleOCR-VL, GLM-OCR) need a GPU and several GB of
  weights. They could not be run in this 2 vCPU / 4 GB environment. Published
  benchmark scores were not used as evidence.
- Two agent-verified pages cannot prove an archive-wide figure in any case.
  A larger independent reference set is required before any acceptance claim.

## 6. Repository reconciliation

- Branch `001` was 29 commits behind `main` with 1,812 question files.
- `main` held 1,932 question files, of which 120 were additions with textbook
  or assignment provenance (Atomic Foundations textbook blocks, Motion
  worksheet figures, Mixtures scans, Tissues plant-tissue questions).
- Each added prompt was checked against the recovered source text with a
  6-word shingle test: **104 of 113 checkable additions (92.0 %)** have at least
  half of their wording present in the source corpus. The remainder come from
  photographed sheets whose OCR is incomplete.
- The 120 additions and 13 source figures were reproduced on `001`. The tree now
  holds **1,932** question files, the same as `main`, plus the OCR work that
  exists only on `001`.
- The 001-only `Work, Energy and Simple Machines/README.md` was kept.
- The audit found no question on `001` that is absent from `main`, so nothing
  was dropped.
- The 100 assistant-authored `Supplementary Original Practice` questions stay
  removed (commit `4f5a143`, already on `main`).

## 7. Not done

- No "Previous Year Chapter" folder was invented. Only Mixtures (80) and Forces
  (7) have source material that identifies itself as previous-year; seven other
  chapters stay without one until evidence is found.
- No fine-tuned model. Existing engines were not accurate enough to justify
  training on 2 vCPU.
- Full archive-to-question reconciliation is not complete: 791 of 1,827
  checkable questions (43.3 %) reach the 50 % shingle threshold. This reflects
  OCR loss on photographed sheets, not proven absence.

## 8. Reproduce

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r tools/requirements-ocr.txt
python tools/archive_manifest.py --needed1 needed1.zip --needed2 needed2.zip --out WORK
python tools/pdf_page_analysis.py --work WORK
python tools/ocr_batch.py --work WORK
python tools/evaluate_ocr.py --work WORK --truth eval/VERIFIED_GROUND_TRUTH
```

`ocr_batch.py` resumes: finished items are skipped on the next run.
