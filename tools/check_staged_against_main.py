#!/usr/bin/env python3
"""Run the Step 1 matcher logic on every staged file against main at f34cfc3.

Staged files are the files in MANIFEST.csv (placed under Grade 9th/ and
UNPLACED/). Same normalisation and thresholds as
tools/match_archive_to_main.py. A staged file that classifies MATCHED is a
duplicate and must be zero.
"""
import csv
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import match_archive_to_main as M  # noqa: E402

MAIN_REF = "f34cfc3"


def main():
    sha = subprocess.check_output(
        ["git", "-C", ROOT, "rev-parse", MAIN_REF], text=True).strip()
    main_entries = M.load_main(MAIN_REF)
    men = []
    unseen = []
    for r in csv.DictReader(
            open(os.path.join(ROOT, "main_integration", "MANIFEST.csv"), encoding="utf-8")):
        if r["placement"] == "unplaced":
            full = os.path.join(ROOT, r["new_file_name"])
        else:
            full = os.path.join(ROOT, "main_integration", r["set_path"], r["new_file_name"])
        if not os.path.exists(full):
            unseen.append(r["record_id"])
            continue
        men.append((r, full))
    if unseen:
        print("FAIL: %d manifest rows point to missing files: %s" % (
            len(unseen), ", ".join(unseen[:5])))
        return 1
    dup = 0
    amb = 0
    details = []
    for r, full in men:
        text = open(full, encoding="utf-8").read()
        stem = re.split(r"\n\s*\n", text.strip())[0]
        full_toks = M.tok_set(text)
        stem_toks = M.tok_set(stem)
        norm_stem = " ".join(M.tokens(stem))
        scored = []
        for m in main_entries:
            cs = M.f1(full_toks, m["toks"])
            ss = M.f1(stem_toks, m["toks"])
            exact = bool(norm_stem) and norm_stem in m["norm"]
            if cs >= M.MID or ss >= M.HIGH_STEM or exact:
                scored.append((cs, ss, exact, m["path"]))
        scored.sort(key=lambda x: (max(x[0], x[1]), x[0], x[1]), reverse=True)
        high = [x for x in scored if x[0] >= M.HIGH_COMBINED or x[1] >= M.HIGH_STEM or x[2]]
        if high:
            dup += 1
            details.append(("MATCHED", r["record_id"], high[0], len(high)))
        elif scored:
            amb += 1
            details.append(("AMBIGUOUS", r["record_id"], scored[0], 0))
    print("ref=%s commit=%s main_files=%d staged_files=%d" % (
        MAIN_REF, sha, len(main_entries), len(men)))
    print("MATCHED(duplicate)=%d AMBIGUOUS(mid)=%d NO_MATCH=%d" % (
        dup, amb, len(men) - dup - amb))
    for cls, rid, best, nh in details:
        if cls == "MATCHED":
            print("  MATCHED %s -> %s combined=%.3f stem=%.3f exact=%s high=%d" % (
                rid, best[3].replace("Grade 9th/", ""), best[0], best[1], best[2], nh))
    if dup:
        print("FAIL: %d staged duplicate(s)" % dup)
        return 1
    print("PASS: duplicate count is 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
