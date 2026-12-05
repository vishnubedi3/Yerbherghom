# Segmented OCR experiment log — branch `001`

## Pipeline

The experiment adds a single command-line pipeline in `tools/segmented_ocr.py` with three confidence-gated passes:

1. **Pass 1 — Tesseract + preprocessing:** OpenCV, NumPy, Pillow and scikit-image generate contrast, denoising, adaptive-threshold, Sauvola and sharpening variants. Tesseract reads text lines. Lines scoring **60/100 or higher** are retained provisionally.
2. **Pass 2 — RapidOCR:** lines below 60 are cropped and sent to the independent RapidOCR ONNX Runtime engine. A result scoring **90/100 or higher** is promoted.
3. **Pass 3 — difficult remainder:** anything still below 90 is retried with multiple image variants and, when installed and enabled, PaddleOCR and EasyOCR. The best candidate is retained with its engine evidence. Results below 90 are marked `needs_review`; the pipeline does not invent missing text.

The stages share one report format and one output file. Each line retains its original candidate, retry candidates, confidence scores, bounding box, final selection and stage status.

## Important interpretation of thresholds

Engine confidence is not a calibrated probability of transcription correctness. A score of 90 is a routing threshold, not proof that 90% of the characters are correct. The script preserves unresolved lines rather than silently discarding them.

## Experiment run

Test image: the previously retained difficult worksheet photograph `worst_photo.jpg` (1350 × 1800 pixels).

Successful baseline run with Tesseract and the preprocessing/variant stack:

| Outcome | Lines |
|---|---:|
| Pass 1 (score ≥ 60) | 16 |
| Pass 2 (RapidOCR score ≥ 90) | 0 |
| Pass 3 recovered (score ≥ 90) | 1 |
| Needs manual review | 6 |
| **Total** | **23** |

The 5 structural unit tests passed. The end-to-end baseline produced 986 characters of OCR text. It recovered the main motion questions, but the lower-page diagram/labels and several fragments remained uncertain.

**Stage 2 is not yet validated on this runner.** RapidOCR was added as a dependency, but the attempt to load its model caused the remote worker to restart before it produced a result. The baseline therefore correctly recorded zero Stage 2 passes; this must not be described as a successful RapidOCR test. PaddleOCR and EasyOCR remain opt-in final-stage backends and were not installed in this experiment.

## Reproducibility

Install the core stack with:

```bash
python -m pip install -r tools/requirements-ocr.txt
sudo apt-get install tesseract-ocr
```

Run:

```bash
python tools/segmented_ocr.py path/to/image-or-pdf --output ocr_report.json
```

Enable optional final-stage engines only after installing them:

```bash
python tools/segmented_ocr.py path/to/input --paddle --easyocr --output ocr_report.json
```

Run structural tests:

```bash
python -m unittest discover -s tools -v
```

## Next experiments

- Validate RapidOCR in a separate, memory-limited process on one crop before enabling it for a full page.
- Compare line-level character error rate against a manually transcribed ground truth, not just engine confidence.
- Add deskew and perspective correction for photographed pages.
- Add table and diagram-region detection as separate region classes; OCR alone cannot reconstruct every diagram.
- Keep every candidate and uncertainty marker so a reviewer can correct the source without losing provenance.
