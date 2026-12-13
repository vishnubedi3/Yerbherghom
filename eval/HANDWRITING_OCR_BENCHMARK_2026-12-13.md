# Handwriting OCR benchmark — 2026-12-13

**Branch:** `001`. **Engine:** RapidOCR (`rapidocr-onnxruntime` 1.4.4), CPU,
ONNX runtime, default models. **Tool:** `tools/benchmark_six_pages.py`.
**Raw output:** `archive_recovery/reeval_2026-12-13/ocr/<page>.<variant>.json`.
**Scores:** `eval/handwriting_digit_benchmark_2026-12-13.json`.

## 1. What was tested

The six pages inspected on 2026-12-13 were re-OCRed from their preserved
images in two variants:

- `raw`: the image unchanged.
- `upscale2`: 2× cubic upscaling, the only preprocessing that helped a printed
  page in session 1.

Each new OCR result went through the same production pipeline
(`reading_order` → `rules_for`). Ground truth is the manual numbering from
2026-12-13. One reviewer; not independent.

## 2. Results

Micro recall over all six pages: raw **113/166 = 0.681**; upscale2 **107/166 =
0.645**. No page produced a number outside its visible numbering in either
variant (0 extras).

| Page | Content | Raw recall | Raw found | Upscale2 recall | Upscale2 found |
|---|---|---:|---:|---:|---:|
| `N1-img-83951dd0e1ab` | Printed worksheet, 1-50 | 0.96 | 48 | 0.96 | 48 |
| `N1-img-fabc195210a0` | Printed worksheet, 1-50 | 0.98 | 49 | **1.00** | **50** |
| `N1-img-d179bd51bc05` | Handwritten, 1-25 | 0.16 | 7 | 0.08 | 4 |
| `N1-img-3db5f48395a5` | Handwritten, Q1-Q18 | 0.11 | 3 | 0.17 | 4 |
| `N1-img-e7121d2dae5e` | Handwritten, 1-12 | 0.50 | 7 | 0.25 | 4 |
| `N1-img-1dcbb0274019` | Handwritten, 1-11 | 0.36 | 4 | 0.09 | 1 |

Runtime: 19.5 s for six raw pages, 30.3 s for six upscaled pages (about
3.2 s and 5.0 s per page). Memory stayed inside the sandbox limit; the engine
loaded once.

## 3. Findings

1. **Upscaling does not help handwriting.** It helped one printed page
   (Journey of an Atom: 49 → 50 numbers, the only full recovery in this
   session) and made three of the four handwritten pages worse. It is not a
   general fix and is not enabled by default.
2. **The printed pages are now solved at the numbering level.** Tissues: 48 of
   50 in both variants; questions 1 and 4 are not in the OCR output. Journey:
   50 of 50 with upscaling, 49 of 50 raw.
3. **Handwriting remains unread.** RapidOCR is a printed-text engine. On the
   four handwritten pages it read 0.08-0.50 of the question numbers. The text
   it returns is mostly word-shaped noise ("Deeutisrs", "Robeit hooke").
   CER/WER for handwriting stays **NOT ESTABLISHED**: there is no verified
   gold transcription of these pages to compare against.
4. **No fabricated numbers.** On all six pages and both variants the pipeline
   emitted no number that is absent from the visible numbering. The
   precision checks in `tools/test_readorder_regression.py` enforce this.

## 4. Recommendation for the next cycle

- Keep RapidOCR for printed pages, at raw resolution.
- Use upscaling only for printed pages where raw output is close but
  incomplete; measure each page, do not apply it globally.
- For handwriting, evaluate a model trained on handwriting (TrOCR
  handwritten, or a line-level Kraken/Calamity model) on these same six pages
  and the same ground truth, so the numbers are comparable. This session did
  not install such a model: the download is large and the sandbox has no GPU.
  Accuracy for handwriting therefore stays NOT ESTABLISHED.
- Do not use RapidOCR handwriting output as training data or as ground truth.

## 5. Reproduction

```
python -m venv .venv
.venv/bin/pip install numpy "opencv-python-headless>=4.9" PyMuPDF rapidocr-onnxruntime Pillow
.venv/bin/python work001/tools/benchmark_six_pages.py
```

The script stores every raw engine output before scoring, so a later run can
be compared without re-OCRing.
