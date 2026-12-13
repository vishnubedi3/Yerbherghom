# Source-to-output audit, session 7 — 2026-12-13

This audit compares the source archive with what the outputs actually contain.
Counts come from the files named beside them. `NOT ESTABLISHED` means the number
is unknown and is not guessed.

## Reconciliation

| Content category | Identified | Candidate | Recovered | Verified | Partial | Unresolved |
| --- | --- | --- | --- | --- | --- | --- |
| Pages | 771 (`pages/page_inventory.jsonl`) | 276 (`page_recovery_session7.jsonl`) | 276 have a record | 0 | 31 | 225 classified only; 20 candidate-only |
| Assignments | NOT ESTABLISHED | NOT ESTABLISHED | 0 | 0 | 0 | all |
| Questions | 298 addresses | 298 | 298 have engine text | 0 | 264 | 34 |
| Subquestions | 6 recorded | 6 | 6 | 0 | 6 | 0 |
| Diagrams | NOT ESTABLISHED | 67 regions | 67 crops | 0 | 0 | all 67 |
| Diagram labels | NOT ESTABLISHED | 34 regions with label text | same | 0 | 0 | all |
| Captions | NOT ESTABLISHED | 5 | 5 text strings | 0 | 0 | 5 |
| Tables | NOT ESTABLISHED | 15 regions | 15 crops | 0 | 0 | all |
| Table cells | NOT ESTABLISHED | 42 strings | 42 | 0 | 0 | all |
| Formulas | NOT ESTABLISHED | 63 pattern matches | 0 verified | 0 | 0 | 63 |
| Handwritten regions | NOT ESTABLISHED | NOT ESTABLISHED | 0 | 0 | 0 | all |

## Statements that the evidence supports

- Every one of the 51 pages that carries candidate addresses now has a page record
  with its candidate count and status (`eval/page_recovery_session7.jsonl`).
- Every page in the archive inventory has at least one record in the 276-page
  classification, but 495 inventory rows (mostly PDF pages) are not tracked in the
  recovery manifests. That gap is real and is not closed this session.
- Manually confirmed numbers missing from OCR (Tissues 1, 4, Journey 1) are now
  recovered as engine text from the source, with bboxes and raw files.
- No page is marked `VERIFIED`. Handwriting and visual content are unchecked.
- The six-page regression suite still passes, and the old 298-record manifest is
  unchanged.

## Statements the evidence does not support

- "All 298 candidates are verified." False: 264 are partially verified by one
  reviewer, 34 remain candidates.
- "Diagram recovery has started." Only region extraction has started, and the
  regions are mostly not diagrams. No diagram is catalogued as a figure.
- "Handwriting is solved." False: TrOCR recovers almost no numbers and invents
  fluent text on some lines.
- "Printed OCR meets 4 %." False: 12.4 % CER on the one reference page.
- "The archive is complete." False: 495 inventory pages have no recovery record,
  and non-prose content is largely unextracted.
