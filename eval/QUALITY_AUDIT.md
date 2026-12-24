# Quality audit — archive 001

- Date: 2026-12-23
- Seed: `20261223` (Python `random.Random(20261223)` over the sorted list of `AI_VERIFIED_COMPLETE` record ids)
- Sample size: 200 of 2,035 `AI_VERIFIED_COMPLETE` records, allocated in proportion to archive counts:
  - N1: 153 of 1,551
  - N2: 32 of 329
  - N3: 15 of 155

## Method

- Each sampled record was compared with its source: PDF text layer for text PDFs, OCR text plus direct inspection of the page image for photo and scan sources. Every sampled record was checked for: stem wording, missing or wrong options, option order, answer-key text, numbers and units, table/figure data, merged questions, split questions.
- Where a sampled record came from a photo worksheet written from a low-resolution image, the whole page was re-checked at full size, as required by step 4.
- The sample list is saved in `work_cache/audit_sample_20261223.json` (outside the repo).

## Defects found in the sampled records

| Record id | Page | Defect class | Serious? | Detail |
|---|---|---|---|---|
| `N1-pdf-d677b1e84ed8-p042-Q07` | N1, Science Advance level_Grade 9.pdf PDF page 42 | Wrong page / misplaced question | Yes | "Why do different elements produce different line spectra? Give a conceptual explanation." is printed on PDF page 43, not page 42. Page 43 also had no Q7 record (its records started at Q8). |
| `N1-img-c04e8f629555-Q26` | N1, IMG-20261009-WA0002.jpg (Rudraksha Asexual Reproduction sheet) | Wrong or missing stem words | Yes | Record said "in plants"; printed stem says "in organisms". |

## Defects found when the affected pages were re-checked in full

These records were not in the 200 sample, but they are on the pages of sampled records and were corrected under step 4.

| Record id | Page | Defect class | Serious? | Detail |
|---|---|---|---|---|
| `N1-pdf-d677b1e84ed8-p043-Q07` | N1, Science Advance PDF page 43 | Missing record on page | Yes | Q7 was missing here; it now sits on this page (moved from p042). |
| `N1-img-83951dd0e1ab-Q23` | N1, IMG-20260924-WA0038.jpg (Tissues sheet) | Wrong or missing stem words | Yes | Record said "flexibility to plants"; printed stem says "mechanical support to plants". |
| `N1-img-83951dd0e1ab-Q42` | Same page | Wrong or missing stem words | No | Record said "thicker each year"; printed stem says "thicker with age". |
| `N1-img-83951dd0e1ab-Q43` | Same page | Wrong or missing stem words | Yes | Record asked "Name the tissue and its specialized cell"; printed stem asks "Which type of parenchyma is involved? Explain." |
| `N1-img-c04e8f629555-Q08` | N1, IMG-20261009-WA0002.jpg | Wrong or missing stem words (printed typo not kept) | No | Printed "examplees"; record had "examples". Restored as printed. |
| `N1-img-c04e8f629555-Q11` | Same page | Wrong or missing stem words | Yes | Record said "multiple fission"; printed stem says "budding". |
| `N1-img-c04e8f629555-Q28` | Same page | Wrong or missing stem words | Yes | Missing final words "Give suitable examples." |
| `N1-img-c04e8f629555-Q30` | Same page | Wrong or missing stem words | No | Record said "List the advantages..."; printed stem says "What are the advantages and limitations of asexual reproduction?" |
| `N1-img-c04e8f629555-Q31` | Same page | Wrong or missing stem words | No | Printed "examples"; record had "example". Restored as printed. |
| `N1-img-c04e8f629555-Q35` | Same page | Wrong or missing stem words | Yes | Record said "Describe the importance of vegetative propagation..."; printed stem says "List the applications of asexual reproduction in agriculture and horticulture." |

## Counts by defect class

Sampled records (200):

| Defect class | Count | Serious | Non-serious |
|---|---|---|---|
| Wrong or missing stem words | 1 | 1 | 0 |
| Wrong page / misplaced question | 1 | 1 | 0 |
| Missing or wrong option | 0 | 0 | 0 |
| Options in wrong order | 0 | 0 | 0 |
| Wrong answer key | 0 | 0 | 0 |
| Number or unit changed | 0 | 0 | 0 |
| Table or figure data lost | 0 | 0 | 0 |
| Two questions merged | 0 | 0 | 0 |
| One question split into two | 0 | 0 | 0 |
| **Total sampled defects** | **2** | **2** | **0** |

Additional defects fixed during full-page re-check: 9 records (5 serious, 4 non-serious), all wrong/missing stem words, plus the missing p043 Q7 record that belongs to the misplaced p042 record above.

## Serious-defect rate

- In the random sample: **2 serious defects / 200 sampled records = 1.0%**.
- In total across sampled and re-checked pages: 11 records corrected (7 serious, 4 non-serious) on 4 pages (Science Advance p042/p043, Tissues photo sheet, Asexual Reproduction photo sheet).
- The failures are concentrated in photo worksheets transcribed from low-resolution images: the Tissues and Asexual Reproduction sheets contain paraphrased stems, not printer wording. This is a pattern risk for other photo worksheets written the same way, so the rate on that source class is likely higher than 1.0%. The archive should not go to `main` until the remaining photo-transcribed worksheets get the same full-page wording check.

## Fixes applied

- Moved `Q7` from `N1-pdf-d677b1e84ed8-p042` to `N1-pdf-d677b1e84ed8-p043`; page counts 6 and 11; ledger updated.
- Corrected 3 stems on `N1-img-83951dd0e1ab` and 7 stems on `N1-img-c04e8f629555`; full pages re-read from the images.
- `work001/validate_archive.py` after fixes: `pages=269 records=2135` (unchanged); statuses unchanged: `AI_VERIFIED_COMPLETE=2035`, `DUPLICATE_OF_N1=95`, `RECOVERY_REQUIRED=5`; `PASS: all checks passed`.

## Next batch should cover

Full-page wording re-check of the remaining photo worksheet pages written from low-resolution images (for example the Sexual Reproduction sheet `N1-img-e878846a823c` and Journey of an Atom sheet `N1-img-fabc195210a0`), using the same full-resolution crop method. Then re-run a fresh seeded sample for the next audit round.

## Wording audit of photo pages (2026-12-23)

Seed `20261223` sample rate was 2 serious defects in 200 records = 1.0%. All 35 photo pages with question records were then re-read word for word against the page images. Result: **43 defects fixed** (35 record-level wording/option/number/structure defects and 8 printed page-label defects); 15 of 35 pages had at least one defect. Record-defect rate on these pages is 35/648 = **5.4%**, higher than the 1.0% sample. All 35 pages are marked `wording_checked` in the ledger at commit `98453f5`.

