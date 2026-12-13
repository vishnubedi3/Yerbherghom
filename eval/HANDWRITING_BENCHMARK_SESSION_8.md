# Handwriting benchmark, session 8 — 2026-12-13

## Test set

12 handwritten line crops from four notebook pages, cut by session 7 from the
preserved page images. Every crop exists on disk and every reference line was
read from that crop at 2x.

Reference status: `SINGLE_REVIEWER_REFERENCE`. The same agent read the lines, so
this measures the model against one reading, not against a verified truth. Two
lines carry explicit uncertainty (number could be 41 or 44; one word is not
legible).

File: `eval/handwriting_references_session8.json`.

## Model

| Item | Value |
| --- | --- |
| Model | `microsoft/trocr-small-handwritten` |
| Device | CPU, 4 cores |
| Torch | 2.15.0+cpu |
| Load time | 1.45 s |
| Output limit | 32 tokens |

## Result

| Metric | Value |
| --- | --- |
| Lines scored | 12 |
| CER (mean) | **0.5875** |
| WER (mean) | **0.7500** |
| Digit recall (mean) | **0.0833** |
| Unsupported-token rate (mean) | **0.6141** |
| Lines with unsupported tokens | 12 of 12 |
| Exact lines | 0 of 12 |
| Runtime | 5.17 s for 12 lines (about 0.43 s/line) |

Examples (reference → model):

| Reference | Output | CER |
| --- | --- | --- |
| `17. Name` | `strOLIVATIVE` | 1.43 |
| `24. Write` | `observable` | 1.00 |
| `09. Name` | `gap from the` | 1.29 |
| `15 Cell Theory` | `for Cell Theory I` | 0.36 |
| `41 Apical meristem tissue` | `# A pical menithen tissue` | 0.28 |

File: `eval/handwriting_benchmark_session8.json`.

## Reading of the result

- The model can follow the letter shapes on some words, but it invents words on
  others. `strOLIVATIVE` and `observable` are fluent English that the pixels do
  not contain.
- The unsupported-token rate is the important number: 61 % of output tokens are
  neither in the reference nor one edit from a reference token. That fails the
  rule "reject a model that produces plausible but unsupported text".
- Digit recall is 8 %. The benchmark needs question numbers; the model almost
  never gets them right.

## Full-page recognition

Not scored. TrOCR takes a single line image, and no reference transcription of a
complete handwritten page exists. Running it page-wide would produce output that
cannot be scored, and scoring it against a guess would violate the no-fabrication
rule.

## CPU options researched (not installed)

| Option | Size | Note |
| --- | --- | --- |
| PP-OCRv6 tiny / small for kraken | 0.69M / 3.24M parameters | CTC line recogniser, trained on handwritten and printed lines; kraken runtime needed |
| wormocr-2M / 9M | 8.7 MB / 33.5 MB | CRNN + CTC, about 14 ms/line on a laptop CPU, print and handwriting |
| Indra OCR | about 1M parameters, about 76 MB download | full-page pipeline, ONNX Runtime, reports weak handwriting (25.2 on a handwriting benchmark) |
| TrOCR base | 2.5 GB | already tested in session 7, slower and not better |

None was installed. The machine has 8 GB RAM and no GPU; downloading and wiring
a new runtime without a verified reference set would add cost without evidence.
The 4 % / usable-output bar is not met by any tested model, so the honest result
is: **no usable handwriting model on these photographs**.

## What is retained for manual review

Every crop used here is preserved under
`archive_recovery/audits/candidate_sheets_session7/crops/`. The 34 records still
at `OCR_CANDIDATE` keep their crops and their source page. A human can read them
directly; nothing is filled in by the model.

## Reproduce

```
python tools/handwriting_benchmark_session8.py --repo .
```
