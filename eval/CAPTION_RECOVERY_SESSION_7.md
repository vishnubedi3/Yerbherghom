# Caption recovery, session 7 — 2026-12-13

## Method

Stored OCR lines were scanned for caption keywords (`fig`, `figure`, `table`,
`diagram`, `flowchart`, `graph`, `chart`) and kept when shorter than 160
characters. Each hit keeps its page, bbox and engine score. Manifest:
`eval/caption_inventory_session7.jsonl`.

## Result

| Item | Count |
| --- | --- |
| Caption candidates | 5 |
| Verified captions | 0 |

The five hits:

| Page | Text candidate | Reading |
| --- | --- | --- |
| N1-img-38dab2ec8ab8 | `Fig.8.5:Planetary model` | likely a real figure caption |
| N1-img-38dab2ec8ab8 | `the atom (Fig.` | wrapped caption fragment, incomplete |
| N1-img-38dab2ec8ab8 | `Fig.3.19:Regeneration of a carrot plart` | likely a real caption; `plart` is an OCR error for `plant` |
| N1-img-38dab2ec8ab8 | `ExplainThomson's atomicmodel withasuitable diagram` | question text, not a caption |
| N1-img-38dab2ec8ab8 | `ctomgiving diagram:` | question text fragment, not a caption |

So two candidates look like true captions, one is a fragment, and two are false
positives caused by the word "diagram" inside a question.

## Limits

- Keyword matching finds words, not captions. Page structure (caption below a
  figure) is not checked.
- The text is raw OCR and is not corrected. `plart` is recorded as `plart`.
- Only OCR text was searched, so a caption that OCR missed is invisible here.
