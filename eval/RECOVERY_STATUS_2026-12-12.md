# Exhaustive recovery status — 2026-12-12

**Branch:** `001`. **Target:** every accessible source file, page, question,
diagram, table and formula accounted for.

**State: inventory complete, transcription incomplete.** All 215 source
entries, 659 PDF pages and 104 unique photographs are inventoried, opened and
recorded. 276 pages could not be segmented into questions and are listed as
unresolved with a preserved page image. Nothing is claimed as recovered unless
it has a source record.

## 1. Sources (recounted from the ZIPs, not from notes)

| Measure | Value |
|---|---:|
| Archive A entries (`needed1.zip`) | 186 |
| Archive B entries (`needed2.zip`) | 29 |
| Total entries | 215 |
| Unique PDF contents | 95 |
| PDF pages | 659 |
| Unique photographs | 104 |
| Duplicate photographs (second name, same content) | 8 |
| WhatsApp text exports | 2 |

Hashes and ZIP integrity tests still pass. No nested archive, unusual
extension or extra attachment was found: the two archives contain PDF, JPEG
and TXT entries only.

## 2. Page-level records

| Measure | Value |
|---|---:|
| Page records (659 PDF pages + 104 photos + 8 duplicate records) | 771 |
| Records with stored text | 763 |
| Records without text | 8 (duplicate photograph records) |
| Pages with embedded images | 692 |
| Pages with at least one preserved visual record | 692 (100 %) |

Every page has a text file at `pages/text/<page_id>.txt` and a source pointer
(archive, file, page, SHA-256).

## 3. Content candidates (rule based, unverified)

| Measure | Value |
|---|---:|
| Question candidates | 2,664 |
| Sub-question candidates | 723 |
| Equation or formula line candidates | 593 |
| Assignment records (one per PDF) | 101 |
| Visual element records | 1,919 |
| - embedded images extracted | 1,789 |
| - rendered page crops (inline or nested images) | 130 |
| Table records (native-text pages) | 74 |
| Tables with extracted cells and Markdown | 74 |
| Attachment names parsed from the chat exports | 2 exports |

A candidate is an address, not a transcription. Each one keeps its page,
line index and rule that found it, and is marked `unverified`.

## 4. Independent audit

The auditor re-reads the ZIPs, re-opens every PDF and recounts pages. It does
not trust the manifests.

| Coverage measure | Percent |
|---|---:|
| Source files inventoried | 100.0 |
| PDF pages recorded | 100.0 |
| Photographs recorded | 100.0 |
| Pages carrying images with a preserved visual record | 100.0 |
| Question candidates with page provenance | 100.0 |
| PDFs with an assignment record | 100.0 |
| Text pages that yield a question candidate | 63.8 |

## 5. Unresolved, with evidence

| Group | Pages |
|---|---:|
| Text present but not interpretable (handwriting, skew, embedded scan text) | 171 |
| Text readable but no question rule matched (needs manual review) | 105 |
| Readable prose pages with no question numbering (front matter, theory) | 34 |
| Total listed for manual or vision transcription | 276 |

By page kind, the 276 are 223 handwritten or degraded scans and 53 typed or
printed pages that need a manual question check. Each has a rendered page image
in `unresolved/images/`, its OCR text, and a `next_action` field. They are open
work, not silent omissions.

### 5.1 Triage of the 276 open pages

`tools/recovery_triage.py` measures each preserved page image and ranks the
pages by a readiness score. See `eval/UNRESOLVED_TRIAGE_2026-12-12.md` for the
full ranked list and one note per page. The typed count below is corrected in
section 5.2: a text layer with a printed header was taken as a sign of a typed
page, and on 30 pages the content under that header is handwriting.

| Measured item | How it is measured |
|---|---|
| Ink fraction | Share of dark pixels. Near zero means no content. |
| Ink bands | Runs of rows that hold ink. A lower bound on text lines. |
| Contrast | Standard deviation of the grey image, 0-255. |
| Sharpness | Variance of the 3x3 Laplacian. Lower means more blur. |
| Pixel size | Shorter side of the stored image. |
| OCR line score | Mean recorded RapidOCR score, where one exists. |

The readiness score uses only those numbers plus the stored text. It never
uses an accuracy estimate. It orders the work; it does not show that a page
will be read.

| Page kind | Effort group | Pages | What it needs |
|---|---|---:|---|
| typed | `render_300dpi_and_reocr` | 32 | Render at 300 dpi, then printed-text OCR. 30 of these have a text layer that holds only a header or page number. |
| typed | `manual_question_check` | 12 | A reader compares the image with the stored text. |
| typed | `check_crop_or_fragment` | 4 | The stored photograph is a narrow strip. Find the full page first. |
| typed | `photo_reocr_with_preprocess` | 3 | Re-OCR the photograph after upscaling and deskew. |
| typed | `faint_page_needs_contrast_boost` | 2 | Light page. Enhance contrast and binarise, then try again. |
| handwritten | `vision_or_human_transcription` | 181 | Adequate image, but needs a handwriting model or a person. |
| handwritten | `faint_page_needs_contrast_boost` | 37 | Light page. Enhance contrast and binarise, then try again. |
| handwritten | `poor_source_needs_better_copy` | 3 | The scan itself is too faint or too small. Needs a better original. |
| handwritten | `check_crop_or_fragment` | 1 | The stored photograph is a narrow strip. Find the full page first. |
| handwritten | `verify_near_blank` | 1 | Almost no ink. Check the image, then close the page if empty. |

