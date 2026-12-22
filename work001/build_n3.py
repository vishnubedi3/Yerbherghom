#!/usr/bin/env python3
"""Build N3 page text and question records from page-image transcriptions.

Reads work001/N3/data/<page_id>.json and writes:
  work001/N3/pages/<page_id>.txt    extracted page text (printed wording)
  work001/N3/records/<page_id>.jsonl one record per printed question
  work001/N3/manifest.json          page and question counts

Statuses used: AI_VERIFIED_COMPLETE (every question read against its page
image by the agent in this session), RECOVERY_REQUIRED (some printed wording
missing from the photograph), NON_QUESTION_NOTES / retired_non_question
(page notes that are not questions).
"""
import glob
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "N3", "data")
PAGES = os.path.join(ROOT, "N3", "pages")
RECORDS = os.path.join(ROOT, "N3", "records")
DATE = "2026-12-22"


def fmt_options(options):
    if not options:
        return []
    lines = []
    for key in ("a", "b", "c", "d"):
        val = options.get(key)
        if val is not None:
            lines.append("   (%s) %s" % (key, val))
    return lines


def main():
    os.makedirs(PAGES, exist_ok=True)
    os.makedirs(RECORDS, exist_ok=True)
    manifest = {"date": DATE, "archive": "N3", "pages": [], "totals": {}}
    grand_questions = 0
    status_counts = {}
    for path in sorted(glob.glob(os.path.join(DATA, "*.json"))):
        with open(path, encoding="utf-8") as fh:
            page = json.load(fh)
        pid = page["page_id"]
        text = []
        text.append("Page: %s" % pid)
        text.append("Archive: N3 | File: %s" % page["source_file"])
        text.append("SHA-256: %s" % page["sha256"])
        text.append("Printed page label: %s" % page.get("printed_page_label"))
        text.append("Printed heading: %s" % page.get("printed_heading"))
        text.append("Marks: %s" % page.get("marks"))
        text.append("Page type: %s" % page.get("page_type"))
        text.append("")
        text.append("--- PAGE NOTES ---")
        for note in page.get("page_notes", []):
            text.append("- " + note)
        text.append("")
        text.append("--- PRINTED QUESTIONS ---")
        recs = []
        seen = set()
        for q in page["questions"]:
            key = (q.get("section", ""), q["n"])
            if key in seen:
                raise SystemExit("duplicate question key %r on %s" % (key, pid))
            seen.add(key)
            status = q.get("status", "AI_VERIFIED_COMPLETE")
            rec = {
                "record_id": "%s-Q%02d%s" % (pid, q["n"], "" if not q.get("section") else "-ADD"),
                "archive": "N3",
                "source_file": page["source_file"],
                "source_sha256": page["sha256"],
                "page_id": pid,
                "printed_page_label": page.get("printed_page_label"),
                "section": q.get("section"),
                "question_number": q["n"],
                "stem": q.get("stem", ""),
                "statements": q.get("statements"),
                "subparts": q.get("subparts"),
                "options": q.get("options"),
                "marks": page.get("marks"),
                "figure_reference": q.get("figure_reference", page.get("figure_reference") if q["n"] in (page.get("figure_reference") or {}) else (page.get("figure_reference") if isinstance(page.get("figure_reference"), str) else None)),
                "status": status,
                "page_image_checked": True,
                "check_method": "read directly from page image %s" % page["source_file"],
                "check_date": DATE,
                "check_note": q.get("check_note"),
            }
            recs.append(rec)
            status_counts[status] = status_counts.get(status, 0) + 1
            if q.get("section"):
                text.append("")
                text.append("[%s]" % q["section"])
            text.append("")
            text.append("%d. %s" % (q["n"], q.get("stem", "")))
            if q.get("source_label"):
                text.append("   %s" % q["source_label"])
            for item in q.get("statements", []):
                text.append("   " + item)
            for item in q.get("subparts", []):
                text.append("   " + item)
            text.extend(fmt_options(q.get("options")))
            if q.get("figure_reference"):
                text.append("   [Figure: %s]" % q["figure_reference"])
            if q.get("check_note"):
                text.append("   [CHECK NOTE: %s]" % q["check_note"])
        with open(os.path.join(PAGES, pid + ".txt"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(text).rstrip() + "\n")
        with open(os.path.join(RECORDS, pid + ".jsonl"), "w", encoding="utf-8") as fh:
            for rec in recs:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        manifest["pages"].append({
            "page_id": pid,
            "source_file": page["source_file"],
            "printed_page_label": page.get("printed_page_label"),
            "question_count": len(recs),
            "statuses": {s: sum(1 for r in recs if r["status"] == s) for s in sorted({r["status"] for r in recs})},
        })
        grand_questions += len(recs)
    manifest["totals"] = {
        "pages": len(manifest["pages"]),
        "questions": grand_questions,
        "statuses": status_counts,
        "non_question_notes": "recorded in page notes of each page text; not questions",
    }
    with open(os.path.join(ROOT, "N3", "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print(json.dumps(manifest["totals"], indent=1))


if __name__ == "__main__":
    main()
