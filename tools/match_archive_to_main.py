#!/usr/bin/env python3
"""Match sealed archive records (work001/N1|N2|N3) against main question files.

Main question files are read from the git ref MAIN_REF (default f34cfc3), never
from the working tree. Every sealed record is classified as MATCHED, AMBIGUOUS
or NO_MATCH.

Normalisation (both sides):
  - Unicode NFKC, lower case
  - unify dashes to '-', quotes to '"' / "'", middle dots to space
  - strip simple Markdown (images, emphasis, backticks, table pipes)
  - keep words and numbers as tokens (Unicode letters/digits)
  - collapse repeated whitespace

Scores:
  combined = token-set F1 of (stem + statements + subparts + table + options)
             versus the whole main file text
  stem     = token-set F1 of stem versus the whole main file text
  Exact normalized stem equality is also checked.

Classification (documented rule):
  HIGH_COMBINED = 0.85, HIGH_STEM = 0.85, MID = 0.55
  A main file is a candidate if combined >= MID or stem >= HIGH_STEM or the
  normalized stems are equal.
  MATCHED   : exactly one candidate at or above HIGH_COMBINED or HIGH_STEM
              (or one exact-stem candidate, when it is the only high candidate).
  AMBIGUOUS : two or more high candidates, or a best score between MID and HIGH.
  NO_MATCH  : no candidate above MID.

Usage:
  python3 tools/match_archive_to_main.py [--ref f34cfc3]
      [--csv main_integration/archive_vs_main.csv] [--min-eval 1]
"""
import argparse
import csv
import glob
import json
import os
import re
import subprocess
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN_REF = "f34cfc3"
HIGH_COMBINED = 0.85
HIGH_STEM = 0.85
MID = 0.55

DASHES = "\u2010\u2011\u2012\u2013\u2014\u2015\u2212\ufe63\uff0d"
QUOTES = {
    "\u2018": "'", "\u2019": "'", "\u201a": "'", "\u201b": "'",
    "\u201c": '"', "\u201d": '"', "\u201e": '"', "\u201f": '"',
    "\u2032": "'", "\u2033": '"', "\u00b4": "'", "\u0060": "'",
}
MIDDOTS = "\u00b7\u2022\u2027\u22c5\u2219\u30fb\u00d7"


def normalise(text):
    if text is None:
        return ""
    s = unicodedata.normalize("NFKC", str(text)).lower()
    for ch in DASHES:
        s = s.replace(ch, "-")
    for a, b in QUOTES.items():
        s = s.replace(a, b)
    for ch in MIDDOTS:
        s = s.replace(ch, " ")
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", s)  # markdown images
    s = s.replace("|", " ").replace("`", " ").replace("*", " ")
    s = re.sub(r"_{2,}", " ", s)
    return s


def tokens(text):
    s = normalise(text)
    toks = re.findall(r"[^\W_]+", s, re.UNICODE)
    return toks


def tok_set(text):
    return set(tokens(text))


def f1(a, b):
    if not a or not b:
        return 0.0
    inter = len(a & b)
    if not inter:
        return 0.0
    return 2.0 * inter / (len(a) + len(b))


def record_texts(rec):
    parts = []
    if rec.get("stem"):
        parts.append(str(rec["stem"]))
    if rec.get("statements"):
        parts.extend(str(x) for x in rec["statements"])
    if rec.get("subparts"):
        parts.extend(str(x) for x in rec["subparts"])
    if rec.get("table"):
        for row in rec["table"]:
            if isinstance(row, list):
                parts.extend(str(c) for c in row)
            else:
                parts.append(str(row))
    if rec.get("options"):
        opts = rec["options"]
        if isinstance(opts, dict):
            for k in sorted(opts):
                parts.append("(%s) %s" % (k, opts[k]))
        elif isinstance(opts, list):
            for i, v in enumerate(opts):
                parts.append("(%s) %s" % ("abcd"[i] if i < 4 else str(i), v))
    stem = str(rec.get("stem") or "")
    return stem, " ".join(parts)


def main_question_paths(ref):
    out = subprocess.check_output(
        ["git", "-C", ROOT, "ls-tree", "-r", "--name-only", ref, "Grade 9th"],
        text=True,
    ).splitlines()
    paths = []
    for p in out:
        if re.search(r"/Question [0-9]+\.md$", p):
            paths.append(p)
    return sorted(paths)


def read_main_file(ref, path):
    return subprocess.check_output(["git", "-C", ROOT, "show", "%s:%s" % (ref, path)]).decode(
        "utf-8", "replace"
    )


