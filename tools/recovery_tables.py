#!/usr/bin/env python3
"""Detect and extract tables on native-text PDF pages, one page per process.

Usage:
  python tools/recovery_tables.py --work DIR --out OUT [--timeout 25] [--limit N]

Why one process per page: pymupdf table detection can stall on dense pages.
A page that takes longer than --timeout is killed, recorded as
`timeout_skipped`, and the run continues. That keeps one bad page from
stopping the recovery, and keeps the gap visible.

Output:
  OUT/tables/table_inventory.jsonl
  OUT/tables/page_fragments/<page_id>.json   (resume cache)
  OUT/tables/table_summary.json

Every row keeps page, archive, file, bounding box and the extracted cells.
Cells are stored exactly as the engine returns them, None for empty cells.
"""
import argparse
import json
import os
import subprocess
import sys

COLS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]


def worker(path, page_no, dpi_unused=None):
    import pymupdf

    doc = pymupdf.open(path)
    page = doc[page_no - 1]
    out = {"tables": [], "error": None}
    try:
        found = page.find_tables()
        for i, table in enumerate(found.tables):
            rows = table.extract()
            out["tables"].append({
                "index": i, "bbox": [round(v, 1) for v in table.bbox],
                "rows": table.row_count, "cols": table.col_count,
                "cells": [[(c if c is None else str(c)) for c in row] for row in rows],
            })
    except Exception as exc:
        out["error"] = "%s: %s" % (type(exc).__name__, exc)
    doc.close()
    print(json.dumps(out, ensure_ascii=False))
    return 0


def to_markdown(cells):
    if not cells:
        return None
    width = max(len(r) for r in cells)
    head = cells[0] + [""] * (width - len(cells[0]))
    lines = ["| " + " | ".join((c or "").replace("|", "\\|") for c in head) + " |",
             "|" + "|".join(["---"] * width) + "|"]
    for row in cells[1:]:
        row = row + [""] * (width - len(row))
        lines.append("| " + " | ".join((c or "").replace("|", "\\|") for c in row) + " |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--timeout", type=float, default=25.0)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--page-file", default=None)
    ap.add_argument("--page", type=int, default=0)
    args = ap.parse_args()

    if args.page_file:
        return worker(args.page_file, args.page)

    work = os.path.abspath(args.work)
    out = os.path.abspath(args.out)
    src = os.path.join(os.path.dirname(work), "src")
    roots = {"N1": os.path.join(src, "needed1"), "N2": os.path.join(src, "needed2")}

    pages = []
    with open(os.path.join(out, "pages", "page_inventory.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            if row.get("page") and row["text_source"] == "native_text_layer":
                pages.append(row)
    pages.sort(key=lambda r: (r["archive"], r["file"], r["page"]))
    if args.limit:
        pages = pages[:args.limit]

    frag_dir = os.path.join(out, "tables", "page_fragments")
    os.makedirs(frag_dir, exist_ok=True)
    done = skipped = 0
    tables_found = 0
    for n, page in enumerate(pages, 1):
        frag = os.path.join(frag_dir, page["page_id"] + ".json")
        if os.path.exists(frag):
            cached = json.load(open(frag, encoding="utf-8"))
            tables_found += len(cached.get("tables", []))
            done += 1
            continue
        path = os.path.join(roots[page["archive"]], page["file"])
        record = {"page_id": page["page_id"], "archive": page["archive"],
                  "file": page["file"], "page": page["page"],
                  "tables": [], "status": "ok", "error": None}
        try:
            proc = subprocess.run(
                [sys.executable, os.path.abspath(__file__),
                 "--page-file", path, "--page", str(page["page"]),
                 "--work", work, "--out", out],
                capture_output=True, text=True, timeout=args.timeout)
            payload = json.loads(proc.stdout.strip().splitlines()[-1]) if proc.stdout.strip() else {}
            record["tables"] = payload.get("tables", [])
            record["error"] = payload.get("error")
            if record["error"]:
                record["status"] = "engine_error"
        except subprocess.TimeoutExpired:
            record["status"] = "timeout_skipped"
            record["error"] = "no result within %.0f s" % args.timeout
            skipped += 1
        except Exception as exc:
            record["status"] = "run_error"
            record["error"] = "%s: %s" % (type(exc).__name__, exc)
        for table in record["tables"]:
            table["markdown"] = to_markdown(table["cells"])
        json.dump(record, open(frag, "w", encoding="utf-8"), ensure_ascii=False)
        tables_found += len(record["tables"])
        done += 1
        print("[%d/%d] %s tables=%d %s" % (n, len(pages), page["page_id"],
                                           len(record["tables"]), record["status"]),
              flush=True)

    rows = []
    for name in sorted(os.listdir(frag_dir)):
        if not name.endswith(".json"):
            continue
        record = json.load(open(os.path.join(frag_dir, name), encoding="utf-8"))
        if record.get("status") != "ok":
            rows.append({
                "table_id": "T-%s" % record["page_id"], "page_id": record["page_id"],
                "archive": record["archive"], "file": record["file"],
                "page": record["page"], "status": record["status"],
                "error": record.get("error"),
                "verification": "not_recovered",
            })
            continue
        for table in record["tables"]:
            rows.append({
                "table_id": "T-%s-%02d" % (record["page_id"], table["index"] + 1),
                "page_id": record["page_id"], "archive": record["archive"],
                "file": record["file"], "page": record["page"],
                "bbox": table["bbox"], "rows": table["rows"], "cols": table["cols"],
                "cells": table["cells"], "markdown": table["markdown"],
                "status": "ok", "verification": "detected_unverified",
            })
    with open(os.path.join(out, "tables", "table_inventory.jsonl"), "w",
              encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    summary = {"native_pages_scanned": len(pages),
               "pages_with_result": done,
               "pages_timeout_or_error": skipped,
               "tables_found": tables_found,
               "table_rows_written": len(rows)}
    json.dump(summary, open(os.path.join(out, "tables", "table_summary.json"), "w"),
              indent=1)
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
