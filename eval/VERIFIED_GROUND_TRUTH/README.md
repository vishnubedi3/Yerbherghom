# Verified ground-truth transcripts

These files are the only reference transcripts in this repository that were
transcribed directly from the source image by reading it, not produced by OCR.

| File | Source image | Archive | SHA-256 of source | Content |
|---|---|---|---|---|
| `IMG-20260818-WA0002.txt` | `IMG-20260818-WA0002.jpg` | Needed (N1) | `23b5db12e32008a3614abf2d5687d1807282f6598438f529823574b71b6c122d` | Printed textbook page: Atomic Foundations MCQs 60–70 and HOTS 71–73 |
| `IMG-20261121-WA0005.txt` | `IMG-20261121-WA0005.jpg` | Needed (N1) | `2ae066b2e8cf2d5d8055dc119d385b407e16c9e19c52bb22e34d0bacf88bca50` | Handwritten worksheet "Atoms and Molecules", 9 questions |

## Limits of this reference set

- Two images are not enough to represent 215 archive entries. The measured
  figures below describe these two pages only.
- The transcripts were made by the same agent that runs the OCR pipeline.
  They are an independent read of the pixels, but they are **not** a second
  human reviewer. Treat them as agent-verified, not human-verified.
- Text that could not be read is not guessed. Both chosen pages are fully
  legible, so no `[unreadable]` markers were needed.
- Rejected image: `IMG-20260918-WA0015.jpg` is a rotated answer key partly
  covered by a finger. It was excluded because a complete reference cannot be
  written for it.

## How to use them

```
python tools/evaluate_ocr.py --work WORKDIR --truth eval/VERIFIED_GROUND_TRUTH
```

`WORKDIR` must contain `ocr_results.jsonl` from `tools/ocr_batch.py`. Each truth
file is matched to an OCR record by the source file stem.
