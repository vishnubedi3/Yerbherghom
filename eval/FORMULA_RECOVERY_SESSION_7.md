# Formula recovery, session 7 — 2026-12-13

## Method

Stored OCR text was scanned for patterns that can mark scientific notation:
element-plus-digit (`H2O`), `=`, `→`, `⇌`, temperatures (`°C`), units (`cm2`,
`cm3`), and ion signs. Each hit keeps page, bbox, engine score and the matched
string. Nothing is converted to proper notation. Manifest:
`eval/formula_inventory_session7.jsonl`.

## Result

| Item | Count |
| --- | --- |
| Pattern matches | 63 |
| Plausible chemistry strings | few, see below |
| Verified formulas | 0 |

## Inspection

Most matches are not formulas. Examples from the manifest: `A2`, `O11`, `O12`,
`J3`, `S9`, `G4`, `Bn1001`, `Z203`, `H31`, `E9`. These come from handwriting
pages where the OCR reads letters and digits as one token, and from printed table
values.

A small number look like real chemistry that the OCR partly got right:
`Co2`, `H202` (probably `H2O2`), `Na2Co`, `C2HCOOCH3`, `K2SoLy`, `No3`.
These are recorded as raw strings. None is corrected, because correcting
`H202` to `H2O2` would be an interpretation, not a recovery.

The 26 `=` matches are equation separators in worked answers. They are recorded
because they show where equations exist, but no equation is reconstructed.

## Limits

- Subscripts and superscripts are flattened by the OCR, so `H2O` and `H₂O` are
  indistinguishable in the stored text.
- Greek symbols, fractions and square roots are not handled at all.
- No visual formula region was cropped yet; all matches come from OCR text only.
- The 4 % CER target is not relevant here, but nothing in this file is verified.
