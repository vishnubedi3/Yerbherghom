# OCR reference drafts

The text files in this directory are **provisional reference drafts**, not gold-standard transcriptions. They were prepared by a prior agent workflow and have not been independently checked character-by-character against the original source photographs.

- Each reference uses the source image filename plus `.txt` (for example, `IMG-20260725-WA0012.jpg.txt`).
- `manifest.json` records that the references are unverified and ineligible for acceptance testing.
- `python eval/make_gt.py` regenerates drafts here; it does not modify the legacy files or source archives.
- `eval/ground_truth/` is a legacy directory of text references with misleading `.jpg` suffixes, not a source-image directory.
- The original photographs are expected under the ignored archive extraction directories `archives/needed1/` and `archives/needed2/`.
- Evaluators refuse to run by default. `--allow-provisional` enables diagnostic comparisons only; the output remains blocked from acceptance.

Acceptance requires independently verified references, at least 96% character accuracy and 96% word accuracy on every mandatory test item, and the same thresholds on each archive aggregate and the combined aggregate.
