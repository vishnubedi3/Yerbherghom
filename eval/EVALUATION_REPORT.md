# OCR Stress Test & Validation Report

Branch: `001` (experimental). `main` not touched.

## A. Archive Inventory

| Metric | Archive 1 ("needed" / WhatsApp chat) | Archive 2 ("needed 2" / Document) |
|---|---:|---:|
| Total files | 186 | 29 |
| Photographs (JPG) | 98 | 14 |
| PDFs | 87 | 14 |
| Text/chat logs | 1 | 1 |
| Photographs inspected (dimensions) | 98 | 14 |
| Worst-case photographs selected | 9 | 5 (+2 duplicates of Archive 1 photos) |
| Corrupted/unreadable files | 0 | 0 |
| Duplicate photographs (exact, cross-archive) | 8 pairs (WA0005, WA0007, WA0009, WA0011, WA0012, WA0013, WA0014, WA0015) |

Unique photographs across both archives: 104 (112 total JPGs minus 8 exact duplicates).

## B. Worst-Case Test Set (12 unique photographs)

| # | Photograph | Archive | Degradation type | Why selected |
|---|---|---|---|---|
| 1 | IMG-20260725-WA0012.jpg | 1 | Photographed printed page, zero Tesseract output | Known zero-output case; low contrast, perspective |
| 2 | IMG-20260725-WA0013.jpg | 1 | Handwritten notebook in front of monitor | Mixed media, monitor glare, handwriting |
| 3 | IMG-20260908-WA0005.jpg | 1 | Photographed printed page, zero Tesseract output | Variant of #1; monitor+notebook mixed media |
| 4 | IMG-20261128-WA0035.jpg | 1 | Extreme low resolution (1280x88 strip) | Severe vertical crop, tiny text |
| 5 | IMG-20261128-WA0033.jpg | 1 | Low resolution strip (1280x128) | Cropped header strip |
| 6 | IMG-20261128-WA0032.jpg | 1 | Low resolution strip (1280x133) | Cropped question strip |
| 7 | IMG-20261128-WA0036.jpg | 1 | Low resolution strip (1280x156) | Cropped problem strip |
| 8 | IMG-20260820-WA0000.jpg | 1 | Narrow vertical strip (192x1376), rotated 90° | Rotated page, sideways text |
| 9 | IMG-20261120-WA0041.jpg | 1 | Complex layout (classification tree) | Diagram with arrows/boxes, small text |
| 10 | IMG-20260724-WA0035.jpg | 2 | Handwritten table (colloid comparison) | Messy handwriting, uncertain cells |
| 11 | IMG-20260824-WA0001.jpg | 2 | Datesheet table (14x9 grid) | Dense table, small cells |
| 12 | IMG-20261025-WA0016.jpg | 2 | Handwritten calculation (pump power) | Handwritten math, struck-through values |

Archive 2 test set additionally re-uses #1 and #2 (identical files present in Archive 2).

## C. Method: Current OCR System (segmented_ocr.py)

Pipeline: deskew → Tesseract (PSM 6+11, optional) → full-image RapidOCR → per-line RapidOCR retry → Tesseract variants on crops. Tesseract binary unavailable in this environment; ran via RapidOCR fallback. Thresholds: STAGE1=60, STAGE2=90.

## D. Individual Photograph Results — Current System

| Photograph | Archive | Ref chars | OCR chars | CER | Char acc | WER | Result |
|---|---|---:|---:|---:|---:|---:|---|
| IMG-20260725-WA0012.jpg | 1 | 1188 | 1771 | 70.45% | 29.55% | 93.00% | FAIL |
| IMG-20260725-WA0013.jpg | 1 | 408 | 4241 | 989.22% | -889.22% | 532.38% | FAIL |
| IMG-20260908-WA0005.jpg | 1 | 408 | 449 | 92.16% | 7.84% | 100.00% | FAIL |
| IMG-20261128-WA0035.jpg | 1 | 251 | 11 | 96.41% | 3.59% | 100.00% | FAIL |
| IMG-20261128-WA0033.jpg | 1 | 242 | 145 | 71.49% | 28.51% | 84.44% | FAIL |
| IMG-20261128-WA0032.jpg | 1 | 164 | 51 | 82.93% | 17.07% | 91.67% | FAIL |
| IMG-20261128-WA0036.jpg | 1 | 298 | 106 | 79.19% | 20.81% | 91.67% | FAIL |
| IMG-20260820-WA0000.jpg | 1 | 329 | 126 | 77.81% | 22.19% | 96.67% | FAIL |
| IMG-20261120-WA0041.jpg | 1 | 474 | 802 | 98.31% | 1.69% | 95.77% | FAIL |
| IMG-20260724-WA0035.jpg | 2 | 1128 | 1436 | 90.07% | 9.93% | 95.16% | FAIL |
| IMG-20260824-WA0001.jpg | 2 | 1697 | 2949 | 118.21% | -18.21% | 122.89% | FAIL |
| IMG-20261025-WA0016.jpg | 2 | 227 | 114 | 82.38% | 17.62% | 97.06% | FAIL |

## E. Aggregate Results — Current System

