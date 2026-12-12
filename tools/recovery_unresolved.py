#!/usr/bin/env python3
"""Build the unresolved-page queue with a preserved image for each entry.

Usage:
  python tools/recovery_unresolved.py --work DIR --out OUT [--dpi 150]

Pages whose stored text could not be segmented into questions stay in the
audit. For each of them this tool keeps a readable image so a later vision or
human pass can continue from the exact page, instead of re-opening 95 PDFs.

Output:
  OUT/unresolved/unresolved_pages.jsonl
  OUT/unresolved/images/<page_id>.png   (PDF pages)
  OUT/unresolved/unresolved_summary.json
"""
import argparse
import json
import os
import shutil
import sys

UNRESOLVED = ("text_unusable", "candidate_rules_did_not_match", "no_text")


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dpi", type=int, default=150)
    args = ap.parse_args()

    import pymupdf

    work = os.path.abspath(args.work)
    out = os.path.abspath(args.out)
    src = os.path.join(os.path.dirname(work), "src")
    roots = {"N1": os.path.join(src, "needed1"), "N2": os.path.join(src, "needed2")}

    coverage = json.load(open(os.path.join(out, "pages", "page_coverage.json"),
                              encoding="utf-8"))
    pages = {p["page_id"]: p for p in
             load_jsonl(os.path.join(out, "pages", "page_inventory.jsonl"))}
    img_dir = os.path.join(out, "unresolved", "images")
    os.makedirs(img_dir, exist_ok=True)

    rows = []
    doc_cache = {}
    rendered = 0
    for entry in coverage:
        if entry["status"] not in UNRESOLVED:
            continue
        page = pages.get(entry["page_id"], {})
        image_path = None
        if page.get("page"):
            path = os.path.join(roots[page["archive"]], page["file"])
            doc = doc_cache.get(path)
            if doc is None:
                doc = pymupdf.open(path)
                doc_cache[path] = doc
            target = os.path.join(img_dir, entry["page_id"] + ".png")
            if not os.path.exists(target):
                doc[page["page"] - 1].get_pixmap(dpi=args.dpi).save(target)
                rendered += 1
            image_path = os.path.relpath(target, out)
        elif page:
            source = os.path.join(roots[page["archive"]], page["file"])
            target = os.path.join(img_dir, entry["page_id"] + ".jpg")
            if not os.path.exists(target):
                shutil.copyfile(source, target)
                rendered += 1
            image_path = os.path.relpath(target, out)
        head = ""
        if page.get("text_path"):
            tp = os.path.join(out, page["text_path"])
            if os.path.exists(tp):
                head = open(tp, encoding="utf-8").read()[:400].lower()
        if "date" in head[:60] or (entry.get("text_usability") or 1) < 0.55:
            page_kind = "handwritten_or_degraded_scan"
        else:
            page_kind = "typed_or_printed_page"
        rows.append({
            "page_id": entry["page_id"], "archive": entry["archive"],
            "file": entry["file"], "page": entry["page"],
            "status": entry["status"], "reason": entry["no_candidate_reason"],
            "page_kind": page_kind,
            "text_source": entry["text_source"],
            "text_chars": entry["text_chars"],
            "text_usability": entry.get("text_usability"),
            "text_path": page.get("text_path"),
            "image_path": image_path,
            "next_action": ("manual_or_vision_transcription_required"
                            if entry["status"] != "no_text"
                            else "check_duplicate_photo_record"),
            "resolved": False,
        })
    for doc in doc_cache.values():
        doc.close()

    os.makedirs(os.path.join(out, "unresolved"), exist_ok=True)
    with open(os.path.join(out, "unresolved", "unresolved_pages.jsonl"), "w",
              encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    summary = {"unresolved_pages": len(rows), "images_written": rendered,
               "by_status": {}, "by_archive": {}, "by_page_kind": {}}
    for row in rows:
        summary["by_status"][row["status"]] = summary["by_status"].get(row["status"], 0) + 1
        summary["by_archive"][row["archive"]] = summary["by_archive"].get(row["archive"], 0) + 1
        kind = row["page_kind"]
        summary["by_page_kind"][kind] = summary["by_page_kind"].get(kind, 0) + 1
    json.dump(summary, open(os.path.join(out, "unresolved", "unresolved_summary.json"),
                            "w"), indent=1)
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
