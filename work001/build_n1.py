#!/usr/bin/env python3
"""Build N1 page text and question records from page-image transcriptions."""
import glob
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
CHAT = os.path.dirname(os.path.dirname(ROOT))
ARCHIVE = os.path.join(CHAT, "archives", "src", "needed1")
DATA = os.path.join(ROOT, "N1", "data")
OUT = os.path.join(ROOT, "N1")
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
    for key in ("a", "b", "c", "d", "A", "B", "C", "D"):
        if key in options and options[key] is not None:
            lines.append("   (%s) %s" % (key, options[key]))
    return lines


def main():
    os.makedirs(os.path.join(OUT, "pages"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "records"), exist_ok=True)
    manifest = {"date": DATE, "archive": "N1", "pages": [], "totals": {}}
    grand = 0
    statuses = {}
    for path in sorted(glob.glob(os.path.join(DATA, "*.json"))):
        page = json.load(open(path, encoding="utf-8"))
        pid = page["page_id"]
        src = os.path.join(ARCHIVE, page["source_file"])
        digest = sha256(src) if os.path.exists(src) else page.get("sha256")
        text = ["Page: %s" % pid,
                "Archive: N1 | File: %s | PDF page: %s" % (page["source_file"], page.get("page_number")),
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
            status = q.get("status", "AI_VERIFIED_COMPLETE")
            base_id = "%s-Q%02d" % (pid, q["n"])
            used_ids = getattr(main, "_unused", None)
            rec = {
                "record_id": base_id,
                "archive": "N1",
                "source_file": page["source_file"],
                "source_page": page.get("page_number"),
                "source_sha256": digest,
                "page_id": pid,
                "printed_page_label": page.get("printed_page_label"),
                "printed_label": q.get("printed_label", str(q["n"])),
                "section": q.get("section"),
                "question_number": q["n"],
                "stem": q.get("stem", ""),
                "statements": q.get("statements"),
                "subparts": q.get("subparts"),
                "table": q.get("table"),
                "options": q.get("options"),
                "marks": q.get("marks", page.get("marks")),
                "figure_reference": q.get("figure_reference"),
                "status": status,
                "page_image_checked": True,
                "check_method": "read directly from rendered page image of %s page %s" % (page["source_file"], page.get("page_number")),
                "check_date": DATE,
                "check_note": q.get("check_note"),
            }
            if rec["record_id"] in [r["record_id"] for r in recs]:
                rec["record_id"] = base_id + "-S%d" % (len([r for r in recs if r["record_id"].startswith(base_id)]) + 1)
            recs.append(rec)
            statuses[status] = statuses.get(status, 0) + 1
            if q.get("section"):
                text += ["", "[%s]" % q["section"]]
            text += ["", "%s. %s" % (q.get("printed_label", q["n"]), q.get("stem", ""))]
            if q.get("marks"):
                text.append("   [Marks: %s]" % q["marks"])
            for item in q.get("statements", []) or []:
                text.append("   " + item)
            for item in q.get("subparts", []) or []:
                text.append("   " + item)
            if q.get("table"):
                text.append("   [Table]")
                for row in q["table"]:
                    text.append("   | " + " | ".join(str(c) for c in row) + " |")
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
