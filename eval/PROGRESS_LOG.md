# Durable progress log — branch `001`

A later session can resume from here. Each entry states what was done, where the
output lives, and what remains.

## 2026-12-11 — session 1

### Done and persisted

1. **Archives re-downloaded and verified.** Both ZIPs match the recorded
   SHA-256 and size. ZIP integrity tests pass.
   `tools/archive_manifest.py` reproduces the inventory: 215 entries
   (101 PDF, 112 JPEG, 2 text), 201 unique contents, 14 duplicate groups,
   95 unique PDFs, 104 unique photographs.
2. **PDF page classification.** `tools/pdf_page_analysis.py`: 659 pages,
   368 with a native text layer, 291 scanned.
3. **Full OCR pass.** `tools/ocr_batch.py`, RapidOCR CPU, 300 dpi:
   395 of 395 items processed, 0 empty, 0 errors.
   Scanned pages 147,031 chars; photographs 114,355 chars.
4. **Verified reference set.** Two images transcribed by reading the pixels:
   `eval/VERIFIED_GROUND_TRUTH/`. Measured CER/WER: printed page 20.5 % /
   24.0 %; handwritten page 63.4 % / 88.5 %.
5. **Preprocessing experiment.** 2× upscaling, sharpening and CLAHE all made
   the printed page worse (CER 18.4 % raw → 24–28 %). Default stays raw.
6. **Branch reconciliation.** The 120 source-backed question files and 13
   source figures that existed only on `main` were reproduced on `001`.
   `001` now holds 1,932 question files, equal to `main`, and keeps its own
   OCR engineering and `Work, Energy and Simple Machines/README.md`.
7. **Acceptance:** NOT MET. See `eval/OCR_ARCHIVE_REPORT_2026-12-11.md`.

### Open work

- Build a larger verified reference set (target: ≥ 30 stratified items across
  printed, scanned, rotated, low-contrast, table and multi-column pages). Two
  items cannot support an archive-level claim.
- Evaluate a stronger engine. PaddleOCR-VL or GLM-OCR need a GPU and several GB
  of weights; this runner has 2 vCPU / 4 GB. Do not quote their published
  scores as evidence.
- Reading-order handling for two-column spreads: match OCR lines to text-layer
  blocks before computing CER on native pages.
- Complete the archive-to-question reconciliation. 43.3 % of questions pass a
  50 % shingle test; the rest are mostly on photographed sheets.
- Look for evidence before adding "Previous Year Chapter" folders to the eight
  chapters that lack one.

### Do not repeat

- Do not use the legacy `eval/ground_truth/*.jpg` files as references. They are
  text files, and at least one is mismatched with its image.
- Do not treat engine confidence as accuracy.
- Do not force upscaling or thresholding on by default.

## 2026-12-12 — session 2: exhaustive recovery

### Done and persisted

1. **Inventory and audit.** 215 source entries, 659 PDF pages, 104 unique
   photographs. All 771 page records have text or a recorded reason. See
   `eval/RECOVERY_STATUS_2026-12-12.md`.
2. **Content candidates.** 2,664 questions, 723 sub-questions, 593 equation
   lines, 101 assignments, 1,919 visual records, 74 tables with cells and
   Markdown. All unverified, all with provenance.
3. **Unresolved queue.** 276 pages could not be segmented: 171 text not
   interpretable, 105 rules did not match. Each has a preserved page image.
4. **Triage.** `tools/recovery_triage.py` measures each preserved image (ink,
   contrast, sharpness, pixel size) and ranks the 276. Result: 53 typed, 223
   handwritten or degraded. See `eval/UNRESOLVED_TRIAGE_2026-12-12.md`.
5. **Finding.** 30 pages hold a text layer with only a header such as
   "MOTION PHYSICS CLASS 9". The content below the header is not in the text
   layer.
6. **300 dpi re-OCR of the 32 typed pages.** `tools/recovery_reocr_typed.py`,
   RapidOCR 1.4.4 on CPU, 152.9 s for 32 pages. Result: text grew on 28 pages,
   5 pages matched a question rule, 0 real questions. All 11 matches are graph
   ticks, sums or numbered notes. 30 of the 32 pages are handwritten notes
   under a printed header strip. Page split corrected to 23 typed / 253
   handwritten. See `eval/RECOVERY_REOCR_2026-12-12.md`.
