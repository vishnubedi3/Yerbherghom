#!/usr/bin/env python3
"""Measure CER, WER and question-number recall against a reference transcription.

The reference is a transcription read from the preserved page image
(eval/ground_truth/*.jsonl). Each hypothesis is a text file of engine output for
the same page. Normalisation is reported with the result:

  raw        - lowercase, whitespace collapsed; punctuation kept
  alnum      - lowercase, only letters, digits and single spaces kept

CER and WER are Levenshtein distances divided by reference length. Number
recall is the share of reference question numbers that appear at the start of a
line or after whitespace in the hypothesis.

Usage:
  python tools/measure_ocr_accuracy.py --ref eval/ground_truth/tissues_N1-img-83951dd0e1ab.jsonl \
      --hyp stored_ocr=../archive_recovery/pages/text/N1-img-83951dd0e1ab.txt \
      --hyp readorder=../archive_recovery/readorder/text/N1-img-83951dd0e1ab.txt \
      --out eval/ocr_accuracy_session7.json
"""
import argparse
import json
import re
import sys
import unicodedata


def norm(text, mode):
    text = unicodedata.normalize("NFKC", text).lower()
    text = text.replace("\u2019", "'").replace("\u2013", "-").replace("\u2014", "-")
    if mode == "alnum":
        text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def edit(a, b):
    if a == b:
        return 0
    la, lb = len(a), len(b)
    if la == 0:
        return lb
    if lb == 0:
        return la
    prev = list(range(lb + 1))
    for i in range(1, la + 1):
        cur = [i]
        ca = a[i - 1]
        for j in range(1, lb + 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != b[j - 1])))
        prev = cur
    return prev[lb]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", required=True)
    ap.add_argument("--hyp", action="append", required=True, help="name=path")
    ap.add_argument("--out", required=True)
    ap.add_argument("--page", default="")
    args = ap.parse_args()

    ref_rows = [json.loads(l) for l in open(args.ref) if l.strip()]
    ref_text = "\n".join(r["text"] for r in ref_rows)
    ref_numbers = [r["number"] for r in ref_rows if r["kind"] == "question" and r["number"] is not None]

    results = {
        "number_rule": "number must start a line (optional bracket or dot, then a space and text)",
        "reference": args.ref, "page_id": args.page or (ref_rows[0].get("page_id") if ref_rows else None),
               "reference_questions": len(ref_numbers),
               "reference_lines": len(ref_rows), "hypotheses": []}

    for spec in args.hyp:
        name, path = spec.split("=", 1)
        try:
            hyp_text = open(path, encoding="utf-8").read()
        except FileNotFoundError:
            results["hypotheses"].append({"name": name, "path": path, "error": "file not found"})
            continue
        entry = {"name": name, "path": path}
        for mode in ("raw", "alnum"):
            r = norm(ref_text, mode)
            h = norm(hyp_text, mode)
            dist = edit(r, h)
            wer = edit(r.split(), h.split()) / max(1, len(r.split()))
            entry[mode] = {"cer": round(dist / max(1, len(r)), 4), "wer": round(wer, 4),
                           "ref_chars": len(r), "hyp_chars": len(h)}
        found = []
        for n in ref_numbers:
            # a question number must start a line, so a header range like
            # "(1-10)" or a number inside a sentence does not count
            if re.search(r"(?m)^\s*[\\(]?\s*%d\s*[\.\)]?\s+\S" % n, hyp_text):
                found.append(n)
        entry["number_recall"] = round(len(found) / max(1, len(ref_numbers)), 4)
        entry["numbers_missing"] = [n for n in ref_numbers if n not in found]
        entry["hyp_lines"] = len(hyp_text.splitlines())
        results["hypotheses"].append(entry)
        print(name, entry["alnum"], "num_recall", entry["number_recall"], flush=True)

    with open(args.out, "w") as fh:
        json.dump(results, fh, indent=1)
    print("wrote", args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
