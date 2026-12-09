# Source Recovery and OCR Status — Branch 001

**Status date:** 2026-12-09  
**Working branch:** `001`  
**Verified branch head before this report:** `7bd7f7a1d582c00c518be40780215f3c05fc2a95`  
**Acceptance status:** NOT PROVEN — the 96% OCR requirement has not been met.

## 1. Repository state

- Repository: `vishnubedi3/Yerbherghom` (private; authorized GitHub integration access confirmed).
- Branch `001` exists and points to the commit above.
- That commit's direct parent is the historically recorded `1b65d116a60493d5c4158e1af3b86650c7c6a415`.
- The recursive branch tree contains ten Grade 9 chapter directories and 1,812 `Question N.md` files.
- Two chapter trees contain explicit previous-year folders; the chapter-specific arrangement still requires a source-by-source completeness check.
- No repository modifications were made during the recovery and OCR experiments described here, other than this status report.
- No other branch was modified.

## 2. Original archive recovery

Both original ZIPs were found in the connected Google Drive account. Their Drive file IDs and metadata were checked before download. ZIP integrity tests passed.

| Archive | Size in bytes | Extracted entries | MD5 | SHA-256 |
|---|---:|---:|---|---|
| `WhatsApp Chat with Needed` | 286,251,899 | 186 | `35413168dbdcdbcf9dc5d94337789589` | `89496cc1f0dd93a2aa344fb4c5204e9dc640da5946c725093285cd4866d4d33e` |
| `Document from Needed 2` | 35,917,618 | 29 | `43d8a884ee2da07aa30fd229973e4b3e` | `096e901e93f41ed175ab7f4e049bff78dd6600ebc179e9aaa635e59e244a9e45` |

The combined extraction contained 215 entries: 101 PDFs, 112 JPEG photographs, and two WhatsApp text exports. Hash comparison found 95 unique PDF contents (six exact duplicate groups) and 104 unique photographs (eight exact duplicate pairs). The two archives must remain separate provenance roots even where their contents are byte-identical.

## 3. Extraction and source-integrity experiment

A temporary source inventory was built with file size, extension, relative path, MD5, SHA-256, and image/PDF metadata. The inventory and extracted outputs were held in the worker workspace rather than committed to durable storage. The experiment reported:

- 215 expected extracted source files.
- Zero missing extracted files.
- Zero source-file hash changes during processing.
- 101 PDFs containing 700 pages in total.
- 404 PDF pages with an extractable text layer.
- 296 scanned-page entries, representing 291 unique PDF-page keys because one five-page PDF is duplicated byte-for-byte in both archives.

A local Tesseract 5.x baseline run processed 104 unique photographs and 291 unique scanned PDF pages. It produced approximately 130,627 characters from photographs and 139,515 characters from scanned PDF pages. Two photographs and two scanned PDF pages returned empty text; no scanned-page timeouts were recorded.

These are extraction-volume and integrity observations, **not accuracy measurements**. The Tesseract text outputs, per-file inventory, and page-level OCR artifacts were also lost when the temporary worker sandbox reset. Their summary counts remain recorded here, but the raw results must be regenerated before audit, correction, or repository integration.

## 4. OCR candidate experiments

### Tesseract baseline

- English model, page segmentation mode 6.
- Original source photographs were read without writing to their paths.
- Scanned PDF pages were rendered to separate temporary images before OCR.
- The original source hashes remained unchanged in the recorded run.

### OCR.space connected service

A separate run processed all 104 unique photographs using the connected OCR.space service, English, engine 1, orientation detection, and scaled/compressed working copies.

- 104 requests completed.
- Zero request errors.
- One image returned empty text.
- Approximately 156,445 characters were returned.
- Mean reported processing time was approximately 927 ms.
- Source-image hash mismatches: zero.

The raw output from this cloud run was held in a temporary worker workspace and was lost when that worker was reset. It must be rerun before its transcription can be integrated or audited.

### Resource-limited model attempt

The repository's RapidOCR-based pipeline was invoked against a source image in an isolated environment. The worker was terminated during model initialization/inference under the available resource limits. This is an environment/resource failure, not evidence of model accuracy.

## 5. Ground-truth audit

The existing 12-image reference set is not acceptable as independent ground truth.

A visual inspection of `IMG-20260725-WA0013.jpg` showed a photographed examination page containing questions. Its provisional reference text instead represented an answer-key-like sequence. The reference therefore does not faithfully transcribe that image.

For the 12 provisional references, OCR.space diagnostic calculations produced aggregate CER of approximately 85.16% and WER of approximately 94.49% (error rates, not accuracies). These values are **not valid benchmark results** because the references are unverified and at least one is demonstrably mismatched. Individual provisional scores above 100% also occur when the reference is shorter than the actual page transcription.

The 29.55% historical figure is not independently validated by this experiment. Neither it nor the provisional OCR.space scores may be used to claim acceptance.

## 6. Evaluation and script safety checks

The exact branch-`001` versions of these files were retrieved into an isolated validation snapshot:

- `tools/segmented_ocr.py`
- `tools/test_segmented_ocr.py`
- `eval/make_gt.py`
- `eval/evaluate.py`
- `eval/evaluate_indra.py`

Observed results:

- 11 structural OCR unit tests passed after correcting an OpenCV headless dependency mismatch in the isolated environment.
- Python compilation passed for the retrieved OCR and evaluation scripts.
- `make_gt.py` created a `.txt` draft under `eval/reference_drafts/`; it did not create or overwrite an image path.
- The default evaluation command correctly refused to treat unverified references as ground truth.

No claim is made that the 96% requirement has been demonstrated.

## 7. Preliminary source classification

An evidence-limited classification of extracted PDF samples assigned content across the existing chapter taxonomy. Seventeen of 101 PDFs remained supplementary/unclear. For photographs, 26 of 104 remained supplementary/unclear. This classification was generated from partial OCR samples and is only a triage aid; it is not a verified source-to-chapter reconciliation.

The recovered material includes content apparently relevant to the ten chapter areas, but completeness, authenticity, question numbering, answer fidelity, and previous-year status have not yet been reconciled against the full originals and repository files.

## 8. Required next work

1. Re-fetch both archives into durable storage and persist extraction/OCR artifacts outside transient worker memory.
2. Rebuild the complete per-file source inventory and provenance manifest.
3. Inspect every low-confidence or empty OCR item against its original page.
4. Construct independently transcribed and reviewed ground truth from a representative stratified sample.
5. Repair mismatched provisional references; retain all raw OCR separately.
6. Evaluate Tesseract and OCR.space on the same verified references with documented Unicode, whitespace, punctuation, formula, and tokenization rules.
7. Reconcile every original document and question against the ten chapter folders and their chapter-specific previous-year folders.
8. Verify the origin of the previously self-supplied 100-question set before any removal action.
9. Integrate only source-backed, reviewed material. Keep reconstructed or uncertain content explicitly labelled.
10. Continue all repository changes on branch `001`. No branch expansion is authorized by this report.

## 9. Acceptance decision

**NOT ACCEPTED.** No independently verified, representative evaluation demonstrates 96% OCR accuracy. The current benchmark references are unreliable, and the source-to-repository reconciliation remains incomplete. Branch `001` remains the exclusive working branch.
