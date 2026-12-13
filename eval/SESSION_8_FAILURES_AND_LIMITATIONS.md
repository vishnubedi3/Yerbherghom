# Session 8 failures and limitations — 2026-12-13

This file lists what did not work, what stayed blocked and what was not tried.
None of it is hidden inside an average.

## Blocked by unavailable resources

| Item | Why | Effect |
| --- | --- | --- |
| Human second reviewer | no person is available in this environment | `VERIFIED_TRANSCRIPTION` stays at 0 for the whole project |
| Tissues independent review | the page is a photograph with no text layer | Tissues reference stays `SINGLE_REVIEWER_REFERENCE` |
| Independent check of 111 candidates | their pages' stored text is the PDF text layer, so the comparison is circular | no candidate promoted |
| Handwritten reference page | only one reader exists | handwriting score is against a single reading |
| Diagram label reading | labels too small in the available crop | labels stay unresolved |

## Attempted and unsuccessful

| Attempt | Result |
| --- | --- |
| Reach 4 % CER on printed pages | best is 12.1 % CER at 200 dpi (best WER 14.0 % at 300 dpi) |
| Improve accuracy with column-aware reading order | CER rose from 12.1 % to 24.1 %; the rule must not be applied to pages whose engine order is already correct |
| Improve accuracy by de-spacing | CER 0.2413 → 0.2424; merged tokens 3.15 → 3.04 per 1000; not adopted |
| Use TrOCR-small for handwriting | CER 0.5875, WER 0.75, digit recall 0.08, unsupported-token rate 0.61; rejected |
| Recover the six wrong-association candidates with a fresh line cut | not done; they keep `OCR_CANDIDATE` |
| Confirm figures from detector output | 1 confirmed diagram out of 67 regions; the detector finds ink, not figures |

## Numbers that must not be quoted out of context

- **12.1 % CER** is a mean over 40 digitally created PDF pages. It is not the
  accuracy on the photographed worksheets, which are much harder.
- **15 % WER** here and **78 % WER** in session 7 are both true; they measure
  different documents. The difference is word spacing in the source OCR.
- **47 % CER on figure pages** is inflated by reference mismatch: the text layer
  of a figure page is a set of short labels, not body text.
- **0 promoted candidates** is not a failure of the manifest; it is the correct
  result when no independent evidence exists.

## Not attempted

- Cell-level table extraction and row/column relationships.
- Formula structure recovery and symbol disambiguation.
- Caption-to-figure linkage.
- Diagram label transcription.
- Preprocessing variants (binarisation, deskew, contrast) on printed pages.
- A second OCR engine on the benchmark pages.
- Re-cutting the six wrong associations and re-detecting the 14 misread numbers.
- Extracting text for the 495 pages without an extraction record.
- Installing a new handwriting runtime (PP-OCRv6, wormocr, Indra) — cost without
  a verified reference set.

## Process failures found and corrected

| Failure | Correction |
| --- | --- |
| First ledger pass marked 68 image pages `SOURCE_UNAVAILABLE` | files were in `ocr-work/src/needed1`; matched by sha256 and name; final count 0 |
| First candidate pass promoted 108 records using a text-layer "exact match" | the stored text was that same layer; circularity flag added; promotions removed |
| First visual pass classified the atom diagram as a page margin | the crop is the diagram; corrected after reading the focused sheet |

## Standing limitations

- One reviewer for all visual and reference reading.
- No human ground truth for any photographed page.
- CPU only, 4 cores, 8 GB RAM; no model fine-tuning is allowed before verified
  handwritten transcripts exist.
- The archive is the authority. OCR remains a measuring instrument, not a source.