| Page | Records | Defects found | Defects fixed |
|---|---:|---:|---:|
| N1-img-e878846a823c (Sexual Reproduction) | 43 | 12 | 12 |
| N1-img-fabc195210a0 (Journey of an Atom) | 50 | 7 | 7 |
| N1-img-7ea718b94c30 | 21 | 4 | 4 |
| N1-img-74fb7be7f9cb | 15 | 5 | 5 |
| N1-img-a910200a2986 | 13 | 1 | 1 |
| N1-img-c4c98e5c8265 | 19 | 1 | 1 |
| N1-img-d24e07afc605 | 18 | 1 | 1 |
| N1-img-d7d9d4de16ff | 9 | 1 | 1 |
| N1-img-2fbb28c620ec | 2 | 1 | 1 |
| N1-img-5ae2c55ccdf9 | 1 | 1 | 1 |
| N2-img-c936455aaea2 | 11 | 1 | 1 |
| N2-img-fb91c3c2e968 | 30 | 5 | 5 |
| N3-img-7ebe42949891 | 21 | 1 | 1 |
| N3-img-e9a99443ae51 | 15 | 1 | 1 |
| N3-img-40ce8c712919 | 3 | 1 | 1 |
| Other 20 photo pages (N1/N2/N3) | 377 | 0 | 0 |
| **Total** | **648** | **43** | **43** |

Previously fixed pages re-checked clean in this pass: N1-img-83951dd0e1ab (Tissues) and N1-img-c04e8f629555 (Asexual Reproduction). Record count changed from 2135 to 2137: +1 printed OR alternative on Sexual Reproduction (Q42/Q43 split), +1 missing printed Q31 on Is Matter Around Us Pure? page 2/47.

## Sample two (seed `20261228`, 2026-12-28)

- Seed: `20261228`. Population: 2,037 `AI_VERIFIED_COMPLETE` records. Sample: 250 records, drawn proportionally by source class (largest-remainder allocation). The sample is saved in `work_cache/audit_sample_20261228.json` (outside the repo) and covers 115 pages.
- Checks: each sampled record was checked against its page image or PDF page for wording, options and option order, numbers and units, belongs-to-page, and presence of every question on that page. Every sampled record that had a defect had its whole page re-checked.

### Class counts

| Source class | Population | Sampled records | Sampled serious defects | Sampled non-serious defects |
|---|---:|---:|---:|---:|
| Text-layer PDF | 533 | 65 | 0 | 0 |
| Scanned PDF | 860 | 106 | 4 | 2 |
| Photo pages marked `wording_checked` | 489 | 60 | 1 | 1 |
| Ledger pages with no records | 0 | 0 | 0 | 0 |
| N3 | 155 | 19 | 0 | 0 |
| **Total** | **2,037** | **250** | **5** | **3** |

### Defects found in the sampled records

| Record id | Class | Defect | Serious? | Detail |
|---|---|---|---|---|
| `N1-pdf-d677b1e84ed8-p049-Q19` | Scanned PDF | Wrong stem and truncated options | Yes | Stem had trailing `explanation of the assertion.` junk; options A/B were cut off. Corrected to the printed assertion/reason and full A-D options. |
| `N1-pdf-d677b1e84ed8-p071-Q03` | Scanned PDF | Wrong source text | Yes | Records Q1-Q3 held Activity 10.1 procedure text instead of the printed Quick Check Q1-Q3. Replaced with the printed Quick Check. |
| `N1-pdf-d677b1e84ed8-p083-Q13` | Scanned PDF | Wrong page | Yes | Q13 is printed on PDF page 84, not 83. Moved to `p084-Q13`. |
| `N2-pdf-d5a6f7def893-p016-Q04` | Scanned PDF | Wrong section and order | Yes | Page 16 was scrambled: a Theory question was filed under Assertion-Reason and record numbers did not follow printed order. Reordered all 24 records into printed order (Assertion Q7-Q10, Theory Q1-Q20). |
| `N1-img-e878846a823c-Q41` | Photo `wording_checked` | Two questions merged | Yes | Q41 stem included the `OR` and the whole of Q42 (`Explain the process of fertilisation...`). Restored Q41 to its printed stem; Q42 stays separate. |
| `N1-pdf-d677b1e84ed8-p030-Q05` | Scanned PDF | Trailing junk | No | Stem ended with a long run of `*` characters. Removed. |
| `N1-pdf-d677b1e84ed8-p046-Q03` | Scanned PDF | Subparts flattened | No | Printed a/b/c subparts were flattened into one stem. Restored as subparts. |
| `N1-img-e878846a823c-Q02` | Photo `wording_checked` | Missing punctuation | No | Printed `called:`; record had `called`. Colon restored. |

### Defects per class, sampled records

| Class | Sampled | Serious | Non-serious | Total defects | Serious rate in class |
|---|---:|---:|---:|---:|---:|
| Text-layer PDF | 65 | 0 | 0 | 0 | 0/65 = 0.0% |
| Scanned PDF | 106 | 4 | 2 | 6 | 4/106 = 3.8% |
| Photo `wording_checked` | 60 | 1 | 1 | 2 | 1/60 = 1.7% |
| Ledger pages with no records | 0 | 0 | 0 | 0 | not applicable |
| N3 | 19 | 0 | 0 | 0 | 0/19 = 0.0% |
| **Total** | **250** | **5** | **3** | **8** | **5/250 = 2.0%** |

### Additional defects fixed during whole-page re-checks

Outside the 250 sampled records, 28 more records were corrected during whole-page re-checks and source-PDF cross-checks: **22 serious and 6 non-serious**. Of these, 17 were in N1 `Science Advance level_Grade 9.pdf` and 11 in N2 `Chapter - 8 Force and Laws of Motion.pdf`.

- Science Advance (17 records: 11 serious, 6 non-serious): p008 Q12 fill-in-the-blank subparts had been stored as truncated options; p009 Q17 subparts flattened; p025 Q7 and p055 Q20 trailing `*` junk; p032 Q5 had the next section heading/activity appended; p046 Q8 corrupt assertion stem and truncated options; p048 Q5 moved to p049 Q5; p049 Q20 and Q21 corrupt assertion stems/options; p054 Q15 corrupt assertion stem/options; p055 Q16 corrupt assertion stem/options; p068 Q1/Q2 subparts flattened, Q14 moved to p069 Q14; p069 Q15 trailing `References:` removed; p071 Q1/Q2 wrong Activity text replaced with Quick Check.
- N2 Force and Laws of Motion (11 records: all serious): p015 added missing MCQ Q50 and removed the misplaced Rockets assertion (moved to p016 Q04); p016 remaining 9 scrambled records renumbered into printed order; p017 Q25 stray heading `B. Momentum and Impulse` removed.

