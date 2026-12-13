#!/usr/bin/env python3
"""Score the session 8 OCR benchmark against the PDF text layer.

The reference for each page is the text layer of the archive PDF (see
tools/build_source_references.py). The hypothesis is RapidOCR output on a
rendered image of the same page. Both are normalised with the same function.

Variants measured for every page and resolution:
  engine     - lines in the order the engine returned them, joined by newlines
  readorder  - lines reordered by the column-aware reading order (tools/reading_order)
  joinwrap   - readorder, then a line that does not end a sentence is joined to
               the following line when the layout supports it
  despaced   - joinwrap, then long unknown tokens are split with a word list
               built only from reference pages outside the benchmark set

Everything is deterministic and nothing is corrected by hand.

Usage:
  python tools/score_ocr_benchmark.py --repo . \
      --out eval/ocr_experiments_session8.json \
      --records ../archive_recovery/ocr_benchmark_session8/ocr
"""
import argparse
import glob
import json
import os
import re
import sys
import unicodedata

from rapidfuzz.distance import Levenshtein
from rapidfuzz import fuzz

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reading_order as ro  # noqa: E402

QUESTION = re.compile(r"(?m)^\s*(?:Q\s*)?(\d{1,3})\s*[.)]\s+\S")
TOKEN = re.compile(r"[a-z0-9]+")


def norm(text, mode="alnum"):
    text = unicodedata.normalize("NFKC", text).lower()
    text = text.replace("\u2019", "'").replace("\u2013", "-").replace("\u2014", "-")
    if mode == "alnum":
        text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def cer(ref, hyp):
    return Levenshtein.distance(ref, hyp) / max(1, len(ref))


def wer(ref, hyp):
    return Levenshtein.distance(ref.split(), hyp.split()) / max(1, len(ref.split()))


def numbers(text):
    return [int(n) for n in QUESTION.findall(text)]


def load_vocab(ref_files, exclude):
    vocab = set()
    for path in ref_files:
        pid = os.path.basename(path)[:-4]
        if pid in exclude:
            continue
        vocab.update(TOKEN.findall(norm(open(path, encoding="utf-8").read())))
    return vocab


def despace_token(tok, vocab, max_parts=3):
    """Split a token into vocabulary words, cheapest split wins.

    Returns the original token when no split into known words exists, so an
    unknown name is never invented into words.
    """
    if tok in vocab or len(tok) < 6 or not tok.isalpha():
        return tok
    n = len(tok)
    best = {0: (0.0, [])}
    for i in range(n):
        if i not in best:
            continue
        cost, parts = best[i]
        for j in range(i + 1, min(n, i + 18) + 1):
            word = tok[i:j]
            if word not in vocab:
                continue
            nc = cost + 1 + (0.15 if len(word) == 1 else 0.0)
            if j == n or j not in best or nc < best[j][0]:
                best[j] = (nc, parts + [word])
    if n not in best or len(best[n][1]) < 2 or len(best[n][1]) > max_parts:
        return tok
    return " ".join(best[n][1])


def despace(text, vocab):
    out = []
    for tok in text.split():
        out.append(despace_token(tok, vocab) if tok.isalpha() else tok)
    return " ".join(out)


def merge_wrapped(rows):
    """Join a line that does not end a sentence to the next line.

    Only joins when the next line starts with a lower-case letter or a
    continuation mark, which is the common wrapped-question pattern.
    """
    out = []
    for text, bbox in rows:
        t = text.strip()
        if out and out[-1] and not re.search(r"[.!?:;)\]%]$", out[-1]) and re.match(r"^[a-z(]", t):
            out[-1] = out[-1] + " " + t
        else:
            out.append(t)
    return out


def missing_line_rate(ref_text, hyp_text):
    ref_lines = [l.strip() for l in ref_text.splitlines() if len(l.strip()) >= 12]
    if not ref_lines:
        return None
    miss = 0
    for line in ref_lines:
        if fuzz.partial_ratio(norm(line), norm(hyp_text)) < 70:
            miss += 1
    return miss / len(ref_lines)