7. **Environment.** RapidOCR installed again. `opencv-python` had to be
   replaced with `opencv-python-headless`, because the GUI build needs
   `libxcb.so.1`, which this sandbox does not have.
8. **Acceptance:** NOT MET. CER 20.5 % printed and 63.4 % handwritten remain
   the measured numbers.

### Open work

- 211 pages still need a handwriting model or a person (181 + the 30 moved from
  typed).
- Read the 12 typed pages that only need a check against their stored text.
- Test the contrast recommendation on the 39 faint pages. RapidOCR is installed
  again; this test was not run.
- Diagram labels and captions are still not recovered.

## 2026-12-12 — session 3: reading order and faint-page test

### Done and persisted

1. **Column-aware reading order.** `tools/recovery_readorder.py` rebuilds line
   order from stored OCR boxes: cluster into columns, pair each bare number box
   with the nearest text box at the same height, then apply the same question
   rules. Pages with no OCR boxes use their native text layer line boxes
   instead (47 pages). Result on the 276 open pages: 26 pages now yield 249
   numbered addresses (0 before), 137 from OCR and 112 from native text.
   See `eval/RECOVERY_READORDER_2026-12-12.md`.
2. **Real recovery, not a count.** `cell mcq.pdf`, `cell mcqs .pdf` and
   `is matter around us pure .pdf` are printed worksheets that now read in
   order (for example 17 numbered questions with no gap on the last one). The
   tissues worksheet `IMG-20260924-WA0038.jpg` is a printed 50-question paper
   and now yields 43 numbered lines, numbers 3-50.
3. **Faint-page preprocessing benchmark, negative result.**
   `tools/recovery_faint_boost.py` rendered the 39 faint pages at 300 dpi and
   ran six variants (raw, clahe, unsharp, otsu, sauvola, deskew+clahe): 234
   runs, 0 errors, 1227 s. Mean characters per page: raw 332, clahe and
   deskew+clahe 334, unsharp 329, sauvola 319, otsu 290. Only 14 pages gained
   text over raw, and the biggest gains are on handwriting. Three pages gave a
   numbered run of 5 or more (`cell mcqs .pdf` p2-p4), and those were already
   recovered from the text layer. **Contrast enhancement is withdrawn as the
   fix for the faint pages.** See section 5c of
   `eval/RECOVERY_STATUS_2026-12-12.md`.
4. **The 12 `manual_question_check` pages are classified.**
   `eval/MANUAL_PAGE_CHECKS_2026-12-12.md`: 2 printed worksheets, 4 printed
   prose pages, 1 screenshot, 6 handwritten notebook pages. One page
   (`N1-img-2643cc5737f6`) holds printed question 14 with parts (a)-(f); that
   text is transcribed from the image and is a reference draft, not gold truth.
   The triage had called `N1-pdf-cdbdacd99769-p001` typed; it is handwriting.

### Open work

- 250 of the 276 open pages still yield no numbering. Most are handwritten.
- Every new address is unverified engine or text-layer text. A reader must
  compare them with the page before they enter a chapter folder.
- Five numbers are missing inside the tissues worksheet run (3-50) and one in
  `IMG-20260924-WA0001.jpg`. Neither gap is explained yet.
- The 249 read-order addresses are not yet merged into the candidate question
  list, and none are placed in a chapter folder.

### Do not repeat

- Do not run the question rules on flat OCR text and call a page empty. Rebuild
  column order first; that alone recovered 249 addresses.
- Do not present the readiness score as a recovery rate. It orders the work.
- Do not call a page blank from the ink measure alone. Check the image first.
- Do not treat a native text layer with a header as proof that the page is
  typed. The content under a printed header strip can be handwriting.

## 2026-12-12 — session 4: verified addresses, page classification, research, tests

### Done and persisted

1. **Checkpoint verified.** Branch `001` at `35d748d`, `main` at `172c072`,
   worktree clean. All six previously pushed files present with matching blob
   hashes. See `eval/CHECKPOINT_REPORT_2026-12-12.md`.
2. **249 candidate addresses re-derived with provenance.**
   `tools/recovery_verify_addresses.py` rebuilds reading order with bounding
   boxes and writes `eval/verified_question_addresses.jsonl` (249 records).
   Every record keeps `verification_status = OCR_CANDIDATE`; none promoted
   to `VERIFIED_TRANSCRIPTION`. Report:
   `eval/VERIFIED_QUESTION_ADDRESSES_2026-12-12.md`.