| Metric | Archive 1 | Archive 2 | Combined |
|---|---:|---:|---:|
| Photographs tested | 9 (+2 dup) | 5 (+2 dup) | 14 |
| Total reference chars | 3762 | 4648 | 8410 |
| Substitutions+deletions+insertions | 6758 | 8082 | 14840 |
| Aggregate CER | 179.64% | 173.88% | 176.46% |
| Character accuracy | -79.64% | -73.88% | -76.46% |
| Aggregate WER | 157.46% | 160.15% | 158.87% |
| Overall result | FAIL | FAIL | FAIL |

## F. Error Analysis (Current System)

- Most common errors: missing spaces between words ("Measuresinstantaneous"), dropped characters, duplicated lines, hallucinated/garbage fragments ("ons", "its"), and reading the wrong region (monitor instead of notebook).
- Lowest accuracy: IMG-20261128-WA0035 (3.59%), IMG-20261120-WA0041 (1.69%), IMG-20260908-WA0005 (7.84%).
- Image conditions responsible: extreme low resolution/crops, rotated pages, mixed media (monitor+notebook), complex diagrams, dense tables, handwriting.
- Errors are both systematic (spacing, duplication) and isolated (region capture).
- Preprocessing (deskew, CLAHE) helps partially but does not close the gap.
- Fundamental limitations: RapidOCR/Tesseract struggle with low-res crops, handwriting, complex layouts, and mixed media; the segmented pipeline duplicates/merges lines incorrectly and reads background regions.

## G. Alternative Method Tested: Indra OCR (CPU, ONNX)

Installed and ran Indra OCR 1.2.0 on the same 12 ground-truth photographs.

| Photograph | Ref chars | Indra CER | Indra acc | RapidOCR acc |
|---|---:|---:|---:|---:|
| IMG-20260725-WA0012.jpg | 1188 | 7.74% | 92.26% | 29.55% |
| IMG-20260820-WA0000.jpg | 329 | 24.32% | 75.68% | 22.19% |
| IMG-20260824-WA0001.jpg | 1697 | 39.07% | 60.93% | -18.21% |
| IMG-20261120-WA0041.jpg | 474 | 49.58% | 50.42% | 1.69% |
| IMG-20260724-WA0035.jpg | 1128 | 62.23% | 37.77% | 9.93% |
| IMG-20261128-WA0036.jpg | 298 | 66.44% | 33.56% | 20.81% |
| IMG-20260908-WA0005.jpg | 408 | 70.59% | 29.41% | 7.84% |
| IMG-20261128-WA0035.jpg | 251 | 81.27% | 18.73% | 3.59% |
| IMG-20261128-WA0032.jpg | 164 | 75.61% | 24.39% | 17.07% |
| IMG-20261128-WA0033.jpg | 242 | 83.06% | 16.94% | 28.51% |
| IMG-20261025-WA0016.jpg | 227 | 87.22% | 12.78% | 17.62% |
| IMG-20260725-WA0013.jpg | 408 | 714.71% | -614.71% | -889.22% |

Indra aggregate: Archive1 CER 115.31%, Archive2 CER 98.34%, Combined CER 105.93%. Best single image: WA0012 at 92.26% (still below 96%). Indra did not pass the 96% threshold on any image.

## H. Final Decision

**FAIL — REJECT THE METHOD.**

The current OCR system (segmented RapidOCR pipeline) fails every mandatory criterion:
- No worst-case photograph exceeds 96% accuracy (best current: 29.55%).
- Aggregate accuracy is deeply negative.
- Archive 1 and Archive 2 both fail.

The tested alternative (Indra OCR) also fails (best: 92.26%, still < 96%), though it shows substantial improvement on some images.

Recommended next steps:
1. Test PaddleOCR (stronger on degraded photos per benchmarks) on a machine with libGL/GPU; it could not run in this environment.
2. Evaluate VLM-based OCR (Qwen2.5-VL / Phi-4-MM) which report CER ~0.03 on noisy documents; requires more compute.
3. Consider cloud OCR APIs (Google Vision, Azure, AWS Textract) for the hardest pages.
4. Obtain a manually verified gold set and a second human reviewer before any method is accepted.

## I. Evidence & Reproducibility

- Original archives preserved: `archives/needed1.zip`, `archives/needed2.zip` (not modified).
- Extracted (unmodified): `archives/needed1/`, `archives/needed2/`.
- Ground truth: `eval/ground_truth/` (12 files).
- Raw OCR output (current system): `eval/ocr_output/` (12 JSON files).
- Raw OCR output (Indra): `eval/indra_output/` (12 text files).
- Metrics: `eval/per_image_results.json`, `eval/all_results.json`, `eval/summary.json`.
- Evaluation script: `eval/evaluate.py`, `eval/evaluate_indra.py`.
- OCR config: tools/segmented_ocr.py (STAGE1=60, STAGE2=90, RapidOCR fallback, no Tesseract binary available).

Limitations: Ground truth transcriptions were produced by a single AI vision pass, not independently verified by a second human reviewer as the protocol ideally requires. Mixed-media images (notebook in front of monitor) contain more visible text than transcribed; their CER is inflated but the system also failed to recover the intended foreground text. Tesseract binary was unavailable; pipeline ran via RapidOCR fallback.
