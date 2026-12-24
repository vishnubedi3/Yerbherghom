# Closure verification — archive 001 (2026-12-25)

Branch: `001`. `main` was not touched. Nothing was pushed.

## Step 1: Page coverage

Source list: `work_cache/source_inventory.json` (outside the repo).

- Source files: **224 entries** — 186 N1, 29 N2, 9 N3. These are 101 PDFs, 120 JPGs and 3 TXT files.
- Source pages: **820** — 700 PDF pages (615 N1 + 85 N2) plus 120 JPG pages (98 N1 + 14 N2 + 8 N3). The 3 TXT files are not page images.
- Ledger rows: `work001/ledger.jsonl` has **813 rows** total: **812 page rows** plus 1 `history_correction` row. All 812 page rows have a non-empty `state`.
- Coverage result: all **820 source pages** map by source hash and page number to a ledger `page_id`. **0 source pages have no ledger row.**
- Reason 820 source pages map to 812 page rows: 8 source pages are N2 duplicate PDF pages that share page IDs with their N1 canonical pages. Their ledger row is the existing canonical row in N1 (archive field N1, state `question_records`):
  - `N2-pdf-9c36fe983e6a-p001` — `cell assignment .pdf` page 1
  - `N2-pdf-b3acdbfca14a-p001` — `cell mcqs .pdf` page 1
  - `N2-pdf-b3acdbfca14a-p002` — `cell mcqs .pdf` page 2
  - `N2-pdf-b3acdbfca14a-p003` — `cell mcqs .pdf` page 3
  - `N2-pdf-b3acdbfca14a-p004` — `cell mcqs .pdf` page 4
  - `N2-pdf-b3acdbfca14a-p005` — `cell mcqs .pdf` page 5
  - `N2-pdf-4d7d6d7f8446-p001` — `cell test 1.pdf` page 1
  - `N2-pdf-3d17ce5d3607-p001` — `cell test 2.pdf` page 1
- Archive manifest check: **269 page entries** (N1 236 + N2 25 + N3 8) across `work001/N1/manifest.json`, `work001/N2/manifest.json` and `work001/N3/manifest.json`. All **269 / 269** have a ledger row by `page_id`; **0 missing**. There are 261 unique page IDs because the 8 N2 duplicate entries share page IDs with their N1 entries.
- Missing pages: **none**.