3. **Page-level classification for all 276 open pages.**
   `archive_recovery/unresolved/page_classification.jsonl` (276 rows) and
   `eval/page_classification.jsonl`. Counts: printed_worksheet 15,
   handwritten_notebook 6, printed_prose 1, printed_prose_with_diagram 2,
   screenshot 1, faint_page 35, printed_header_over_handwriting 32,
   fragment_or_crop 5, photo_needs_preprocess 3, poor_source 3, near_blank 1,
   handwritten_or_degraded 172.
4. **Handwriting OCR research.** Report:
   `eval/HANDWRITING_OCR_RESEARCH_2026-12-12.md`. Systems investigated:
   TrOCR, PaddleOCR PP-OCRv5, Kraken, Calamari, EasyOCR, Tesseract,
   formula-specific models. PaddlePaddle 3.3.1 + PaddleOCR 3.8.0 installed;
   inference blocked by oneDNN/PIR runtime error. No benchmark numbers
   reported. Accuracy remains NOT ESTABLISHED.
5. **Diagram/table/math recovery report.**
   `eval/DIAGRAM_RECOVERY_2026-12-12.md`: 1,919 visual elements (all
   unclassified, unverified), 74 tables (unverified), 593 equation lines
   (unverified). Labels, captions and verified cells not yet recovered.
6. **No-fabrication validation tests.**
   `tools/test_no_fabrication.py` passes: 249 addresses, 276 pages, all
   candidates remain OCR_CANDIDATE, no false verified claims.
7. **Independent audit.** `recovery_audit.py` re-run; coverage at 100% for
   files, PDF pages, photographs, visual records, question provenance,
   assignment records. 276 open findings (tracked gaps).

### Open work

- 250 pages still yield no numbering; most are handwritten.
- 249 candidate addresses unverified.
- 5 + 1 + 1 + 1 missing numbers unexplained.
- Diagram labels, captions, verified tables and formulas not recovered.
- Handwriting OCR not yet run successfully.
- Ground truth: only 2 verified references exist; target 4% CER/WER not met.

### Do not repeat

- Do not install opencv-contrib-python (GUI build needs libGL.so.1); use
  opencv-python-headless.
- Do not run `paddleocr` expecting success on this CPU without resolving
  the oneDNN/PIR error first.
- Do not promote any OCR_CANDIDATE to VERIFIED_TRANSCRIPTION without
  evidence.

## 2026-12-13 — session 5: suspicious candidates and missing numbers resolved

### Done and persisted

1. **Six suspicious pages inspected against their images.** Report:
   `eval/SUSPICIOUS_CANDIDATES_RESOLUTION_2026-12-13.md`. Evidence rows:
   `eval/manual_observations_2026-12-13.jsonl` (6 records).
2. **Missing numbers are a tool gap, not missing content.** The two printed
   worksheets `N1-img-83951dd0e1ab` (Tissues) and `N1-img-fabc195210a0`
   (Journey of an Atom) both show all numbers 1-50 in order. The pairing tool
   missed 4, 5, 16, 46, 47 on the first page and 29 on the second. Section
   dividers and wrapped text lines break the pairing.
3. **The four handwriting candidates are OCR digit errors.** `N1-img-d179bd51bc05`
   holds 1-25, so 94/95/99/8 are misreads. `N1-img-3db5f48395a5` holds Q1-Q18,
   so the `0` is a false detection. `N1-img-e7121d2dae5e` holds 1-12, and the
   duplicate 2 is the subpart label 8.(ii). `N1-img-1dcbb0274019` holds 1-11,
   and only 5, 6, 7, 1 were detected.
4. **Status unchanged.** All 249 addresses stay `OCR_CANDIDATE`. No candidate
   promoted. No number fabricated to fill a gap.

### Open work

- The pairing rule under-counts these six pages. A future run should add the
  missed numbers (4, 5, 16, 29, 46, 47, and the handwriting items) with real
  text, not placeholders.
- 250 pages still yield no numbering; most are handwritten.
- Handwriting OCR still not established.

### Do not repeat

- Do not report a missing number as missing content before opening the image.
  On all six checked pages the numbering was complete.

## 2026-12-13 — session 6: regression suite, detector fix, benchmark, audit

### Done and persisted

1. **Checkpoint verified.** `001` local and remote both at `de31262`; `main` at
   `172c072`; the four reported files present; six valid JSONL records. See
   `eval/EXECUTION_CHECKPOINT_2026-12-13.md`.
