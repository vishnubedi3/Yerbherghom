# Printed OCR experiments, session 8 — 2026-12-13

## Design

- **Reference:** the PDF text layer of each page (independent of OCR).
- **Hypothesis:** RapidOCR (`rapidocr-onnxruntime`) on the rendered page image.
- **Pages:** 40, stratified by page type, all with at least 200 characters of
  text layer. Selection rule: per type, sort by page id, take the first 6.
- **Resolutions:** 150, 200 and 300 dpi, same page, same engine, no preprocessing.
- **Scoring:** CER and WER on letters and digits with whitespace collapsed; number
  recall on question numbers at line start; false-positive numbers; missing-line
  rate; merged-token rate; runtime.

This is 40 pages, not one worksheet. Per-page results are in
`eval/ocr_experiment_pages_session8.jsonl`; aggregates in
`eval/ocr_experiments_session8.json`.

Selection:

| Page type | Pages available | Pages tested |
| --- | --- | --- |
| numbered worksheet | 129 | 6 |
| printed prose | 95 | 6 |
| diagram with caption | 61 | 6 |
| mathematical | 30 | 6 |
| other printed | 13 | 6 |
| figure page | 8 | 6 |
| two-column worksheet | 3 | 3 |
| table | 1 | 1 |

## Result: resolution and variant (mean over pages)

| Variant | dpi | CER | WER | Number recall | FP rate | Runtime |
| --- | --- | --- | --- | --- | --- | --- |
| engine order | 150 | 0.1300 | 0.1753 | 0.4188 | 0.0187 | 119.1 s |
| engine order | 200 | **0.1213** | 0.1532 | 0.4954 | 0.0187 | 145.1 s |
| engine order | 300 | 0.1293 | **0.1399** | 0.4838 | 0.0187 | 152.7 s |
| read order | 200 | 0.2408 | 0.2710 | 0.4954 | 0.0187 | 145.1 s |
| join wrapped lines | 200 | 0.2408 | 0.2710 | 0.4954 | 0.0187 | 145.1 s |
| de-spaced | 200 | 0.2419 | 0.2805 | 0.4954 | 0.0187 | 145.1 s |

Best engine-order CER is **12.1 % at 200 dpi**. Best WER is **14.0 % at 300 dpi**.
The 4 % target is **not met**.

## Result by page type at 300 dpi, engine order

| Page type | Pages | CER | WER | Number recall | Merged tokens / 1000 |
| --- | --- | --- | --- | --- | --- |
| diagram with caption | 6 | 0.0360 | 0.0554 | 0.2222 | 4.48 |
| other printed | 6 | 0.0418 | 0.0673 | 0.9444 | 2.49 |
| two-column worksheet | 3 | 0.0498 | 0.0779 | 0.9167 | 0.74 |
| numbered worksheet | 6 | 0.0692 | 0.1512 | 0.8502 | 1.08 |
| printed prose | 6 | 0.0832 | 0.1063 | 0.0833 | 3.00 |
| mathematical | 6 | 0.1135 | 0.1377 | 0.5000 | 2.47 |
| table | 1 | 0.1148 | 0.1116 | 0.0000 | 0.00 |
| figure page | 6 | 0.4743 | 0.3571 | 0.1667 | 20.00 |

The figure pages dominate the error. Their text layer is mostly figure labels and
short strings, and OCR also reads text that the text layer does not contain, so
character error is large even when the printed page is read well. This is a
reference-mismatch effect, not proof that the pages are unreadable.

## Per-page spread at 200 dpi

- 17 of 40 pages have CER below 5 %.
- 4 of 40 pages have CER above 30 % (all figure pages, worst 81.4 %).
- False-positive numbers are low: mean rate 1.87 %, and the rate does not change
  with resolution.

## Why WER was 78 % in session 7 and 15 % here

The session 7 page was a **photograph**. Its OCR output joined words
(`Whatisatissue`), so word error stayed high while character error looked better
after reading-order repair. These 40 pages are **digital PDFs rendered to an
image**. Their OCR output keeps word spaces: only 1–4 merged tokens per 1000.
The earlier 78 % WER was a property of the photographed page, not of printed text
in general.

## Reading order hurt on these pages

Re-ordering the stored boxes with the column-aware rule more than doubled CER
(12.1 % → 24.1 %) and raised the missing-line rate from 0 % to 7.7 %. These
digital pages already come back in correct order, so the reorder only moved
lines away from their reference position. This is a real negative result: the
reading-order fix is needed for photographed two-column pages, and it must not
be applied to pages whose engine order is already correct.

## De-spacing did not help

The de-spacer used a word list built only from reference pages outside the
benchmark set (held out). It changed CER from 0.2413 to 0.2424 and WER from
0.2603 to 0.2698. Merged tokens fell only from 3.15 to 3.04 per 1000. On this
corpus there is almost nothing to de-space, and the splitter sometimes broke a
correct word. Not adopted.

## Failure categories seen

| Category | Evidence |
| --- | --- |
| figure labels read as body text | figure pages, merged-token rate 20/1000 |
| reference has no question numbers | printed prose, number recall 8 % |
| math symbols dropped or replaced | mathematical pages, CER 11.4 % |
| table cells flattened | single table page, number recall 0 % |
| scanning/rotation not tested | no rotated page in the sample |

## What was not attempted

- Preprocessing variants (binarisation, deskew, contrast) — not measured; the
  sample is digital, so they are not the bottleneck.
- Other engines — rapidocr only, so runtime and error are comparable.
- Handwritten pages — covered separately.

## Claim

On 40 digitally created pages, RapidOCR on a 200 dpi render reaches 12.1 % CER
and 15.3 % WER against the file's own text. The 4 % target is not reached. No
result here is independently reviewed; the reference side is independent, the
OCR side is one engine.

## Reproduce

```
python tools/build_source_references.py --repo .
python tools/run_ocr_benchmark.py --repo . --dpi 150 200 300
python tools/score_ocr_benchmark.py --repo .
```
