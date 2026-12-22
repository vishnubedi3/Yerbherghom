# Restart inventory — 2026-12-22

State measured before any new archive work. Branch `001` only. `main` was not touched.

## 1. Repository state

| Item | Measured |
|---|---|
| Repo | `vishnubedi3/Yerbherghom` |
| Branch | `001` (tracking `origin/001`) |
| Local HEAD | `4f987c65742566e4524c448b4349181fe3d10ba2` |
| Remote `001` | `4f987c65742566e4524c448b4349181fe3d10ba2` |
| Remote `main` | `f34cfc3d2e37c0b73c74af0a822c41ce9ee048a4` |
| Worktree | clean at start |

## 2. What survived outside git

Checked the whole visible machine for a leftover working folder from the deleted
chat (`work001`, `s16_work`, any `Yerbherghom` copy):

- `/workspace/chats/` holds only this chat folder.
- No `work001`, no `s16_work`, no `archive_recovery` folder exists.
- `/workspace/.freebuff-backups` and `/workspace/state` are not readable (permission denied); nothing was read from them.
- The deleted chat's recovery output (`archive_recovery/`, about 694 MB in 2,649 files, path recorded in `eval/RECOVERY_STATUS_2026-12-12.md` as `/workspace/chats/a347e775cad2082717728bc7/archive_recovery/`) is **gone**.

Result: **no local work survived.** All extraction, question records and
validators made after Session 8 are lost.

## 3. What the repo at `001` actually holds

| Area | Files | Notes |
|---|---:|---|
| `Grade 9th/` | 1,967 | 1,932 `Question*.md`, 25 chapter READMEs, 2 exam-page JPGs, 12 figure PNGs, 1 extra PNG |
| `eval/` | 162 | 48 MD reports, 48 JSON, 24 JSONL, 26 TXT, 12 legacy `.jpg` (text files, not images), 4 PY |
| `tools/` | 45 | 42 Python tools, 2 OCR experiment notes, 1 requirements file |
| `OCR Experiment/` | 1 | README only |
| `.github/workflows/` | 2 | CI workflow files |

### Question records present at `001`

1,932 numbered question Markdown files in 10 chapter folders:

| Chapter | Questions |
|---|---:|
| Cell: The Building Block of Life | 336 |
| Tissues in Action | 284 |
| Describing Motion Around Us | 221 |
| Exploring Mixtures and their Separation | 162 |
| How Forces Affect Motion | 214 |
| Work, Energy and Simple Machines | 1 |
| Journey Inside the Atom | 182 |
| Atomic Foundations of Matter | 215 |
| Reproduction: How Life Continues | 212 |
| Patterns in Life: Diversity and Classification | 105 |
| **Total** | **1,932** |

These are the older chapter-bank files. Their source-match status from Session 1:
791 of 1,827 checkable questions (43.3 %) reach a 50 % 6-word shingle match.
They are not a page-verified question archive for N1/N2/N3.

### Source archives and page images in the repo

**None.** The repo at `001` contains no PDF, no ZIP, and no source photograph:

- The 12 `eval/ground_truth/*.jpg` files are UTF-8 text, not JPEG (checked magic bytes).
- The only real images are 2 exam-page JPGs and 13 PNG figures inside `Grade 9th/`.
- Source archives were always ignored (`archives/` in `.gitignore`) and lived in a worker workspace outside git.
- `work001` does not exist.

### OCR text and intermediate records

No extracted page text, no `ocr_results.jsonl`, no `page_inventory.jsonl`, no
page images and no candidate question records are in the repo or on disk.
Only the reports and the small summary/JSONL manifests in `eval/` survived.

### Recorded totals from the Session 1–8 reports (historical, not re-provable now without re-running)

| Measure | Value | Source report |
|---|---:|---|
| N1 entries | 186 (87 PDF, 98 JPG, 1 TXT) | `OCR_ARCHIVE_REPORT_2026-12-11.md` |
| N2 entries | 29 (14 PDF, 14 JPG, 1 TXT) | same |
| Unique PDF contents | 95 | same |
| PDF pages | 659 (368 native text layer, 291 scanned) | same |
| Unique photographs | 104 | same |
| Page records | 771 | `RECOVERY_STATUS_2026-12-12.md` |
| Rule-based question candidates | 2,664 (all unverified) | same |
| Verified candidate addresses | 298 (264 `PARTIALLY_VERIFIED`, 34 `OCR_CANDIDATE`) | `EXECUTION_REPORT_SESSION_8.md` |
| `VERIFIED_TRANSCRIPTION` | 0 | same |
| Page ledger | 771 rows (708 processed, 31 partial, 24 review, 8 not processed) | same |

Status vocabulary found in the repo (`eval/verification_status_schema_session8.json`):
`OCR_CANDIDATE`, `PARTIALLY_VERIFIED`, `INDEPENDENTLY_REVIEWED`,
`VERIFIED_TRANSCRIPTION`, `UNREADABLE`, `SOURCE_UNAVAILABLE`.
The names in Vishnu's brief (`AI_VERIFIED_COMPLETE`, `RECOVERY_REQUIRED`,
`VERIFICATION_PENDING`, `DUPLICATE_OF_N1`, `NON_QUESTION_NOTES`,
`retired_non_question`) come from the lost later work and are not in the repo.

### Tools and validators

- 42 Python tools exist, including the archive manifest, PDF page analysis, OCR batch, recovery, read-order, candidate manifest, ground-truth, and validation scripts.
- Python dependencies from `tools/requirements-ocr.txt` are **not installed** in this fresh sandbox.
- `tools/test_no_fabrication.py` and `tools/validate_verification_session8.py` **fail** at start: both expect the lost sibling folder `../archive_recovery/` (FileNotFoundError on `reference_session8/textlayer/...`). They cannot pass until the recovery output is rebuilt.

## 4. Sources recovered from Google Drive this turn

All three archives are in the connected Google Drive and were downloaded to the
ignored workspace `archives/` (outside git):

| Tag | Drive file | Size | SHA-256 | Integrity |
|---|---|---:|---|---|
| N1 | WhatsApp Chat with Needed | 286,251,899 | `89496cc1…6d4d33e` (matches recorded) | ZIP test passed |
| N2 | Document from Needed 2 | 35,917,618 | `096e901e…44a9e45` (matches recorded) | ZIP test passed |
| N3 | WhatsApp Chat with Needed 3 | 1,351,135 | `5c98a491e6a70a4d75807bddeb72494272e8726d4bcc62f8d1643f0ebbc696fa` (new, 2026-12-19) | ZIP test passed |

Extracted entry counts:

- N1: 186 (87 PDF, 98 JPG, 1 TXT) — matches the historical count.
- N2: 29 (14 PDF, 14 JPG, 1 TXT) — matches the historical count.
- N3: 9 (8 JPG, 1 TXT) — the 8 WhatsApp photographs named in the brief.

## 5. What this means for the rebuild

1. The machine has no copy of the lost work. The repo only has tools, reports and the 1,932 old chapter-bank files.
2. The three source archives are recovered and hash-checked from Google Drive outside git.
3. The rebuild must start from the 223 source files (101 PDF, 120 JPG, 3 TXT), page by page, with page-image checks. No old candidate output can be reused.
4. Work stays on `001`, in small committed batches. `main` stays untouched. Nothing is pushed.