2. **Six-page regression suite.** Fixture
   `eval/fixtures/readorder_regression_2026-12-13.json`; runner
   `tools/test_readorder_regression.py`; results
   `eval/readorder_regression_results_2026-12-13.json`. The runner drives the
   real pipeline over stored OCR boxes and checks precision, order, recall and
   pairing. 0 of 6 pages fail; every recall gap is named with its reason.
3. **Reading-order fix, with measured effect.** New shared module
   `tools/reading_order.py`. Printed worksheets: 43/50 and 48/50 became 48/50
   and 49/50, in strict ascending order (both reversed at the section boundary
   before). Across the 276 open pages: 249 addresses on 26 pages became 298
   addresses on 51 pages, on the same stored OCR. `rules_for`/`usability`
   moved to `recovery_questions.py`; both read-order tools import one
   implementation.
4. **298-candidate manifest with evidence fields.**
   `eval/verified_question_addresses_2026-12-13.jsonl`. All stay
   `OCR_CANDIDATE`. 4 OCR digit errors, 1 false positive, 2 duplicate
   occurrences on the inspected pages; 291 `requires_further_processing`.
5. **Handwriting benchmark, real run.** `tools/benchmark_six_pages.py` on the
   six preserved images, raw and 2× upscaled. Micro recall 0.681 raw, 0.645
   upscaled; 0 unsupported numbers. Printed 48/50 and 49/50 raw; the Journey
   page reaches 50/50 upscaled. Handwriting stays at 0.08-0.50; CER/WER NOT
   ESTABLISHED. See `eval/HANDWRITING_OCR_BENCHMARK_2026-12-13.md`.
6. **No-fabrication tests extended and run.** Fixture/results agreement, new
   classification vocabulary, per-record evidence for non-default
   classifications, and "a recorded gap must have a reason" are now enforced.
   `python3 tools/test_no_fabrication.py` passes.
7. **Page classification refreshed** with the new read-order counts; old
   values kept as `readorder_questions_2026_12_12`.
8. **Audit.** `eval/SOURCE_TO_OUTPUT_AUDIT_2026-12-13.md`, with
   `NOT ESTABLISHED` for every count that has no independent basis.

### Open work

- 291 candidates still need a page check. 0 verified transcriptions exist.
- Handwriting needs a handwriting-specific model; a printed-text engine cannot
  read it. Numbers 1, 4 (Tissues) and 1 (Journey) are absent from the OCR
  output and stay unresolved.
- Diagram labels, captions, table cells and formulas are unchanged since
  `eval/DIAGRAM_RECOVERY_2026-12-12.md`. No new extraction was run.
- 4 % CER/WER target not met; handwriting accuracy NOT ESTABLISHED.

### Do not repeat

- Do not judge a two-column worksheet column-by-column: it reads in horizontal
  bands, left to right. Both printed pages reversed at 45 -> 6 before this fix.
- Do not apply 2× upscaling to handwriting. It helped one printed page and
  made three handwritten pages worse.
- Do not compare number strings to decide which box was paired; compare box
  identity. Two boxes can hold the same text.

## Session 7 — 2026-12-13

Branch `001`, from `3c14532`.

### Done

1. **Checkpoint re-checked.** Branch, local head, remote `001`, remote `main`,
   worktree, both test suites, manifest arithmetic (291+4+2+1=298) and the 12 raw
   OCR files. All match. See `eval/EXECUTION_CHECKPOINT_2026-12-13_SESSION_7.md`.
2. **All 298 candidates checked against the source page.** Crops were cut at the
   recorded bbox, laid on 15 numbered contact sheets and read. 137 PDF-page
   candidates needed their page rendered from the original PDF first. Result:
   264 `PARTIALLY_VERIFIED`, 34 still `OCR_CANDIDATE`, 0 verified. 14 digit
   errors, 6 wrong associations, 3 table numbers, 7 numeric working lines, 1
   heading, 1 page number, 6 subquestions. See
   `eval/CANDIDATE_VERIFICATION_SESSION_7.md`.
3. **Three missing numbers recovered.** Tissues 1 and 4 and Journey 1 appear in
   column-cropped 2x line re-OCR as `1. What is a tissue?`,
   `4. Name the three types of meristematic tissues` and `1. What is an atom?`.
   Method and bboxes: `eval/MISSING_NUMBER_RECOVERY_SESSION_7.md`.
