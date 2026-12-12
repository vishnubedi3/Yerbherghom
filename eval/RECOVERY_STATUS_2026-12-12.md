# Exhaustive recovery status — 2026-12-12

**Branch:** `001`. **Target:** every accessible source file, page, question,
diagram, table and formula accounted for.

**State: inventory complete; transcription incomplete and unverified.**

## 1. Sources (recounted from the ZIPs)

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

Both ZIPs match their recorded SHA-256 and pass the integrity test. No nested
archive or extra file type exists: PDF, JPEG and TXT only.

## 2. Page records

| Measure | Value |
|---|---:|
| Page records (659 PDF pages + 104 photos + 8 duplicates) | 771 |
| Records with stored text | 763 |
| Records without text | 8 (duplicate photographs) |
| Pages with embedded images | 692 |
| Pages with a preserved visual record | 692 (100 %) |

Every page has `pages/text/<page_id>.txt` and a source pointer (archive, file,
page, SHA-256).

## 3. Content candidates (rule based, unverified)

| Measure | Value |
|---|---:|
| Question candidates | 2,664 |
| Sub-question candidates | 723 |
| Equation or formula line candidates | 593 |
| Assignment records (one per PDF) | 101 |
| Visual element records | 1,919 |
| - embedded images extracted | 1,789 |
| - rendered page crops | 130 |
| Table records (native-text pages) | 74 |
| Tables with cells and Markdown | 74 |

A candidate is an address, not a transcription. Each keeps its page, line index
and rule, and stays marked `unverified`.

## 4. Independent audit

The auditor re-reads the ZIPs and re-opens every PDF; it does not trust the
manifests. Source files, PDF pages, photographs, pages with images and
question provenance are all at 100.0 %. PDFs with an assignment record: 100.0 %.
Text pages that yield a question candidate: 63.8 %.

Sections 5c and 5d add 26 pages with numbered question lines (249 addresses)
and close the 12 `manual_question_check` pages. They do not change CER or WER.

## 5. Unresolved queue

| Group | Pages |
|---|---:|
| Text present but not interpretable | 171 |
| Text readable but no rule matched | 105 |
| Readable prose, no question numbering | 34 |
| Total open | 276 |

Each open page has a rendered image in `unresolved/images/`, its OCR text and a
`next_action`. They are open work, not silent omissions.

### 5.1 Triage (`tools/recovery_triage.py`)

The triage measures ink fraction, ink bands, contrast, Laplacian sharpness and
pixel size, plus stored text, and ranks the 276. It never uses an accuracy
estimate. Group counts: 181 `vision_or_human_transcription`, 39
`faint_page_needs_contrast_boost`, 32 `render_300dpi_and_reocr`, 12
`manual_question_check`, 5 `check_crop_or_fragment`,
3 `photo_reocr_with_preprocess`, 3 `poor_source_needs_better_copy`,
1 `verify_near_blank`. Median readiness: 76.4 typed, 43.4 handwritten.
Twenty files hold 133 of the 276 pages; the largest are
`Class 9 - Physics - Motion - Class Notes.pdf` (18) and
`New Doc 08-13-2026 19.16.pdf` (14).

### 5.2 300 dpi re-OCR of the 32 typed pages

32 pages, 152.9 s. More text on 28 pages, 5 pages matched a rule, 11 addresses,
**0 real questions** (axis ticks, sums, numbered notes). Report:
`eval/RECOVERY_REOCR_2026-12-12.md`. Opening 5 images showed 30 of the 32 are
handwriting under a printed header. The split is corrected to 23 printed /
253 handwritten or degraded.

### 5a. Tables

All 368 native-text pages were scanned with a 25 s limit; none timed out. 74
tables keep their cells and a Markdown rendering. Cells are unverified.

### 5c. Contrast test on the 39 faint pages

`tools/recovery_faint_boost.py`: 39 pages, six variants (raw, clahe, unsharp,
otsu, sauvola, deskew+clahe), 234 runs, 0 errors, 1227 s.