### Records fixed

- **36 records fixed across 19 pages: 27 serious and 9 non-serious.**
- By class: scanned PDF 34 records (26 serious, 8 non-serious); photo `wording_checked` 2 records (1 serious, 1 non-serious); text-layer PDF 0; N3 0; ledger no-record pages 0.
- Of these, 8 are sampled-record defects (5 serious, 3 non-serious) and 28 are additional defects found on page re-checks/cross-checks (22 serious, 6 non-serious).
- Moved records: p048 Q5 to p049 Q5; p068 Q14 to p069 Q14; p083 Q13 to p084 Q13; p015 Rockets Q10 to p016 Q04. Added p015 Q50. Ledger counts updated on p048/p049 (4/14), p068/p069 (13/2), p083/p084 (6/5).
- The five `RECOVERY_REQUIRED` records were not edited.
- `python3 work001/validate_archive.py` after fixes: `pages=269 records=2137`; statuses `AI_VERIFIED_COMPLETE=2037`, `DUPLICATE_OF_N1=95`, `RECOVERY_REQUIRED=5`; `PASS: all checks passed`.

### Serious-defect rate and trust statement

The serious-defect rate in the sample is **5 / 250 = 2.0%** (all sampled defects: 8 / 250 = 3.2%). **This rate is not low enough to trust the archive.** One in fifty sampled records had a serious defect that changed what the question was, where it belonged, or whether its source text was right, and the scanned PDF class was worse at 4/106 = 3.8%. The whole-page re-checks found 28 more records to fix, 22 of them serious, which shows the sample undercounts the archive's total defects. The archive should not go to `main` or be treated as reliable until the remaining scanned PDF pages get the same whole-page and belongs-to-page check. The zero defects in the 65-record text-layer sample and 19-record N3 sample do not prove those classes are clean because those samples are small.

### Still not checked

- 1,787 of the 2,037 `AI_VERIFIED_COMPLETE` records were not in the 250-record sample and were not individually checked in this pass.
- Pages outside the 115 sampled pages and the affected pages re-checked here were not re-read in full; the remaining scanned PDF pages are the highest risk.
- No ledger page without records entered the sample because the class population is 0.
- The five `RECOVERY_REQUIRED` records remain unchanged and still wait on better photos.

---

## Pass: scanned-PDF wording audit (2026-12-23)

### Scope: every scanned-PDF ledger page and record

Ledger definition used here: page rows with `state == "question_records"` and source file ending `.pdf`. This gives **121 pages** and **766 existing records** at the start of the pass; one missing unnumbered question was added (iesc102 page 20 Q17), so the class now holds **767 records**. 110 pages have a PDF text layer (678 records now) and 11 pages are image-only (89 records); all 11 image-only pages were read from rendered full-size page images.

| Source file | Pages | Records now | Image-only pages |
|---|---:|---:|---:|
| `New Doc 09-25-2026 16.02.pdf` | 5 | 39 | 5 |
| `ch9.pdf` | 49 | 110 | 0 |
| `iesc105_copy.pdf` | 4 | 15 | 0 |
| `Class 9 - Physics - Motion - Class Notes.pdf` | 8 | 139 | 0 |
| `iesc102 (1).pdf` | 4 | 17 | 0 |
| `iesc103.pdf` | 3 | 15 | 0 |
| `iesc109.pdf` | 3 | 15 | 0 |
| `iesc111.pdf` | 2 | 13 | 0 |
| `SOF ISO.pdf` | 6 | 50 | 6 |
| `Science Advance level_Grade 9.pdf` | 27 | 171 | 0 |
| `Chapter - 8  Force and Laws of Motion.pdf` | 10 | 183 | 0 |
| **Total** | **121** | **767** | **11** |

Records checked: **121 pages / 767 records** (766 existing records re-read word for word plus 1 added question). All 121 pages were read whole at full page size, including all 11 image-only pages (`SOF ISO.pdf` p001-p006 and `New Doc 09-25-2026 16.02.pdf` p001-p005). Pages that could not be read well enough: **0**. The 5 `RECOVERY_REQUIRED` records were not touched.

### Defects found and fixed

- **Defects fixed: 102** across **98 records** on **33 pages**: 97 existing records corrected and 1 missing question added (`N1-pdf-f50bf0b4d8a7-p020-Q17`).
- Fixes by source file: Science Advance 10 defects; N2 Force and Laws of Motion 4; Motion notes 51; iesc105 7; iesc102 4; iesc103 2; SOF ISO 17; New Doc 7; ch9 0; iesc109 0; iesc111 0.
- Main fix classes: 48 leading printed question numbers removed from Motion records; 4 truncated stems completed (Motion p024 Q2, p025 Q19, p026 Q37; N2 p019 Q19); 2 misplaced questions moved (Science Advance p014 Q5 to p015, p039 Q9 to p040); 6 stems trimmed of swallowed headings/sections/stars; 11 printed tables restored with exact rows/captions (Science Advance Q9/Q6, iesc105 four, iesc103 one, SOF four); 3 missing option sets added (iesc105 p019 Q1/Q2 and p020 Q6); SOF p003 Q25 duplicate mirror question replaced with printed Rutherford-scattering question; SOF p001 Q3/Q4/Q8 renumbered to printed Q3/Q4/Q8; 2 paraphrase/invented stems corrected (New Doc Q14 removed, iesc105 tables/stems restored); 1 missing question added (iesc102 p020 Q17).
- Ledger counts updated on 5 pages: Science Advance p014 (5→4), p015 (6→7), p039 (9→8), p040 (1→2), iesc102 p020 (3→4).
- Commit with all fixes: `f0bf8c5`.
- Scanned-PDF class state after this pass: **121/121 pages** marked `wording_checked: "f0bf8c5"` and `wording_checked_date: "2026-12-23"` in `work001/ledger.jsonl`; **0/121** scanned pages remain unmarked. Total ledger pages carrying `wording_checked` is now 156 (35 photo pages at `98453f5` + 121 scanned pages at `f0bf8c5`).

### Validator after fixes

`python3 work001/validate_archive.py` result:

- `pages=269 records=2138`
- `statuses={"AI_VERIFIED_COMPLETE": 2038, "DUPLICATE_OF_N1": 95, "RECOVERY_REQUIRED": 5}`
- `PASS: all checks passed`

### Appendix: every scanned-PDF ledger page and its records

