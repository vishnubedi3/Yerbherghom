# Diagram and visual-content recovery — 2026-12-12

**Branch:** `001`. **Source:** `archive_recovery/diagrams/diagram_inventory.jsonl`
(1,919 records), `archive_recovery/tables/table_inventory.jsonl` (74),
`archive_recovery/mathematics/equation_inventory.jsonl` (593).

## 1. What exists today

| Content | Records | Pages | Verification |
|---|---:|---:|---|
| Visual elements (extracted images) | 1,919 | 684 | `extracted_awaiting_visual_review` (all) |
| - stored embedded images | 1,789 | — | unverified |
| - photographed pages kept in place | 104 | — | unverified |
| - rendered page crops (fallback) | 25 | — | unverified |
| - rendered inline | 1 | — | unverified |
| Tables (native-text pages) | 74 | 71 | `detected_unverified` (all) |
| Equation/formula lines | 593 | — | `unverified_heuristic` (all) |

## 2. Classification of visual elements

| Category | Count |
|---|---:|
| unclassified | 1,790 |
| photographed_page | 104 |
| page_with_nested_images | 25 |

All 1,919 elements are `unclassified` as to type (biological diagram, apparatus,
graph, etc.). No labels, captions, or figure numbers have been recovered.
The extracted JPEGs exist under `archive_recovery/diagrams/originals/`.

## 3. Label recovery status

Not performed. Region-based OCR on diagram crops has not been run. Rotated
text, small labels, arrows and crowded scientific diagrams are not yet handled.
Each visual element keeps its source page, coordinates and extracted image
path, so label recovery can be added without re-extracting.

## 4. Table recovery status

74 tables on 71 native-text pages have row/column counts and cell text
extracted, plus a Markdown rendering. Cells are unverified (`detected_unverified`).
No table has been checked against its source page.

## 5. Mathematical content status

593 equation/formula lines: 335 from the native text layer, 258 from OCR.
All marked `unverified_heuristic`. Ordinary prose recognition is not proof
that the mathematical content is correct. Superscripts, subscripts, fractions
and Greek symbols need separate checking.

## 6. What is NOT recovered

- Diagram type classification (biological, chemical, circuit, graph, map, etc.).
- Diagram labels and captions.
- Label-to-structure links.
- Verified table cells.
- Verified mathematical expressions.
- Hand-drawn illustrations beyond extracted images.

## 7. Next actions

1. Classify the 1,919 visual elements by type using page context and image size.
2. Run region-based OCR on diagram crops for labels; handle rotation.
3. Verify table cells against source pages.
4. Check equation lines for superscript/subscript/Greek symbol errors.
5. Link each visual element to its question or assignment where applicable.
