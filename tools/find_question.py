#!/usr/bin/env python3
"""Find a question record by stem words, page id, or question number.

Examples:
  python3 tools/find_question.py --stem "fractional distillation"
  python3 tools/find_question.py --page-id N1-img-d7d9d4de16ff --number 27
  python3 tools/find_question.py --number 27
"""
import argparse
import glob
import json
import os
import re
import sys
import unicodedata

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(value):
    text = unicodedata.normalize("NFKC", str(value or ""))
    return re.sub(r"\s+", " ", text).strip()


def main():
    parser = argparse.ArgumentParser(description="Find archive question records.")
    parser.add_argument("--stem", help="words that must all appear in the stem")
    parser.add_argument("--page-id", help="page id, for example N1-img-d24e07afc605")
    parser.add_argument("--number", type=int, help="question number")
    parser.add_argument("--limit", type=int, default=20, help="maximum matches to print")
    args = parser.parse_args()
    if not (args.stem or args.page_id or args.number is not None):
        parser.print_help()
        return 2

    words = [w.lower() for w in norm(args.stem).split()] if args.stem else []
    matches = []
    for record_file in sorted(glob.glob(os.path.join(REPO_ROOT, "work001", "N*", "records", "*.jsonl"))):
        for line in open(record_file, encoding="utf-8"):
            if not line.strip():
                continue
            record = json.loads(line)
            if args.page_id and record.get("page_id") != args.page_id:
                continue
            if args.number is not None and record.get("question_number") != args.number:
                continue
            if words:
                haystack = norm(record.get("stem")).lower()
                if not all(word in haystack for word in words):
                    continue
            matches.append((record_file, record))

    print("matches=%d" % len(matches))
    for record_file, record in matches[:args.limit]:
        rel = os.path.relpath(record_file, REPO_ROOT).replace(os.sep, "/")
        stem = norm(record.get("stem"))
        if len(stem) > 150:
            stem = stem[:147] + "..."
        print("- file: %s" % rel)
        print("  record_id: %s" % record.get("record_id"))
        print("  page_id: %s | question_number: %s | printed_label: %s | status: %s"
              % (record.get("page_id"), record.get("question_number"),
                 record.get("printed_label"), record.get("status")))
        print("  stem: %s" % stem)
        options = record.get("options") or {}
        if options:
            print("  options: %s" % ", ".join("%s=%s" % (k, norm(v)) for k, v in options.items()))
    if len(matches) > args.limit:
        print("... %d more matches not shown (use --limit)" % (len(matches) - args.limit))
    return 0 if matches else 1


if __name__ == "__main__":
    sys.exit(main())
