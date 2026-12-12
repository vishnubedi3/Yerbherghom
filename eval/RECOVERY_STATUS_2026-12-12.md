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

## 5a. Tables

All 368 native-text pages were scanned one page per process with a 25 s limit.
No page timed out. 74 tables were found, and all 74 kept their cells and a
Markdown rendering. Table cells are unverified; the engine reads column order
from the layout, so a merged cell can split.

**Not yet started:** diagram labels and captions.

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
- `tools/recovery_audit.py` — independent recount and omission report

Rebuild:

```bash
python tools/recovery_inventory.py --work WORK --out RECOVERY
python tools/recovery_questions.py --out RECOVERY
python tools/recovery_unresolved.py --work WORK --out RECOVERY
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
