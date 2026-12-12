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

### Do not repeat

- Do not present the readiness score as a recovery rate. It orders the work.
- Do not call a page blank from the ink measure alone. Check the image first.
- Do not treat a native text layer with a header as proof that the page is
  typed. The content under a printed header strip can be handwriting.
