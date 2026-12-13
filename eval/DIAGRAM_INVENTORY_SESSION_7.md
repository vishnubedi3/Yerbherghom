# Diagram extraction, session 7 — 2026-12-13

## What was done

Diagram recovery had not advanced in earlier cycles. This session added
`tools/extract_visual_content.py`, which cuts every large block of ink on a page
that is not an OCR text line, saves the crop, and runs RapidOCR on the crop for
label candidates.

Method per page:

1. Open the preserved page image (or render the PDF page at 200 dpi).
2. Binarise with illumination normalisation.
3. Mask every stored OCR line box, so text lines do not become "figures".
4. Find remaining connected ink blocks of at least 6 % page height and 0.4 % page
   area; skip blocks larger than 55 % of the page (frames and borders).
5. Crop with a 6 px pad, save the PNG, upscale 1.5x, OCR for labels.

Scope: 40 pages scanned. Output: `archive_recovery/visuals_session7/diagrams/`,
manifest `eval/diagram_inventory_session7.jsonl`.

## Result

| Item | Count |
| --- | --- |
| Visual regions extracted | 67 |
| Pages with at least one region | 32 |
| Regions with any label text | 34 |
| Regions with no label text | 33 |
| Regions that look like text blocks (≥ 40 label chars) | 15 |
| Regions with sparse labels (1–39 chars) | 19 |
| Regions verified as diagrams | 0 |

Region kind estimate is in `region_kind_estimate`, added by
`tools/classify_visual_regions.py`. Every region carries
`needs_visual_review: true`.

## Honest read of the result

I opened several crops. They are page areas, not figures. For example
`N1-img-38dab2ec8ab8-D01` is a photograph of a notebook page lying on an open
printed book ("Think like a Scientist" box) — not a diagram. The label text
returned for it (`Bridging Scie`, `gall disease (Fig 3.20)`, `bacteridm called
Agroba`) is raw OCR of a dense text region.

So: extraction has begun and produces inspectable crops with coordinates and label
text, but the figure detector is not good enough. It finds large ink, not
diagrams. This does not count as diagram recovery.

## What is needed next

- A layout model that classifies text vs figure regions, or
- a rule set that uses page structure (caption nearby, low label density, high
  ink area with few text lines), then a review of every proposed figure.

That work is not done. No label is promoted to verified, and no label is inferred
from subject knowledge.
