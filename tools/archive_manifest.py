#!/usr/bin/env python3
"""Build a hash-verified inventory of both source archives.

Usage:
  python tools/archive_manifest.py --needed1 ZIP --needed2 ZIP --out DIR

Reads the two original ZIPs read-only, extracts them into DIR/src/<tag>/,
and writes DIR/manifest.json with one row per extracted entry:

  archive, rel path, size, sha256, md5, extension, duplicate_group

It also records the archive hashes, so a later run can prove the inputs did
not change. The original ZIPs are never modified.
"""
import argparse
import collections
import hashlib
import json
import os
import zipfile

EXPECTED = {
    "N1": {"size": 286251899,
           "sha256": "89496cc1f0dd93a2aa344fb4c5204e9dc640da5946c725093285cd4866d4d33e"},
    "N2": {"size": 35917618,
           "sha256": "096e901e93f41ed175ab7f4e049bff78dd6600ebc179e9aaa635e59e244a9e45"},
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def extract(zip_path, dest):
    with zipfile.ZipFile(zip_path) as zf:
        bad = zf.testzip()
        if bad is not None:
            raise SystemExit("corrupt member in %s: %s" % (zip_path, bad))
        zf.extractall(dest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--needed1", required=True)
    ap.add_argument("--needed2", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    roots = {"N1": os.path.join(args.out, "src", "needed1"),
             "N2": os.path.join(args.out, "src", "needed2")}
    archives = {"N1": args.needed1, "N2": args.needed2}
    report = {"archives": {}, "entries": []}

    for tag, path in archives.items():
        digest = sha256(path)
        size = os.path.getsize(path)
        ok = digest == EXPECTED[tag]["sha256"] and size == EXPECTED[tag]["size"]
        report["archives"][tag] = {
            "path": os.path.basename(path), "size": size, "sha256": digest,
            "matches_recorded_value": ok,
        }
        extract(path, roots[tag])
        print(f"{tag}: {os.path.basename(path)} {size} bytes sha256={digest} match={ok}")

    for tag, root in roots.items():
        for dirpath, _, files in os.walk(root):
            for name in sorted(files):
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, root)
                report["entries"].append({
                    "archive": tag,
                    "rel": rel,
                    "size": os.path.getsize(full),
                    "sha256": sha256(full),
                    "ext": os.path.splitext(name)[1].lower(),
                })

    groups = collections.defaultdict(list)
    for row in report["entries"]:
        groups[row["sha256"]].append(row)
    dup_id = 0
    for digest, rows in groups.items():
        if len(rows) > 1:
            dup_id += 1
            for row in rows:
                row["duplicate_group"] = dup_id
    report["summary"] = {
        "entries": len(report["entries"]),
        "unique_contents": len(groups),
        "duplicate_groups": dup_id,
        "cross_archive_duplicates": sum(
            1 for rows in groups.values()
            if len(rows) > 1 and len({r["archive"] for r in rows}) > 1),
        "by_ext": dict(collections.Counter(r["ext"] for r in report["entries"])),
    }
    out = os.path.join(args.out, "manifest.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1)
    print(json.dumps(report["summary"], indent=1))
    print("wrote", out)


if __name__ == "__main__":
    main()
