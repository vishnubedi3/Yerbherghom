# Handwriting OCR research — 2026-12-12

**Branch:** `001`. **Status:** research complete; benchmark blocked by runtime.

## 1. Systems investigated

| System | Installed | Benchmark result |
|---|---|---|
| PaddleOCR 3.8.0 + PaddlePaddle 3.3.1 | yes | blocked: `NotImplementedError: ConvertPirAttribute2RuntimeAttribute not support [pir::ArrayAttribute<pir::DoubleAttribute>]` during inference |
| TrOCR (base handwritten) | no (PyTorch + 1.3-2.2 GB weights not attempted in budget) | not run |
| Kraken | no | not run |
| Calamari | no | not run |
| EasyOCR | no | not run |
| Tesseract (handwriting) | not evaluated | — |
| Formula models (LaTeX OCR) | not evaluated | — |

## 2. PaddlePaddle failure detail

Error: `NotImplementedError: (Unimplemented) ConvertPirAttribute2RuntimeAttribute not
support [pir::ArrayAttribute<pir::DoubleAttribute>]`.

Attempted mitigations (all failed):
- `PADDLE_PIR_API=0`
- `FLAGS_use_mkldnn=0`
- CPU-only inference flags

The GUI build of OpenCV is unavailable (`libxcb.so.1`, `libGL.so.1`); only
`opencv-python-headless` 5.1.0 is installed. `opencv-contrib-python` was not
installed.

## 3. Page-level handwriting classification

See `eval/page_classification.jsonl` (276 rows). Handwriting-relevant buckets:
- `handwritten_notebook`: 6
- `printed_header_over_handwriting`: 32
- `handwritten_or_degraded`: 172
- `faint_page`: 35

Total pages with a handwriting component: ~245.

## 4. Handwriting styles present (observed, not yet model-tested)

- Cursive and print handwriting.
- Individual handwritten answers on printed templates.
- Notebook pages with dense writing.
- Handwriting over printed headers.
- Faint handwriting.
- Scientific notation and mathematical expressions.
- Multiple handwriting styles.

## 5. Conclusion

The outstanding problem is handwriting recognition, not insufficient contrast.
The faint-page experiment (39 pages, 6 variants, 234 OCR runs) showed contrast
enhancement does not recover handwriting (mean chars/page: raw 332, CLAHE 334,
unsharp 329, Sauvola 319, Otsu 290). Handwriting OCR must be the next research
priority. No accuracy number for handwriting is established.

## 6. Next actions

1. Install TrOCR (base handwritten) in a separate venv and run on line crops.
2. Fix or work around the PaddlePaddle oneDNN/PIR incompatibility.
3. Build a representative handwriting benchmark (clear, faint, dense, short,
   long, scientific, mathematical).
4. Compare full-page vs line-level vs region-level recognition.
5. Preserve coordinates for every recognised region.
