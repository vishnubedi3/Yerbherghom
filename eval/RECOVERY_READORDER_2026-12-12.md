# Column-aware reading order — what the 276 open pages yielded

**Date:** 2026-12-12. **Branch:** `001`. **Tool:** `tools/recovery_readorder.py`.

## 1. The defect this fixes

The recovery pipeline reads OCR text in the order the engine returns it, then
applies one regular expression per line. On a worksheet that order is wrong:

- the question number is its own OCR box, so `1.` lands on one line and
  `What is a tissue?` on another;
- a two- or four-column worksheet is interleaved, so line *n* of column 1
  follows line *n* of column 4.

The rule then finds nothing and the page is filed as "rules did not match",
although the questions are printed plainly on it. That was the state of 105
typed pages and 171 unreadable-text pages: 276 open pages, 0 question
addresses on any of them.

## 2. What the tool does

1. Merge the stored OCR boxes into column clusters by x-interval overlap.
2. Inside a cluster, pair each bare number box (`7.`, `(c)`, `3`) with the
   nearest text box at the same height, and prefix it to that line.
3. Sort the cluster by the top of the box, so reading order follows the paper.
4. Run the same rules as `tools/recovery_questions.py` on the rebuilt text.
5. If a page has no OCR boxes at all, use the PDF's own text layer line boxes
   (`page.get_text("dict")`) through the same three steps. 47 of the open pages
   are in that state: they have a native text layer, never went through OCR, and
   the flat text also failed the rules.

No character is changed and no image is re-OCRed. Only line order and the
position of a number relative to its line change, so every address still points
at engine or text-layer text that already existed.

## 3. Result on the 276 open pages

| Measure | Value |
|---|---:|
| Pages in the open list | 276 |
| Pages processed | 276 |
| Pages that now yield a numbered line | 26 |
| Numbered addresses found | 249 |
| - from OCR boxes | 137 |
| - from the native text layer | 112 |
| Addresses that were found before | 0 |
| Pages still without any question numbering | 250 |
| Multi-column pages detected | 78 |

Rule split of the 249 addresses: 243 `number_dot`, 3 `paren_number`,
3 `roman`. Option lines such as `(A) Protein synthesis` were not counted as
questions; the parentheses rule needs a digit.

## 4. The pages that changed, largest first

| Page | Source file | Addresses |
|---|---|---:|
| `N1-img-fabc195210a0` | `IMG-20260924-WA0001.jpg` | 48 |
| `N1-img-83951dd0e1ab` | `IMG-20260924-WA0038.jpg` | 43 |
| `N1-pdf-afbb7071e72c-p001` | `is matter around us pure .pdf` p1 | 20 |
| `N1-img-a392052e667c` | `IMG-20261017-WA0001.jpg` | 19 |
| `N1-pdf-bb7331a87c70-p002` | `cell mcq.pdf` p2 | 19 |
| `N1-pdf-bb7331a87c70-p003` | `cell mcq.pdf` p3 | 15 |
| `N1-pdf-bb7331a87c70-p001` | `cell mcq.pdf` p1 | 13 |
| `N1-pdf-b3acdbfca14a-p002` | `cell mcqs .pdf` p2 | 12 |
| `N1-pdf-b3acdbfca14a-p003` | `cell mcqs .pdf` p3 | 12 |
| `N1-pdf-b3acdbfca14a-p004` | `cell mcqs .pdf` p4 | 11 |
| 16 further pages | photographs and single pages | 1-6 each |

Printed worksheets now readable in order:

- `is matter around us pure?` — 17 numbered questions (1-17, no gap). The
  header reads `Rudraksha academy / STD 9 Science [Exploration] / Total Marks :
  104`, and the questions run from "Write one property of colloids" through
  short-answer item 12.
- `cell mcq.pdf` — MCQs with four options each, from "What is the primary
  function of lysosomes in a cell?" onward.
- `cell mcqs .pdf` — the same style over pages 1-5.
- `IMG-20260924-WA0038.jpg` — the tissues worksheet. See section 5.

## 5. Two worksheets with close to a full numbered run

The number sequences per page were checked for gaps:

| Page | Numbers found | First-last | Missing inside the range |
|---|---|---:|---:|
| `N1-img-83951dd0e1ab` (tissues) | 43 | 3-50 | 5 |
| `N1-img-fabc195210a0` | 48 | 2-50 | 1 |

The tissues worksheet was opened as an image and read: it is a printed
`RUDRAKSHA ACADEMY / CLASS 9 - SCIENCE ASSIGNMENT`, `CHAPTER: TISSUES`,
`Total Questions: 50`, in five sections (A very short 1-10, B short 11-20,
C 21-30, D 31-40, E 41-50). The rebuilt text keeps that section order and
pairs most numbers with their question, for example

```
Section A-VeryShortAnswerQuestions(1-10)
Whatis atissue?
6. Name thethreetypesofsimplepermanenttissues.
2 Why are tissues important inmulticellular
7. What is themain function of parenchyma?
```

Pairing is not perfect. Number 6 sits in front of question 1's text, and the
spelling is the engine's, not the paper's. The page is recoverable; the text is
not yet verified.

## 6. What this does and does not show

Shown:

- 26 pages that produced no question address now produce 249 numbered lines.
- 3 printed worksheet sets (`cell mcq`, `cell mcqs`, `is matter around us
  pure?`) are readable in order from their native text layer, with no OCR pass.
- The tissues worksheet is readable from its photograph at 300 dpi OCR.

Not shown:

- No human has checked the 249 lines against the paper. They stay
  `unverified_rules_over_reordered_ocr`.
- A one-row error is possible where a number box and its text box differ in
  height by more than the tolerance. The tissues page shows at least one.
- 250 pages of the 276 still yield no numbering. Most are handwritten notes.
- Gaps inside a numbered run (5 numbers on the tissues page, 1 on the other)
  are not explained. They can be a missed OCR box or a number that the paper
  does not print.

## 7. Reproduce

```bash
python tools/recovery_readorder.py --out RECOVERY [--redo]
```

Output: `RECOVERY/readorder/text/<page_id>.txt` (rebuilt text),
`RECOVERY/readorder/results.jsonl` (per page: columns, addresses, rules),
`RECOVERY/readorder/summary.json`.
