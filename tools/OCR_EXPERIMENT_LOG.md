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

## Branch 001 follow-up — blind-spot hardening (2026-12-05)

### Blind spots identified in the prior formulation

1. **Tesseract-first failure:** if Tesseract returned zero lines, the whole page
   produced no text because every later stage only retried Tesseract-detected lines.
2. **Missed lines:** RapidOCR was only run on Tesseract crops, so text Tesseract
   never detected (including lower-page questions) could not be recovered.
3. **Tilted photographs:** no deskew, so rotated pages fed raw to OCR.
4. **Single PSM:** only PSM 6 was used; complex layouts (PSM 11) were ignored.
5. **Exact-match consensus only:** near-identical readings from independent engines
   did not reinforce each other.
6. **Hard failure on missing Tesseract:** a missing binary aborted the whole input.

### Changes applied on branch 001

- Added `deskew_image()` (min-area-rect skew correction, bounded to ±15°) applied
  before variant generation.
- Added a **full-image RapidOCR pass** on the original, CLAHE and deskewed images;
  its lines are merged with Tesseract seeds by bounding-box IoU, keeping the
  higher-confidence reading and adding unmatched lines as new seeds.
- Tesseract now runs with both PSM 6 and PSM 11, deduplicated by IoU.
- Tesseract is optional: when the binary is absent the pipeline falls back to
  RapidOCR-only instead of failing.
- Consensus ranking in `_best_candidate` now adds a fuzzy-agreement bonus
  (SequenceMatcher) on top of exact-match consensus.
- `image_variants` gained a `deskewed` variant; existing variant keys preserved.

### Validation

- `tools/test_segmented_ocr.py`: 11 tests passing (thresholds, variants,
  candidate selection, crop bounds, deskew size, tesseract availability,
  bbox IoU, seed merging).
- Synthetic end-to-end run on a clean 1200×300 image recovered all three lines
  with exit code 0 even without Tesseract installed.
- Degraded (small, rotated, blurred, noisy) sample still produced garbage on
  several lines, confirming that some photographs are below the recoverable
  threshold and need a better capture or manual transcription. This is an honest
  limit, not a silent failure: lines remain marked for review.

### What remains unproven

- No manually transcribed gold set exists; character error rate is still not
  measured.
- Deskew uses min-area rect of the whole text block; severe perspective
  distortion is not corrected.
- Multi-scale upscaling beyond 2.5× was not added; very small text may stay
  unrecoverable.

## Low-quality photograph benchmark — 2026-12-05

### Scope and method

A second benchmark was run against the six lowest-confidence photographs in the original Needed archive (baseline Tesseract confidence 24.01–34.30; 77–221 detected words) and the retained difficult motion worksheet photograph `worst_photo.jpg`. The independent OCR.Space connector was tested with English recognition, automatic orientation detection, standard and experimental engines, and automatic scaling on/off. Preprocessing candidates were raw grayscale, autocontrast, unsharp-mask sharpening, global thresholding, and 2× enlargement.

### Results

| Source photograph | Raw OCR.Space text chars | Sharpened chars | Thresholded chars | Observed result |
|---|---:|---:|---:|---|
| `IMG-20260708-WA0011.jpg` (Cell) | 257 | 287 | 314 | Sharpening exposed an additional prompt fragment; thresholding produced more fragments, not a cleaner transcript |
| `IMG-20260708-WA0010.jpg` (Cell) | 1,059 | 995 | 701 | Raw image retained the most coherent question-sheet text |
| `IMG-20260626-WA0021.jpg` (Matter) | 1,218 | 1,251 | 992 | Sharpening gave a small text increase; raw and sharpened both useful |
| `IMG-20260630-WA0005.jpg` (Matter) | 1,163 | 1,106 | 605 | Raw image was clearer; thresholding lost substantial text |
| `IMG-20260702-WA0015.jpg` (Mixtures) | 1,394 | 1,294 | not tested | Raw image gave the more complete-looking output |
| `IMG-20260612-WA0003.jpg` (spiral/answer-grid page) | 160 | 239 | not tested | Neither candidate recovered a dependable question transcript; numeric/answer marks dominate |
| `worst_photo.jpg` (Motion) | 1,116 | 1,130 | 1,107 | Raw and sharpened outputs were both coherent; sharpening added little |

Character counts are diagnostic only. They are **not** accuracy scores. OCR.Space Engine 1 and Engine 2 produced identical text on the three-photo engine comparison; enabling or disabling automatic scaling also produced identical text. This provides no evidence to justify the extra engine call or forced upscaling for these examples.

### Selected formulation

1. Submit the **unaltered original photograph first** to OCR.Space Standard Engine 1 (`OCREngine=1`), English, `detectOrientation=true`, `scale=false`.
2. If the output is incomplete or visibly garbled, submit a separate **mild unsharp-mask** candidate (Pillow UnsharpMask radius 2, percent 200, threshold 2). Keep both transcripts.
3. Do not use hard global thresholding as the default. It increased apparent character volume in one image but fragmented or removed text in several others.
4. Use Tesseract as a secondary candidate, testing page segmentation modes 6 and 11 and cropped regions when the full-page layout is complex. Do not let engine confidence or raw character count select the final transcript by itself.
5. Compare candidates at question/line level. Preserve disagreements and uncertain spans for human review; never fill missing words from subject knowledge.

### Limits and validation status

This is a practical formulation selected by cross-photo readability, not a measured character-error-rate result: no manually verified ground-truth transcription exists yet for these six photographs. The spiral/answer-grid image remained unrecoverable as a question transcript. Some photographed pages are clipped, blurred, or obstructed; OCR cannot restore information that is absent from the pixels. A fresh, square-on photograph or manual transcription is required for those regions.

The tests used the connected OCR.Space service in this workspace. The repository script does not contain credentials and was not changed to embed or expose an API key. Main was not modified; this record is committed on branch `001` only.
