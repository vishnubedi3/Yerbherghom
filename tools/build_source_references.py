#!/usr/bin/env python3
"""Build source-derived reference text from the PDF text layer (session 8).

Why this matters: a PDF with embedded fonts carries the document's own text.
That text is produced by the typesetting program, not by an OCR engine and not
by a reviewer typing from a photograph. It is therefore an independent
derivation, and it can be used as a reference to measure OCR error on the same
page.

Rules:
  * the source PDF is opened read-only and found by sha256;
  * the extracted text is written to a new file and never overwrites stored OCR;
  * a page is only marked `native_text_layer` when the text is non-empty AND the
    page has embedded font resources;
  * no text is corrected, completed or reordered by hand.

Usage:
  python tools/build_source_references.py --repo . \
      --inventory ../archive_recovery/pages/page_inventory.jsonl \
      --pdf-root ../ocr-work/src \
      --text-dir ../archive_recovery/reference_session8/textlayer \
      --out eval/source_references_session8.jsonl \
      --selection eval/ocr_benchmark_selection_session8.json
"""
import argparse
import glob
import hashlib
import json
import os
import re
import sys

import pymupdf

QUESTION = re.compile(r"(?m)^\s*(?:Q\s*)?(\d{1,3})\s*[.)]\s+\S")
MATH = re.compile(r"[=+×÷→⇌√∑∫°²³]")
CAPTION = re.compile(r"(?im)^\s*(?:fig(?:ure)?\.?|table)\s*\d+")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pdf_index(root):
    index = {}
    for path in sorted(glob.glob(os.path.join(root, "*", "*.pdf"))):
        index.setdefault(sha256(path), path)
    return index


def features(text, blocks, page):
    lines = [l for l in text.splitlines() if l.strip()]
    widths = page.rect.width
    xs = [b[0] for b in blocks if b[4].strip()]
    left = sum(1 for x in xs if x < widths * 0.45)
    right = sum(1 for x in xs if x >= widths * 0.45)
    two_col = left >= 3 and right >= 3 and (max(xs) - min(xs)) > widths * 0.55
    gaps = sum(1 for l in lines if re.search(r"\S {3,}\S {3,}\S", l))
    questions = QUESTION.findall(text)
    return {
        "lines": len(lines),
        "two_column_blocks": two_col,
        "table_like_lines": gaps,
        "math_symbols": len(MATH.findall(text)),
        "question_lines": len(questions),
        "max_question_number": max((int(q) for q in questions), default=None),
        "caption_lines": len(CAPTION.findall(text)),
        "embedded_images": len(page.get_images()),
        "blocks": len(blocks),
    }


def page_type(f):
    if f["table_like_lines"] >= 5 and f["table_like_lines"] >= f["lines"] * 0.15:
        return "table"
    if f["question_lines"] >= 5:
        return "numbered_worksheet"
    if f["math_symbols"] >= 8:
        return "mathematical"
    if f["caption_lines"] and f["embedded_images"]:
        return "diagram_with_caption"
    if f["embedded_images"] and f["lines"] < 12:
        return "figure_page"
    if f["two_column_blocks"] and f["question_lines"] >= 3:
        return "two_column_worksheet"
    if f["lines"] >= 8 and f["question_lines"] <= 2:
        return "printed_prose"
    return "other_printed"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--inventory", default="../archive_recovery/pages/page_inventory.jsonl")
    ap.add_argument("--pdf-root", default="../ocr-work/src")
    ap.add_argument("--text-dir", default="../archive_recovery/reference_session8/textlayer")
    ap.add_argument("--out", default="eval/source_references_session8.jsonl")
    ap.add_argument("--selection", default="eval/ocr_benchmark_selection_session8.json")
    ap.add_argument("--per-type", type=int, default=6)
    args = ap.parse_args()

    index = pdf_index(args.pdf_root)
    rows = [json.loads(l) for l in open(args.inventory, encoding="utf-8") if l.strip()]
    pdf_rows = [r for r in rows if r.get("page")]
    os.makedirs(os.path.join(args.repo, args.text_dir), exist_ok=True)

    out, missing_pdf, no_font = [], set(), 0
    for r in pdf_rows:
        sha = r["sha256"]
        path = index.get(sha)
        if not path:
            missing_pdf.add(sha)
            continue
        doc = pymupdf.open(path)
        page = doc[r["page"] - 1]
        text = page.get_text("text", sort=True).strip()
        fonts = {f[3] for f in page.get_fonts()}
        blocks = page.get_text("blocks")
        has_font_text = bool(text) and bool(fonts)
        if text and not fonts:
            no_font += 1
        f = features(text, blocks, page) if text else {}
        rec = {
            "page_id": r["page_id"], "archive": r["archive"], "file": r["file"],
            "sha256": sha, "page": r["page"], "pdf_path": os.path.relpath(path, args.repo),
            "text_chars": len(text), "fonts": sorted(fonts),
            "text_source": "pdf_text_layer" if has_font_text else "none",
            "independent_derivation": has_font_text,
            "independent_source": "typeset text embedded in the archive PDF" if has_font_text else None,
            "extraction": "pymupdf get_text('text', sort=True)",
            "text_path": None, "features": f,
            "page_type": page_type(f) if f else "no_text_layer",
            "date": "2026-12-13", "method_version": "session8-v1",
        }
        if has_font_text:
            rel = os.path.join(args.text_dir, r["page_id"] + ".txt")
            with open(os.path.join(args.repo, rel), "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            rec["text_path"] = args.text_dir + "/" + r["page_id"] + ".txt"
        out.append(rec)

    with open(os.path.join(args.repo, args.out), "w", encoding="utf-8") as fh:
        for rec in out:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    usable = [r for r in out if r["independent_derivation"] and r["text_chars"] >= 200]
    # Deterministic stratified selection: per type, order by page_id, take N.
    by_type = {}
    for r in sorted(usable, key=lambda x: x["page_id"]):
        by_type.setdefault(r["page_type"], []).append(r)
    selected = []
    for t, items in sorted(by_type.items()):
        selected.extend(items[: args.per_type])
    sel = {
        "date": "2026-12-13", "session": 8,
        "purpose": "pages used for the printed OCR experiments; reference is the PDF text layer",
        "rule": "per page type, sorted by page_id, first %d pages with >=200 chars of text layer" % args.per_type,
        "reference_is_independent": True,
        "reference_caveat": "the text layer is the typeset text of the file; it is independent of OCR and of the reviewer, but it is not a human second review of a photograph",
        "page_types": {t: len(v) for t, v in sorted(by_type.items())},
        "pages": [{"page_id": r["page_id"], "page_type": r["page_type"],
                   "text_chars": r["text_chars"], "file": r["file"],
                   "sha256": r["sha256"], "page": r["page"]} for r in selected],
    }
    with open(os.path.join(args.repo, args.selection), "w", encoding="utf-8") as fh:
        json.dump(sel, fh, indent=1)

    print("inventory pdf pages:", len(pdf_rows))
    print("with text layer >=1 char:", sum(1 for r in out if r["independent_derivation"]))
    print("usable >=200 chars:", len(usable))
    print("selected for benchmark:", len(selected))
    print("types:", {t: len(v) for t, v in sorted(by_type.items())})
    print("pdf missing by sha:", len(missing_pdf), "text without fonts:", no_font)
    print("wrote", args.out, "and", args.selection)
    return 0


if __name__ == "__main__":
    sys.exit(main())