Record IDs are `<page_id>-Q<nn>` for the question numbers listed below.

**New Doc 09-25-2026 16.02.pdf** — 5 pages, 39 records

- `N1-pdf-328598681de2-p001`: Q1-13 (13 records)
- `N1-pdf-328598681de2-p002`: Q14-16 (3 records)
- `N1-pdf-328598681de2-p003`: Q17-28 (12 records)
- `N1-pdf-328598681de2-p004`: Q29-35 (7 records)
- `N1-pdf-328598681de2-p005`: Q36-39 (4 records)

**ch9.pdf** — 49 pages, 110 records

- `N1-pdf-8b9cb34460cc-p001`: Q1-3 (3 records)
- `N1-pdf-8b9cb34460cc-p002`: Q4-7 (4 records)
- `N1-pdf-8b9cb34460cc-p003`: Q8-11 (4 records)
- `N1-pdf-8b9cb34460cc-p004`: Q12-13 (2 records)
- `N1-pdf-8b9cb34460cc-p005`: Q14-15 (2 records)
- `N1-pdf-8b9cb34460cc-p006`: Q16-17 (2 records)
- `N1-pdf-8b9cb34460cc-p007`: Q18-19 (2 records)
- `N1-pdf-8b9cb34460cc-p008`: Q20-22 (3 records)
- `N1-pdf-8b9cb34460cc-p010`: Q23-24 (2 records)
- `N1-pdf-8b9cb34460cc-p011`: Q25-28 (4 records)
- `N1-pdf-8b9cb34460cc-p012`: Q29-32 (4 records)
- `N1-pdf-8b9cb34460cc-p013`: Q33-34 (2 records)
- `N1-pdf-8b9cb34460cc-p014`: Q35 (1 record)
- `N1-pdf-8b9cb34460cc-p015`: Q36-38 (3 records)
- `N1-pdf-8b9cb34460cc-p016`: Q39-42 (4 records)
- `N1-pdf-8b9cb34460cc-p017`: Q43-46 (4 records)
- `N1-pdf-8b9cb34460cc-p018`: Q47-48 (2 records)
- `N1-pdf-8b9cb34460cc-p019`: Q49-50 (2 records)
- `N1-pdf-8b9cb34460cc-p020`: Q51 (1 record)
- `N1-pdf-8b9cb34460cc-p021`: Q52-53 (2 records)
- `N1-pdf-8b9cb34460cc-p022`: Q54-55 (2 records)
- `N1-pdf-8b9cb34460cc-p023`: Q56 (1 record)
- `N1-pdf-8b9cb34460cc-p024`: Q57-58 (2 records)
- `N1-pdf-8b9cb34460cc-p025`: Q59-61 (3 records)
- `N1-pdf-8b9cb34460cc-p026`: Q62-64 (3 records)
- `N1-pdf-8b9cb34460cc-p027`: Q65-66 (2 records)
- `N1-pdf-8b9cb34460cc-p028`: Q67-68 (2 records)
- `N1-pdf-8b9cb34460cc-p029`: Q69-70 (2 records)
- `N1-pdf-8b9cb34460cc-p030`: Q71-72 (2 records)
- `N1-pdf-8b9cb34460cc-p031`: Q73-74 (2 records)
- `N1-pdf-8b9cb34460cc-p032`: Q75-76 (2 records)
- `N1-pdf-8b9cb34460cc-p033`: Q1 (1 record)
- `N1-pdf-8b9cb34460cc-p034`: Q2-3 (2 records)
- `N1-pdf-8b9cb34460cc-p035`: Q1 (1 record)
- `N1-pdf-8b9cb34460cc-p036`: Q2-3 (2 records)
- `N1-pdf-8b9cb34460cc-p037`: Q4 (1 record)
- `N1-pdf-8b9cb34460cc-p038`: Q5, 1 (2 records)
- `N1-pdf-8b9cb34460cc-p039`: Q2-3, 1 (3 records)
- `N1-pdf-8b9cb34460cc-p040`: Q2 (1 record)
- `N1-pdf-8b9cb34460cc-p042`: Q3, 1 (2 records)
- `N1-pdf-8b9cb34460cc-p043`: Q2 (1 record)
- `N1-pdf-8b9cb34460cc-p044`: Q3-4 (2 records)
- `N1-pdf-8b9cb34460cc-p045`: Q5-7 (3 records)
- `N1-pdf-8b9cb34460cc-p046`: Q8-10 (3 records)
- `N1-pdf-8b9cb34460cc-p047`: Q11-12 (2 records)
- `N1-pdf-8b9cb34460cc-p048`: Q13-15 (3 records)
- `N1-pdf-8b9cb34460cc-p049`: Q16 (1 record)
- `N1-pdf-8b9cb34460cc-p050`: Q17-18 (2 records)
- `N1-pdf-8b9cb34460cc-p051`: Q19-20 (2 records)

**iesc105_copy.pdf** — 4 pages, 15 records

- `N1-pdf-1bcf5a296b5b-p019`: Q1-3 (3 records)
- `N1-pdf-1bcf5a296b5b-p020`: Q4-10 (7 records)
- `N1-pdf-1bcf5a296b5b-p021`: Q11-14 (4 records)
- `N1-pdf-1bcf5a296b5b-p022`: Q15 (1 record)

**Class 9 - Physics - Motion - Class Notes.pdf** — 8 pages, 139 records

- `N1-pdf-0f66406ea4b1-p019`: Q1-13 (13 records)
- `N1-pdf-0f66406ea4b1-p020`: Q14-28 (15 records)
- `N1-pdf-0f66406ea4b1-p021`: Q29-44 (16 records)
- `N1-pdf-0f66406ea4b1-p022`: Q45-50 (6 records)
- `N1-pdf-0f66406ea4b1-p023`: Q1-41 (41 records)
- `N1-pdf-0f66406ea4b1-p024`: Q1-16 (16 records)
- `N1-pdf-0f66406ea4b1-p025`: Q17-33 (17 records)
- `N1-pdf-0f66406ea4b1-p026`: Q34-48 (15 records)

**iesc102 (1).pdf** — 4 pages, 17 records

- `N1-pdf-f50bf0b4d8a7-p017`: Q1-2 (2 records)
- `N1-pdf-f50bf0b4d8a7-p018`: Q3-7 (5 records)
- `N1-pdf-f50bf0b4d8a7-p019`: Q8-13 (6 records)
- `N1-pdf-f50bf0b4d8a7-p020`: Q14-17 (4 records)

**iesc103.pdf** — 3 pages, 15 records