| Variant | Mean chars per page |
|---|---:|
| raw (control) | 332 |
| clahe | 334 |
| deskew+clahe | 334 |
| unsharp | 329 |
| sauvola | 319 |
| otsu | 290 |

14 pages gained text over raw. The best variant is 0.6 % above raw; Otsu loses
13 %. The largest gains (+73, +60 chars) are on handwriting, where more
characters are not better text. Only 3 pages produced a numbered run of 5 or
more (`cell mcqs .pdf` p2-p4), and those were already recovered from the text
layer. **Result: contrast enhancement does not help, and the recommendation for
these 39 pages is withdrawn.** They are mostly handwriting failures.

### 5d. Column-aware reading order

`tools/recovery_readorder.py` clusters stored OCR boxes into columns, prefixes
each number box onto the nearest text box at the same height, and applies the
same rules. Pages with no OCR boxes use the PDF text-layer line boxes (47
pages). Full report: `eval/RECOVERY_READORDER_2026-12-12.md`.

| Measure | Value |
|---|---:|
| Open pages processed | 276 |
| Pages that now yield numbered lines | 26 |
| Numbered addresses | 249 |
| - from OCR boxes | 137 |
| - from the native text layer | 112 |
| Addresses before | 0 |
| Pages still without question numbering | 250 |

Recovered printed worksheets: `cell mcq.pdf` (13 + 19 + 15 + 3),
`cell mcqs .pdf` (6 + 12 + 12 + 11 + 1), `is matter around us pure .pdf` p1
(17 numbered questions, no gap), the tissues worksheet
`IMG-20260924-WA0038.jpg` (43 lines, numbers 3-50) and
`IMG-20260924-WA0001.jpg` (48 lines, numbers 2-50). All text stays unverified.

## 5b. What is still not proven

- No person has checked the 249 new addresses against the paper.
- 250 of the 276 open pages still yield no numbering; most are handwriting.
- Diagram labels, captions and label-to-structure links are not recorded.
- The contrast test is one engine and one setting set, not proof that no
  preprocessing can help.
- Handwriting needs a model or a person; none runs in this 2 vCPU / 4 GB
  sandbox.

## 6. Where the data lives

The full output is 694 MB in 2,649 files, too large for this repository:

```
/workspace/chats/a347e775cad2082717728bc7/archive_recovery/
```

The repository holds the tools that rebuild it and the reports:

- `tools/recovery_inventory.py` — manifests, page text, questions, visuals
- `tools/recovery_questions.py` — question rules over stored text
- `tools/recovery_unresolved.py` — unresolved queue with page images
- `tools/recovery_triage.py` — measured rank and per-page note
- `tools/recovery_reocr_typed.py` — 300 dpi re-OCR of the typed group
- `tools/recovery_faint_boost.py` — six preprocessing variants, one text file
  per variant
- `tools/recovery_readorder.py` — column-aware order from OCR boxes or the
  native text layer
- `tools/recovery_audit.py` — independent recount and omission report

Rebuild:

```bash
python tools/recovery_inventory.py --work WORK --out RECOVERY
python tools/recovery_questions.py --out RECOVERY
python tools/recovery_unresolved.py --work WORK --out RECOVERY
python tools/recovery_triage.py --out RECOVERY --md RECOVERY/unresolved/UNRESOLVED_TRIAGE.md
python tools/recovery_reocr_typed.py --work WORK --out RECOVERY
python tools/recovery_faint_boost.py --work WORK --out RECOVERY
python tools/recovery_readorder.py --out RECOVERY
python tools/recovery_audit.py --work WORK --out RECOVERY
```

## 7. Known limits

- CER 20.5 % printed, 63.4 % handwritten. No page reaches 4 %.
- Handwritten notebook pages are the main unresolved group.
- Diagram labels, captions and structured chemistry are not recovered.
- Nothing here is human-verified; candidates stay marked `unverified`.
