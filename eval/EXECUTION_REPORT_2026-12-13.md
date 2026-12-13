# Technical execution report — 2026-12-13

**Branch:** `001`. **Baseline commit:** `de31262`. This report records what was
executed in session 6, what it measured, and what remains.

## 1. Executed

1. **Checkpoint verified** — local and remote `001` both at `de31262`; the four
   reported files present; 6 valid JSONL records; worktree clean apart from two
   untracked scratch directories. `eval/EXECUTION_CHECKPOINT_2026-12-13.md`.
2. **Six-page regression suite built and run** — fixture
   `eval/fixtures/readorder_regression_2026-12-13.json`, runner
   `tools/test_readorder_regression.py`. The runner drives the real pipeline
   over stored OCR boxes and scores precision, order, recall and pairing.
3. **Detector and reading order re-engineered** — new shared module
   `tools/reading_order.py`: column anchors from number-box x positions,
   gutter fallback, horizontal banding for sectioned two-column pages,
   wrapped-text pairing, pairing by box identity. `rules_for` and `usability`
   moved to `recovery_questions.py` so the test needs no OCR or PDF library.
   Both production tools now import the one implementation. New
   `MERGED_NUMBER` rule for a paired number whose OCR lost its dot.
4. **Manifests regenerated** — 298 candidates on 51 pages (was 249 on 26), all
   `OCR_CANDIDATE`. `eval/verified_question_addresses_2026-12-13.jsonl` and
   `eval/VERIFIED_QUESTION_ADDRESSES_2026-12-13.md`.
5. **Manual evidence applied** — `tools/apply_manual_evidence.py` marks 4 OCR
   digit errors, 1 false positive and 2 duplicate occurrences on the inspected
   pages; 291 records stay `requires_further_processing`.
6. **Handwriting and printed-text benchmark** — real re-OCR of the six pages
   with RapidOCR, raw and 2× upscaled:
   `eval/HANDWRITING_OCR_BENCHMARK_2026-12-13.md`.
7. **Environment restored** — `.venv` with numpy, opencv-python-headless,
   PyMuPDF, rapidocr-onnxruntime. `tools/test_no_fabrication.py` ran and passed
   with four new rule groups (see section 3).
8. **Page classification updated** — `eval/page_classification.jsonl` keeps the
   2026-12-12 read-order columns and adds the 2026-12-13 values plus a
   revision field. Pages with numbering: 51 (was 26).
9. **Audit** — `eval/SOURCE_TO_OUTPUT_AUDIT_2026-12-13.md`, with
   `NOT ESTABLISHED` wherever no independent count exists.

## 2. Measured results

| Measure | Result |
|---|---|
| Printed worksheet numbering, stored OCR | 48/50 and 49/50, strict ascending order |
| Printed worksheet numbering, fresh OCR raw | 48/50 and 49/50 |
| Printed worksheet numbering, fresh OCR 2× | 48/50 and **50/50** |
| Handwritten numbering, stored OCR | 6/25, 3/18, 8/12, 4/11 |
| Handwritten numbering, fresh OCR (best variant) | 7/25, 4/18, 7/12, 4/11 |
| Unsupported numbers emitted, all runs | 0 |
| Candidates | 298, of which 0 verified |
| Printed CER / WER | 20.5 % / 24.0 % (unchanged, two-reference set) |
| Handwritten CER / WER | NOT ESTABLISHED |
| 4 % target | NOT MET |

## 3. Tests that ran

- `python3 tools/test_readorder_regression.py` → **0 of 6 pages failed**
  (all `PASS_WITH_RECORDED_GAP`; gaps listed per number with a reason).
- `python3 tools/test_no_fabrication.py` → **PASS**
  (249 + 298 candidates, 276 pages).

## 4. Not done, and why

- **Independent ground truth.** No independent reviewer is available. All
  ground truth in this session is a single-agent reading. Handwriting CER/WER
  stays NOT ESTABLISHED.
- **A handwriting model.** TrOCR or Kraken needs a large download and, for
  practical speed, a GPU. The sandbox has 2 vCPU and no GPU. The comparison
  was run with the engine that exists, and it fails on handwriting; that
  negative result is recorded.
- **Diagram labels, captions, table cells, formulas.** No new extraction was
  attempted this session; the status in `eval/DIAGRAM_RECOVERY_2026-12-12.md`
  therefore still holds. No placeholder report was written.
- **Verification of the 291 remaining candidates.** Each needs a page-by-page
  check against its image. This session fixed the pipeline and the evidence
  pipeline; it did not perform 291 manual checks, and it does not claim them.
- **Fine-tuning.** Not justified: there is no verified training data.

## 5. State after this session

- Branch `001` gains: `tools/reading_order.py`, `tools/test_readorder_regression.py`,
  `tools/benchmark_six_pages.py`, `tools/apply_manual_evidence.py`, updated
  `recovery_readorder.py`, `recovery_verify_addresses.py`,
  `recovery_questions.py`, `recovery_reocr_typed.py`, `test_no_fabrication.py`,
  the fixture, the results JSONs, the benchmark JSON, the 298-record manifest,
  and the reports listed above.
- Raw new OCR output: `archive_recovery/reeval_2026-12-13/ocr/` (12 files, two
  variants per page). This directory is outside the repository worktree and is
  not committed.
- One new SSH deploy key was created for the push, kept outside the
  repository; two orphaned deploy keys were removed. See
  `eval/ENVIRONMENT_AND_CREDENTIALS_2026-12-13.md`. No key or secret is in the
  repository.