def boundary_errors(ref_text, hyp_text):
    ref_words = norm(ref_text).split()
    hyp_words = norm(hyp_text).split()
    ref_vocab = set(ref_words)
    merged = sum(1 for w in hyp_words if w not in ref_vocab and len(w) >= 8
                 and any(w == a + b for a, b in zip(ref_words, ref_words[1:])))
    splits = sum(1 for w in ref_words if len(w) >= 8 and w not in set(hyp_words)
                 and any(h1 + h2 == w for h1, h2 in zip(hyp_words, hyp_words[1:])))
    return {"merged_tokens": merged, "split_tokens": splits,
            "hyp_tokens": len(hyp_words), "ref_tokens": len(ref_words)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--selection", default="eval/ocr_benchmark_selection_session8.json")
    ap.add_argument("--refs", default="eval/source_references_session8.jsonl")
    ap.add_argument("--text-dir", default="../archive_recovery/reference_session8/textlayer")
    ap.add_argument("--records", default="../archive_recovery/ocr_benchmark_session8/ocr")
    ap.add_argument("--out", default="eval/ocr_experiments_session8.json")
    ap.add_argument("--per-page", default="eval/ocr_experiment_pages_session8.jsonl")
    args = ap.parse_args()

    sel = json.load(open(os.path.join(args.repo, args.selection), encoding="utf-8"))
    selected = {p["page_id"] for p in sel["pages"]}
    ref_files = sorted(glob.glob(os.path.join(args.repo, args.text_dir, "*.txt")))
    vocab = load_vocab(ref_files, selected)
    print("vocabulary (held-out pages):", len(vocab))

    by_page = {}
    for path in sorted(glob.glob(os.path.join(args.repo, args.records, "*.json"))):
        rec = json.load(open(path, encoding="utf-8"))
        by_page.setdefault(rec["page_id"], {})[rec["settings"]["dpi"]] = rec

    per_page, rows = [], []
    for page in sel["pages"]:
        pid = page["page_id"]
        ref_path = os.path.join(args.repo, args.text_dir, pid + ".txt")
        if not os.path.exists(ref_path):
            rows.append({"page_id": pid, "error": "reference text missing"})
            continue
        ref_text = open(ref_path, encoding="utf-8").read()
        ref_norm = norm(ref_text)
        ref_nums = numbers(ref_text)
        for dpi, rec in sorted(by_page.get(pid, {}).items()):
            lines = [{"text": l["text"], "bbox": l["bbox"]} for l in rec["lines"] if l["text"].strip()]
            ordered, ncols = ro.reading_order(lines)
            variants = {
                "engine": [l["text"] for l in rec["lines"] if l["text"].strip()],
                "readorder": [t for t, _ in ordered],
            }
            variants["joinwrap"] = merge_wrapped(list(zip(variants["readorder"],
                                                          [None] * len(variants["readorder"]))))
            variants["despaced"] = [despace(v, vocab) for v in variants["joinwrap"]]
            for name, lines_out in variants.items():
                hyp_text = "\n".join(lines_out)
                h = norm(hyp_text)
                hyp_nums = numbers(hyp_text)
                fp = [n for n in hyp_nums if n not in ref_nums]
                r = {
                    "page_id": pid, "page_type": page["page_type"], "dpi": dpi,
                    "variant": name, "n_columns": ncols,
                    "cer": round(cer(ref_norm, h), 4), "wer": round(wer(ref_norm, h), 4),
                    "ref_chars": len(ref_norm), "hyp_chars": len(h),
                    "ref_numbers": len(ref_nums),
                    "number_recall": round(len([n for n in ref_nums if n in hyp_nums]) / max(1, len(ref_nums)), 4),
                    "false_positive_numbers": fp,
                    "fp_rate": round(len(fp) / max(1, len(hyp_nums)), 4),
                    "missing_line_rate": None if name == "engine" else round(missing_line_rate(ref_text, hyp_text) or 0, 4),
                    "boundary": boundary_errors(ref_text, hyp_text),
                    "runtime_s": rec["elapsed_s"],
                }
                rows.append(r)

    with open(os.path.join(args.repo, args.per_page), "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    # Aggregate per variant and dpi, then per page type.
    def agg(items):
        items = [i for i in items if "cer" in i]
        if not items:
            return None
        return {
            "pages": len(items),
            "cer": round(sum(i["cer"] for i in items) / len(items), 4),
            "wer": round(sum(i["wer"] for i in items) / len(items), 4),
            "number_recall": round(sum(i["number_recall"] for i in items) / len(items), 4),
            "fp_rate": round(sum(i["fp_rate"] for i in items) / len(items), 4),
            "missing_line_rate": round(sum(i["missing_line_rate"] or 0 for i in items) / len(items), 4),
            "merged_tokens_per_1000": round(1000 * sum(i["boundary"]["merged_tokens"] for i in items) / max(1, sum(i["boundary"]["hyp_tokens"] for i in items)), 2),
            "runtime_s_total": round(sum(i["runtime_s"] for i in items), 2),
            "cer_min": min(i["cer"] for i in items), "cer_max": max(i["cer"] for i in items),
        }

    summary = {"date": "2026-12-13", "session": 8,
               "reference": "PDF text layer (independent of OCR)",
               "pages_selected": len(sel["pages"]),
               "engine": "rapidocr-onnxruntime", "settings": "render pymupdf, no preprocessing",
               "normalisation": "alnum: lowercase, NFKC, letters digits spaces",
               "by_variant_dpi": {}, "by_page_type": {}}
    dpis = sorted({r["dpi"] for r in rows if "dpi" in r})
    for dpi in dpis:
        for name in ["engine", "readorder", "joinwrap", "despaced"]:
            summary["by_variant_dpi"]["%s@%d" % (name, dpi)] = agg(
                [r for r in rows if r.get("dpi") == dpi and r.get("variant") == name])
    types = sorted({r["page_type"] for r in rows if r.get("page_type")})
    for t in types:
        summary["by_page_type"][t] = {
            name: agg([r for r in rows if r.get("page_type") == t and r.get("variant") == name and r.get("dpi") == 300])
            for name in ["engine", "readorder", "joinwrap", "despaced"]}
    with open(os.path.join(args.repo, args.out), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps({k: v for k, v in summary["by_variant_dpi"].items() if v}, indent=1)[:4000])
    print("wrote", args.out, args.per_page)
    return 0


if __name__ == "__main__":
    sys.exit(main())