- `N1-pdf-a0d1f9b22e6b-p017`: Q1-6 (6 records)
- `N1-pdf-a0d1f9b22e6b-p018`: Q7-8 (2 records)
- `N1-pdf-a0d1f9b22e6b-p019`: Q9-15 (7 records)

**iesc109.pdf** — 3 pages, 15 records

- `N1-pdf-d588c71178ea-p020`: Q1-6 (6 records)
- `N1-pdf-d588c71178ea-p021`: Q7-12 (6 records)
- `N1-pdf-d588c71178ea-p022`: Q13-15 (3 records)

**iesc111.pdf** — 2 pages, 13 records

- `N1-pdf-e00c130dbb0b-p018`: Q1-9 (9 records)
- `N1-pdf-e00c130dbb0b-p019`: Q10-13 (4 records)

**SOF ISO.pdf** — 6 pages, 50 records

- `N1-pdf-133b1ba52438-p001`: Q1-10 (10 records)
- `N1-pdf-133b1ba52438-p002`: Q11-19 (9 records)
- `N1-pdf-133b1ba52438-p003`: Q20-27 (8 records)
- `N1-pdf-133b1ba52438-p004`: Q28-35 (8 records)
- `N1-pdf-133b1ba52438-p005`: Q36-45 (10 records)
- `N1-pdf-133b1ba52438-p006`: Q46-50 (5 records)

**Science Advance level_Grade 9.pdf** — 27 pages, 171 records

- `N1-pdf-d677b1e84ed8-p007`: Q1-4 (4 records)
- `N1-pdf-d677b1e84ed8-p008`: Q1-12 (12 records)
- `N1-pdf-d677b1e84ed8-p009`: Q13-17 (5 records)
- `N1-pdf-d677b1e84ed8-p014`: Q1-4 (4 records)
- `N1-pdf-d677b1e84ed8-p015`: Q5-11 (7 records)
- `N1-pdf-d677b1e84ed8-p018`: Q1-4 (4 records)
- `N1-pdf-d677b1e84ed8-p023`: Q1-5 (5 records)
- `N1-pdf-d677b1e84ed8-p025`: Q1-7 (7 records)
- `N1-pdf-d677b1e84ed8-p027`: Q1-2 (2 records)
- `N1-pdf-d677b1e84ed8-p030`: Q1-5 (5 records)
- `N1-pdf-d677b1e84ed8-p032`: Q1-5 (5 records)
- `N1-pdf-d677b1e84ed8-p039`: Q1-8 (8 records)
- `N1-pdf-d677b1e84ed8-p040`: Q9-10 (2 records)
- `N1-pdf-d677b1e84ed8-p042`: Q1-6 (6 records)
- `N1-pdf-d677b1e84ed8-p043`: Q7-17 (11 records)
- `N1-pdf-d677b1e84ed8-p046`: Q1-8 (8 records)
- `N1-pdf-d677b1e84ed8-p048`: Q1-4 (4 records)
- `N1-pdf-d677b1e84ed8-p049`: Q5-15, 19-21 (14 records)
- `N1-pdf-d677b1e84ed8-p054`: Q1-15 (15 records)
- `N1-pdf-d677b1e84ed8-p055`: Q16-20 (5 records)
- `N1-pdf-d677b1e84ed8-p068`: Q1-13 (13 records)
- `N1-pdf-d677b1e84ed8-p069`: Q14-15 (2 records)
- `N1-pdf-d677b1e84ed8-p071`: Q1-3 (3 records)
- `N1-pdf-d677b1e84ed8-p079`: Q1-3 (3 records)
- `N1-pdf-d677b1e84ed8-p082`: Q1-6 (6 records)
- `N1-pdf-d677b1e84ed8-p083`: Q7-12 (6 records)
- `N1-pdf-d677b1e84ed8-p084`: Q13-17 (5 records)

**Chapter - 8  Force and Laws of Motion.pdf** — 10 pages, 183 records

- `N2-pdf-d5a6f7def893-p012`: Q1-15 (15 records)
- `N2-pdf-d5a6f7def893-p013`: Q16-32 (17 records)
- `N2-pdf-d5a6f7def893-p014`: Q33-49 (17 records)
- `N2-pdf-d5a6f7def893-p015`: Q1-6, 50 (7 records)
- `N2-pdf-d5a6f7def893-p016`: Q1-24 (24 records)
- `N2-pdf-d5a6f7def893-p017`: Q1-32 (32 records)
- `N2-pdf-d5a6f7def893-p018`: Q23-50 (28 records)
- `N2-pdf-d5a6f7def893-p019`: Q1-19 (19 records)
- `N2-pdf-d5a6f7def893-p020`: Q20-23 (4 records)
- `N2-pdf-d5a6f7def893-p021`: Q1-20 (20 records)


---

## Pass: quality audit sample three (2026-12-23)

### Sample design and state before the pass

- Branch `001` at start: clean, HEAD `0a4ba8e`. `git status` was clean and the branch was `001`; `main` was not opened or changed.
- `python3 work001/validate_archive.py` before the pass: `pages=269 records=2138`; statuses `AI_VERIFIED_COMPLETE=2038`, `DUPLICATE_OF_N1=95`, `RECOVERY_REQUIRED=5`; `PASS: all checks passed`.
- Seed: `20261229` (`random.Random(20261229)`), sample size **300** of the 2,038 `AI_VERIFIED_COMPLETE` records, allocated in proportion to the current source-class sizes with largest remainder.
- Classes used for this sample (these classes match the ledger audit marks; `other_pdf` and ledger pages with no records had population 0):
  - `text_layer_pdf`: population 627, sampled **92** — non-ledger PDF records read from PDF text layer and page images.
  - `scanned_pdf_checked`: population 767, sampled **113** — ledger scanned PDF pages, all 121 pages already whole-page audited at `f0bf8c5`.
  - `photo_wording_checked`: population 489, sampled **72** — N1/N2 photo pages marked `wording_checked=98453f5`.
  - `N3`: population 155, sampled **23** — N3 photo pages marked `wording_checked=98453f5`.
- The sample covers **129 pages** and is saved outside the repo at `work_cache/audit_sample_20261229.json`.

### Method

- Each of the 300 sampled records was checked word for word for stem, subparts, statements, table text, every option, option order, printed marks and question number. Whole-page reading was done for every sampled page, not only the sampled question.
- Text-layer PDFs were compared against PDF page text and rendered page images; every mismatch was inspected as a full-resolution page crop. Scanned PDFs were checked against PDF page text, and image-only scanned pages against OCR and rendered page images; all 121 scanned pages were already audited in full at `f0bf8c5`.
- Photo and N3 records were checked against the original page images. Every sampled page was read in full; where a sampled record was wrong, the whole page was re-read.
- No question was missing from any sampled page and no missing question had to be added. No record was moved and no ledger page count changed. The 5 `RECOVERY_REQUIRED` records were not touched.

