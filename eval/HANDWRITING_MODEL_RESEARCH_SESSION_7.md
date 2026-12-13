# Handwriting model research, session 7 — 2026-12-13

## Requirement

The archive has handwritten pages. RapidOCR returned 0.08–0.50 of the expected
question numbers on them, and the earlier upscale experiment made three of four
pages worse. A handwriting-specific recogniser was needed that runs on CPU.

## Candidates examined

| System | Type | Weights / model | Notes from the model card or project page |
| --- | --- | --- | --- |
| `microsoft/trocr-small-handwritten` | ViT encoder + RoBERTa decoder, line level | 234.5 MB download | English handwriting; CPU works; no licence field on the card |
| `microsoft/trocr-base-handwritten` | same family, larger | 2.5 GB download (two weight formats) | licence `mit`; CPU works; 9 s/line measured below |
| `microsoft/trocr-large-handwritten` | same family, larger still | not downloaded | CPU cost judged impractical on 8 GB / 4 cores |
| Kraken | line/segment recognition, ONNX | models fetched separately (Zenodo) | mature, needs its own segmentation and a model choice per script |
| Calamari | line recognition, TensorFlow | models via its own hub | needs TensorFlow, which is not installed and is large |
| PaddleOCR handwriting models | detection + recognition | PaddlePaddle runtime | new heavy runtime; not installed |

Decision: evaluate the two TrOCR models now, because they need one small
dependency set (`torch` CPU + `transformers`), run on CPU, and are line-level,
which matches "one handwritten answer line per question". Kraken and Calamari are
recorded as the next candidates if TrOCR fails.

## Deployment

- `torch 2.15.0+cpu` and `transformers 5.27.1` installed into the existing venv.
- Models cached under `~/.cache/huggingface/hub/`.
- Implementation: `tools/handwriting_benchmark.py` (line detection + engine run)
  and `tools/line_reocr.py --engine trocr` (single line).
- Install steps, reproducible:

```
python3 -m venv .venv
.venv/bin/pip install numpy "opencv-python-headless>=4.9" PyMuPDF rapidocr-onnxruntime Pillow
.venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
.venv/bin/pip install transformers sentencepiece
```

No GPU is required. `torch` was not added to `tools/requirements-ocr.txt`; it is
only needed for the handwriting tools.

## Constraint found

These pages are photographs, not scans. A plain ink projection merges every line:
the ruled margin and the page shadow keep ink on almost every row. Line detection
therefore uses illumination normalisation followed by a horizontal word-merge
before connected-component boxes. Even then, the number often sits in its own
component, so the benchmark merges components that share a row band and cuts the
full column width.

## Result summary

See `eval/HANDWRITING_MODEL_BENCHMARK_SESSION_7.md`. Short version: TrOCR produces
plausible words on some lines but invents fluent text on others, and recovers
almost no question numbers. Handwriting CER/WER is still `NOT ESTABLISHED`,
because there is no verified handwritten reference transcription yet.
