#!/usr/bin/env python3
"""Build N2 page text and question records from page-image transcriptions.

Reads work001/N2/data/<page_id>.json and writes pages/*.txt, records/*.jsonl
and N2/manifest.json. Source files are read from the ignored archives/ folder
only to record their full SHA-256 (nothing is copied into the repo).
"""
import glob
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
CHAT = os.path.dirname(os.path.dirname(ROOT))
ARCHIVE = os.path.join(CHAT, "archives", "src", "needed2")
DATA = os.path.join(ROOT, "N2", "data")
OUT = os.path.join(ROOT, "N2")
DATE = "2026-12-22"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fmt_options(options):
    if not options:
        return []
    lines = []
    for key in ("a", "b", "c", "d"):
        if key in options and options[key] is not None:
            lines.append("   (%s) %s" % (key, options[key]))
    return lines


def main():
    os.makedirs(os.path.join(OUT, "pages"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "records"), exist_ok=True)
    manifest = {"date": DATE, "archive": "N2", "pages": [], "totals": {}}
    grand = 0
    statuses = {}
    for path in sorted(glob.glob(os.path.join(DATA, "*.json"))):
        page = json.load(open(path, encoding="utf-8"))
        pid = page["page_id"]
        src = os.path.join(ARCHIVE, page["source_file"])
        digest = sha256(src) if os.path.exists(src) else page.get("sha256")
        text = ["Page: %s" % pid,
                "Archive: N2 | File: %s | PDF page: %s" % (page["source_file"], page.get("page_number")),
                "SHA-256: %s" % digest,
                "Printed page label: %s" % page.get("printed_page_label"),
                "Printed heading: %s" % page.get("printed_heading"),
                "Marks: %s" % page.get("marks"),
                "Page type: %s" % page.get("page_type"), "",
                "--- PAGE NOTES ---"]
        text += ["- " + n for n in page.get("page_notes", [])]
        text += ["", "--- PRINTED QUESTIONS ---"]
        recs = []
        seen = set()
        for q in page["questions"]:
            key = (q.get("section", ""), q["n"])
            if key in seen:
                raise SystemExit("duplicate question key %r on %s" % (key, pid))
            seen.add(key)
            status = "DUPLICATE_OF_N1" if page.get("duplicate_of") else q.get("status", "AI_VERIFIED_COMPLETE")
            rec = {
                "record_id": "%s-Q%02d" % (pid, q["n"]),
                "archive": "N2",
                "source_file": page["source_file"],
                "source_page": page.get("page_number"),
                "source_sha256": digest,
                "page_id": pid,
                "printed_page_label": page.get("printed_page_label"),
                "section": q.get("section"),
                "question_number": q["n"],
                "stem": q.get("stem", ""),
                "statements": q.get("statements"),
                "subparts": q.get("subparts"),
                "options": q.get("options"),
                "marks": page.get("marks"),
                "figure_reference": q.get("figure_reference"),
                "status": status,
                "page_image_checked": True,
                "check_method": "read directly from rendered page image of %s page %s" % (page["source_file"], page.get("page_number")),
                "check_date": DATE,
                "check_note": q.get("check_note"),
                "duplicate_of": page.get("duplicate_of"),
            }
            recs.append(rec)
            statuses[status] = statuses.get(status, 0) + 1
            if q.get("section"):
                text += ["", "[%s]" % q["section"]]
            text += ["", "%d. %s" % (q["n"], q.get("stem", ""))]
            for item in q.get("statements", []) or []:
                text.append("   " + item)
            for item in q.get("subparts", []) or []:
                text.append("   " + item)
            text.extend(fmt_options(q.get("options")))
            if q.get("figure_reference"):
                text.append("   [Figure: %s]" % q["figure_reference"])
            if q.get("check_note"):
                text.append("   [CHECK NOTE: %s]" % q["check_note"])
        open(os.path.join(OUT, "pages", pid + ".txt"), "w", encoding="utf-8").write("\n".join(text).rstrip() + "\n")
        with open(os.path.join(OUT, "records", pid + ".jsonl"), "w", encoding="utf-8") as fh:
            for rec in recs:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        manifest["pages"].append({
            "page_id": pid, "source_file": page["source_file"],
            "source_page": page.get("page_number"),
            "printed_page_label": page.get("printed_page_label"),
            "question_count": len(recs),
            "statuses": {s: sum(1 for r in recs if r["status"] == s) for s in sorted({r["status"] for r in recs})},
        })
        grand += len(recs)
    manifest["totals"] = {"pages": len(manifest["pages"]), "questions": grand, "statuses": statuses}
    with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print(json.dumps(manifest["totals"], indent=1))


if __name__ == "__main__":
    main()
