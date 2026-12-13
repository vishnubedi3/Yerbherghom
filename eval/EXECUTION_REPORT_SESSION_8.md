# Execution report, session 8 — 2026-12-13

Branch `001`, starting commit `57f598f`.

## Completed

1. **Checkpoint verified.** Branch, local head, remote head, `main`, worktree,
   both test suites and 49 JSON files re-checked from scratch. 298 candidates
   reconcile: 264 `PARTIALLY_VERIFIED` + 34 `OCR_CANDIDATE`, and the nine
   classifications sum to 298.
2. **Independent review method established.** The PDF text layer is an
   independent derivation for 368 pages (340 with at least 200 characters,
   772,758 characters). Text: `archive_recovery/reference_session8/textlayer/`.
3. **Ground truth expanded.** 8 new reference pages covering 7 document types,
   241 lines, all `SOURCE_DERIVED`, all lines machine-checked against the source.
   File: `eval/reference_index_session8.json`.
4. **Printed OCR measured at scale.** 40 pages × 3 resolutions × 4 variants.
   Best CER 12.1 % at 200 dpi; best WER 14.0 % at 300 dpi. Per-page results kept.
5. **Handwriting benchmarked honestly.** 12 source crops, TrOCR-small on CPU:
   CER 0.588, WER 0.75, digit recall 0.083, unsupported-token rate 0.61. Rejected.
6. **Candidate manifest rebuilt.** 298 records with original value, visible
   value, type, bbox, evidence, append-only correction history and reason.
   20 corrections preserved. 111 circular checks flagged, 0 promoted.
7. **Visual regions classified against source pages.** 87 regions: 1 confirmed
   diagram, 8 tables, 22 handwriting, 21 text, 20 photographs or screenshots,
   13 layout elements, 2 uncertain.
8. **All 771 pages accounted.** Ledger with explicit state, omissions, failure
   reason and next action. 771 = 112 image + 659 PDF; 95 unique PDFs, 101 files
   (six duplicates).
9. **Tests extended.** Five new check groups 14–19 and check 20 in
   `tools/test_no_fabrication.py`, plus a standalone validator with negative
   controls. Both suites pass.
10. **Reports written.** Ten reports, listed below.

## Measured results

| Item | Result |
| --- | --- |
| Six-page regression | 0 of 6 fail |
| Candidates reconciled | 298 of 298 |
| Candidates promoted | 0 |
| `INDEPENDENTLY_REVIEWED` | 0 |
| `VERIFIED_TRANSCRIPTION` | 0 |
| Reference pages (source-derived) | 8, 241 lines |
| Printed OCR pages tested | 40 at 150/200/300 dpi |
| Printed CER, best | 12.1 % (200 dpi, engine order) |
| Printed WER, best | 14.0 % (300 dpi) |
| Number recall, best | 49.5 % (200 dpi) |
| Handwriting CER / WER | 0.588 / 0.750 |
| Handwriting unsupported-token rate | 61.4 % |
| Visual regions classified | 87 of 87 |
| Confirmed diagrams | 1 |
| Confirmed tables | 8 |
| Page ledger rows | 771 |
| Pages with no source pixels | 0 |

## Attempted but unsuccessful

- 4 % CER/WER target: not reached.
- Reading-order repair on digital pages: doubled CER; not adopted.
- De-spacing: no gain; not adopted.
- Handwriting recognition: rejected on unsupported output.
- Independent promotion of candidates: circular for the only possible pages.

## Blocked

- Human second review: unavailable, so no `VERIFIED_TRANSCRIPTION`.
- Tissues page independent review: photograph with no text layer.
- Diagram labels and table cells: not legible or not extracted.

## Not attempted

Table cell relationships, formula structure, caption linking, preprocessing
variants, a second OCR engine, re-cutting the six wrong associations, text
extraction for the 495 unprocessed pages, new handwriting runtimes.

## New tools

| Tool | Purpose |
| --- | --- |
| `tools/build_source_references.py` | extract the PDF text layer as an independent reference |
| `tools/run_ocr_benchmark.py` | resumable render + OCR at several resolutions |
| `tools/score_ocr_benchmark.py` | CER/WER/number/missing-line metrics and variants |
| `tools/build_textlayer_references.py` | structured reference lines for six page types |
| `tools/build_candidate_manifest_session8.py` | reconciled candidate manifest |
| `tools/build_page_ledger_session8.py` | 771-page ledger and reconciliation |
| `tools/build_visual_review_sheets.py` | crop plus full page evidence sheets |
| `tools/classify_visual_regions_session8.py` | source-based region classification |
| `tools/handwriting_benchmark_session8.py` | CPU handwriting benchmark with unsupported-token rate |
| `tools/validate_verification_session8.py` | status rules and negative controls |

## Tests

| Command | Exit | Result |
| --- | --- | --- |
| `python tools/test_no_fabrication.py` | 0 | PASS (checks 1–20) |
| `python tools/test_readorder_regression.py` | 0 | 0 of 6 fail |
| `python tools/validate_verification_session8.py` | 0 | PASS, negative controls rejected |

## Reports

`EXECUTION_CHECKPOINT_SESSION_8.md`, `EXECUTION_REPORT_SESSION_8.md`,
`INDEPENDENT_TRANSCRIPTION_REVIEW_SESSION_8.md`, `GROUND_TRUTH_EXPANSION_SESSION_8.md`,
`PRINTED_OCR_EXPERIMENTS_SESSION_8.md`, `HANDWRITING_BENCHMARK_SESSION_8.md`,
`CANDIDATE_MANIFEST_AUDIT_SESSION_8.md`, `VISUAL_REGION_CLASSIFICATION_SESSION_8.md`,
`ARCHIVE_WIDE_PAGE_ACCOUNTING_SESSION_8.md`, `SESSION_8_FAILURES_AND_LIMITATIONS.md`.

## Changes to existing files

- `tools/test_no_fabrication.py`: checks 14–20.
- `eval/PROGRESS_LOG.md`: session 8 entry.
- No source archive file, no original OCR output and no earlier manifest was
  modified.
