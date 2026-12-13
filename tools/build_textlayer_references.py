#!/usr/bin/env python3
"""Build structured reference transcriptions from the PDF text layer.

For six pages, one per document type, every line of the text layer is written as
a record with a line kind. The text is copied exactly; no line is corrected,
completed or reordered by hand. The line kind comes from a rule, so it is marked
as a rule result, not as a reviewer decision.

Review status of these references:
  SOURCE_DERIVED  - the text is the document's own typeset text, not an OCR
                    output and not a reviewer's typing. Independent of OCR.
  A human review of the printed page is still outstanding, so no item is
  promoted to VERIFIED_TRANSCRIPTION.

Usage: python tools/build_textlayer_references.py --repo .
"""
import argparse
import json
import os
import re
import sys

QUESTION = re.compile(r"^\s*(?:Q\s*)?(\d{1,3})\s*[.)]\s+\S")
SECTION = re.compile(r"^\s*(?:SECTION|PART|UNIT|CHAPTER|CLASS)\b", re.I)
HEADING = re.compile(r"^\s*(?:[A-Z][A-Z0-9 ,&/'\u2013\u2014-]{6,}|.{1,80}:)\s*$")
CAPTION = re.compile(r"^\s*(?:Fig(?:ure)?\.?|Table)\s*\d+", re.I)
MATH = re.compile(r"[=+×÷→⇌√∑∫°²³]")
MARKS = re.compile(r"^\s*\[?\d{1,2}\]?\s*$")


def kind_of(line):
    if CAPTION.match(line):
        return "caption"
    if SECTION.match(line):
        return "section"
    n = QUESTION.match(line)
    if n:
        return "question"
    if MARKS.match(line):
        return "marks"
    if len(MATH.findall(line)) >= 2:
        return "formula_or_working"
    if HEADING.match(line):
        return "heading"
    return "text"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--refs", default="eval/source_references_session8.jsonl")
    ap.add_argument("--selection", default="eval/ocr_benchmark_selection_session8.json")
    ap.add_argument("--outdir", default="eval/reference_session8")
    ap.add_argument("--index", default="eval/reference_index_session8.json")
    args = ap.parse_args()

    refs = {}
    for line in open(os.path.join(args.repo, args.refs), encoding="utf-8"):
        r = json.loads(line)
        refs[r["page_id"]] = r
    sel = json.load(open(os.path.join(args.repo, args.selection), encoding="utf-8"))

    wanted = {}
    for p in sel["pages"]:
        wanted.setdefault(p["page_type"], p["page_id"])
    os.makedirs(os.path.join(args.repo, args.outdir), exist_ok=True)

    index = {"date": "2026-12-13", "session": 8,
             "review_status_vocabulary": ["SOURCE_DERIVED", "SINGLE_REVIEWER_REFERENCE", "HUMAN_VERIFIED"],
             "pages": []}
    for ptype, pid in sorted(wanted.items()):
        ref = refs[pid]
        text = open(os.path.join(args.repo, ref["text_path"]), encoding="utf-8").read()
        rows, n = [], 0
        for raw in text.splitlines():
            if not raw.strip():
                continue
            n += 1
            kind = kind_of(raw)
            rows.append({
                "page_id": pid, "line_no": n, "text": raw,
                "kind": kind,
                "kind_source": "rule",
                "number": int(QUESTION.match(raw).group(1)) if QUESTION.match(raw) else None,
                "uncertain_chars": [],
                "review_status": "SOURCE_DERIVED",
            })
        out = os.path.join(args.repo, args.outdir, "%s.jsonl" % pid)
        with open(out, "w", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        counts = {}
        for r in rows:
            counts[r["kind"]] = counts.get(r["kind"], 0) + 1
        index["pages"].append({
            "page_id": pid, "page_type": ptype, "file": ref["file"],
            "sha256": ref["sha256"], "page": ref["page"],
            "reference_path": os.path.relpath(out, args.repo),
            "text_layer_path": ref["text_path"],
            "source_archive": ref["archive"],
            "lines": len(rows), "kinds": counts,
            "reviewer": "none for the text; the text is extracted from the source file",
            "review_method": "PDF text layer extraction with sort=True; line kinds by rule",
            "independent_derivation": True,
            "independent_source": "typeset text embedded in the archive PDF",
            "human_review": "OUTSTANDING",
            "reference_status": "SOURCE_DERIVED",
            "date": "2026-12-13",
        })
        print(ptype, pid, len(rows), counts)

    with open(os.path.join(args.repo, args.index), "w", encoding="utf-8") as fh:
        json.dump(index, fh, indent=1)
    print("wrote", args.index)
    return 0


if __name__ == "__main__":
    sys.exit(main())
