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
