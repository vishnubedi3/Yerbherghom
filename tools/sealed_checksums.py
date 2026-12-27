#!/usr/bin/env python3
"""Write or check work001/SEALED_SHA256SUMS.txt.

The checksum list covers every file the validator reads (records, page text,
manifests), plus the data tree, work001/ledger.jsonl, the validator script and
the recovery zips.

Usage:
  python3 tools/sealed_checksums.py --write
  python3 tools/sealed_checksums.py --check
"""
import glob
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "work001", "SEALED_SHA256SUMS.txt")

PATTERNS = [
    "work001/N*/records/*.jsonl",
    "work001/N*/pages/*.txt",
    "work001/N*/data/*.json",
    "work001/N*/manifest.json",
    "work001/ledger.jsonl",
    "work001/validate_archive.py",
    "recovery/*.zip",
]


def targets():
    files = []
    for pattern in PATTERNS:
        files.extend(glob.glob(os.path.join(ROOT, pattern)))
    return sorted(set(files))


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build():
    lines = []
    for path in targets():
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        lines.append("%s  %s" % (sha256(path), rel))
    return "\n".join(lines) + "\n"


def main():
    data = build()
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(data)
        print("wrote %s with %d lines" % (os.path.relpath(OUT, ROOT), len(data.splitlines())))
        return 0
    current = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if current == data:
        print("OK: %d files match work001/SEALED_SHA256SUMS.txt" % len(data.splitlines()))
        return 0
    cur = {}
    for line in current.splitlines():
        if "  " in line:
            digest, rel = line.split("  ", 1)
            cur[rel] = digest
    new = {}
    for line in data.splitlines():
        digest, rel = line.split("  ", 1)
        new[rel] = digest
    for rel in sorted(set(cur) | set(new)):
        if cur.get(rel) != new.get(rel):
            print("MISMATCH %s recorded=%s current=%s" % (rel, cur.get(rel), new.get(rel)))
    return 1


if __name__ == "__main__":
    sys.exit(main())
