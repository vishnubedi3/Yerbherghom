# Facing-page recovery note — 2026-12-26, updated 2026-12-27

Page row: `N1-img-74fb7be7f9cb` (Pradeep's Science: Chemistry, printed page 2/47).
Cut facing page: the short-answer page in the background of the top strip of the held photos.

## Result (after the 2026-12-27 aligned-composite check)

- **Recovered from the held photos: 2 of 14** — Q10 and Q11. Two records added: `N1-img-74fb7be7f9cb-Q10` and `N1-img-74fb7be7f9cb-Q11`.
- **Not recovered: 12 of 14** — Q9, Q12, Q13, Q14, Q15, Q16, Q17, Q18, Q25, Q26, Q27, Q28. Each is still cut; the seen words and the exact missing words are listed below.
- **Owner ruling (2026-12-26, second ruling):** Chemistry facing-page Q9-Q18 and Q25-Q28 stay in scope. The held photos are good enough. No new photo is needed.
- **Owner ruling (2026-12-27):** the questions stay in scope and must be recovered from the held photos. Method: one aligned composite of the cut page from `IMG-20260917-WA0028.jpg` and `IMG-20260917-WA0030.jpg`, read at 4x-6x, word by word. The MCQ full-page comparison path is dropped (settled wrong).
- **Rule used:** no word was guessed or completed from grammar or memory. A record was added only when every word was seen in the composite or in a second crop. No text was copied from the Rudraksha worksheet PDF.
- **Composite image:** `eval/FACING_PAGE_COMPOSITE_2026-12-27.png` (4285x3200, levelled +22°, 5x upscale of the page region). The transform was solved with SIFT feature matching between the page in WA0030 and the same page in WA0028 (223 inliers). The homography maps WA0030 full-image coordinates to WA0028 coordinates; WA0030 was warped onto WA0028 and only the page regions were blended.

## 2026-12-27 aligned-composite reading (all 14 numbers)

Word-by-word reading of the composite. `[cut]` marks the place where the line leaves both photos.

| Q | Status | Seen text | Missing word(s) |
|---|---|---|---|
| 9 | CUT | `What difference in the property of two miscible liquids enables their separation by fractional distilla[cut]` | the last letters of `distillation` (`tion`) and the end punctuation; the line runs into the page gutter shadow in WA0028 and the page edge curves out of view in WA0030 |
| 10 | **RECOVERED** | `Name one pair of substances whose mixture can be separated by fractional distillation.` | none |
| 11 | **RECOVERED** | `Name one pair of liquids which can be separated by using a separating funnel.` | none |
| 12 | CUT | `State whether the following statements are true or false:` (stem complete) + `(a) Alcohol can be separated from a mixture of alcohol and water by a separa[cut]` + `(b) Salt and water can be recovered from an aqueous salt soluti[cut]` | rest of (a) after `separa` (the rest of `separation` and any following words and punctuation); rest of (b) after `soluti` (the rest of `solution` and any following words and punctuation); any later subpart lines. In WA0028 the foreground page edge cuts (a) and (b); WA0030 and WA0031 cut earlier |
| 13 | CUT | `Name the source from which nitrogen and oxy[cut]` | rest of `oxygen` and all following words and punctuation |
| 14 | CUT | `Name the process by which the various gases of[cut]` | all words and punctuation after `of` |
| 15 | CUT | `A carpenter wants to separate iron nails fro[cut]` and on the next line `choose?` | the rest of the first line after `fro`, and the words between the first line and `choose?`; the middle of the stem is hidden by the foreground page in WA0028 and by the photo edge in WA0030/WA0031 |
| 16 | CUT | `Name any two solid substances whose[cut]` | all words and punctuation after `whose` |
| 17 | CUT | `Name one pair of substances who[cut]` | the rest of `who` (or `which`) and all following words and punctuation |
| 18 | CUT | `How will you separate a mixture[cut]` | all words and punctuation after `mixture` |
| 25 | CUT | `Name the proc[cut]` | rest of the first word and all following words (WA0031 only; WA0028/WA0030 do not reach Q25) |
| 26 | CUT | `Name the ap[cut]` | rest of the second word and all following words (WA0031 only) |
| 27 | CUT | `What dif[cut]` and subpart line `(a) Name[cut]` | rest of the stem and both subparts (WA0031 only) |
| 28 | CUT | `A[cut]` | rest of the stem (WA0031 only) |

Plain statement on the cuts: for the 12 cut numbers the missing words fall outside both WA0028 and WA0030 (and outside WA0031 as well, where its right edge or the foreground page cuts the line). Proof crops: `crops3/v2_q9_11_ends.png` (Q9 end in the gutter), `crops3/v2_q12_18.png` (Q12(a)(b) and Q13-Q18 cut at the WA0028 foreground page edge), `crops3/v2_lines9_12.png` and `crops3/v2_check_q10_11.png` (Q10 and Q11 complete), `crops3/WA0027_cutpage.png` (WA0027 cuts earlier). The stitch shows no photo in which those words are visible; they are not guessed here.

## Step 1 (2026-12-26) — per-number fragment before the composite

All photos are 900x1600 pixels. Pixel boxes are x0,y0,x1,y1 in that photo. The cut facing page has one column. In WA0028 the photo's left edge cuts the first word of each line; in WA0030 and WA0031 the photo's right edge (x=900) cuts the line end; in WA0031 the foreground page edge also cuts Q25-Q28. This table is superseded by the composite reading above for Q9-Q18; it still records the found cuts.

| Q | Exact readable fragment (cut marked `[cut]`) | Where the cut falls | Photo(s), pixel box |
|---|---|---|---|
| 9 | WA0030: `9. What difference in the pro[cut]`; WA0028: `difference in the property of two miscible liquids enables their separation by fractional distillation` | WA0030: right photo edge; WA0028: left photo edge cuts `What`; composite shows the line ends in the gutter shadow. | WA0030 x=620..900, y=10..120; WA0031 x=620..900, y=0..150; WA0028 x=0..900, y=20..210 |
| 10 | WA0030: `10. Name one pair of sub[cut]`; WA0028: `one pair of substances whose mixture can be separated by fractional distillation` | Joined by the composite; full sentence with period seen. | WA0030 x=620..900, y=10..120; WA0031 x=620..900, y=0..150; WA0028 x=0..900, y=20..220 |
| 11 | WA0030: `11. Name one pair of[cut]`; WA0028: `one pair of liquids which can be separated by using a separating funnel` | Joined by the composite; full sentence with period seen. | WA0030 x=620..900, y=10..120; WA0031 x=620..900, y=0..160; WA0028 x=0..900, y=20..230 |
| 12 | `State whether the following statements are true or false:` then `(a) Alcohol can be separated from a mixture of alcohol and water by a separa[cut]` and `(b) Salt and water can be recovered from an aqueous salt solutio[cut]` | (a) and (b) are cut by the foreground page edge in WA0028 and by the photo edge in WA0030/WA0031. | WA0030 x=620..900, y=20..160; WA0031 x=560..900, y=20..170; WA0028 x=0..560, y=90..330 |
| 13 | WA0028: `13. Name the source from which nitrogen and oxy[cut]`; WA0031: `Name the source from which nitrogen an[cut]`; WA0030: `Name the source from which nitrogen a[cut]` | WA0028: foreground page edge; WA0030/WA0031: right photo edge. | WA0028 x=80..560, y=140..260; WA0031 x=560..900, y=100..240; WA0030 x=560..900, y=100..240 |
| 14 | WA0031: `14. Name the process by which the various g[cut]`; WA0030: `Name the process by which the various[cut]`; WA0028: `Name the process by which the various gases of[cut]` | WA0031: right photo edge; WA0028: foreground page edge. | WA0031 x=560..900, y=100..240; WA0030 x=560..900, y=100..240; WA0028 x=80..560, y=140..260 |
| 15 | `15. A carpenter wants to separate iron[cut]`; next line `choose?` | First line cut at right photo edge (WA0031) and foreground page edge (WA0028/WA0030). The middle of the stem is not visible. | WA0031 x=700..900, y=120..230; WA0030 x=560..900, y=100..240; WA0028 x=80..560, y=140..260 |
| 16 | WA0031: `16. Name any two solid substance[cut]`; WA0030: `Name any two solid substa[cut]`; WA0028: `Name any two solid substances whose[cut]` | Right photo edge / foreground page edge. | WA0031 x=560..900, y=100..240; WA0030 x=560..900, y=100..240; WA0028 x=80..560, y=140..260 |
| 17 | WA0031: `17. Name one pair of substance[cut]`; WA0030: `Name one pair of subs[cut]`; WA0028: `Name one pair of substances who[cut]` | Right photo edge / foreground page edge. | WA0031 x=560..900, y=120..260; WA0030 x=560..900, y=120..260; WA0028 x=80..560, y=140..260 |
| 18 | WA0031: `18. How will you separate a mixture of[cut]`; WA0030: `How will you separa[cut]`; WA0028: `How will you separate a mixture[cut]` | WA0031: foreground page edge; WA0030/WA0028: foreground page edge. | WA0031 x=540..900, y=175..275; WA0030 x=560..900, y=160..260; WA0028 x=80..560, y=140..260 |
| 25 | WA0031: `25. Name the proc[cut]` | Foreground page edge after the first word. | WA0031 x=470..780, y=245..340 |
| 26 | WA0031: `26. Name the ap[cut]` | Foreground page edge after the first word. | WA0031 x=470..780, y=245..340 |
| 27 | WA0031: `27. What dif[cut]`; subpart line `(a) Name[cut]` | Foreground page edge. The rest of the stem and both subparts are cut. | WA0031 x=470..780, y=245..340 |
| 28 | WA0031: `28. A[cut]` | Foreground page edge after the first letter. | WA0031 x=470..720, y=250..380 |

Notes:
- The cut facing page is a short-answer page. Its numbering runs Q4-Q29. The gap rows are the 14 numbers above.
- WA0027 shows only the upper part of this cut page (Q4-Q12 fragments) and no Q25-Q28.

## Step 2 (2026-12-26) — comparison with the same number on the four full pages

The four full pages we hold are all multiple-choice pages of the same book. None of their questions at these numbers has the wording of the cut short-answer page. This path is dropped as of the 2026-12-27 ruling (settled wrong); the table is kept only as a record of the earlier check. No MCQ text was used for the facing-page records.

| Q | Full page and same-number question | Comparison |
|---|---|---|
| 9 | 2/45 (WA0027, `N1-img-d24e07afc605`) Q9: `Which of the following is a heterogeneous mixture ?` | Different question. |
| 10 | 2/45 Q10: `Which one of the following is not a heterogeneous mixture ?` | Different question. |
| 11 | 2/45 Q11: `Which of the following pairs does not contain both elements ?` | Different question. |
| 12 | 2/45 Q12: `Which one of the following sets contains only metalloids ?` | Different question. |
| 13 | 2/45 Q13: `Which of the following elements are liquid metals ?` | Different question. |
| 14 | 2/45 Q14: `Elements which are liquids slightly above room temperature are` | Different question. |
| 15 | 2/45 Q15: `Which of the following elements are solid non-metals ?` | Different question. |
| 16 | 2/45 Q16: `Which of the following is a liquid non-metal ?` | Different question. |
| 17 | 2/45 Q17: `Which of the following are radioactive elements ?` | Different question. |
| 18 | 2/45 Q18: `Which of the following statement/s is/are correct ? ...` | Different question. |
| 25 | 2/46 (WA0030, `N1-img-d7d9d4de16ff`) Q25: `A student mixed 7 g of iron filings ...` | Different question. |
| 26 | 2/46 Q26: `Which of the following is not a chemical change ?` | Different question. |
| 27 | 2/46 Q27: `In which of the following chemical changes ...` | Different question. |
| 28 | 2/47 (WA0028, `N1-img-74fb7be7f9cb`) Q28: `Which of the following is a chemical change?` | Different question. |

The 2/48 page (WA0031, `N1-img-51eb12d9be02`) holds Q43-Q54 only, so it has no same-number question for Q9-Q18 or Q25-Q28.

## Step 3 / Step 4 — outcome

- Q10 and Q11: every word and the end period seen in the composite; records `N1-img-74fb7be7f9cb-Q10` and `N1-img-74fb7be7f9cb-Q11` added to `work001/N1/records/N1-img-74fb7be7f9cb.jsonl`, page data, page text, manifest and ledger. Both photos and the composite are named in each record's check metadata.
- Q9, Q12-Q18 and Q25-Q28: cut with the missing words listed above; no record added.
- Page count: 15 records → 17 records (Q10, Q11, Q28-Q42).

## Step 5 — larger copies and OCR cache

- No larger copy exists. Every copy of WA0027, WA0028, WA0030 and WA0031 under `archives/src/needed1`, `tmp_view` and `work_cache/recovery_build` is 900x1600 pixels.
- The OCR cache `work_cache/photo_ocr` holds only text of the foreground pages for these photos. It has no text from the cut facing page beyond the fragments above.

## Archive data and validation (2026-12-27)

- Updated: `work001/N1/records/N1-img-74fb7be7f9cb.jsonl` (17 records), `work001/N1/data/N1-img-74fb7be7f9cb.json`, `work001/N1/pages/N1-img-74fb7be7f9cb.txt`, `work001/N1/manifest.json` (page 15→17, N1 totals 1558→1560), `work001/ledger.jsonl` (page row `question_records` 15→17).
- Added: `eval/FACING_PAGE_COMPOSITE_2026-12-27.png`.
- `work001/validate_archive.py`: `pages=269 records=2140`, `statuses={"AI_VERIFIED_COMPLETE": 2045, "DUPLICATE_OF_N1": 95}`, `PASS: all checks passed`.
- `recovery/RECOVERY_PACKAGE_2026-12-26.zip`: not rebuilt this turn (owner ruling).
