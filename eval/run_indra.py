import json, unicodedata
from pathlib import Path
import indra_ocr

ROOT = Path("/workspace/chats/dc0d7f4b594c6d8f0f08289b")
GT_DIR = ROOT / "eval" / "ground_truth"
OUT_DIR = ROOT / "eval" / "indra_output"
OUT_DIR.mkdir(parents=True, exist_ok=True)

conv = indra_ocr.load(threads=2)

imgs = sorted(GT_DIR.iterdir())
for gt_path in imgs:
    img_name = gt_path.name
    # find source
    src = None
    for d in ["archives/needed1", "archives/needed2"]:
        p = ROOT / d / img_name
        if p.exists():
            src = p; break
    if src is None:
        print("MISSING", img_name); continue
    text_parts = []
    lines_all = []
    for i, page in conv.convert(str(src)):
        if page.text:
            text_parts.append(page.text)
        for ln in page.lines:
            lines_all.append(ln.text)
    full = "\n".join(text_parts)
    (OUT_DIR / (img_name + ".txt")).write_text(full, encoding="utf-8")
    (OUT_DIR / (img_name + ".lines.json")).write_text(json.dumps(lines_all, ensure_ascii=False), encoding="utf-8")
    print(f"{img_name}: {len(full)} chars, {len(lines_all)} lines")