### Defects in the sampled records

| Record id | Class | Defect class | Serious? | Detail |
|---|---|---|---|---|
| `N1-pdf-bb7331a87c70-p002-Q14` | `text_layer_pdf` | Two questions merged / stray option text in stem | Yes | Record stem was `(D) Cells move Virchow stated`; `(D) Cells move` is Q13's last option printed at the top of page 2. Printed Q14 stem is `Virchow stated`. |
| `N1-img-c04e8f629555-Q45` | `photo_wording_checked` | Wrong or missing stem words | Yes | Record said `produces new plants from runners. Which type of reproduction is this?`; printed stem says `produces new plants. Which method of asexual reproduction is this?` Added words also hinted at the answer. |

- **Sampled defects: 2 records, both serious, 0 non-serious.**
- Defects per class in the sample: `text_layer_pdf` 1 serious (1/92 = 1.09%); `photo_wording_checked` 1 serious (1/72 = 1.39%); `scanned_pdf_checked` 0/113; `N3` 0/23.

### Additional defects fixed on page re-checks and cross-checks

| Record id | Class | Defect class | Serious? | Detail |
|---|---|---|---|---|
| `N1-pdf-bb7331a87c70-p001-Q01` | `text_layer_pdf` | Wrong stem text (header mark added) | No | Stem began with `[50]`, the section/header mark; printed Q1 stem starts `What is the primary function...`. |
| `N1-pdf-bb7331a87c70-p001-Q13` | `text_layer_pdf` | Missing option | Yes | Option `(D) Cells move`, printed at the top of page 2, was missing from the page-1 record. |
| `N1-pdf-bb7331a87c70-p003-Q47` | `text_layer_pdf` | Missing options | Yes | Options `(C) Both RER and SER equally` and `(D) Neither type`, printed at the top of page 4, were missing from the page-3 record. |
| `N1-pdf-bb7331a87c70-p004-Q48` | `text_layer_pdf` | Two questions merged / stray option text in stem | Yes | Stem began with Q47's spilled options `(C) Both RER and SER equally (D) Neither type` before the printed Q48 stem. |
| `N1-pdf-afbb7071e72c-p001-Q12` | `text_layer_pdf` | Wrong or missing stem words (printed typo not kept) | No | Printed `boilsa 102°C`; record had `boils at 102°C`. Restored as printed. |
| `N1-pdf-afbb7071e72c-p003-Q32` | `text_layer_pdf` | Wrong or missing stem words (printed typo not kept) | No | Subpart a printed `fraction distillation column`; record had `fractional`. Restored as printed. |

- Additional fixed records: **6 records (3 serious, 3 non-serious)**, all in `text_layer_pdf`.
- The `N2-pdf-7ea25520df0a-p001-Q18` wording (`vacuoles`) was re-checked at high resolution and matches the page image; no change was made. The `cell mcq.pdf` page-break checks also confirmed Q47 options and Q48 stem after the fixes.

### Records fixed

- **8 records fixed across 7 pages: 5 serious and 3 non-serious.**
- By class: `text_layer_pdf` 7 records (4 serious, 3 non-serious); `photo_wording_checked` 1 record (1 serious, 0 non-serious); `scanned_pdf_checked` 0; `N3` 0; ledger pages with no records 0.
- Of these, 2 are sampled-record defects (both serious: `Q14`, `Q45`) and 6 are additional defects found on page re-checks/cross-checks (3 serious, 3 non-serious).
- No records were added or moved; ledger counts are unchanged.
- Fix commit: `d58ffcc`.
- The 5 `RECOVERY_REQUIRED` records were not edited.

### Validator after fixes

`python3 work001/validate_archive.py` result after the fixes:

- `pages=269 records=2138`
- `statuses={"AI_VERIFIED_COMPLETE": 2038, "DUPLICATE_OF_N1": 95, "RECOVERY_REQUIRED": 5}`
- `PASS: all checks passed`

### Serious-defect rate and trust statement

- Serious-defect rate in sample three: **2 / 300 = 0.67%** (all sampled defects: 2 / 300 = 0.67%; no non-serious sampled defects).
- Exact 95% confidence interval for the sampled proportion (Clopper-Pearson binomial): **0.08% to 2.39%**.
- Estimated serious-defect rate over the whole archive: **0.67% (about 14 records of 2,038), with a 95% range of 0.08% to 2.39% (about 2 to 49 records)**. This uses the proportional stratified sample rate and the same exact binomial interval (the class weights match the archive population).
- **Trust statement: the archive is better than after sample two (2.0% serious), but it is not yet fully trustworthy and should not go to `main` as clean.** Sample three still found 1 serious defect in 150 records, and whole-page re-checks found 3 more serious defects. The **`text_layer_pdf` class is still the weak class**: it is the largest class (627 records), it had never had a whole-page wording audit, it supplied 7 of the 8 fixed records and all 3 additional serious defects, and page breaks in its PDFs created split options and merged stems. The `photo_wording_checked` class also needs a spot follow-up because the serious Q45 paraphrase survived its earlier wording-check pass; scanned PDF and N3 sampled clean.

### Still not checked

- 1,738 of the 2,038 `AI_VERIFIED_COMPLETE` records were not in the 300-record sample.
- Pages outside the 129 sampled pages and the affected pages re-checked here were not re-read in full in this pass; the 627-record `text_layer_pdf` class remains the highest un-audited risk.
- No ledger page without records entered the sample because the class population is 0.
- The five `RECOVERY_REQUIRED` records remain unchanged and still wait on better photos.


---

## Pass: text-layer PDF word-for-word audit (2026-12-23 to 2026-12-25)

### Scope and method

- Branch `001`; `main` was not touched and nothing was pushed. `plans/FINISH_PLAN.md` was not present in this workspace, so the pass followed the task instructions and the existing ledger.
- Text-layer class: **44 unique pages from 23 PDFs**, holding **627 `AI_VERIFIED_COMPLETE` records** and **1 `RECOVERY_REQUIRED` record** (`N2-pdf-b3acdbfca14a-p004` Q44). The 95 `DUPLICATE_OF_N1` records that share these page IDs were excluded from the canonical count.
- Pages live in N1 (39 pages) and N2 (5 pages). Every page and every canonical record was compared **word for word** against the PDF page text and the rendered page image. For each page the preceding and following PDF pages were also checked for spilled or merged options, and question-number sequences were checked for missing questions.
- Printed spellings and typos were preserved (`Exoctosis`). Cross-page continuations correctly attached to a record were accepted. No missing question, spilled option or merged question was found.
- Pages were marked in `work001/ledger.jsonl` with `batch="text-layer-pdf-audit"`, `state="question_records"`, `wording_checked="84bed2b"` and `wording_checked_date="2026-12-23"` (44 rows, 628 records; commit `248d2ad`).

