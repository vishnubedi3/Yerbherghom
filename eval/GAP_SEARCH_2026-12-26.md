# Gap search — 2026-12-26

## Result

| Gap | Page row | Source photo | Missing printed questions | Result | Source that closes it |
|---|---|---|---|---|---|
| 1 | `N1-img-7ea718b94c30` (printed page 3/38, Pradeep's Science: Biology 10) | `IMG-20261023-WA0003.jpg` (`7ea718b94c304303f01b904b83a6b4a43058905c898a7b1883f2e1c56980fde3`) | Q41, Q42 | **CLOSED — out of scope by owner decision** (2026-12-26). No fuller photo will be supplied; no photo needed | Owner decision — out of scope |
| 2 | `N1-img-74fb7be7f9cb` (printed page 2/47, Pradeep's Science: Chemistry) | `IMG-20260917-WA0028.jpg` (`74fb7be7f9cbaef0d30b0d33974c8c49e728233bd8f2fcbc710e3d8b9ba8b7cc`) | Facing-page Q9-Q18 and Q25-Q28 | **OPEN** — owner ruled 2026-12-26 that these questions stay in scope; the recovery check found no full-page match and no full text, so 0 of 14 recovered. See `eval/FACING_PAGE_RECOVERY_2026-12-26.md` | None; no record recovered |
| 3 | `N1-img-d7d9d4de16ff` (printed page 2/46, Pradeep's Science: Chemistry) | `IMG-20260917-WA0030.jpg` (`d7d9d4de16ffb6bb8ec27f0e475da735ed580e6da647645cd6f0e24f7ae02351`) | Cut-edge Q28-Q32 | **CLOSED by cross-reference** — Q28-Q32 are printed in the left column of facing page 2/47, shown fully in `IMG-20260917-WA0028.jpg`, and already stored as `N1-img-74fb7be7f9cb-Q28` to `Q32` | `IMG-20260917-WA0028.jpg`, sha256 `74fb7be7f9cbaef0d30b0d33974c8c49e728233bd8f2fcbc710e3d8b9ba8b7cc`, page id `N1-img-74fb7be7f9cb` |

- **Gaps closed: 2 of 3.** Gap 1 is closed as out of scope by owner decision. Gap 3 is closed by cross-reference.
- **Gaps still open: 1 of 3 (gap 2).**
- **Owner ruling, 2026-12-26:** gap 1 (Biology 3/38 Q41-Q42) is out of scope. No fuller photo will be supplied for it. Gap 1 is closed as out of scope and needs no photo. Gap 2 stays open.
- **Owner ruling, 2026-12-26 (second ruling):** gap 2 (Chemistry facing-page Q9-Q18 and Q25-Q28) is in scope. The held photos are good enough. Recovery must come from the held photos; no new photo is needed. The recovery check (see `eval/FACING_PAGE_RECOVERY_2026-12-26.md`) recovered 0 of 14 from the held photos. Gap 2 stays open.
- No question was guessed, completed from memory, or given an invented option.

## Scope and method

- Re-read the three gap photos and enlarged crops of every cut edge by eye.
- Searched all 269 archived page texts, all 2,138 records and page data under `work001/N1`, `work001/N2`, `work001/N3` for the printed page labels `3/38`, `3/39`, `2/46`, `2/47`, `2/48` and for distinctive stems and option words from the three pages and the adjacent pages.
- Searched the same corpus for text that could belong to the missing questions: `Apple, pear`, `Double fertilization`, `most metallic`, `carbon dioxide is not correct`, `chemical change`, `Matter Around Us Pure`, `Pradeep`, `carpenter`, `anthracene`, `copper sulphate`, `fractional distillation`, `naphthalene`, `chromatography`, `sublimation`, `pure substance`. No held page outside the named pages contains the missing question text.
- Checked all 166 files physically present under `archives/src/needed1`, `needed2` and `needed3` (WhatsApp images, photos and PDFs, plus two WhatsApp chat text files). Every file and hash is in Appendix A below.
- Checked the 58 inventory entries listed in `work_cache/source_inventory.json` whose files are not present under `archives/src`, using every archived page text, record, OCR and reference excerpt that is held for them. The full list and hashes are in Appendix B. `iesc105_copy.pdf` is one of these missing files; its held archived pages and reference excerpts are described under gap 2 and in Appendix B.
- Checked the raw OCR/text cache under `work_cache/N1/ocr`, `work_cache/N1/text`, `work_cache/N2`, `work_cache/N3` and `work_cache/photo_ocr` for the same terms. Only `IMG-20260917-WA0028.jpg` and the related spread photos matched, and they show only the partial facing-page fragments described below.
- Checked the other images in the repository outside the source folders: `Grade 9th/...` figures and `eval/ground_truth/*.jpg`. These are chapter figures/text reference files, not recovery source photos of the three pages. They contain no missing question text.

## Gap 1 — `N1-img-7ea718b94c30`, Biology 10 printed page 3/38

### Exact questions still missing

- **Q41** — stem and all options missing. Only a cut sliver is visible at the right photo edge.
- **Q42** — stem and all options missing. Only a cut sliver is visible at the right photo edge.

### What the held photos show for this page

| File | SHA-256 | What it shows for this page |
|---|---|---|
| `needed1/IMG-20261023-WA0003.jpg` | `7ea718b94c304303f01b904b83a6b4a43058905c898a7b1883f2e1c56980fde3` | Source photo `N1-img-7ea718b94c30`: printed page 3/38, Q20-Q40 complete and readable. At the far right edge the facing page is cut off; Q41 and Q42 appear only as narrow line slivers, with no full stem or option visible. |
| `needed3/IMG-20261202-WA0002.jpg` | `7ebe4294989136ad767f10586aadab7be79d7eb47637b009f693596a7380c353` | Second, cleaner photo of the same printed page 3/38 (`N3-img-7ebe42949891`): Q20-Q40 complete, page ends after Q40. It does not contain Q41 or Q42. |
| `needed1/IMG-20261023-WA0002.jpg` | `c4c98e5c8265d2d3e5f07d5ae74eea4d965ce62fa92c872ac520e365c9d194d3` | Printed page 3/37 (`N1-img-c4c98e5c8265`), Q1-Q19. Not page 3/38 or the facing page with Q41-Q42. |
| `needed1/IMG-20261023-WA0001.jpg` | `d773ee8a6b5c65b4698b5ae97b18ceacf322e9729b653c5fc0a743546197271a` | Handwritten Rudraksha Academy Sexual Reproduction Q1-Q19 notes (`N1-img-d773ee8a6b5c`). Handwritten notes; no printed Q41/Q42. |
| `needed1/IMG-20261023-WA0004.jpg` | `02681a08a4fd9314222b3d6b21634fcb5b4ac9bff49b6836e0b7f8dba92ec4d1` | Handwritten answer key (`N1-img-02681a08a4fd`): handwritten answers A-D for Q1-Q50 only. It has no printed question stems or options, so it cannot supply Q41 or Q42. |
| `needed3/IMG-20261202-WA0001.jpg` | `7f6108e76c50b5366075c90a3bdb3155b2b7007359bfb16865430805c5a31c85` | Printed page 3/37 (`N3-img-7f6108e76c50`), Q1-Q19. Not page 3/38 or the Q41-Q42 page. |
| `needed3/IMG-20261202-WA0003.jpg` | `e9a99443ae5151aba98eac16f7a5c797c425ce96b9bf6f61fc85473aae9bb05e` | Revision Exercise MCQs Q1-Q15 (`N3-img-e9a99443ae51`), not the Biology page 3/38/3/39 MCQ page. |
| `needed3/IMG-20261202-WA0004.jpg` | `3d036b9c7cbcd586b3df5503da0585c1e7368ca80f9a2ef8e25dc8e13f4e9ce6` | Printed page 3/53 (`N3-img-3d036b9c7cbc`). Not page 3/38/3/39 and no Q41/Q42. |
| `needed3/IMG-20261202-WA0005.jpg` | `aa9b4978c42c2876fc4de98cb12073b16af397469c2919fdf37919c012b883c0` | Printed page 3/54 (`N3-img-aa9b4978c42c`). Not page 3/38/3/39 and no Q41/Q42. |
| `needed3/IMG-20261210-WA0003.jpg` | `40ce8c712919477990c69fa687b91b43255940cf05d1ecc50679c23fcd042d43` | Practice Exercise 3A (`N3-img-40ce8c712919`), Q1-Q3; the page reference `3/40` is only a solution-file cross-reference. Not Q41/Q42. |
| `needed3/IMG-20261211-WA0003.jpg` | `b0be9d3046f7fd55e67f3c87f6d580b2953c1b5699f08d01e763555d0d400b61` | MTG CBSE Question Bank Science Class-10 page 144 (`N3-img-b0be9d3046f7`). Different book/page; not Q41/Q42. |
| `needed3/IMG-20261201-WA0004.jpg` | `56b3d5124c21206ad951a6a769ca71db1395721f3438184e224de80329308d2f` | Rudraksha Academy Reproduction assignment Q1-Q50 (`N3-img-56b3d5124c21`). Different assignment page; not Pradeep's Biology page 3/38/3/39. |

### Owner ruling (2026-12-26)

Gap 1 (Biology 3/38 Q41-Q42, `N1-img-7ea718b94c30`, `IMG-20261023-WA0003.jpg`) is **out of scope by owner decision**. No fuller photo will be supplied for it. Gap 1 is **closed** as out of scope and **needs no photo**. No record is added for Q41 or Q42.

### Conclusion for gap 1

No held source shows Q41 or Q42 fully. The clean second photo of the same page (`IMG-20261202-WA0002.jpg`) ends at Q40, so there is no held photo of the next printed page on which Q41-Q42 are printed. The slivers in `IMG-20261023-WA0003.jpg` contain no complete stem or option. The sources held do not contain the rest of Q41 or Q42. A new, fuller photo of the facing page is needed.

## Gap 2 — `N1-img-74fb7be7f9cb`, Chemistry printed page 2/47

### Exact questions still missing

- **Facing-page Q9-Q18** — stems and options/subparts not fully shown; only cut partial lines at the photo edge are visible. Specific question numbers: 9, 10, 11, 12, 13, 14, 15, 16, 17, 18.
- **Facing-page Q25-Q28** — stems and options/subparts not fully shown; only cut partial lines at the photo edge are visible. Specific question numbers: 25, 26, 27, 28.

The visible fragments of these facing/background lines are not complete questions. No stem or option can be transcribed in full without guessing, so none was added.

### What the held photos show for this page

| File | SHA-256 | What it shows for this page |
|---|---|---|
| `needed1/IMG-20260917-WA0028.jpg` | `74fb7be7f9cbaef0d30b0d33974c8c49e728233bd8f2fcbc710e3d8b9ba8b7cc` | Source photo `N1-img-74fb7be7f9cb`: page 2/47 Q28-Q42 complete and readable (including Q28-Q32, the full statements and options). The page behind/at the upper-left edge is cut off and shows only partial lines of a short-answer page (Q9-Q18 visible as fragments); Q25-Q28 are likewise only cut partial lines. No full question of Q9-Q18 or Q25-Q28 is visible. |
| `needed1/IMG-20260917-WA0027.jpg` | `d24e07afc605751c8600a4394a0c599ebfb3d4c2fa63e3080f94bc9614a31751` | Printed page 2/45 (`N1-img-d24e07afc605`), Q1-Q18 complete. The background strip above it shows partial short-answer lines (Q4-Q8 area), but not full Q9-Q18 or Q25-Q28. |
| `needed1/IMG-20260917-WA0030.jpg` | `d7d9d4de16ffb6bb8ec27f0e475da735ed580e6da647645cd6f0e24f7ae02351` | Printed page 2/46 (`N1-img-d7d9d4de16ff`), Q19-Q27 complete; the background strip shows partial Q20-Q23 lines, not Q9-Q18/Q25-Q28. |
| `needed1/IMG-20260917-WA0031.jpg` | `51eb12d9be029bd7b12951f5bcc39d94ec99e9f47c4c5802d3fee37647dfc3a5` | Printed page 2/48 (`N1-img-51eb12d9be02`), Q43-Q54 complete and assertion-reason instructions; no Q9-Q18 or Q25-Q28 full text. |
| `needed1/IMG-20260918-WA0015.jpg` | `e34d9378d8bd695046c638399bc1ce08c63bed4feb31f230b94732c61b5b5747` | Printed answer-key page (`N1-img-e34d9378d8bd`, ledger only, no records): printed answer table with partial surrounding question lines about solubility/solutions. It is not the short-answer page with Q9-Q18 or Q25-Q28 and gives no question stems/options. |
| `needed1/is matter around us pure .pdf` | `afbb7071e72c583785388f6bc1484523af0c4d9809f2e00a5ff1ebea0f65a002` | Rudraksha Academy worksheet (`N1-pdf-afbb7071e72c`, 4 archived pages, 39 records). Worksheet, not Pradeep's printed page 2/47 or its facing page; no `carpenter`, `anthracene` or matching Q9-Q18/Q25-Q28 text. |
| `iesc105_copy.pdf` (not present in `archives/src`; inventory sha12 `1bcf5a296b5b`; 22 PDF pages; full sha256 of archived pages `1bcf5a296b5ba157134624330148cadf1ef517e32bd01883adc33e7a69efb6fb`) | `not present in archives/src` | Different book/series: archived pages p019-p022 are new-NCERT `Exploring Mixtures and their Separation`, printed pp. 90-93, end-of-chapter questions Q1-Q15. The file is not present under `archives/src`; archived reference excerpts p001, p004, p007, p008 are chapter prose/figures. No page carries Pradeep's page labels 2/46, 2/47, 3/38 or 3/39, and no archived page contains the missing Q9-Q18/Q25-Q28 text. |
| `Science Advance level_Grade 9.pdf` (not present in `archives/src`; inventory sha12 `d677b1e84ed8`; 85 pages) | `archives/src` absent; archived page texts `work001/N1/pages/N1-pdf-d677b1e84ed8-p001..p085.txt` | Different book (`Science at Advanced Level (Optional), Grade 9`); all 85 archived page texts searched for the mixture/page terms. No Pradeep page 2/46/2/47 label, no `carpenter`/`anthracene` text, no Q9-Q18/Q25-Q28 text. |
| `ch9.pdf` | `8b9cb34460ccbf3529d91829919fd4016cb47758a1b550ddafb1c8232c6ab400` | 52 archived pages, Chapter 9 `Atomic Foundations of Matter` question bank. Different chapter/book; no mixture Q9-Q18/Q25-Q28 text. |
| `Class_9_Science_Worksheet_Unit_5_Unit_8_NCERT.pdf` | `b2133fd1ffd53426656eee69143ced6c26ef95ee17cc0254c472e25c0a0ea26b` | 2 archived pages of NCERT worksheet; different worksheet, not Pradeep page 2/47 facing page. |

### Recovery check (2026-12-26, second owner ruling)

Per-number fragments, pixel boxes and the comparison table are in `eval/FACING_PAGE_RECOVERY_2026-12-26.md`.

- The cut facing page is a short-answer page (numbering Q4-Q29). It is not the same page as the four full MCQ pages we hold: 2/45 (`IMG-20260917-WA0027.jpg`, Q1-Q18), 2/46 (`IMG-20260917-WA0030.jpg`, Q19-Q27), 2/47 (`IMG-20260917-WA0028.jpg`, Q28-Q42) and 2/48 (`IMG-20260917-WA0031.jpg`, Q43-Q54).
- For every number 9-18 and 25-28, the same-numbered question on the full pages is a different question (MCQ). No wording match exists. No full-page question matches the cut page wording under any other number either.
- All 14 numbers stay missing. Fragments: Q9 `What difference in the pro[cut]` / `...difference in the property of two miscible liquids enables their separation by fractional distillation`; Q10 `Name one pair of sub[cut]` / `...one pair of substances whose mixture can be separated by fractional distillation`; Q11 `Name one pair of[cut]` / `...one pair of liquids which can be separated by using a separating funnel`; Q12 `State whether the following statements are true or false:` + `(a) Alcohol can be separated from a mixture of alcohol and water by a separa[cut]` + `(b) Salt and water can be recovered from an aqueous salt solutio[cut]`; Q13 `Name the source from which nitrogen and oxy[cut]`; Q14 `Name the process by which the various g[cut]`; Q15 `A carpenter wants to separate iron[cut]` + `choose?`; Q16 `Name any two solid substance[cut]`; Q17 `Name one pair of substance[cut]`; Q18 `How will you separate a mixture of[cut]`; Q25 `Name the proc[cut]`; Q26 `Name the ap[cut]`; Q27 `What dif[cut]` + `(a) Name[cut]`; Q28 `A[cut]`.
- No larger copy of the four photos exists (all copies are 900x1600), and the photo OCR cache holds only the foreground-page text.
- No record was added to `N1-img-74fb7be7f9cb`. No need for a new owner photo under the second ruling; the question stays open pending a readable source.

### Conclusion for gap 2

No held source shows Q9-Q18 or Q25-Q28 fully. The other photos of the same spread (`IMG-20260917-WA0027.jpg`, `IMG-20260917-WA0030.jpg`, `IMG-20260917-WA0031.jpg`) show only partial background lines of the short-answer page and no full question, and the four full pages hold different (MCQ) questions at these numbers. `iesc105_copy.pdf` is a different NCERT chapter and is not even present as a file in `archives/src`; its held archived pages do not contain these questions. Under the owner ruling of 2026-12-26 (second ruling) gap 2 stays in scope and no new photo is requested; still, the held photos do not close it.

## Gap 3 — `N1-img-d7d9d4de16ff`, Chemistry printed page 2/46

### Exact questions once missing

- **Q28, Q29, Q30, Q31, Q32** — visible only as cut lines in `IMG-20260917-WA0030.jpg`.

### Why this gap is closed

The cut lines at the right edge of `IMG-20260917-WA0030.jpg` are the left column of the facing printed page **2/47**, not content printed on page 2/46. Page 2/47 is fully shown in `IMG-20260917-WA0028.jpg` (sha256 `74fb7be7f9cbaef0d30b0d33974c8c49e728233bd8f2fcbc710e3d8b9ba8b7cc`) and its Q28-Q32 are already transcribed and verified as records `N1-img-74fb7be7f9cb-Q28` through `N1-img-74fb7be7f9cb-Q32`. Therefore no question in gap 3 is missing from the archive, and no duplicate record was created on page 2/46.

| File | SHA-256 | What it shows for this gap |
|---|---|---|
| `needed1/IMG-20260917-WA0030.jpg` | `d7d9d4de16ffb6bb8ec27f0e475da735ed580e6da647645cd6f0e24f7ae02351` | Source photo `N1-img-d7d9d4de16ff`: printed page 2/46, Q19-Q27 complete; Q27 statement (V) and options continue at top of page 2/47. The cut right-edge lines are page 2/47 Q28-Q32. |
| `needed1/IMG-20260917-WA0028.jpg` | `74fb7be7f9cbaef0d30b0d33974c8c49e728233bd8f2fcbc710e3d8b9ba8b7cc` | Page 2/47 complete: Q28-Q42 readable, including Q28-Q32 in full. This is the closing source for gap 3. Records: `N1-img-74fb7be7f9cb-Q28` to `Q32`. |
| `needed1/IMG-20260917-WA0027.jpg` | `d24e07afc605751c8600a4394a0c599ebfb3d4c2fa63e3080f94bc9614a31751` | Printed page 2/45, Q1-Q18; shows Q18 continuation context, not Q28-Q32. |
| `needed1/IMG-20260917-WA0031.jpg` | `51eb12d9be029bd7b12951f5bcc39d94ec99e9f47c4c5802d3fee37647dfc3a5` | Printed page 2/48, Q43-Q54; different page, not Q28-Q32. |

## Evidence row update

- `eval/evidence_audit.jsonl` page row `N1-img-d7d9d4de16ff` changed from `result: gap` to `result: fixed`, with `closed_by_source: IMG-20260917-WA0028.jpg`, `closed_by_page_id: N1-img-74fb7be7f9cb` and `closed_by_records: N1-img-74fb7be7f9cb-Q28` to `Q32`.
- Gap 1 page row `N1-img-7ea718b94c30` stays `result: gap` in `eval/evidence_audit.jsonl` because it is out of scope by owner decision, not recovered. Gap 2 page row `N1-img-74fb7be7f9cb` stays `result: gap`; the 2026-12-26 recovery check added no records and gap 2 is still open.

## Appendix A — every file physically present under `archives/src`

All 166 files were included in the search. SHA-256 is computed from the held file. Content is taken from the page ledger/data and, for the three gap pages, from direct re-reading of the image.

| File | SHA-256 | What it shows / ledger summary |
|---|---|---|
| `needed1/1785577608795_ANIMAL TISSUE.pdf` | `e4836138d2715d43cd20a371f557d2413d62217a13fdc2fff51a8248f5b7537b` | PDF; 1 archived page(s); printed labels 1; Rudraksha Academy — ANIMAL TISSUES |
| `needed1/1786095090003_tissue -1.pdf` | `896b0d1b6ea1251f85c95bed78df891108af96acdfaec7d36d9557455f5b7351` | PDF; 1 archived page(s); printed labels 1; Rudraksha Academy — Tissue assignment — class - ix |
| `needed1/Atoms_and_Molecules_Class_IX_Q1-15.pdf` | `af90353566a5694657cd0fba41b2e45fac2e77b23c531cac0eaf04fde36673aa` | PDF; 2 archived page(s); printed labels Page 2 of 2, Page 1 of 2; CLASS IX SCIENCE — ATOMS AND MOLECULES — PART II Application and Interpretation (19 marks) |
| `needed1/Biodiversity_and_Classification_Short_Questions.pdf` | `4197d94ff61f3166706a0df1dd17303e5551e4d3dadb21d4f13cf9420c3705d2` | PDF; 1 archived page(s); printed labels Page 1 of 1; CLASS IX SCIENCE — DIVERSITY IN THE LIVING WORLD — Short Answer Questions — Biodiversity and Classification — Questions: 10 — Maximum Marks: 25 |
| `needed1/Book 28 Jul 2026.pdf` | `31149c233bb572cfa3ea21d377d0e712456b360ef9122018d30dc83ff6857fc7` | PDF; 0 archived question pages in work001; ledger: Handwritten tissue assignment answers (Q1-Q73) in a notebook. Not question content; holds handwritten answers. |
| `needed1/Class_9_Half_Yearly_Syllabus_2026_27_v2.pdf` | `d0c2eb12e457128c205e2e0928c6feb2e2f8dd2625be2a3569da87827a82041c` | PDF; 0 archived question pages in work001; ledger: Printed school syllabus page (Class_9_Half_Yearly_Syllabus_2026_27_v2.pdf), page 1/2. Syllabus content only; no questions. |
| `needed1/Class_9_Science_Worksheet_Unit_5_Unit_8_NCERT.pdf` | `b2133fd1ffd53426656eee69143ced6c26ef95ee17cc0254c472e25c0a0ea26b` | PDF; 2 archived page(s); printed labels Page 1, Page 2; CLASS IX – SCIENCE WORKSHEET — Unit 5: Exploring Mixtures and their Separation / Unit 8: Journey Inside the Atom — Based on the new NCERT Science book – Exploration |
| `needed1/Diversity_in_the_Living_World_Class_IX.pdf` | `42667cb20ce78a50f3a7ab310ccd5fb220eaadb79366acfd7b77970c0ca42554` | PDF; 3 archived page(s); printed labels Page 1 of 3, Page 2 of 3, Page 3 of 3; CLASS IX SCIENCE — ASSIGNMENT — Chapter: Diversity in the Living World — Academic Session: 2026–27 — Questions: 15 — Maximum Marks: 48 |
| `needed1/Grade_9_Periodic_Assessment_-_2_Complete_Syllabus.pdf` | `df8726ed0a807b4bf66edc89d17b6ff7e12c45ee389d590563dfa53da50103b8` | PDF; 0 archived question pages in work001; ledger: Printed school syllabus page (Grade_9_Periodic_Assessment_-_2_Complete_Syllabus.pdf), page 1/2. Syllabus content only; no questions. |
| `needed1/IMG-20260612-WA0003.jpg` | `bd9c983d01b4d819c3161c53057cd55820dd5096d8b7165865ccb0d45f0e79f8` | Handwritten answer key with tick and cross marks (numbers 1-52). Not question content. |
| `needed1/IMG-20260621-WA0025.jpg` | `97d85b4315f7bc0037a9e6ef83e5cf81939fae9fd71478e9359e86efc6134cf5` | Printed PROBLEMS FOR PRACTICE page 2/11. Q1-Q11 recorded. Printed answers and Q10 hint excluded. |
| `needed1/IMG-20260625-WA0000.jpg` | `27d3e8c02c8bde043c0d5113495faf0a4554a30497a51179b1a4784cd884be33` | Handwritten matter assignment Q1-Q17 with handwritten answers. Not question content. |
| `needed1/IMG-20260626-WA0021.jpg` | `9477df06731bb635bddadc6376c9359b768b50c1a5b1eb87b98fb1900fcf2167` | Handwritten matter assignment Q1-Q19. Not question content. |
| `needed1/IMG-20260630-WA0005.jpg` | `3db5f48395a5ec116aeed886ccd72545d87ef449c2952d4e5070032d8d4b25e6` | Handwritten matter assignment Q1-Q18. Not question content. |
| `needed1/IMG-20260702-WA0014.jpg` | `911fc4e666c32198d99de0334e23f61b5a09f5176a6cc822a8d454fb1b32c647` | Handwritten matter assignment Q1-Q10. Not question content. |
| `needed1/IMG-20260702-WA0015.jpg` | `d68eb65468d3b1ef4e92f77b983005761e9a22c5c9fe8b8708e6b18f97278cde` | Handwritten assignment numbering continued (20-30) with answers. Not question content. |
| `needed1/IMG-20260708-WA0010.jpg` | `fd8baacf4addcc58ddf015902e91d7005a9dbbf1c2ab3a605040ba616e322d8b` | Handwritten cell test Q1-Q3. Not question content. |
| `needed1/IMG-20260708-WA0011.jpg` | `561fa5e46d16e4220366c89bfd3111b0dbf8a696bcfea874056bf19cc943620f` | Handwritten cell questions Q4-Q9. Not question content. |
| `needed1/IMG-20260716-WA0018.jpg` | `753c5dc9c2ffcfac8f2d93658f0f4f233c5e80d5c0fc23662f68fdfa5d01b976` | Handwritten revision test questions and answers. Not question content. |
| `needed1/IMG-20260725-WA0005.jpg` | `a910200a29862a8c6c4836881ce7a96b01584c42c8138ea2053dc05fecaad251` | Printed SKILL-ED GLOBIZENS SCHOOL PA-01 paper (Class IX Set B). Section A Q1-Q7, Long Question a-e, Section B Q1 closed AI_VERIFIED_COMPLETE on 2026-12-26; full page IMG-20260725-WA0007.jpg shows options (a) and (b) only. |
| `needed1/IMG-20260725-WA0007.jpg` | `fd2346c908b6652bef233a0630a3dbf8a5f6a0c507d5f8526d279e09ad6a8a75` | Second photograph of the same printed PA-01 paper as N1-img-a910200a2986 (IMAGE-20260725-WA0005.jpg). Not a second set of questions. |
| `needed1/IMG-20260725-WA0009.jpg` | `97f25af5c948dcc7d98cd2871eab5c1fd06fe91170f81715b73a9226c4090002` | Printed test paper page 1 (Chemistry Section-A/B Q1-Q7, Physics Section-C Q1-Q2). Q1 closed AI_VERIFIED_COMPLETE on 2026-12-26 from IMG-20260725-WA0009.jpg and iesc105_copy.pdf page 19 Q2. Physics Q3-Q5 reappear complete on N1-img |
| `needed1/IMG-20260725-WA0011.jpg` | `f6833cb93f94aa043616f4daf56aeacd1d4b1e063bdaeeb66cf74b92a7ddeda9` | Second photograph of the same printed page 2 as N1-img-9a55bc6dfdc7 (IMG-20260725-WA0012.jpg). Duplicate capture, not a second set. duplicate_of N1-img-9a55bc6dfdc7. |
| `needed1/IMG-20260725-WA0012.jpg` | `9a55bc6dfdc78b3f1501e8c25f612ec2a2adb68e0b1948d6dd55e681286d26d1` | Printed test paper page 2 (Physics Section-C Q3-Q7, Q6 with OR alternate, Q7 with wall-clock figure). Continuation of N1-img-97f25af5c948. |
| `needed1/IMG-20260725-WA0013.jpg` | `50a14204ee35e8f243c44d724885c118eaf29d740dc1de1e88d9062c5dacca8a` | Second photograph of the same printed page 1 as N1-img-97f25af5c948 (IMG-20260725-WA0009.jpg). Duplicate capture, not a second set. duplicate_of N1-img-97f25af5c948. |
| `needed1/IMG-20260815-WA0000.jpg` | `0b4e4f918bd092734a5c9686fa2a479649563f2d8f18345957320c317414926a` | Blackboard photo: handwritten 'Structure of Atom' table (electron, proton, neutron; discovered by, mass, charge). Handwritten notes, no printed questions. |
| `needed1/IMG-20260817-WA0000.jpg` | `28140db32eb9f97adbdc499cedd33b09bd5ccfa97cdd39043f3efec1326029a1` | Printed textbook page: Fig. 8.5 Planetery model suggested by Rutherford and 'Ready to Go Beyond' prose box. Textbook content, no numbered exercise questions. |
| `needed1/IMG-20260818-WA0001.jpg` | `2fbb28c620ec8b46b5220557075d907add011dcbd99a936c9417583d57169c9e` | Printed textbook HOTS continuation. Top repeats Q73 (b)-(g) from N1-img-23b5db12e320 (not duplicated); Q74-Q75 recorded. |
| `needed1/IMG-20260818-WA0002.jpg` | `23b5db12e32008a3614abf2d5687d1807282f6598438f529823574b71b6c122d` | Printed textbook MCQ page (Q60-Q70) and HOTS page (Q71-Q73a). Q60-Q73 recorded; Q73 subparts (b)-(g) are on the next photo and stored once in Q73 here. |
| `needed1/IMG-20260819-WA0016.jpg` | `eacd9194ccb809f5d21b535d4ee9d1d33939827e0a2b77d27d76f03940da567a` | Printed textbook page 'Cell Theory — The Unifying Principle of Biology' with prose and unnumbered marginal curiosity prompts. Textbook content page, no numbered questions. |
| `needed1/IMG-20260820-WA0000.jpg` | `200a6f5fb89d98344429eea9c707e992fcb512c77c3c8097655626ece6d7e50d` | Printed textbook fragment: Sample Problem 3 (Bromine isotopes, worked sample problem with solution). Worked example, not an exercise question; no records. |
| `needed1/IMG-20260820-WA0002.jpg` | `a9e33138d1242ae1ebb29222cc9b784b64da3c008c1c3612fb3c3a62088505f2` | Handwritten atom/nuclear composition numericals with calculations. Handwritten notes, no printed questions. |
| `needed1/IMG-20260821-WA0001.jpg` | `cb21e7bd2ed14b403b9309ae72bf45c51b7cb3e7e526c3b0a4d7da1fd9a9884d` | Printed textbook page (Review section: Reading list / contents matter). Contents/book page, no questions. |
| `needed1/IMG-20260821-WA0002.jpg` | `502e3b651352775dfec2992ae54bf359a7b460e3fc0da92111fc6923e6ae2e8a` | Printed textbook CONTENTS page (1. The Fundamental Unit of Life: Cell; 2. Tissues; 3. Improvements in Food Resources). Contents page, no questions. |
| `needed1/IMG-20260821-WA0003.jpg` | `5b1e1e795515e7d8dc82c2acf36a2f5f7a709f9929ceeeb6de41b0c277982a65` | Book publishing/ISBN/copyright page (S Chand). No questions. |
| `needed1/IMG-20260821-WA0004.jpg` | `8b00bfea0e6d8b285f149efd61bb171304b3dc68f8c9f8da7e17243a736b7416` | Printed textbook contents spread (Matter in Our Surroundings, Is Matter Around Us Pure). Contents page, no questions. |
| `needed1/IMG-20260821-WA0005.jpg` | `fb4e9d99f1252f23001dc1aeceac28592d740d424b2ded281637d11d7900f72b` | Printed textbook contents page (3. Atoms and Molecules etc.). Contents page, no questions. |
| `needed1/IMG-20260821-WA0006.jpg` | `45b35efcc269c774adb72858a4024f66d9ea816e3db16a6029ee2367e01753de` | Printed textbook CONTENTS page (1. Matter in Our Surroundings; 2. Is Matter Around Us Pure). Contents page, no questions. |
| `needed1/IMG-20260821-WA0007.jpg` | `689b35208b1ba21fd09bcdf921358882d749c40bb4ae84a81c5f4181cd5776c6` | Phone screenshot of book CONTENTS page. Contents page, no questions. |
| `needed1/IMG-20260824-WA0005.jpg` | `ec1ab1d37375b3a3bfb4db547f0277f4e01b68d9cae59aac8ea70e207a51c8b6` | Handwritten Rudraksha Academy Structure of Atom Assignment Q1-17. Handwritten notes, no printed questions. |
| `needed1/IMG-20260825-WA0001.jpg` | `3c71c8558d2b72a39b06c89924242d182c483b1f676d9ea3b5ea5a5c597072b1` | Handwritten notebook page with an atom-shell diagram. Handwritten notes, no printed questions. |
| `needed1/IMG-20260831-WA0001.jpg` | `38dab2ec8ab86c65daf2c8fe09a8275c8f0f2089b829521d3974ac406c215484` | Handwritten notebook page with formulas/notes. Handwritten notes, no printed questions. |
| `needed1/IMG-20260902-WA0001.jpg` | `883cf47417fa908fd9e5aa90d0a46d775eb7a18b7f3ee475c06d7e318f031ebb` | Screenshot of PPLO (Pleuropneumonia-Like Organisms / Mycoplasma) note. Not question content. |
| `needed1/IMG-20260903-WA0009.jpg` | `1dcbb0274019bb458380531a01bb8eeda7ff147866e2dbbcbf1f1215184bcd2b` | Handwritten "Scientists" list (cell discoveries). Handwritten notes, no printed questions. |
| `needed1/IMG-20260907-WA0006.jpg` | `7b2b14b74bd5b1f5f518f12835ff5edaa8cb3fa977bab6fff08f66e0768d8fd3` | Handwritten Cell Test Q1-Q13 (Rudraksha Academy). Handwritten notes, no printed questions. |
| `needed1/IMG-20260908-WA0005.jpg` | `191acace2629345f0b9a72ea2ab2cbf1201e3a9049c9b9a4476bb2f8874caca7` | Handwritten MCQ answer key (Q1-Q50) on a notebook placed over a printed textbook page. Only fragments of printed text peek out at the top (tail of Q43 choices and part of Q44/Q45) and are partly hidden; no complete printed questio |
| `needed1/IMG-20260917-WA0027.jpg` | `d24e07afc605751c8600a4394a0c599ebfb3d4c2fa63e3080f94bc9614a31751` | Printed Pradeep's Science: Chemistry page 2/45 MCQs Q1-Q18 recorded with options (Q18 completed from facing page 2/46 photo). |
| `needed1/IMG-20260917-WA0028.jpg` | `74fb7be7f9cbaef0d30b0d33974c8c49e728233bd8f2fcbc710e3d8b9ba8b7cc` | Printed textbook Is Matter Around Us Pure? page 2/47. MCQs Q28-Q42 (15 records) transcribed from page image with options. Facing page Q9-Q18 and Q25-Q28 are cut off at photo edge (partial lines only). |
| `needed1/IMG-20260917-WA0030.jpg` | `d7d9d4de16ffb6bb8ec27f0e475da735ed580e6da647645cd6f0e24f7ae02351` | Printed Pradeep's Science: Chemistry page 2/46 Q19-Q27 recorded; Q27 closed AI_VERIFIED_COMPLETE on 2026-12-26; statement (V) and options read from IMG-20260917-WA0028.jpg page 2/47. Right-column Q28-Q32 remain cut at photo edge. |
| `needed1/IMG-20260917-WA0031.jpg` | `51eb12d9be029bd7b12951f5bcc39d94ec99e9f47c4c5802d3fee37647dfc3a5` | Printed Pradeep's Science: Chemistry page 2/48. MCQs Q43-Q54 recorded. Assertion-Reason instruction block for Q55-Q68 visible but statements not in frame. |
| `needed1/IMG-20260918-WA0015.jpg` | `e34d9378d8bd695046c638399bc1ce08c63bed4feb31f230b94732c61b5b5747` | Printed textbook page with printed ANSWER key table and partial question text from facing page. Printed answer page is not archive content; ledger note only. |
| `needed1/IMG-20260921-WA0012.jpg` | `dc077011996427a547007e9f9c99ab01240d4162bf136d6ed8efae0901a22435` | Printed textbook separation-techniques question (subparts a-j) recorded as one question. |
| `needed1/IMG-20260921-WA0013.jpg` | `2643cc5737f6626b417e9bdc4e9dc34b42249812b8dd970c866fb89b8293ddbd` | Close-up photo of printed textbook Q14 (non-metals) with subparts (a)-(f). Q14 recorded. |
| `needed1/IMG-20260921-WA0014.jpg` | `5e194b0f754a34028e37f296f2347454af4b0df4927971b61e3042268fe2ef7a` | Close-up photo of printed textbook Q24 (mass percent sodium sulphate). Q24 recorded. |
| `needed1/IMG-20260921-WA0017.jpg` | `9a6a36005a320045d4fe6bb9a2feb256b3dd640f72c13068a572559bd67b5820` | Printed Rudraksha Academy Class 9 Physics Important Questions (Motion & Force and Laws of Motion). Q1-Q20 recorded. |
| `needed1/IMG-20260922-WA0015.jpg` | `5765371653981efadab41d757b34bd8222443ab85b3fb0b6226d45f203019b8a` | Handwritten notebook page (Ch-8 notes with worked examples). Handwritten notes, no printed questions. |
| `needed1/IMG-20260922-WA0022.jpg` | `bd224f93658e36ce2b6460dfe981223648430d26d6b3e310530521cece6f1c1e` | Handwritten notebook chemical calculation (relative atomic mass/percentage). No printed questions. |
| `needed1/IMG-20260924-WA0000.jpg` | `57d3a6b4f40cbb56d76f4ab8c93d619d71398c35af00d759cfe412458e5b5e89` | Printed Rudraksha Academy Class 9 Science Cell 50-Question Assignment. Q1-Q50 recorded (sections A-D). |
| `needed1/IMG-20260924-WA0001.jpg` | `fabc195210a07e341060ecfa878b3058863209963d6f96e9c2bbdcf5aea1e005` | Printed Rudraksha Academy Journey of an Atom assignment Q1-Q50 recorded. |
| `needed1/IMG-20260924-WA0038.jpg` | `83951dd0e1abc3167845650d6bc5ca2fa01884fb3ca694fc2de7e3d533b356ac` | Printed Rudraksha Academy Class 9 Science Assignment Chapter: Tissues (50 questions). Q1-Q50 recorded. Quality audit 2026-12-23: stems corrected against page image after full-page re-check. |
| `needed1/IMG-20260928-WA0005.jpg` | `cd86d9bb89610f7959904ea9cb10cbf9b23450adaa3c4158b9ed08ed3ca86d61` | IndiaMART mobile screenshot (Hedge Plant at Rs 10/piece). Not question content. |
| `needed1/IMG-20261001-WA0021.jpg` | `be67538c1f7e12068ba037bbcd120dd79ce42f463ea556b31533da245574767f` | Printed textbook page Science for Ninth Class: Biology, Reproduction: Flowering Plants, with flower diagram and prose. No questions printed. |
| `needed1/IMG-20261001-WA0022.jpg` | `9c4210224f41100ab404cdbc4adcc06071c43ab1b30239e80fe1e7328cdb843d` | Google AI overview screenshot about hibiscus pollination. Not question content. |
| `needed1/IMG-20261005-WA0032.jpg` | `762cf522937500e00c5c4ac07bb5d660b3ea066cddb1371db41469d374ff9be1` | Printed textbook page (Pradeep's Science: Biology 10) human male reproductive system with Figure 3.15 and prose. No printed questions. Ledger note only. |
| `needed1/IMG-20261005-WA0033.jpg` | `ec5757cc04c0aab170c4f9a448199b957a966387d2d9e0077a10ec20d3165f1d` | Printed textbook page 3/19 How do Organisms Reproduce? with Figure 3.16 male reproductive system flowchart and female system diagram/prose. No questions printed. |
| `needed1/IMG-20261008-WA0016.jpg` | `3c461800fdc4d56ca31659b31ad46d0e69f902505a7d424354c820f4b5db1df4` | Printed textbook page (How Do Organisms Reproduce?, page 226) with prose, a "Think as a Scientist" activity box and "At a Glance" summary. Unnumbered activity prompts and prose; no numbered questions. Ledger note only. |
| `needed1/IMG-20261009-WA0002.jpg` | `c04e8f6295552619e331625dbe16c8f8ffd0867c59a0b91c0a6a78a3c4f50cb9` | Printed Rudraksha Academy Asexual Reproduction assignment Q1-Q50 recorded. Quality audit 2026-12-23: stems corrected against page image after full-page re-check. |
| `needed1/IMG-20261010-WA0002.jpg` | `595ac1e62f28904d174ea4d705cfe7918051d2de9c1fd790414cc75a9d8dd922` | Printed Rudraksha Academy Class 9 Physics Test (Motion & Force and Laws of Motion). Q1-Q15 recorded (sections A-D). |
| `needed1/IMG-20261013-WA0001.jpg` | `23ba88e3e73f733b066d1d7f237ae7da19eed2f639e40d6fe6dd2fc98cc68df5` | Flipkart screenshot of a Bryophyllum pinnatum plant listing. Not question content. |
| `needed1/IMG-20261013-WA0002.jpg` | `dc7c9ef9a6d45c9931d405385ed2a324cfdc330f0e5f894d4bd6f49a0bae10e6` | Printed textbook page on Leaves and Artificial Vegetative Propagation (cutting, grafting, layering) with figures. Prose only, no questions. |
| `needed1/IMG-20261014-WA0000.jpg` | `e878846a823c9e3fa9c3d1c0a01c5d5f0f40bb99e5286cc0d950ef044a4e7111` | Printed Rudraksha Academy Sexual Reproduction assignment recorded (Q1-Q43). |
| `needed1/IMG-20261016-WA0001.jpg` | `5c60e0e106e5a049cdb83bcdbef239360ae4dd53372f62747984f56d93d47dcd` | Handwritten "Reproduction Assignment-2" Q1-Q16. Handwritten notes, no printed questions. |
| `needed1/IMG-20261016-WA0020.jpg` | `d179bd51bc050657267287ffb5aca567db03a6e853ce6c3d507725cb93bc1cd4` | Handwritten Rudraksha Academy How do organisms reproduce questions Q1-18. Handwritten notes, no printed questions. |
| `needed1/IMG-20261016-WA0021.jpg` | `30bb038fa958694d0f4953f201735e7ada402aaf0d232ce7368bb3943ec14dc6` | Handwritten "How do organisms reproduce" assignment Q1-Q19. Handwritten notes, no printed questions. |
| `needed1/IMG-20261017-WA0001.jpg` | `a392052e667cfa39a562452276c0fc6dd3667c6f49883ffb8196178d6787b22f` | Printed Rudraksha Academy Test: Asexual Reproduction Class 9 Science. Q1-Q20 recorded (10 MCQ, 5 short, 5 long). |
| `needed1/IMG-20261021-WA0020.jpg` | `d58af0183dd8a1f73861475e51997aa035f20c0c8e35a21fd685ffab1cc56e88` | Handwritten Rudraksha Academy How do organisms reproduce Q1-29. Handwritten notes, no printed questions. |
| `needed1/IMG-20261023-WA0001.jpg` | `d773ee8a6b5c65b4698b5ae97b18ceacf322e9729b653c5fc0a743546197271a` | Handwritten Rudraksha Academy Sexual Reproduction Q1-19. Handwritten notes, no printed questions. |
| `needed1/IMG-20261023-WA0002.jpg` | `c4c98e5c8265d2d3e5f07d5ae74eea4d965ce62fa92c872ac520e365c9d194d3` | Printed Pradeep's Science: Biology 10 page 3/37 MCQs Q1-Q19 recorded with options. |
| `needed1/IMG-20261023-WA0003.jpg` | `7ea718b94c304303f01b904b83a6b4a43058905c898a7b1883f2e1c56980fde3` | Printed Pradeep's Science: Biology 10 page 3/38. MCQs Q20-Q40 transcribed from page image with options; Q41-Q42 cut off at photo edge; out of scope by owner decision (2026-12-26), no photo needed. |
| `needed1/IMG-20261023-WA0004.jpg` | `02681a08a4fd9314222b3d6b21634fcb5b4ac9bff49b6836e0b7f8dba92ec4d1` | Handwritten answer list for an assignment (answers A-D for Q1-Q50). Handwritten answers only, no printed questions. |
| `needed1/IMG-20261028-WA0004.jpg` | `e4ec789aecbd054bb1f6d175379ee88dad9bd3b96f1aa4a4b484acbe73162bbb` | Handwritten molecular masses worksheet (Rudraksha Academy) with list of formulas and atomic masses. Handwritten notes, no printed questions. |
| `needed1/IMG-20261028-WA0005.jpg` | `fe17447342ffe43b14bd50606c6228fe3efa8835a692122012655cf365b9058d` | Handwritten Rudraksha Academy molecular mass worksheet with formulas and atomic masses. Handwritten notes, no printed questions. |
| `needed1/IMG-20261031-WA0002.jpg` | `fa28ddf324b95f9ddb8978a3d613986ad410853ec03ca9697a74e37c712d2335` | Handwritten Rudraksha Academy Atoms and molecules Test Q1-14 with atomic masses. Handwritten notes, no printed questions. |
| `needed1/IMG-20261104-WA0007.jpg` | `c745cdedb23d66d4f3f3306c7a6a8729baaae7e8e4f18fb9d27a4f519672cd91` | Handwritten chemical formulae list. No printed questions. |
| `needed1/IMG-20261105-WA0000.jpg` | `a070131cd8a1e91507525aa165412e641d4e5fa8539156bc559afd64ae07e09d` | Handwritten Ch-3 Atoms and Molecules Q1-Q10 numericals. Handwritten notes, no printed questions. |
| `needed1/IMG-20261106-WA0000.jpg` | `1dbc76c1067df1d44321a8214635bacf37482b1b9c7f9a827f9877f12cc2f54a` | Handwritten "Atoms and molecules" assignment Q1-10. Handwritten notes, no printed questions. |
| `needed1/IMG-20261106-WA0001.jpg` | `dcc0d6a64092a0cde19b643f14171d524f7c7adee35b8c7c4b8b514538476139` | Handwritten list of ions/valencies and atomic masses. Handwritten notes, no printed questions. |
| `needed1/IMG-20261110-WA0022.jpg` | `a192f56ac421d5702bcb141b1dd044873fd8884efa2d05835a146355590486c5` | Screenshot of numeric prefixes list (Mono, Di, Tri...). Not question content. |
| `needed1/IMG-20261112-WA0018.jpg` | `db1836075cf9cf8bf1fa0ebefa45c23e9854746149e71baf4fa6e573ff3c9548` | Handwritten Rudraksha Academy Ch 3 Atoms and molecules Q1-9. Handwritten notes, no printed questions. |
| `needed1/IMG-20261116-WA0001.jpg` | `b8101ac76b2cc4219e20161999bd283dee5f5590f7b6328854048bfd7dbbadc8` | Printed school exam timetable (SKILL-ED GLOBIZENS SCHOOL Senior Secondary, PA2/Pre Board Examination Datesheet 2026-27). No questions. Ledger note only. |
| `needed1/IMG-20261116-WA0045.jpg` | `d468b8d7e5fca9ff21c878d614a4163a61951a549bdc9fefa75166e223151d05` | Times of India mobile screenshot (giant lizard). Not question content. |
| `needed1/IMG-20261120-WA0041.jpg` | `a1ce0c09558b4e3dd750fb8b0c0fed78db95bf05f4682e8e3dfbee22f8d6aa88` | Printed textbook flowchart of Kingdom Plantae (Thallophyta to Angiosperms). No questions. Ledger note only. |
| `needed1/IMG-20261121-WA0005.jpg` | `2ae066b2e8cf2d5d8055dc119d385b407e16c9e19c52bb22e34d0bacf88bca50` | Handwritten "Atoms and molecules" assignment (MM:35) Q1-Q9. Handwritten notes, no printed questions. |
| `needed1/IMG-20261126-WA0033.jpg` | `f6a7ad534b26242e8d935c940825347a12ec196dd69c642fc19fa32637be171d` | Handwritten Rudraksha Academy Diversity in living organisms Q1-25. Handwritten notes, no printed questions. |
| `needed1/IMG-20261128-WA0004.jpg` | `0597283110d185e5a834d5348588f7d3ccb98dafb2bb3212557c723e77ad5d61` | Handwritten "Is matter around us pure" assignment Q1-Q20 with answers. Handwritten notes, no printed questions. |
| `needed1/IMG-20261128-WA0027.jpg` | `a82a0f1c24aea3fbb94f4b48959642d5d48a1d316bc38bb441058824ef45edae` | Handwritten Rudraksha Academy Structure of Atom Assignment Q1-Q9. Handwritten notes, no printed questions. |
| `needed1/IMG-20261128-WA0028.jpg` | `6f2f39543a2133eb69f47400bdb3ecc578c39b00a61ba7a23ccbb93a97765de6` | Handwritten Rudraksha Academy Structure of Atom Assignment Q1-Q13. Handwritten notes, no printed questions. |
| `needed1/IMG-20261128-WA0029.jpg` | `8e8bfdd0199d8d3c33d08b522466aae02c75a3cca7c9abbb70a248cfc83536c1` | Handwritten Chemistry assignment Q1-Q24 (HOTS). Handwritten notes, no printed questions. |
| `needed1/IMG-20261128-WA0030.jpg` | `b9d2cf7f6cf97239546a757e1395933bd54857f69fdfe07beef6ec64be89766e` | Printed textbook worked Example 3 (Atomic number of fluorine is 9 and mass number is 19...). Worked example, not an exercise question. |
| `needed1/IMG-20261128-WA0031.jpg` | `6eba8b74289d6870d8a95058668ac71972d3a147f0c9ce94549b677989625bd9` | Handwritten Rudraksha Academy Structure of Atom Assignment Q1-Q20. Handwritten notes, no printed questions. |
| `needed1/IMG-20261128-WA0032.jpg` | `b65b0fc368e9245d4e6b731f7c1d72f4ba5229bb2c15ae5880b71e4f818abbb2` | Close-up photo of printed question Q.11 (average atomic mass of element X, 16.2 u). Q11 recorded. |
| `needed1/IMG-20261128-WA0033.jpg` | `5ae2c55ccdf9051117981d734e2adfe9dce0a19b5adf81c050b66230105b3262` | Printed close-up of Pradeep's Science: Chemistry Q.10 (bromine isotopes average atomic mass). Q10 recorded. |
| `needed1/IMG-20261128-WA0034.jpg` | `6babc87fe3d6dcc61c4156bc4acd35e710c0a728849e7817462f03e684d3961a` | Handwritten "Structure of Atom" assignment Q1-Q45. Handwritten notes, no printed questions. |
| `needed1/IMG-20261128-WA0035.jpg` | `5323db589551d5723e558006d095dec83f123952f3d79f8ca7a1108dd9813d76` | Printed worked example "Example 2. Atomic number of aluminium is 13 and mass number is 27..." from textbook. Worked example (solution), not an exercise question; ledger note only. |
| `needed1/IMG-20261128-WA0036.jpg` | `a9a2b32a67f28c4a830ef5b2221c6fda34708ace5bb42feff4101322fa038151` | Printed textbook "PROBLEMS BASED" worked Example 1 (atomic number of sodium is 11 and mass number 23...). Worked example, not an exercise question; ledger note only. |
| `needed1/IMG-20261128-WA0037.jpg` | `e7121d2dae5ecfac94683d6932b57f243a46dcd7063d44d3a4a9c41903f80111` | Handwritten Rudraksha Academy Asexual Reproduction assignment Q1-12. Handwritten notes, no printed questions. |
| `needed1/IMG-20261128-WA0038.jpg` | `09a437d1b8c0ec9f9da9b516e43f7237d154e89343f7aef6729201dc8f7a5a37` | Handwritten "Structure of Atom" assignment Q1-25 with answers. Handwritten notes, no printed questions. |
| `needed1/New Doc 06-06-2026 13.45.pdf` | `109ab758b22f8b79a3e192dc02de2c9cfa282edfbd78e53efaa05da664f8c4b2` | PDF; 0 archived question pages in work001; ledger: Handwritten MCQ answer key, test answers and osmosis explanation. |
| `needed1/New Doc 06-13-2026 17.47.pdf` | `74ac58809af0f17e1159cfcf9f29236de7a02a8673efa600827426daa61b9936` | PDF; 0 archived question pages in work001; ledger: Handwritten matter Q&A page. |
| `needed1/New Doc 06-25-2026 19.25.pdf` | `6a06d26dffe66241122d28ebbb960065bc590898acc0f80980cce19e70f912a3` | PDF; 0 archived question pages in work001; ledger: Handwritten Assignment-1 on matter with answers. |
| `needed1/New Doc 07-08-2026 18.36.pdf` | `baf8208e9beb28c4db052d16ffac456157befbee1723cd1ac64a1ff043851b79` | PDF; 0 archived question pages in work001; ledger: Handwritten cell Test Q1-Q3 with answers. |
| `needed1/New Doc 07-14-2026 19.55.pdf` | `0cbb5ba5619f9d2de3534c467b4fecf19c1794ffc814a946d325c712d5744bd2` | PDF; 0 archived question pages in work001; ledger: Handwritten Tissue Questions Q1-Q15 with handwritten answers. |
| `needed1/New Doc 08-13-2026 16.00.pdf` | `e07467ffe6776ab9eb1edfa5aeadba573d47eba099afb9f20bfef010a969b7c1` | PDF; 0 archived question pages in work001; ledger: Handwritten notebook page (OKEN scan): leeanmint3 / Tussue. Not printed question content. |
| `needed1/New Doc 08-18-2026 13.02.pdf` | `4c19c02a328fcb9101c4ed33025bd10c16683f4c539134e668eded28cb2f42ec` | PDF; 0 archived question pages in work001; ledger: Handwritten notebook page (OKEN scan): Date / Ch-Structorean Alem. Not printed question content. |
| `needed1/New Doc 08-25-2026 18.54.pdf` | `22cc5fabe9d074f306f9e2c9802a864f6165d489f9589cf07dc123e874303a66` | PDF; 0 archived question pages in work001; ledger: Handwritten notebook page (OKEN scan): Date: / Hssinnuut-. Not printed question content. |
| `needed1/New Doc 10-20-2026 19.35.pdf` | `f3ddafe829a44910b3ce55cb9d7d629dcd6b993281695d54fda9db4b9f9e89fa` | PDF; 0 archived question pages in work001; ledger: Handwritten notebook page (OKEN scan): Dater / Hssgnnuct-y. Not printed question content. |
| `needed1/New Doc 11-14-2026 16.27.pdf` | `bc2da3fa32a64c164b1852ea3fe5f2f396b7419138a2aa134707d30b9cedcc61` | PDF; 0 archived question pages in work001; ledger: Handwritten notebook page (OKEN scan): Test. crganatle(1) QildyameBre cell Grer onon gerelr aterial hich Contain bneCeu. Not printed question content. |
| `needed1/ScienceAd_SecP1_2026-27-pages-deleted.pdf` | `73708348c75515e98e109eff292bb7ed19fe13d8c108839aebcd120db2a162a9` | PDF; 0 archived question pages in work001; ledger: Checked: ScienceAd page 1 content matches Science Advance page 56 (similarity 1.000); same printed page. Questions on it are recorded once on the Science Advance page. Not recorded |
| `needed1/Science_Class_9_Asexual_Reproduction.pdf` | `ad8d9935fcc558735eeadd39bf2fc23551f68a243a65a7537681aff02cc4cbf9` | PDF; 2 archived page(s); printed labels Page 2, Page 1; SCIENCE – CLASS IX — Asexual Reproduction — continued |
| `needed1/Science_Class_9_Reproduction_Assignment_2.pdf` | `2200c8aeb445246b8315f9ae1cf49eb80cf9727beb850a1adba863680a942850` | PDF; 3 archived page(s); printed labels Page 2, Page 3, Page 1; SCIENCE — CLASS IX — Reproduction: How Life Continues — Assignment 2 — continued |
| `needed1/Self_Assignment_Three_Diversity_in_the_Living_World.pdf` | `0ac0cde4c22ae93b025bc4566ebf66b150efe4d71810a5593ae4618e647f08b9` | PDF; 1 archived page(s); printed labels Page 1 of 1; CLASS IX SCIENCE — SELF ASSIGNMENT THREE — Diversity in the Living World — Questions 1 to 10 — Maximum Marks: 25 |
| `needed1/Self_Assignment_Two_Diversity_in_the_Living_World.pdf` | `7c5666571d99a0a7ad7da02a5211b2f98a31474a54e386c8e3d8c309670618f9` | PDF; 1 archived page(s); printed labels Page 1 of 1; CLASS IX SCIENCE — SELF ASSIGNMENT TWO — Diversity in the Living World — Questions 1 to 10 — Maximum Marks: 25 |
| `needed1/WhatsApp Chat with Needed.txt` | `29d7d04f78727d291d79a72a8df2d85b3c14d322ad4b9cf866a8bd7bc2c7c749` | WhatsApp chat log text file; message list and attached filenames only, no question page images. |
| `needed1/cell (1).pdf` | `59e66e9cb943406a52f9ee5d8f0c32fd627262a6701ee7c0658776256fbbdc2b` | PDF; 1 archived page(s); printed labels 1; Rudraksha Academy — Extra Question - Cell |
| `needed1/cell -1.pdf` | `21ec1656e0dab13be1f7f97045cd0ea0c1060124369ba2d92307e883621a0aab` | PDF; 1 archived page(s); printed labels 1; Rudraksha Academy — THE FUNDAMENTAL UNIT OF LIFE |
| `needed1/cell assignment .pdf` | `9c36fe983e6a1df4430d1f2cdfa97ee5ab46b4ade3b32b6214f0d9fb19642fd4` | PDF; 2 archived page(s); printed labels Page 1; Rudraksha Academy — STD 9 Science [Exploration] — Date : 01-06-2026 — Total Marks : 42 — cell |
| `needed1/cell assignment.pdf` | `7b7cf2f80ec77f61d09782e67e492b7c7bbb7438724e0d41ee0f6ca20ce290fa` | PDF; 3 archived page(s); printed labels Page 2, Page 1, Page 3; Rudraksha academy — STD 9 Science [Exploration] — cell — * case study based quetion. [4] — * Answer the Questions in detail. [45] |
| `needed1/cell mcq.pdf` | `bb7331a87c70447533fb95c5e24b245fa45b7e40851b9b3510019abf15b9bf19` | PDF; 4 archived page(s); printed labels Page 3, Page 1, Page 4, Page 2; Rudraksha academy — STD 9 Science [Exploration] — cell — Date : 08-09-2026 — Total Marks : 50 — * Choose the correct option from the given options. [50] |
| `needed1/cell mcqs .pdf` | `b3acdbfca14a0f95e2baa0cab5fb93819482dbd2f327a30abc8a4dee91775a2a` | PDF; 10 archived page(s); printed labels Page 2, Page 3, Page 4, Page 1; Text-layer PDF page compared word for word with PDF page text and rendered page; 9 question records recorded, 9 AI verified. |
| `needed1/cell test 1.pdf` | `4d7d6d7f844674286ed6bce9e3bc92503c34f0bee73ab0b1d19d4d19b3b9930d` | PDF; 2 archived page(s); printed labels Page 1; Rudraksha Academy — STD 9 Science [Exploration] — Date : 06-06-2026 — Total Marks : 25 — Time : 1 hour — cell |
| `needed1/cell test 2.pdf` | `3d17ce5d36071f7c6067e7d7b9fc8edf0a47c770034e51b6c992de75d6115227` | PDF; 2 archived page(s); printed labels Page 1; Rudraksha Academy — STD 9 Science [Exploration] — Date : 13-06-2026 — Total Marks : 30 — cell |
| `needed1/ch9.pdf` | `8b9cb34460ccbf3529d91829919fd4016cb47758a1b550ddafb1c8232c6ab400` | PDF; 52 archived page(s); Chapter 9 Atomic Foundations of Matter — Exercise |
| `needed1/is matter around us pure .pdf` | `afbb7071e72c583785388f6bc1484523af0c4d9809f2e00a5ff1ebea0f65a002` | PDF; 4 archived page(s); printed labels Page 4, Page 3, Page 1, Page 2; Rudraksha academy — STD 9 Science [Exploration] — is matter around us pure? — Date : 22-09-2026 — Total Marks : 104 |
| `needed1/tissue.pdf` | `972f091399317ac2855e480f8c11f86637f698b3ac4105fddb7e36b4cb220282` | PDF; 1 archived page(s); printed labels 1; Rudraksha Academy — Tissue |
| `needed2/Cell_Questions_-2.pdf` | `cc597916edb32fb226257080e2d6ee76d190207503469db0ab03720494dfc8c4` | PDF; 1 archived page(s); printed labels 1; Cell Questions — Section A: Very Short Answer Questions — Section B: Short Answer Questions — Section C: Application and Higher-Order Thinking Questions — Section D: Long Answer Qu |
| `needed2/Class_9_Physics_Motion_Test_260822_180632.pdf` | `a4c648556c52f797388524c4f5f6c1c1462404a50e770e4be256f51155caa765` | PDF; 2 archived page(s); printed labels Page 1 of 2, Page 2 of 2; RUDRAKSHA ACADEMY — CLASS IX: PHYSICS (MOTION) TEST — Time: 1 Hour — Max Marks: 25 Marks |
| `needed2/IMG-20260609-WA0000.jpg` | `c936455aaea27d7f4b98af89eaf5a9a535ff03aeca4a59a201cd371b7a522fd5` | Printed Rudraksha Academy Distance & Displacement assignment Q1-Q10 and Bonus Question recorded (diagrams noted). |
| `needed2/IMG-20260702-WA0014.jpg` | `911fc4e666c32198d99de0334e23f61b5a09f5176a6cc822a8d454fb1b32c647` | Handwritten matter assignment Q1-Q10. Not question content. |
| `needed2/IMG-20260702-WA0015.jpg` | `d68eb65468d3b1ef4e92f77b983005761e9a22c5c9fe8b8708e6b18f97278cde` | Handwritten assignment numbering continued (20-30) with answers. Not question content. |
| `needed2/IMG-20260724-WA0035.jpg` | `c884240a011999b3d19a3f61fdd88fb04e913f25d8fc37a6be58f6f20ec5abfe` | Handwritten table Difference between solution, suspension and colloid. Handwritten notes, no printed questions. |
| `needed2/IMG-20260725-WA0005.jpg` | `a910200a29862a8c6c4836881ce7a96b01584c42c8138ea2053dc05fecaad251` | Printed SKILL-ED GLOBIZENS SCHOOL PA-01 paper (Class IX Set B). Section A Q1-Q7, Long Question a-e, Section B Q1 closed AI_VERIFIED_COMPLETE on 2026-12-26; full page IMG-20260725-WA0007.jpg shows options (a) and (b) only. |
| `needed2/IMG-20260725-WA0007.jpg` | `fd2346c908b6652bef233a0630a3dbf8a5f6a0c507d5f8526d279e09ad6a8a75` | Second photograph of the same printed PA-01 paper as N1-img-a910200a2986 (IMAGE-20260725-WA0005.jpg). Not a second set of questions. |
| `needed2/IMG-20260725-WA0009.jpg` | `97f25af5c948dcc7d98cd2871eab5c1fd06fe91170f81715b73a9226c4090002` | Printed test paper page 1 (Chemistry Section-A/B Q1-Q7, Physics Section-C Q1-Q2). Q1 closed AI_VERIFIED_COMPLETE on 2026-12-26 from IMG-20260725-WA0009.jpg and iesc105_copy.pdf page 19 Q2. Physics Q3-Q5 reappear complete on N1-img |
| `needed2/IMG-20260725-WA0011.jpg` | `f6833cb93f94aa043616f4daf56aeacd1d4b1e063bdaeeb66cf74b92a7ddeda9` | Second photograph of the same printed page 2 as N1-img-9a55bc6dfdc7 (IMG-20260725-WA0012.jpg). Duplicate capture, not a second set. duplicate_of N1-img-9a55bc6dfdc7. |
| `needed2/IMG-20260725-WA0012.jpg` | `9a55bc6dfdc78b3f1501e8c25f612ec2a2adb68e0b1948d6dd55e681286d26d1` | Printed test paper page 2 (Physics Section-C Q3-Q7, Q6 with OR alternate, Q7 with wall-clock figure). Continuation of N1-img-97f25af5c948. |
| `needed2/IMG-20260725-WA0013.jpg` | `50a14204ee35e8f243c44d724885c118eaf29d740dc1de1e88d9062c5dacca8a` | Second photograph of the same printed page 1 as N1-img-97f25af5c948 (IMG-20260725-WA0009.jpg). Duplicate capture, not a second set. duplicate_of N1-img-97f25af5c948. |
| `needed2/IMG-20260824-WA0001.jpg` | `cd8abd78ea3aeb862438f09d4f209fbaa4338702c619f514a7d3304910392d79` | Printed school HALF YEARLY EXAMINATION DATESHEET (2026-27), SKILL-ED GLOBIZENS SCHOOL Senior Secondary. No questions. |
| `needed2/IMG-20260905-WA0000.jpg` | `3dd966b8adbe2a69ade6b97943b64f6a69baffbacbfdfbc3a14a563333c0eea9` | Printed textbook Contents page (Science for Ninth Class: Physics, Chemistry, Biology). Contents page, no questions. |
| `needed2/IMG-20260923-WA0024.jpg` | `fb91c3c2e968135aa4510f661168f237e6bd199cc2920892b5a272f1180d8b09` | Printed Rudraksha Academy Class 9 Physics Important Questions Assignment (Motion Q1-Q15, Force and Laws of Motion Q16-Q30) recorded. |
| `needed2/IMG-20261025-WA0016.jpg` | `86b255c972e0a6cdf8f5f70e44d06a8fff3141457743bfc5f6efe3a5067afa99` | Handwritten physics numericals (work/energy calculation). Handwritten notes, no printed questions. |
| `needed2/New Doc 08-29-2026 18.54.pdf` | `ab085f9ab989c7e4539fe831c79599840826614d27440e0a88e693f5636916fd` | PDF; 0 archived question pages in work001; ledger: Handwritten physics notes (v-t graph derivation, equations of motion). Handwritten notes, not printed question content. |
| `needed2/PLANT TISSUE_260721_181554.pdf` | `7ea25520df0a42fa2ab51c6df45a4f33dcaae94fb18cb7c5cfe4570100e50679` | PDF; 2 archived page(s); printed labels 2, 1; Rudraksha Academy — ASSIGNMENT QUESTIONS SET – 1 — TISSUES |
| `needed2/WhatsApp Chat with Needed 2.txt` | `233ce04506a711a62ce4ade2801bc97bca9056dba46633eaf7bd5fe958319f69` | WhatsApp chat log text file; message list and attached filenames only, no question page images. |
| `needed2/cell assignment .pdf` | `9c36fe983e6a1df4430d1f2cdfa97ee5ab46b4ade3b32b6214f0d9fb19642fd4` | PDF; 2 archived page(s); printed labels Page 1; Rudraksha Academy — STD 9 Science [Exploration] — Date : 01-06-2026 — Total Marks : 42 — cell |
| `needed2/cell mcqs .pdf` | `b3acdbfca14a0f95e2baa0cab5fb93819482dbd2f327a30abc8a4dee91775a2a` | PDF; 10 archived page(s); printed labels Page 2, Page 3, Page 4, Page 1; Text-layer PDF page compared word for word with PDF page text and rendered page; 9 question records recorded, 9 AI verified. |
| `needed2/cell test 1.pdf` | `4d7d6d7f844674286ed6bce9e3bc92503c34f0bee73ab0b1d19d4d19b3b9930d` | PDF; 2 archived page(s); printed labels Page 1; Rudraksha Academy — STD 9 Science [Exploration] — Date : 06-06-2026 — Total Marks : 25 — Time : 1 hour — cell |
| `needed2/cell test 2.pdf` | `3d17ce5d36071f7c6067e7d7b9fc8edf0a47c770034e51b6c992de75d6115227` | PDF; 2 archived page(s); printed labels Page 1; Rudraksha Academy — STD 9 Science [Exploration] — Date : 13-06-2026 — Total Marks : 30 — cell |
| `needed3/IMG-20261201-WA0004.jpg` | `56b3d5124c21206ad951a6a769ca71db1395721f3438184e224de80329308d2f` | N3 photo page; wording check 2026-12-23 at commit 98453f5. |
| `needed3/IMG-20261202-WA0001.jpg` | `7f6108e76c50b5366075c90a3bdb3155b2b7007359bfb16865430805c5a31c85` | N3 photo page; wording check 2026-12-23 at commit 98453f5. |
| `needed3/IMG-20261202-WA0002.jpg` | `7ebe4294989136ad767f10586aadab7be79d7eb47637b009f693596a7380c353` | N3 photo page; wording check 2026-12-23 at commit 98453f5. |
| `needed3/IMG-20261202-WA0003.jpg` | `e9a99443ae5151aba98eac16f7a5c797c425ce96b9bf6f61fc85473aae9bb05e` | N3 photo page; wording check 2026-12-23 at commit 98453f5. Q15 closed AI_VERIFIED_COMPLETE on 2026-12-26 from IMG-20261202-WA0004.jpg page 3/53. |
| `needed3/IMG-20261202-WA0004.jpg` | `3d036b9c7cbcd586b3df5503da0585c1e7368ca80f9a2ef8e25dc8e13f4e9ce6` | N3 photo page; wording check 2026-12-23 at commit 98453f5. |
| `needed3/IMG-20261202-WA0005.jpg` | `aa9b4978c42c2876fc4de98cb12073b16af397469c2919fdf37919c012b883c0` | N3 photo page; wording check 2026-12-23 at commit 98453f5. |
| `needed3/IMG-20261210-WA0003.jpg` | `40ce8c712919477990c69fa687b91b43255940cf05d1ecc50679c23fcd042d43` | N3 photo page; wording check 2026-12-23 at commit 98453f5. |
| `needed3/IMG-20261211-WA0003.jpg` | `b0be9d3046f7fd55e67f3c87f6d580b2953c1b5699f08d01e763555d0d400b61` | N3 photo page; wording check 2026-12-23 at commit 98453f5. |
| `needed3/WhatsApp Chat with Needed 3.txt` | `d76b61a983a0111bfac906aa5bd7220326a720a7797b6adde81780a7d1ee996f` | WhatsApp chat log text file; message list and attached filenames only, no question page images. |

## Appendix B — inventory PDFs/files not present under `archives/src`

`work_cache/source_inventory.json` lists 224 entries. Of these, 166 files are present under `archives/src` (Appendix A) and 58 inventory files are not present there. The file itself is absent, so the hash shown is the inventory `sha12` prefix. Where archived page texts/records exist under `work001`, every one was searched; otherwise the entry is listed as not held with no archived question pages.

| Inventory file | Tag | SHA-12 (inventory) | PDF pages | Archived pages / what is held |
|---|---|---|---|---|
| `Class 9 - Physics - Motion - Class Notes.pdf` | N1 | `0f66406ea4b1` | 28 | Archived pages: 8; printed_notes_questions; labels Page 21, Page 20, Page 24, Page 26, Page 23. Multiple Choice Questions Q29-Q44 |
| `Is matter around us pure notes.pdf` | N1 | `23da10f7fc18` | 7 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notes on matter, mixtures, solutions, solubility, suspension and colloid. |
| `New Doc 06-01-2026 19.14.pdf` | N1 | `397ed7850644` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten cell question answers (Q1-Q50) in a notebook. |
| `New Doc 06-05-2026 11.53.pdf` | N1 | `2aced7b36186` | 3 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten Revision answer page (Q1-Q22). |
| `New Doc 06-13-2026 17.45.pdf` | N1 | `7d03c3a2eae6` | 2 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten Revision-2 answer page. |
| `New Doc 06-25-2026 14.27.pdf` | N1 | `cdbdacd99769` | 12 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten matter/solution Q&A, worked numerical calculations and revision answers. Page 6 is a short calculation fragment. |
| `New Doc 06-26-2026 19.34.pdf` | N1 | `48f48ce5d2f0` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten Assignment-2 and Practice Qns on matter/solutions with answers. |
| `New Doc 07-01-2026 12.59.pdf` | N1 | `fc6d6ca152a9` | 3 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten Assignment-2 on matter/solutions with answers. |
| `New Doc 07-12-2026 15.12.pdf` | N1 | `80c88cd9188a` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten Assignment-4 numerical solutions and matter answers. |
| `New Doc 07-13-2026 19.33.pdf` | N1 | `decc408fac7d` | 2 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten Ch-Tissue Q1-Q10 with answers. |
| `New Doc 08-03-2026 19.18.pdf` | N1 | `b28e13210219` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten Assignment-2 animal tissues Q1-Q49 with answers. |
| `New Doc 08-13-2026 19.16.pdf` | N1 | `0eb9edd21b0b` | 18 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date: / Assppiment-2. Not printed question content. |
| `New Doc 08-21-2026 15.44.pdf` | N1 | `67de09981d4a` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): 2o02 / 49761503. Not printed question content. |
| `New Doc 08-21-2026 20.39.pdf` | N1 | `d6d4375fd95f` | 3 | Not present under archives/src; 0 archived pages in work001; ledger note: Printed S Chand School Books publishing/imprint page (OKEN scan). No questions. |
| `New Doc 08-25-2026 15.40.pdf` | N1 | `e4cefd8be0f6` | 3 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Dale / Asicpmurt-1. Not printed question content. |
| `New Doc 08-27-2026 18.42.pdf` | N1 | `55a09b6086e0` | 3 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): omsm / mwa  Caloim eto. Not printed question content. |
| `New Doc 08-31-2026 18.24.pdf` | N1 | `c4d8d50f2a10` | 7 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date: / Assprmnt=5. Not printed question content. |
| `New Doc 09-10-2026 16.14.pdf` | N1 | `5cd984e69b67` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): celt rleht / ptastids. Not printed question content. |
| `New Doc 09-21-2026 19.12.pdf` | N1 | `1a82a1fb5a81` | 9 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): is We hotal porr lnath rorla / Nislonce.. Not printed question content. |
| `New Doc 09-25-2026 16.02.pdf` | N1 | `328598681de2` | 5 | Archived pages: 5; printed_worksheet. Section-C (25 marks) Physics — continued |
| `New Doc 09-29-2026 18.06.pdf` | N1 | `9fca9e5294ba` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date: / CeLF-Ouetiom. Not printed question content. |
| `New Doc 10-04-2026 13.51.pdf` | N1 | `b130a9c9a083` | 3 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date. / Assignment. Not printed question content. |
| `New Doc 10-09-2026 15.19.pdf` | N1 | `64890f9b1649` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date: / GeLF-Oncotions. Not printed question content. |
| `New Doc 10-09-2026 15.22.pdf` | N1 | `3eccf1e308a5` | 6 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): SelF-Duestion-2 / Ch-Roprideio. Not printed question content. |
| `New Doc 10-10-2026 15.57.pdf` | N1 | `9b8265c54f9c` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): e/ o/Qodl / Pocce onddaas_of. yotim. Not printed question content. |
| `New Doc 10-12-2026 15.27.pdf` | N1 | `391b16b4f908` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date u /o. /Q6 / Assignnent-. Not printed question content. |
| `New Doc 10-13-2026 17.19.pdf` | N1 | `a0bfcff43228` | 12 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date/o/26 / Assiqnnnt-. Not printed question content. |
| `New Doc 10-17-2026 11.10.pdf` | N1 | `4534eddcf49b` | 8 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Dtte: / Hssignea/&. Not printed question content. |
| `New Doc 10-17-2026 12.16.pdf` | N1 | `15b590779ad6` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date: / HcezualReproduxtm. Not printed question content. |
| `New Doc 10-21-2026 15.36.pdf` | N1 | `196f0598ee48` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date: / Assiguent-s. Not printed question content. |
| `New Doc 10-21-2026 19.22.pdf` | N1 | `636413600840` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date: / Assignmment-5. Not printed question content. |
| `New Doc 10-21-2026 21.37.pdf` | N1 | `881c11f7cc9f` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Plerer / rcovodctiv. Not printed question content. |
| `New Doc 10-23-2026 11.58.pdf` | N1 | `f38675479897` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date: / Assignment -7. Not printed question content. |
| `New Doc 10-27-2026 15.16.pdf` | N1 | `2ff01e2b2788` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): opper 0xde x1088 / 10. Not printed question content. |
| `New Doc 10-27-2026 18.56.pdf` | N1 | `754dcb66a2fe` | 3 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Dale: 29/06! / Guestieord. Not printed question content. |
| `New Doc 10-29-2026 22.45.pdf` | N1 | `c889fbfae7a3` | 11 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date: / A ssicmmemb-L. Not printed question content. |
| `New Doc 10-30-2026 13.22.pdf` | N1 | `37145fc18bb9` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Date. Questiors &x6 (i) =)X2O5 X Ex (bValency abm = Valerey bhe Oatom=2x3 = G Va. Not printed question content. |
| `New Doc 10-31-2026 15.48.pdf` | N1 | `8e7ee329e98f` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Dale y/10 /36 Test Atems Can neibherbe created norbe desbrtyed hre(Kind and (num. Not printed question content. |
| `New Doc 11-04-2026 18.56.pdf` | N1 | `f32f0551db7d` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): CRSO AEome fourdatins Sfriobte Hesignnnent(Caoestions) (@). yC1 2 4 S = N2 S (C). Not printed question content. |
| `New Doc 11-05-2026 18.59.pdf` | N1 | `2ffb22a2257d` | 3 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Dute / / Assigmnwent- Y20 CY, COOMA aCOCn(On) 2.2g 8.39 5.7g 113g #u·Bg Hence sh. Not printed question content. |
| `New Doc 11-06-2026 10.47.pdf` | N1 | `7d46d47c89d2` | 7 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Aanmenke2 C4D CO2 4-09+2g 691= 515x60h 2=15-409 616.07= h L0.919 CacO3 CO24CaO y. Not printed question content. |
| `New Doc 11-12-2026 16.31.pdf` | N1 | `c524a2bdb316` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): S.1.12//26 Ch-9 Test. Zn(eO) POy 2n &llag 2 S0y A12(SO4)s A1 q 3 POy Ca 2 3 0ymg. Not printed question content. |
| `New Doc 11-13-2026 21.05.pdf` | N1 | `c4ecf6721a2a` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Self.issimem-I PARr.I. isbebuidirg block of miatterard bh wiatrer smaillt unitu . Not printed question content. |
| `New Doc 11-26-2026 21.17.pdf` | N1 | `c452cc049fe7` | 8 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Daer elfHssigneant1 Aristote amd Theopratrus α9 a charactertics Choosen basedon . Not printed question content. |
| `New Doc 11-28-2026 10.13.pdf` | N1 | `02c38b7742ba` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page (OKEN scan): Cy-3 Q2 .Solute Solvent Q3 lecan Cbnverb Into an. ensaturatred Solubien by heati. Not printed question content. |
| `SOF ISO.pdf` | N1 | `133b1ba52438` | 6 | Archived pages: 6; printed_worksheet; labels Page 7, Page 4, Page 6, Page 3, Page 5. ACHIEVERS SECTION (Q46-Q50) |
| `Science Advance level_Grade 9.pdf` | N1 | `d677b1e84ed8` | 85 | Archived pages: 85; printed_textbook_questions; labels 69, 14, 63, 45, 79. Science at Advanced Level (Optional), Grade 9 — page 69 |
| `iesc102 (1).pdf` | N1 | `f50bf0b4d8a7` | 20 | Archived pages: 4; printed_textbook_questions. End-of-chapter questions — Revise, Reflect, Refine (Q14-Q16) |
| `iesc103.pdf` | N1 | `a0d1f9b22e6b` | 20 | Archived pages: 3; printed_textbook_questions. End-of-chapter questions — Revise, Reflect, Refine (Q1-Q6) |
| `iesc105_copy.pdf` | N1 | `1bcf5a296b5b` | 22 | Archived pages: 4; printed_textbook_questions; labels 93, 92, 90, 91. End-of-chapter questions (Q15) and The Journey Beyond |
| `iesc109.pdf` | N1 | `d588c71178ea` | 22 | Archived pages: 3; printed_textbook_questions. End-of-chapter questions — Revise, Reflect, Refine (Q7-Q12) |
| `iesc111.pdf` | N1 | `e00c130dbb0b` | 20 | Archived pages: 2; printed_textbook_questions. End-of-chapter questions — Revise, Reflect, Refine (Q1-Q9) |
| `Chapter - 8  Force and Laws of Motion.pdf` | N2 | `d5a6f7def893` | 21 | Archived pages: 10; printed_worksheet; labels Page 18, Page 21, Page 15, Page 19, Page 13. FORCE AND LAWS OF MOTION — Topic wise Numericals for Practice (B Q23-Q30, C Q31-Q45, D Q46-Q50) |
| `Class 9 - Physics - Motion - Class Notes.pdf` | N2 | `0f66406ea4b1` | 28 | Archived pages: 8; printed_notes_questions; labels Page 21, Page 20, Page 24, Page 26, Page 23. Multiple Choice Questions Q29-Q44 |
| `New Doc 07-23-2026 20.39.pdf` | N2 | `95ba550a3edd` | 4 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten 'Cell Assignment' notebook page with handwritten answers. Handwritten notes, not printed question content. |
| `New Doc 07-24-2026 10.19.pdf` | N2 | `322984d6416d` | 5 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten 'Cell: The Basic Unit of Life Questions' notebook page (handwritten questions/answers, Section A/B/C/D). Handwritten notes, not printed qu |
| `New Doc 09-09-2026 15.35.pdf` | N2 | `24b718e05c6a` | 6 | Not present under archives/src; 0 archived pages in work001; ledger note: Handwritten notebook page with MCQ answer list / answers. Handwritten notes, not printed question content. |
| `New Doc 09-25-2026 16.02.pdf` | N2 | `328598681de2` | 5 | Archived pages: 5; printed_worksheet. Section-C (25 marks) Physics — continued |

## Plain statement

The sources held do not contain the rest of gap 1 (Q41 and Q42) or gap 2 (facing-page Q9-Q18 and Q25-Q28). Gap 3 is closed by the full page 2/47 view in `IMG-20260917-WA0028.jpg`, whose Q28-Q32 are already stored as `N1-img-74fb7be7f9cb-Q28` to `Q32`. Gap 1 is out of scope by owner decision. Gap 2 stays in scope by the second owner ruling of 2026-12-26; the held photos were re-read and the four full pages checked, but 0 of 14 questions were recovered, so gap 2 stays open. Details: `eval/FACING_PAGE_RECOVERY_2026-12-26.md`.

