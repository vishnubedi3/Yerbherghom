# Printed accuracy and reference transcription, session 7 — 2026-12-13

## Reference transcription

`eval/ground_truth/tissues_N1-img-83951dd0e1ab.jsonl` is the first reference
transcription in the project. It covers the Tissues worksheet page: header, five
section headers, all 50 questions, footer.

How it was made: I opened the page image in two halves at 1.55x and typed what is
visible. Spelling is the page spelling (`ameristematic` was a previous OCR
artefact; the page reads `a meristematic`). Nothing was completed from subject
knowledge. No line in it is marked unreadable, because all 50 lines are legible.

Limit: one reviewer (the agent). This is not independent human review, so it is a
reference transcription, not an independently verified ground truth. The tests
enforce that it is a plain reading of the page.

## Normalisation

Both texts: lowercase, Unicode NFKC, curly quotes flattened, whitespace collapsed
(`raw`). A second pass keeps only letters, digits and single spaces (`alnum`).
CER and WER are Levenshtein distances divided by reference length.

## Measurements on the Tissues page

| Engine output | CER (raw) | CER (alnum) | WER (alnum) | Number recall | Missing numbers |
| --- | --- | --- | --- | --- | --- |
| Stored full-page OCR (flat order) | 0.6196 | 0.6076 | 0.8585 | 0.96 | 1, 4 |
| Read-order rebuilt text | 0.1437 | 0.1244 | 0.7810 | 0.96 | 1, 4 |
| Line re-OCR, 2x, left column only | 0.7252 | 0.7211 | 0.8663 | 0.22 | most |
| TrOCR-small line crops | 0.9133 | 0.9158 | 0.9709 | 0.02 | most |

File: `eval/ocr_accuracy_session7.json`.

## Reading of the numbers

- Reading order matters a lot: the same stored text, put in page order, drops CER
  from 0.61 to 0.12. That is the shared reading-order fix from the previous
  session, measured on one page with a real reference.
- WER stays high (0.78) because the stored OCR joins words
  (`RUDRAKSHAACADEMY`, `Whatisatissue`). Character accuracy can be good while word
  accuracy is bad. Any word-level target needs a de-spacing step first; that step
  does not exist yet and would risk inventing word boundaries.
- The 4 % CER/WER target is NOT met. Best measured CER on one printed page is
  12.4 %; best WER is 78.1 %.
- Previous reported figures (20.5 % CER / 24.0 % WER) came from two other
  references. They are not directly comparable to this page and are left as they
  were.

## Error categories seen

| Category | Example | Count on this page |
| --- | --- | --- |
| Missing spaces | `Namealabelleddiagramof aneuron` | everywhere |
| Dropped leading number | `Whatisatissue?` (Q1) | 1 |
| Dropped leading number | Q4 | 1 |
| Substitution | `ameristematic` for `a meristematic` | 1 |
| Punctuation loss | question marks absorbed into the next token | frequent |

The missing 1 and 4 are not reading-order failures: no box exists for them. They
are recovered by line re-OCR, see `eval/MISSING_NUMBER_RECOVERY_SESSION_7.md`.

## Next step for printed OCR

De-spacing is the single largest error source. A dictionary-based word splitter
using a fixed word list from the same archive would fix many errors, but it can
also invent words, so it must be scored per line and reviewed. Not done here.
