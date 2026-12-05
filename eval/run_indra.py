import json
from pathlib import Path
import indra_ocr

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "eval" / "reference_drafts" / "manifest.json"
OUT_DIR = ROOT / "eval" / "indra_output"
ARCHIVE_DIRS = [ROOT / "archives" / "needed1", ROOT / "archives" / "needed2"]
OUT_DIR.mkdir(parents=True, exist_ok=True)

if not MANIFEST.is_file():
    raise SystemExit("Missing reference manifest. Run eval/make_gt.py first.")
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
image_names = manifest.get("images", [])
if not image_names:
    raise SystemExit("Reference manifest contains no image names.")

source_index = {}
for directory in ARCHIVE_DIRS:
    if directory.is_dir():
        for candidate in directory.rglob("*"):
            if candidate.is_file() and candidate.name in image_names:
                source_index.setdefault(candidate.name, candidate)
missing = [name for name in image_names if name not in source_index]
if missing:
    for name in missing:
        print("MISSING_SOURCE_IMAGE", name)
    raise SystemExit(f"Missing {len(missing)} of {len(image_names)} source images; OCR was not started.")

conv = indra_ocr.load(threads=2)
for img_name in image_names:
    src = source_index[img_name]
    text_parts = []
    lines_all = []
    for _, page in conv.convert(str(src)):
        if page.text:
            text_parts.append(page.text)
        for line in page.lines:
            lines_all.append(line.text)
    full = "\n".join(text_parts)
    (OUT_DIR / (img_name + ".txt")).write_text(full, encoding="utf-8")
    (OUT_DIR / (img_name + ".lines.json")).write_text(json.dumps(lines_all, ensure_ascii=False), encoding="utf-8")
    print(f"{img_name}: {len(full)} chars, {len(lines_all)} lines")

