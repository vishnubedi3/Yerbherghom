# Reading-order and question-number regression — 2026-12-13

**Branch:** `001`. **Fixture:** `eval/fixtures/readorder_regression_2026-12-13.json`.
**Runner:** `tools/test_readorder_regression.py`.
**Raw results:** `eval/readorder_regression_results_2026-12-13.json`.

The runner feeds the stored OCR line boxes through the real pipeline:

```
stored OCR boxes -> tools/reading_order.py:reading_order
                 -> tools/recovery_questions.py:rules_for
```

The expected numbers come from the manual page inspection of 2026-12-13. The
detected numbers come from the pipeline. No expected list is fed to the
pipeline.

## 1. Failure modes found in the old pipeline

| Mode | Cause | Change |
|---|---|---|
| Two columns read as one | x-interval clustering merged both columns when one wide box (header, section rule) crossed the gutter | Column anchors come from the x positions of bare number boxes; a vertical-gutter test is the fallback |
| Wrapped question text lost | A number with no text box on its own row was dropped | Pass 2 pairs a number with the next unassigned text box below it in the same column |
| Number dropped when another number had the same text | The "already paired" check compared number strings, not box identity | Pairing is tracked by box index |
| Section blocks read column-major | Left column read to the bottom, then the right column | Page is cut into horizontal bands at gaps larger than 2.2 times the median line pitch; each band reads left to right |
| Number and text read as separate lines | The OCR box for "2" lost its dot, so `2 Why are tissues ...` matched no question rule | `MERGED_NUMBER` rule, applied after the three existing rules, for `^<number> <Capitalised text>` |

`recovery_readorder.py` and `recovery_verify_addresses.py` now import the one
implementation. `rules_for` and `usability` moved to `recovery_questions.py`,
which has no third-party imports, so the test needs no OCR engine or PDF
library.

## 2. Result on the six pages

Flat = the same rules on the engine's own line order. Old = candidates in the
2026-12-12 manifest. Recall = visible numbers emitted by the pipeline.

| Page | Content | Flat | Old | New | Recall | Verdict |
|---|---|---:|---:|---:|---:|---|
| `N1-img-83951dd0e1ab` | Tissues worksheet, printed, 50 Q | 0 | 43 | 48 | 0.96 | pass with recorded gap |
| `N1-img-fabc195210a0` | Journey of an Atom, printed, 50 Q | 0 | 48 | 49 | 0.98 | pass with recorded gap |
| `N1-img-d179bd51bc05` | Handwritten, 1-25 | 0 | 5 | 6 | 0.12 | pass with recorded gap |
| `N1-img-3db5f48395a5` | Handwritten, Q1-Q18 | 0 | 1 | 3 | 0.11 | pass with recorded gap |
| `N1-img-e7121d2dae5e` | Handwritten, 1-12 | 0 | 6 | 8 | 0.50 | pass with recorded gap |
| `N1-img-1dcbb0274019` | Handwritten, 1-11 | 0 | 4 | 4 | 0.36 | pass with recorded gap |

- **Order:** assessed on the two printed pages (recall ≥ 0.8). Both are in
  strict ascending order after the fix. Before the fix both reversed at the
  section boundary (`45, 6`). Order is not assessed on the four handwritten
  pages, because 50-89 % of their numbers were never detected; the runner
  records `order_assessed: false`.
- **Precision:** 0 unsupported numbers on all six pages. Every number the
  pipeline emits is either part of the visible numbering or listed in the
  fixture as a known OCR digit misread (`99, 94, 95, 8` on
  `N1-img-d179bd51bc05`) or a false detection (`0` on
  `N1-img-3db5f48395a5`). The duplicate `2` and `6` on
  `N1-img-e7121d2dae5e` are listed as allowed duplicates because the page
  evidence shows a subpart label, not a new question.
- **Pairing:** no row consists of a number alone. Every emitted number has
  text.

## 3. Remaining failures, with cause

- `N1-img-83951dd0e1ab`: questions 1 and 4 are absent from the stored OCR
  output. The page shows them. The pipeline cannot emit a number that the OCR
  engine did not read. Recorded in the fixture under `known_detection_gaps`.
- `N1-img-fabc195210a0`: question 1 is absent from the stored OCR output.
  Same reason.
- `N1-img-d179bd51bc05`, `N1-img-3db5f48395a5`, `N1-img-e7121d2dae5e`,
  `N1-img-1dcbb0274019`: most handwritten numbers are absent from the stored
  OCR output. Every missing number is recorded in the fixture with its reason.
  A printed-text engine cannot read this handwriting. See
  `eval/HANDWRITING_OCR_BENCHMARK_2026-12-13.md`.
- The acceptance rule is therefore split: precision and order are hard
  failures; a recall shortfall is accepted only when the fixture names the
  missing number and the reason. A new, unexplained shortfall fails the test.

## 4. Test rules

1. **Precision** — a number outside the visible numbering fails, unless the
   fixture lists it as a known misread or false detection.
2. **Order** — a number that goes backwards fails when recall ≥ 0.8.
3. **Recall** — a missing number must appear in `known_detection_gaps` with a
   reason of at least 20 characters.
4. **Pairing** — a row that holds only the number fails.
5. **Duplicates** — a repeated number fails unless the fixture allows it.

`tools/test_no_fabrication.py` now checks that the fixture has six pages, that
every fixture page is in `page_classification.jsonl`, that the results file
covers exactly the fixture pages, that no result is `FAIL`, and that no
inspected page has a status other than `OCR_CANDIDATE`.

## 5. Effect on the wider archive

Re-running `tools/recovery_readorder.py` over the same 276 open pages with the
new implementation gives 298 numbered addresses on 51 pages, against 249
addresses on 26 pages before. The engine was not re-run; the same stored OCR
was used. All 298 stay `OCR_CANDIDATE`. The increase is a pairing and
reading-order gain, not new source material.

## 6. Limits

- The ordering fix is measured on two printed worksheets. The banding
  threshold (2.2 × median line pitch) is a heuristic; a page with very loose
  line spacing could over-split into bands.
- The regression runner uses stored OCR output, not a fresh OCR run, except in
  the separate benchmark. A change to the OCR engine therefore needs the
  benchmark re-run too.