4. **Two TrOCR models deployed on CPU and measured.** Small model: 0.76-1.61 s
   per line, number recall 0.00-0.16, CER 0.916 on the printed reference page.
   Base model: 9.3 s per line, recall 0.04. Both invent fluent text on some
   lines. Handwriting CER/WER stays `NOT ESTABLISHED`. See
   `eval/HANDWRITING_MODEL_RESEARCH_SESSION_7.md` and
   `eval/HANDWRITING_MODEL_BENCHMARK_SESSION_7.md`.
5. **First reference transcription.** All 50 questions of the Tissues page, read
   from the page image: `eval/ground_truth/tissues_N1-img-83951dd0e1ab.jsonl`.
   Measured on it: stored OCR CER 60.8 %, read-order text CER 12.4 % (WER 78.1 %),
   TrOCR-small 91.6 %. 4 % target not met.
6. **Visual extraction started.** 67 ink regions with crops and label text,
   15 table regions, 5 caption candidates, 63 formula pattern matches. Honest
   result: the region detector finds page areas, not figures. See
   `eval/DIAGRAM_INVENTORY_SESSION_7.md` and the table/caption/formula reports.
7. **Page accounting.** 276 pages: 31 `PARTIALLY_RECOVERED`, 20 `OCR_CANDIDATE`,
   225 `CLASSIFIED`, 0 `VERIFIED`.
8. **Tests extended** with checks 10-13 (session 7 manifest, reference
   transcription, visual manifests and crop files, page accounting). Both suites
   pass.

### Open work

- 34 candidates need a second look: 14 digit errors need the correct number
  re-detected, 6 associations need a new line cut, 2 are uncertain.
- Handwriting is not solved: no usable model on these photographs.
- Diagram, table, caption and formula work is at the candidate stage only.
- 495 inventory pages have no recovery record.
- 4 % CER/WER target not met.

### Do not repeat

- Do not treat a large ink block as a diagram. On these photos it is usually a
  page edge, a header or dense text.
- Do not use TrOCR output as recovered text. It invents fluent sentences.
- Do not judge a candidate by its recorded bbox alone: six bboxes point at the
  wrong line.
- Do not edit the six-page fixture to remove the Tissues 1/4 and Journey 1 gaps;
  they are real detector gaps and now have a recovery path beside them.

## Session 8 — 2026-12-13

### Done

- Verified the session 7 checkpoint: `001` local and remote at `57f598f`,
  `main` at `172c072`, worktree clean apart from `.chunks/` and `eval/.parts/`.
- Found an independent derivation for printed pages: the PDF text layer.
  368 pages have one; 340 have at least 200 characters.
- Expanded references to 8 pages and 241 lines across 7 document types. Every
  line is checked to exist in its source text layer.
- Measured printed OCR on 40 pages at 150, 200 and 300 dpi with four variants.
  Best CER 12.1 % at 200 dpi; best WER 14.0 % at 300 dpi.
- Benchmarked TrOCR-small on 12 handwritten lines: CER 0.588, WER 0.75,
  unsupported-token rate 0.61. Rejected.
- Rebuilt the candidate manifest with correction history. 0 promoted; 111
  records flagged as circular because their stored text is the text layer.
- Classified all 87 visual regions against their source pages: 1 confirmed
  diagram, 8 tables, 22 handwriting, 21 text, 20 photos, 13 layout, 2 uncertain.
- Built a ledger for all 771 pages: 708 PROCESSED, 31 PARTIALLY_RECOVERED,
  24 REVIEW_REQUIRED, 8 NOT_PROCESSED.
- Added checks 14–20 to the no-fabrication suite and a standalone validator with
  negative controls. Both suites pass.

### Open work

- No human second reviewer: `VERIFIED_TRANSCRIPTION` remains 0.
- 34 candidates still `OCR_CANDIDATE`; 6 need a fresh line cut.
- 495 pages have text but no extraction record.
- Diagram labels, table cells and formula structure are not extracted.
- 4 % CER/WER target not met.

### Do not repeat

- Do not compare a candidate with the text layer of a page whose stored text is
  that same layer. It is circular and was caught and reverted this session.
- Do not apply column-aware reading order to digital pages. It doubled CER on
  the 200 dpi benchmark.
- Do not mark 68 image pages missing before checking `ocr-work/src/needed1`.
- Do not quote 12.1 % CER as the accuracy on the photographed worksheets.
