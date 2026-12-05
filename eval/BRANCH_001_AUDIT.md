# Branch 001 OCR audit

**Audit date:** 2026-12-05  
**Branch:** `001`  
**Audited head:** `1b65d116a60493d5c4158e1af3b86650c7c6a415`

## Executive result

The 96% character-accuracy and 96% word-accuracy requirement is **not met**. No current OCR result is eligible for acceptance. The available metrics are diagnostic only because the reference set has not been independently verified against the original source pixels.

## Source and reference integrity

- The GitHub tree contains 12 files under `eval/ground_truth/` with `.jpg` suffixes.
- All 12 blobs were fetched and decoded. Every one is UTF-8 text, none has JPEG magic bytes. These are legacy reference transcriptions, not photographs.
- The original source images are expected in the ignored extraction directories `archives/needed1/` and `archives/needed2/`. Those image files are not present as tracked blobs in the audited branch tree.
- The Drive search found `Document from Needed 2` (35,917,618 bytes) and `WhatsApp Chat with Needed` (286,251,899 bytes). Their contents have not yet been restored into this processing workspace.
- The reference text is not gold-standard data: one table reference contains two `[unreadable]` placeholders; the bromine sample reference ends mid-sentence; and two reference files contain identical text. The duplicate text may reflect duplicate source pages, but that has not been confirmed against the photographs.

## Existing OCR results

`eval/all_results.json` contains the **current segmented/RapidOCR system** results: 14 rows representing 12 unique image names, with two archive-copy repeats.

| Current segmented system | Best reported result | Required | Status |
|---|---:|---:|---|
| Character accuracy (100 − CER) | 29.55% | ≥96% | Fail |
| Word accuracy (100 − WER) | 15.56% | ≥96% | Fail |

That result set includes CER as high as 989.22% and WER as high as 532.38%. These are error rates, not accuracy scores. Values above 100% can occur when OCR output is much longer than the reference.

The separate Indra OCR table in `eval/EVALUATION_REPORT.md` reports a best single-image character accuracy of **92.26%** (CER 7.74%) and a combined CER of 105.93%. Indra therefore also fails the 96% character threshold, even on its best image. The committed `eval/indra_output/` contains only six text transcripts and seven line-JSON files, so the full 12-image Indra run cannot be reproduced from committed outputs alone.

The segmented OCR experiment log separately records that its synthetic structural tests passed, but the degraded sample still produced garbage on several lines. Engine confidence and character volume were explicitly not validated as accuracy.

## Evaluation contract

A method passes only when all of the following hold:

1. Every reference used for acceptance is independently checked against its original source image or PDF page.
2. Character accuracy is at least 96% (CER ≤4%) on every mandatory item.
3. Word accuracy is at least 96% (WER ≤4%) on every mandatory item.
4. The same CER and WER limits hold for each archive aggregate and the combined aggregate.
5. Source, page/image identity, preprocessing, engine version, settings, and raw outputs are preserved so the run can be reproduced.

Engine confidence is not an accuracy score. Subject-matter plausibility must never be used to silently fill unreadable words. Uncertain spans remain marked for review.

## Candidate OCR systems for the next controlled test

These are research candidates only; neither has been tested on the user's archive in this audit.

- **PaddleOCR-VL-1.8:** the 2026-12-04 release reports 97.44 on OmniDocBench v1.6, 94.67 on Real5-OmniDocBench, 91.02 on MDPBench, and 91.18 on Wild-OmniDocBench. Its reported four-benchmark mean is 93.58, so the published results do not establish a universal 96% result on degraded real pages. Sources: https://huggingface.co/blog/PaddlePaddle/paddleocr-vl-18-higher-accuracy-faster-inference-b and https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- **GLM-OCR:** its official model card reports 94.62 on OmniDocBench v1.5 and recommends its layout-aware SDK pipeline for document parsing. It is a second candidate, not a guaranteed threshold solution. Sources: https://github.com/zai-org/GLM-OCR and https://huggingface.co/zai-org/GLM-OCR

Published benchmark scores use different datasets and scoring protocols. They cannot replace a local, source-verified evaluation.

## Prepared engineering corrections

A tested patch has been prepared in the processing workspace, but has not been committed:

- Move diagnostic reference drafts to `eval/reference_drafts/` with explicit `.txt` extensions; leave the legacy files untouched.
- Mark the references `provisional_unverified` in a manifest and block acceptance scoring by default.
- Make repository paths relative to the script location rather than a previous worker's absolute workspace path.
- Make the Indra runner enumerate source names from the manifest and search the archive extraction directories, rather than treating the legacy text files as images.
- Calculate CER and WER separately and enforce the 4% maximum error threshold per item and per archive/combined aggregate.
- Add README notes explaining the legacy `.jpg`-named files are text, not source images.

Synthetic validation passed: all four scripts compile; 12 provisional drafts are generated without modifying the legacy files; evaluators block by default; diagnostic opt-in works; and even perfect synthetic OCR scores remain `BLOCKED_UNVERIFIED_REFERENCES`.

## Remaining blockers

1. Restore the two original archives into the current processing workspace and verify their ZIP integrity and extracted inventory.
2. Reconcile every selected photograph/PDF page with its source archive and remove duplicate or ambiguous test identities.
3. Independently verify the reference transcriptions, including the unreadable and truncated spans.
4. Run the same controlled image/PDF test set through the candidate engines and compare per-item CER/WER.
5. Do not promote any transcript to the question repository until it meets the threshold or has been manually corrected against the source.

**Current disposition:** OCR method not accepted; no claim of 96% accuracy is made.