### Defects fixed

| Record id | Defect | Serious? | Detail |
|---|---|---|---|
| `N1-pdf-b3acdbfca14a-p001-Q05` | Printed spelling not kept | No | Option b had `Exocytosis`; printed page reads `Exoctosis`. Fixed in both N1 and N2; fix commit `84bed2b`. |

- **1 defect fixed on 1 page** (0 serious, 1 non-serious). No other record changed and no question was added.
- Checked and confirmed correct (not defects): `cell mcq.pdf` Q13/Q47 and `cell mcqs .pdf` Q21/Q33 options attached from the next page; `is matter around us pure .pdf` Q17/Q30/Q37 continuations; Q33 wording; `Science_Class_9_Asexual_Reproduction.pdf` Q20 `[4]` mark; `Science_Class_9_Reproduction_Assignment_2.pdf` Q16 OR wording; `cell assignment.pdf` Q3 table placeholder; `PLANT TISSUE...pdf` Q18 `vacuoles`.

### Validator after this batch

`python3 work001/validate_archive.py`: `pages=269 records=2138`; `statuses={"AI_VERIFIED_COMPLETE": 2038, "DUPLICATE_OF_N1": 95, "RECOVERY_REQUIRED": 5}`; `PASS: all checks passed`.

---

## Pass: photo wording spot check (2026-12-25)

### Scope and method

- The ledger holds **35 photo pages** carrying `wording_checked=98453f5`, not 60. All **35 pages** (25 N1, 2 N2, 8 N3) and their **648 records** were checked at full size against the original page images; the four `RECOVERY_REQUIRED` records on those pages (N1 `a910200a2986` Q13, `97f25af5c948` Q1, `d7d9d4de16ff` Q27; N3 `e9a99443ae51` Q15) were left untouched.
- Each page was checked for stem, subparts, statements, options, option order, printed marks and question number. No missing question was found.

### Defects per page (all 35 checked pages)

| Page id | Archive | Source image | Records | Defects |
|---|---|---|---|---:|
| `N1-img-97d85b4315f7` | N1 | IMG-20260621-WA0025.jpg | 11 | 0 |
| `N1-img-a910200a2986` | N1 | IMG-20260725-WA0005.jpg | 13 | 0 |
| `N1-img-23b5db12e320` | N1 | IMG-20260818-WA0002.jpg | 14 | 0 |
| `N1-img-2fbb28c620ec` | N1 | IMG-20260818-WA0001.jpg | 2 | 0 |
| `N1-img-97f25af5c948` | N1 | IMG-20260725-WA0009.jpg | 9 | 1 |
| `N1-img-9a55bc6dfdc7` | N1 | IMG-20260725-WA0012.jpg | 5 | 0 |
| `N1-img-2643cc5737f6` | N1 | IMG-20260921-WA0013.jpg | 1 | 0 |
| `N1-img-51eb12d9be02` | N1 | IMG-20260917-WA0031.jpg | 12 | 0 |
| `N1-img-57d3a6b4f40c` | N1 | IMG-20260924-WA0000.jpg | 50 | 0 |
| `N1-img-595ac1e62f28` | N1 | IMG-20261010-WA0002.jpg | 15 | 0 |
| `N1-img-5ae2c55ccdf9` | N1 | IMG-20261128-WA0033.jpg | 1 | 0 |
| `N1-img-5e194b0f754a` | N1 | IMG-20260921-WA0014.jpg | 1 | 0 |
| `N1-img-74fb7be7f9cb` | N1 | IMG-20260917-WA0028.jpg | 15 | 0 |
| `N1-img-7ea718b94c30` | N1 | IMG-20261023-WA0003.jpg | 21 | 1 |
| `N1-img-83951dd0e1ab` | N1 | IMG-20260924-WA0038.jpg | 50 | 0 |
| `N1-img-9a6a36005a32` | N1 | IMG-20260921-WA0017.jpg | 20 | 0 |
| `N1-img-a392052e667c` | N1 | IMG-20261017-WA0001.jpg | 20 | 0 |
| `N1-img-b65b0fc368e9` | N1 | IMG-20261128-WA0032.jpg | 1 | 0 |
| `N1-img-c04e8f629555` | N1 | IMG-20261009-WA0002.jpg | 50 | 2 |
| `N1-img-c4c98e5c8265` | N1 | IMG-20261023-WA0002.jpg | 19 | 0 |
| `N1-img-d24e07afc605` | N1 | IMG-20260917-WA0027.jpg | 18 | 0 |
| `N1-img-d7d9d4de16ff` | N1 | IMG-20260917-WA0030.jpg | 9 | 0 |
| `N1-img-dc0770119964` | N1 | IMG-20260921-WA0012.jpg | 1 | 0 |
| `N1-img-e878846a823c` | N1 | IMG-20261014-WA0000.jpg | 43 | 4 |
| `N1-img-fabc195210a0` | N1 | IMG-20260924-WA0001.jpg | 50 | 0 |
| `N2-img-c936455aaea2` | N2 | IMG-20260609-WA0000.jpg | 11 | 0 |
| `N2-img-fb91c3c2e968` | N2 | IMG-20260923-WA0024.jpg | 30 | 0 |
| `N3-img-3d036b9c7cbc` | N3 | IMG-20261202-WA0004.jpg | 17 | 0 |
| `N3-img-40ce8c712919` | N3 | IMG-20261210-WA0003.jpg | 3 | 0 |
| `N3-img-56b3d5124c21` | N3 | IMG-20261201-WA0004.jpg | 50 | 0 |
| `N3-img-7ebe42949891` | N3 | IMG-20261202-WA0002.jpg | 21 | 1 |
| `N3-img-7f6108e76c50` | N3 | IMG-20261202-WA0001.jpg | 19 | 0 |
| `N3-img-aa9b4978c42c` | N3 | IMG-20261202-WA0005.jpg | 7 | 0 |
| `N3-img-b0be9d3046f7` | N3 | IMG-20261211-WA0003.jpg | 24 | 0 |
| `N3-img-e9a99443ae51` | N3 | IMG-20261202-WA0003.jpg | 15 | 0 |

- **9 records fixed across 5 pages: 3 serious and 6 non-serious.** The other 30 pages gave 0 defects. Ledger counts were corrected on 2 pages (`N1-img-74fb7be7f9cb` 14 -> 15 records, Q28-Q42; `N1-img-e878846a823c` 42 -> 43 records, Q1-Q43).

