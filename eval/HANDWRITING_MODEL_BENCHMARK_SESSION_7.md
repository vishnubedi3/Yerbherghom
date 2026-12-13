# Handwriting model benchmark, session 7 — 2026-12-13

Hardware: CPU only, 4 cores, 8 GB RAM. Same six source pages as the regression
fixture. Raw outputs: `archive_recovery/reeval_2026-12-13/handwriting/`.

## What is measured, and what is not

- `number_recall`: share of the page's expected question numbers that TrOCR put
  at the start of a line. The expected numbers are source-checked in the six-page
  fixture, so this is a real measurement.
- `number_found_anywhere`: numbers that appear anywhere in the text, which also
  catches numbers inside sentences (weaker evidence).
- `CER` / `WER`: computed only where a reference transcription exists. For the
  handwritten pages there is none, so handwriting CER/WER is `NOT ESTABLISHED`.
  The printed Tissues page reference is used instead (see below).

## TrOCR-small (`microsoft/trocr-small-handwritten`)

| Page | Lines | Non-empty | Number recall | Anywhere | s/line | Total s |
| --- | --- | --- | --- | --- | --- | --- |
| Tissues (printed) | 18 | 18 | 0.02 | 4 | 0.76 | 13.7 |
| Journey (printed) | 21 | 21 | 0.16 | 11 | 1.45 | 30.5 |
| Handwritten 1–25 | 9 | 9 | 0.00 | 0 | 1.13 | 10.1 |
| Handwritten Q1–18 | 4 | 4 | 0.056 | 1 | 1.20 | 4.8 |
| Handwritten 1–12 | 5 | 5 | 0.00 | 0 | 1.32 | 6.6 |
| Handwritten scientists | 7 | 7 | 0.091 | 1 | 1.61 | 11.3 |

Printed Tissues page, against the reference transcription:
CER 0.9158, WER 0.9709, 18 lines produced against 50 question lines.

## TrOCR-base (`microsoft/trocr-base-handwritten`)

One page was run, because of the cost:

| Page | Lines | Non-empty | Number recall | Anywhere | s/line | Total s |
| --- | --- | --- | --- | --- | --- | --- |
| Tissues (printed) | 18 | 18 | 0.04 | 6 | 9.32 | 167.7 |

No handwritten page was run with the base model: at 9–12 s per line a
30-line page costs 5–6 minutes, and the small model already showed what happens
on these photographs.

## Observed output quality

- Some lines are right: `What is a tissue ?`, `Name the three types of simple
  permanent tissues .`, `Who discovered ...`.
- Many lines are invented fluent text, for example
  `I should be sometimes excited to be used` and
  `is also a small point of the following time in the`. These are model
  hallucinations, not source text. They are never used as recovered content.
- Question numbers are almost always lost. On the handwritten pages TrOCR found
  0–1 of 25, 18, 12 and 11 expected numbers.

## What this means

- TrOCR on CPU is fast enough for printed line crops with the small model, but it
  is not accurate enough on these photographs to replace RapidOCR.
- Number recall on handwriting stays at or near zero, so the detection problem is
  not solved by swapping the recogniser alone.
- Handwriting is not solved. A segmenter trained on these images plus verified
  transcripts is needed before fine-tuning is allowed by the project rules.

## Comparison with the stored pipeline

| Engine | Tissues printed, CER (alnum) | Tissues printed, WER | Number recall |
| --- | --- | --- | --- |
| Stored full-page OCR (flat text) | 0.6076 | 0.8585 | 0.96 |
| Read-order rebuilt text | 0.1244 | 0.7810 | 0.96 |
| TrOCR-small line crops | 0.9158 | 0.9709 | 0.02 |
| TrOCR-base line crops | not measured end-to-end | – | 0.04 |

The read-order text is the best printed result found this session. The high WER is
caused by missing spaces between words in the stored OCR (`RUDRAKSHAACADEMY`), which
also explains why character error is much lower than word error.
