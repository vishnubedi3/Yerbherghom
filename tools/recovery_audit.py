#!/usr/bin/env python3
"""Independent completeness audit of the archive recovery output.

Usage:
  python tools/recovery_audit.py --work DIR --out OUT

The audit does not trust the recovery manifests. It re-reads both original
ZIPs, recounts entries and pages, and then compares those counts with the
inventory files. Every gap goes into the omission report; nothing is hidden.

Output:
  OUT/audits/source_coverage/audit.json
  OUT/audits/omission_reports/omissions.json
  OUT/audits/final_completeness_report/COMPLETENESS.md
"""
import argparse
import hashlib
import json
import os
import sys
import zipfile


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True,
                    help="directory with inventory.json, pdf_pages.json, ocr_results.jsonl")
    ap.add_argument("--out", required=True)
    ap.add_argument("--archives", default=None, help="directory holding the original ZIPs")
    args = ap.parse_args()

    import pymupdf

    work = os.path.abspath(args.work)
    out = os.path.abspath(args.out)
    src = os.path.join(os.path.dirname(work), "src")
    archive_dir = os.path.abspath(args.archives or os.path.join(
        os.path.dirname(work), "archives"))
    roots = {"N1": os.path.join(src, "needed1"), "N2": os.path.join(src, "needed2")}
    zips = {"N1": os.path.join(archive_dir, "needed1.zip"),
            "N2": os.path.join(archive_dir, "needed2.zip")}

    # 1. Enumerate the sources again, from the ZIPs themselves.
    source = {"N1": [], "N2": []}
    zip_info = {}
    for tag, path in zips.items():
        with zipfile.ZipFile(path) as zf:
            names = [i for i in zf.infolist() if not i.is_dir()]
            zip_info[tag] = {"path": os.path.basename(path),
                             "size": os.path.getsize(path),
                             "sha256": sha256(path), "entries": len(names)}
            for info in names:
                source[tag].append({"name": info.filename, "size": info.file_size})
    source_count = sum(len(v) for v in source.values())

    # 2. Count PDF pages from the files.
    page_total = 0
    pdf_files = 0
    page_counts = {}
    seen = set()
    for tag, root in roots.items():
        for dirpath, _, files in os.walk(root):
            for name in files:
                if not name.lower().endswith(".pdf"):
                    continue
                pdf_files += 1
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, root)
                digest = sha256(full)
                if digest in seen:
                    continue
                seen.add(digest)
                doc = pymupdf.open(full)
                page_counts[digest] = doc.page_count
                page_total += doc.page_count
                doc.close()

    inventory = json.load(open(os.path.join(work, "inventory.json"), encoding="utf-8"))
    pdf_pages = json.load(open(os.path.join(work, "pdf_pages.json"), encoding="utf-8"))
    pages = load_jsonl(os.path.join(out, "pages", "page_inventory.jsonl"))
    questions = load_jsonl(os.path.join(out, "questions",
                                        "question_inventory.jsonl"))
    subqs = load_jsonl(os.path.join(out, "questions",
                                    "subquestion_inventory.jsonl"))
    visuals = load_jsonl(os.path.join(out, "diagrams", "diagram_inventory.jsonl"))
    assignments = load_jsonl(os.path.join(out, "assignments",
                                          "assignment_inventory.jsonl"))
    manifest = load_jsonl(os.path.join(out, "manifests", "combined_manifest.jsonl"))

    page_ids = {p["page_id"] for p in pages}
    q_pages = {q["page_id"] for q in questions}
    by_page = {}
    for p in pages:
        by_page[p["page_id"]] = p

    omissions = []

    # 3. Files: every inventoried file has a manifest row.
    if source_count != len(inventory):
        omissions.append({"kind": "inventory_count_mismatch",
                          "source": source_count, "inventory": len(inventory)})
    if len(inventory) != len(manifest):
        omissions.append({"kind": "manifest_row_missing",
                          "inventory": len(inventory), "manifest": len(manifest)})

    # 4. Pages: every page of every unique PDF has a record and a text file.
    expected_pages = 0
    for digest, count in page_counts.items():
        expected_pages += count
        rows = [p for p in pages if p["sha256"] == digest]
        if len(rows) != count:
            omissions.append({"kind": "page_records_incomplete", "sha256": digest,
                              "expected": count, "found": len(rows)})
    if expected_pages != page_total:
        omissions.append({"kind": "page_count_error", "expected": expected_pages,
                          "total": page_total})

    missing_text = []
    for p in pages:
        if p.get("text_path") is None:
            continue
        tp = os.path.join(out, p["text_path"])
        if not os.path.exists(tp):
            missing_text.append({"page_id": p["page_id"], "path": p["text_path"]})
    if missing_text:
        omissions.append({"kind": "text_file_missing", "count": len(missing_text),
                          "items": missing_text[:20]})

    # 5. Photographs: every unique photo has a page record.
    photo_sha = {r["sha256"] for r in inventory if r["ext"].startswith(".jp")}
    recorded_photo_sha = {p["sha256"] for p in pages if p.get("page") is None}
    unrecorded = photo_sha - recorded_photo_sha
    if unrecorded:
        omissions.append({"kind": "photograph_not_recorded", "count": len(unrecorded),
                          "sha256": sorted(unrecorded)[:20]})

    # 6. Visuals: every page that carries images has visual rows.
    pages_with_images = {p["page_id"] for p in pages
                         if (p["embedded_images"] or 0) > 0
                         and p["text_source"] != "duplicate_of_earlier_photo"}
    visual_pages = {v["page_id"] for v in visuals}
    if pages_with_images - visual_pages:
        omissions.append({"kind": "page_with_images_without_visual_row",
                          "count": len(pages_with_images - visual_pages),
                          "sample": sorted(pages_with_images - visual_pages)[:20]})
    broken_visuals = []
    for v in visuals:
        if v.get("image_path") and v["extraction"].startswith("stored"):
            if not os.path.exists(os.path.join(out, v["image_path"])):
                broken_visuals.append(v["visual_id"])
    if broken_visuals:
        omissions.append({"kind": "visual_file_missing", "count": len(broken_visuals),
                          "sample": broken_visuals[:20]})

    # 7. Questions: pages with text but no candidate stay visible, grouped by
    #    the reason recorded by recovery_questions.py.
    text_pages = [p for p in pages if (p["text_chars"] or 0) > 0
                  and p["text_source"] != "duplicate_of_earlier_photo"]
    prose_pages = set()
    cov_path_all = os.path.join(out, "pages", "page_coverage.json")
    if os.path.exists(cov_path_all):
        for entry in json.load(open(cov_path_all, encoding="utf-8")):
            if entry["status"] == "prose_page":
                prose_pages.add(entry["page_id"])
    no_candidate = [p["page_id"] for p in text_pages
                    if p["page_id"] not in q_pages and p["page_id"] not in prose_pages]
    reasons = {}
    cov_path = os.path.join(out, "pages", "page_coverage.json")
    if os.path.exists(cov_path):
        for entry in json.load(open(cov_path, encoding="utf-8")):
            if entry["status"] in ("text_unusable", "candidate_rules_did_not_match"):
                reasons[entry["status"]] = reasons.get(entry["status"], 0) + 1
    if no_candidate:
        omissions.append({"kind": "text_page_without_question_candidate",
                          "count": len(no_candidate),
                          "by_reason": reasons,
                          "sample": sorted(no_candidate)[:30]})

    # 8. Provenance: every question points at a real page.
    bad_provenance = [q["question_id"] for q in questions
                      if q.get("page_id") not in page_ids]
    if bad_provenance:
        omissions.append({"kind": "question_without_page_reference",
                          "count": len(bad_provenance),
                          "sample": bad_provenance[:20]})
    bad_sub = [s["subquestion_id"] for s in subqs
               if s.get("question_id") not in {q["question_id"] for q in questions}]
    if bad_sub:
        omissions.append({"kind": "subquestion_without_question",
                          "count": len(bad_sub), "sample": bad_sub[:20]})

    # 8b. Tables: every table record points at a real page and keeps cells.
    tables = load_jsonl(os.path.join(out, "tables", "table_inventory.jsonl"))
    table_ok = [t for t in tables if t.get("status") == "ok"]
    table_bad_page = [t["table_id"] for t in tables
                      if t.get("page_id") not in page_ids]
    table_empty = [t["table_id"] for t in table_ok if not t.get("cells")]
    if table_bad_page:
        omissions.append({"kind": "table_without_page_reference",
                          "count": len(table_bad_page),
                          "sample": table_bad_page[:20]})
    if table_empty:
        omissions.append({"kind": "table_without_cells",
                          "count": len(table_empty), "sample": table_empty[:20]})

    # 9. Assignments: every unique PDF has one assignment record.
    pdf_sha = {p["sha256"] for p in pages if p.get("page")}
    a_sha = {a["assignment_id"].split("-", 2)[2] for a in assignments}
    a_short = {x[:12] for x in a_sha}
    missing_assign = [s[:12] for s in pdf_sha if s[:12] not in a_short]
    if missing_assign:
        omissions.append({"kind": "pdf_without_assignment_record",
                          "count": len(missing_assign),
                          "sample": missing_assign[:20]})

    audit = {
        "sources": zip_info,
        "source_entries": source_count,
        "archive_a": zip_info["N1"], "archive_b": zip_info["N2"],
        "pdf_files_on_disk": pdf_files,
        "unique_pdf_contents": len(page_counts),
        "pdf_pages_from_files": page_total,
        "pdf_pages_from_analysis": len(pdf_pages),
        "page_records": len(pages),
        "pages_with_text": len(text_pages),
        "photographs_unique": len(photo_sha),
        "manifest_rows": len(manifest),
        "question_candidates": len(questions),
        "subquestion_candidates": len(subqs),
        "visual_elements": len(visuals),
        "table_records": len(tables),
        "tables_with_cells": len(table_ok) - len(table_empty),
        "assignment_records": len(assignments),
        "pages_with_images": len(pages_with_images),
        "omission_findings": len(omissions),
    }
    coverage = {
        "files_inventoried_pct": round(100.0 * len(manifest) / max(source_count, 1), 2),
        "pdf_pages_recorded_pct": round(100.0 * (len(pages) - len(
            [p for p in pages if p.get("page") is None]))
            / max(page_total, 1), 2),
        "photographs_recorded_pct": round(100.0 * len(recorded_photo_sha & photo_sha)
                                          / max(len(photo_sha), 1), 2),
        "pages_with_images_visualised_pct": round(
            100.0 * len(pages_with_images & visual_pages)
            / max(len(pages_with_images), 1), 2),
        "text_pages_with_question_candidate_pct": round(
            100.0 * (len(text_pages) - len(no_candidate)) / max(len(text_pages), 1), 2),
        "questions_with_page_provenance_pct": round(
            100.0 * (len(questions) - len(bad_provenance)) / max(len(questions), 1), 2),
        "pdfs_with_assignment_record_pct": round(
            100.0 * (len(pdf_sha) - len(missing_assign)) / max(len(pdf_sha), 1), 2),
    }
    audit["coverage_pct"] = coverage

    os.makedirs(os.path.join(out, "audits", "source_coverage"), exist_ok=True)
    os.makedirs(os.path.join(out, "audits", "omission_reports"), exist_ok=True)
    os.makedirs(os.path.join(out, "audits", "final_completeness_report"), exist_ok=True)
    json.dump(audit, open(os.path.join(out, "audits", "source_coverage", "audit.json"),
                          "w"), indent=1)
    json.dump(omissions, open(os.path.join(out, "audits", "omission_reports",
                                           "omissions.json"), "w"), indent=1)

    lines = ["# Completeness audit", "",
             "Independent recount from the original ZIPs and PDF files.", "",
             "| Measure | Value |", "|---|---:|",
             "| Source entries in both archives | %d |" % source_count,
             "| Archive A entries | %d |" % zip_info["N1"]["entries"],
             "| Archive B entries | %d |" % zip_info["N2"]["entries"],
             "| Unique PDF contents | %d |" % len(page_counts),
             "| PDF pages from files | %d |" % page_total,
             "| Page records | %d |" % len(pages),
             "| Unique photographs | %d |" % len(photo_sha),
             "| Question candidates | %d |" % len(questions),
             "| Sub-question candidates | %d |" % len(subqs),
             "| Visual element records | %d |" % len(visuals),
             "| Table records | %d |" % len(tables),
             "| Tables with extracted cells | %d |" % (len(table_ok) - len(table_empty)),
             "| Assignment records | %d |" % len(assignments),
             "| Omission findings | %d |" % len(omissions), "",
             "## Coverage", "", "| Measure | Percent |", "|---|---:|"]
    for key, val in coverage.items():
        lines.append("| %s | %s |" % (key, val))
    lines += ["", "## Open findings", ""]
    if omissions:
        for o in omissions:
            detail = ", ".join("%s=%s" % (k, v if not isinstance(v, list) else len(v))
                               for k, v in o.items() if k not in ("kind", "items"))
            lines.append("- `%s` (%s)" % (o["kind"], detail))
    else:
        lines.append("- none")
    lines += ["",
              "A finding is not an automatic failure: it is a tracked gap. Items that",
              "cannot be recovered stay listed here until they are resolved or marked",
              "`unresolved` with evidence."]
    text = "\n".join(lines) + "\n"
    open(os.path.join(out, "audits", "final_completeness_report", "COMPLETENESS.md"),
         "w").write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