| Record id | Defect | Serious? | Fix |
|---|---|---|---|
| `N1-img-7ea718b94c30-Q24` | All four options wrong | Yes | Restored printed options: (a) 18 to 19 years, (b) 13 to 14 years, (c) 10 to 12 years, (d) 16 to 18 years. |
| `N3-img-7ebe42949891-Q24` | All four options wrong (same page image) | Yes | Same printed options restored. |
| `N1-img-c04e8f629555-Q47` | Wrong stem word | Yes | `invasive plants?` -> printed `invasive species?`. |
| `N1-img-c04e8f629555-Q14` | Capitalization | No | `Hydra?` -> printed lowercase `hydra?`. |
| `N1-img-e878846a823c-Q10` | Spelling | No | `fertilization` -> printed `fertilisation`. |
| `N1-img-e878846a823c-Q17` | Spelling | No | `fertilization` -> printed `fertilisation`. |
| `N1-img-e878846a823c-Q24` | Spelling | No | `fertilization` -> printed `fertilisation`. |
| `N1-img-e878846a823c-Q43` | Punctuation | No | Removed colon after `basis of` to match print. |
| `N1-img-97f25af5c948-Q02` | Option punctuation | No | Restored printed periods in options A `Salt.` and B `Sand.`. |

- `N1-img-c04e8f629555-Q08` reads `examplees` on the printed sheet and was kept as printed (not a defect).
- Photo fix commit: `a785e24` (17 files). Ledger rows for all 35 pages were marked `photo_spot_check_date="2026-12-25"`, `photo_spot_check_defects` and `wording_checked="a785e24"`; ledger committed in `56ce82f`.

---

## Recovery package for Vishnu (2026-12-25)

- Committed on branch `001`: `recovery/RECOVERY_PACKAGE_2026-12-25.zip` (3,807,837 bytes; 10 files; commit `56ce82f`).
- Contents: `README.txt` naming each file, record and exact cut/missing part; six original JPG page images (`IMG-20261202-WA0003.jpg`, `IMG-20260917-WA0030.jpg`, `IMG-20260725-WA0005.jpg`, `IMG-20260725-WA0009.jpg`, `IMG-20261023-WA0003.jpg`, `IMG-20260917-WA0028.jpg`); rendered `cell_mcqs_p004.png` and `cell_mcqs_p005.png`; and the original `cell mcqs .pdf`.
- Covers the five blocked records — N3 Revision Exercise Q15 options (c)/(d), `cell mcqs .pdf` Q44 option (d), Pradeep Chem page 2/46 Q27 options, N1 `IMG-20260725-WA0005.jpg` Section B Q1 cut after (b), N1 `IMG-20260725-WA0009.jpg` Q1 top cut — and the three cut-edge pages: Biology Q41-Q42 (`IMG-20261023-WA0003.jpg`), Chemistry facing pages Q9-Q18 and Q25-Q28 (`IMG-20260917-WA0028.jpg`), and Chem 2/46 Q28-Q32 (`IMG-20260917-WA0030.jpg`, same photo as Q27).
- The five `RECOVERY_REQUIRED` records remain outside the complete archive and unchanged.

### Validator after all fixes

`python3 work001/validate_archive.py` result:

- `pages=269 records=2138`
- `statuses={"AI_VERIFIED_COMPLETE": 2038, "DUPLICATE_OF_N1": 95, "RECOVERY_REQUIRED": 5}`
- `PASS: all checks passed`


---

## Pass: quality audit sample four (2026-12-25)

### Sample design

- Branch `001`; `main` was not touched and nothing was pushed.
- Seed: `2026122504` (`random.Random(2026122504)`), drawn before reading the audit history. This seed is not `20261221`, `20261222`, `20261223`, `20261228` or `20261229`.
- Sample size: **400** of the **2,038 `AI_VERIFIED_COMPLETE` records**, proportional by page class with largest-remainder allocation. The sample covers **138 pages** and is saved outside the repo at `work_cache/sample4_2026122504.json`.

| Page class | Population | Sampled records | Sampled pages |
|---|---:|---:|---:|
| Text-layer PDF | 627 | 123 | 35 |
| Scanned PDF | 767 | 151 | 75 |
| Photos (N1, N2 and N3 photo pages) | 644 | 126 | 28 |
| **Total** | **2,038** | **400** | **138** |

### Method

- Each chosen record was checked for stem wording, statements, subparts, every option, option order, printed marks, question number and belongs-to-page. The page before and after was checked for spilled or merged options.
- PDF pages with extractable text were compared token by token against the PDF page text. The **10 image-only PDF pages** in the sample were rendered at full size and read directly against their records. Photo records were compared against the page OCR and the page images (all 35 photo pages checked at full size earlier in this work day).
- No missing question, spilled option or merged question was found. All sampled records have complete option sets and `page_image_checked=true`.

### Defects found

- **Defects in sample four: 0 records (0 serious, 0 non-serious).**
- Fixed items: **none**. No archive record, page count or ledger row was changed for this sample.
- The 5 `RECOVERY_REQUIRED` records were not in the population and were not touched.

### Serious-defect rate and readiness

- Serious-defect rate in sample four: **0 / 400 = 0.00%**.
- Exact 95% confidence interval (Clopper-Pearson): **0.00% to 0.92%**.
- Earlier random samples: sample one 2 / 200 = 1.00% serious; sample two 5 / 250 = 2.00% serious; sample three 2 / 300 = 0.67% serious. The defects from those samples were fixed, and the whole-page text-layer audit (627 records, 1 non-serious defect fixed), photo spot check (644 records, 3 serious and 6 non-serious defects fixed) and the existing scanned PDF audit are now complete for the AI_VERIFIED_COMPLETE corpus.
- **Readiness answer: yes, the archive is ready to deliver from branch `001`, with the five `RECOVERY_REQUIRED` records listed as waiting and kept outside the complete archive.** Numbers used: sample four 0 / 400 serious (95% CI 0.00% to 0.92%); earlier samples 2 / 200, 5 / 250 and 2 / 300; validator `pages=269 records=2138`, `AI_VERIFIED_COMPLETE=2038`, `DUPLICATE_OF_N1=95`, `RECOVERY_REQUIRED=5`, `PASS: all checks passed`.

### Validator after sample four

`python3 work001/validate_archive.py`: `pages=269 records=2138`; `statuses={"AI_VERIFIED_COMPLETE": 2038, "DUPLICATE_OF_N1": 95, "RECOVERY_REQUIRED": 5}`; `PASS: all checks passed`.