Median readiness score: 76.4 for typed pages, 43.4 for handwritten pages
(0-100, higher is easier).

Twenty files hold 133 of the 276 open pages. The largest are
`Class 9 - Physics - Motion - Class Notes.pdf` (18 pages) and
`New Doc 08-13-2026 19.16.pdf` (14 pages).

One finding from the triage: 30 pages were called typed only because their text
layer is a header such as "MOTION PHYSICS CLASS 9". The content below that
header is not in the text layer at all. Section 5.2 tested the 300 dpi re-OCR on
those pages and it did not read them. 31 of the 53 typed pages use a native
text layer at all; the rest are OCR text over scanned images.

### 5.2 300 dpi re-OCR of the 32 typed pages

`tools/recovery_reocr_typed.py` rendered the 32 pages of the
`render_300dpi_and_reocr` group at 300 dpi and ran RapidOCR on the renders. Full
report: `eval/RECOVERY_REOCR_2026-12-12.md`.

| Measure | Value |
|---|---:|
| Pages processed | 32 |
| Time | 152.9 s (4.8 s per page) |
| Pages with more text than before | 28 |
| Pages with a rule match | 5 |
| Rule match addresses | 11 |
| Matches that are real questions | 0 |

The new text is longer but unreadable. All 11 matches are numbers: velocity-axis
ticks (`15.0`, `12.5-`, `5.0`), values in worked sums (`26.7 km`, `6.67m`) and
numbered notes (`1.n`). No question was recovered.

I opened 5 of the 32 page images. 3 are handwritten notebook pages under a
printed header strip, and 2 are printed front matter from the
`Science Advance level_Grade 9.pdf` file, which holds no questions.

**Correction to the page split:** 30 pages move from typed to handwritten.

| Measure | Before | After |
|---|---:|---:|
| Typed or printed pages | 53 | 23 |
| Handwritten or degraded scans | 223 | 253 |

The corrected action for those 30 pages is a handwriting model or a person.
Another printed-text OCR pass will not help.

## 5a. Tables

All 368 native-text pages were scanned one page per process with a 25 s limit.
No page timed out. 74 tables were found, and all 74 kept their cells and a
Markdown rendering. Table cells are unverified; the engine reads column order
from the layout, so a merged cell can split.

**Not yet started:** diagram labels and captions.

## 5b. What the triage does not prove

- The contrast and sharpness numbers come from the stored 150 dpi render or the
  stored photograph, not from the paper original.
- The recommended fix for the 39 faint pages is still untested. RapidOCR is
  installed again, but the 300 dpi test was run on the typed group only, so no
  enhanced copy of a faint page went through an engine.
- Only 5 of the 32 re-OCR page images were opened, and no page was read side by
  side with its new text by a person.
- A high score on a handwritten page still needs a handwriting model or a
  person. No engine in this sandbox did that.

## 6. Where the data lives

The full recovery output is 694 MB in 2,649 files, which is too large for this
repository:

```
/workspace/chats/a347e775cad2082717728bc7/archive_recovery/
```

The repository holds the tooling that rebuilds it and this report:

- `tools/recovery_inventory.py` — manifests, page text, questions, visuals
- `tools/recovery_questions.py` — question rules over stored text (no PDFs)
- `tools/recovery_unresolved.py` — unresolved queue with page images
- `tools/recovery_triage.py` — measured rank and per-page note for the queue
- `tools/recovery_reocr_typed.py` — 300 dpi re-OCR of the typed group, with the
  question rules applied to the new text
- `tools/recovery_audit.py` — independent recount and omission report

Rebuild:

```bash
python tools/recovery_inventory.py --work WORK --out RECOVERY
python tools/recovery_questions.py --out RECOVERY
python tools/recovery_unresolved.py --work WORK --out RECOVERY
python tools/recovery_triage.py --out RECOVERY --md RECOVERY/unresolved/UNRESOLVED_TRIAGE.md
python tools/recovery_reocr_typed.py --work WORK --out RECOVERY
python tools/recovery_audit.py --work WORK --out RECOVERY
```

`WORK` is the directory made by `archive_manifest.py`, `pdf_page_analysis.py`
and `ocr_batch.py`. Per-PDF row fragments make every run resumable, and
`--redo <sha>` reprocesses a single file after a rule change.

## 7. Known limits, stated plainly

- OCR accuracy is unchanged: CER 20.5 % printed, 63.4 % handwritten. No page
  reaches the 4 % target.
- Handwritten notebook pages are the main unresolved group. The local engine
  cannot read them, and no vision model runs in this 2 vCPU / 4 GB sandbox.
- Diagram labels, captions and label-to-structure links are not yet recorded.
  The images are preserved, but label recovery needs a vision pass.
- Tables and structured chemistry formatting are not yet recovered.
- Nothing here is human-verified. The candidates are machine rules over
  machine text, and they stay marked as such.