def load_main(ref):
    entries = []
    for path in main_question_paths(ref):
        text = read_main_file(ref, path)
        entries.append({
            "path": path,
            "text": text,
            "norm": normalise(text),
            "toks": tok_set(text),
        })
    return entries


def load_records():
    recs = []
    for f in sorted(glob.glob(os.path.join(ROOT, "work001", "N*", "records", "*.jsonl"))):
        with open(f, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    recs.append(json.loads(line))
    recs.sort(key=lambda r: r["record_id"])
    return recs


def best_matches(rec, main_entries):
    stem, full = record_texts(rec)
    stem_toks = tok_set(stem)
    full_toks = tok_set(full)
    norm_stem = " ".join(tokens(stem))
    scored = []
    for m in main_entries:
        cs = f1(full_toks, m["toks"])
        ss = f1(stem_toks, m["toks"])
        exact_stem = bool(norm_stem) and norm_stem in m["norm"]
        if cs >= MID or ss >= HIGH_STEM or exact_stem:
            scored.append((cs, ss, exact_stem, m["path"]))
    scored.sort(key=lambda x: (max(x[0], x[1]), x[0], x[1]), reverse=True)
    return scored


def classify(scored):
    if not scored:
        return "NO_MATCH", "", "no main file reaches MID=%.2f" % MID
    high = [x for x in scored if x[0] >= HIGH_COMBINED or x[1] >= HIGH_STEM or x[2]]
    exact = [x for x in scored if x[2]]
    if len(high) == 1:
        cs, ss, ex, path = high[0]
        reason = "unique high candidate combined=%.3f stem=%.3f%s" % (
            cs, ss, " exact_stem" if ex else "")
        return "MATCHED", path, reason
    if len(high) > 1:
        paths = "; ".join(x[3] for x in high)
        best = high[0]
        reason = "%d high candidates; best combined=%.3f stem=%.3f; files: %s" % (
            len(high), best[0], best[1], paths)
        return "AMBIGUOUS", paths, reason
    cs, ss, ex, path = scored[0]
    reason = "middle score combined=%.3f stem=%.3f (MID=%.2f, HIGH=%.2f)" % (
        cs, ss, MID, HIGH_COMBINED)
    return "AMBIGUOUS", path, reason


def stem_start(rec, n=60):
    stem = " ".join(str(rec.get("stem") or "").split())
    return stem[:n]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default=MAIN_REF)
    ap.add_argument("--csv", default=os.path.join(ROOT, "main_integration", "archive_vs_main.csv"))
    ap.add_argument("--min-eval", type=int, default=0, help="1 = only AI_VERIFIED_COMPLETE rows")
    ap.add_argument("--records", action="append", help="optional: only these record ids")
    args = ap.parse_args(argv)

    sha = subprocess.check_output(
        ["git", "-C", ROOT, "rev-parse", args.ref], text=True).strip()
    main_entries = load_main(args.ref)
    recs = load_records()
    if args.min_eval:
        recs = [r for r in recs if r.get("status") == "AI_VERIFIED_COMPLETE"]
    if args.records:
        wanted = set(args.records)
        recs = [r for r in recs if r["record_id"] in wanted]

    print("ref=%s commit=%s main_files=%d records=%d" % (
        args.ref, sha, len(main_entries), len(recs)))

    rows = []
    counts = {"MATCHED": 0, "AMBIGUOUS": 0, "NO_MATCH": 0}
    for rec in recs:
        scored = best_matches(rec, main_entries)
        cls, path, reason = classify(scored)
        counts[cls] += 1
        best = scored[0] if scored else None
        score = ""
        if best:
            score = "combined=%.3f;stem=%.3f" % (best[0], best[1])
        rows.append({
            "record_id": rec["record_id"],
            "page_id": rec["page_id"],
            "question_number": rec.get("question_number", ""),
            "stem start": stem_start(rec),
            "matched main file": path,
            "score": score,
            "class": cls,
            "reason": reason,
        })

    if not args.records:
        os.makedirs(os.path.dirname(args.csv), exist_ok=True)
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=[
                "record_id", "page_id", "question_number", "stem start",
                "matched main file", "score", "class", "reason"])
            w.writeheader()
            w.writerows(rows)
        print("csv=%s rows=%d" % (os.path.relpath(args.csv, ROOT), len(rows)))

    print("MATCHED=%d AMBIGUOUS=%d NO_MATCH=%d" % (
        counts["MATCHED"], counts["AMBIGUOUS"], counts["NO_MATCH"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
