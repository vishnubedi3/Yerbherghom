#!/usr/bin/env python3
"""Count numbered question Markdown files on a git ref (default main).

A question file is a file whose basename matches `Question <digits>.md`.
Counts are grouped by the first folder under `Grade 9th/`.

Usage:
  python3 tools/count_main_questions.py [ref]
"""
import re
import subprocess
import sys
from collections import Counter

ROOT = __file__.rsplit("/tools/", 1)[0]
REF = sys.argv[1] if len(sys.argv) > 1 else "main"
QUESTION = re.compile(r"^Question [0-9]+\.md$")


def main():
    sha = subprocess.check_output(
        ["git", "-C", ROOT, "rev-parse", "--short", REF], text=True).strip()
    paths = subprocess.check_output(
        ["git", "-C", ROOT, "ls-tree", "-r", "--name-only", REF, "Grade 9th"],
        text=True).splitlines()
    counts = Counter()
    all_folders = set()
    for path in paths:
        parts = path.split("/")
        if len(parts) < 3:
            continue
        all_folders.add(parts[1])
        if QUESTION.match(parts[-1]):
            counts[parts[1]] += 1
    chapters = sorted(f for f in all_folders if counts[f] > 0)
    print("ref=%s commit=%s" % (REF, sha))
    for folder in chapters:
        print("%-42s %d" % (folder, counts[folder]))
    print("%-42s %d" % ("TOTAL", sum(counts[f] for f in chapters)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
