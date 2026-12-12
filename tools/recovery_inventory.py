#!/usr/bin/env python3
"""Build the exhaustive source-to-content inventory for both archives.

Usage:
  python tools/recovery_inventory.py --work DIR --out DIR [--tables] [--no-images]

Input (produced by archive_manifest.py, pdf_page_analysis.py, ocr_batch.py):
  DIR/inventory.json      215 entry rows (archive, rel, size, sha256, ext)
  DIR/pdf_pages.json      659 per-page rows of the 95 unique PDFs
  DIR/ocr_results.jsonl   395 OCR records (291 scanned pages, 104 photos)
  DIR/../src/needed1,needed2  extracted read-only originals

Output (directory layout from the recovery directive):
  OUT/manifests/archive_a_manifest.jsonl, archive_b_manifest.jsonl,
                combined_manifest.jsonl
  OUT/pages/page_inventory.jsonl, OUT/pages/text/<page_id>.txt
  OUT/assignments/assignment_inventory.jsonl
  OUT/questions/question_inventory.jsonl
  OUT/questions/subquestion_inventory.jsonl
  OUT/diagrams/originals/pdf/<sha12>/x<xref>.<ext>
  OUT/diagrams/diagram_inventory.jsonl
  OUT/tables/table_inventory.jsonl
  OUT/mathematics/equation_inventory.jsonl
  OUT/text_exports/text_export_inventory.jsonl
  OUT/evaluations/completeness/inventory_counts.json

Resume: every PDF writes a row fragment to OUT/logs/processing/pdf_rows/<sha>.json.
A failed run keeps its fragments, and the next run reuses them instead of
re-opening that PDF. Page text files are also kept.

Nothing is invented: every row carries a source reference. Text that is not
legible stays with the OCR output it came from and is marked unverified.
"""
import argparse
import json
import os
import re
import sys
import time

QUESTION_RE = re.compile(r"^\s*(?:Q(?:uestion)?\.?\s*)?(\d{1,3})\s*[.)]\s*(\S.*)$")
SUBQ_RE = re.compile(r"^\s*\(([a-h])\)\s*(\S.*)$")
OPTION_RE = re.compile(r"\(([a-d])\)\s")
MATH_HINT = re.compile(r"[=^_]|[₀-₉⁰-⁹]|\\frac|√|∑|∫|[α-ωΑ-Ω]|->|→")
FILE_REF_RE = re.compile(r"[\w ()&'-]+\.(?:pdf|jpe?g|png|docx?|xlsx?)", re.I)
MAX_IMAGE_BYTES = 25 * 1024 * 1024


def load_jsonl(path):
    rows = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
    return rows


def write_jsonl(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return len(rows)


def page_key(archive, sha, page):
    return "%s-pdf-%s-p%03d" % (archive, sha[:12], page)


def photo_key(archive, sha):
    return "%s-img-%s" % (archive, sha[:12])


def scan_text(text, base):
    """Rule-based question, sub-question and equation candidates in one text."""
    questions, subqs, equations = [], [], []
    current = None
    for idx, line in enumerate(text.splitlines()):
        line = line.strip()
        if not line:
            continue
        m = QUESTION_RE.match(line)
        if m:
            current = {
                "question_id": "Q-%s-%03d" % (base["page_id"], int(m.group(1))),
                "origin": base["origin"],
                "page_id": base["page_id"], "archive": base["archive"],
                "file": base["file"], "page": base["page"],
                "printed_number": m.group(1), "line_index": idx,
                "text": line[:400], "subquestions": 0,
                "has_options": bool(OPTION_RE.search(line)),
                "verification": base["verification"],
                "assignment_id": base["assignment_id"],
            }
            questions.append(current)
            continue
        if current is not None:
            s = SUBQ_RE.match(line)
            if s:
                current["subquestions"] += 1
                subqs.append({
                    "subquestion_id": current["question_id"] + "-" + s.group(1),
                    "question_id": current["question_id"], "label": s.group(1),
                    "text": line[:300], "page_id": base["page_id"],
                    "verification": base["verification"],
                })
        if MATH_HINT.search(line) and len(line) > 6:
            equations.append({
                "equation_id": "E-%s-%04d" % (base["page_id"], idx),
                "page_id": base["page_id"], "archive": base["archive"],
                "file": base["file"], "page": base["page"],
                "line_index": idx, "text": line[:300],
                "source": base["text_source"],
                "verification": "unverified_heuristic",
            })
    return questions, subqs, equations


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-images", action="store_true")
    ap.add_argument("--tables", action="store_true",
                    help="also run pymupdf table detection (slow on dense pages)")
    ap.add_argument("--redo", default="",
                    help="comma-separated SHA-256 prefixes to reprocess, "
                         "discarding their cached row fragments")
    args = ap.parse_args()

    import pymupdf

    work = os.path.abspath(args.work)
    out = os.path.abspath(args.out)
    src = os.path.join(os.path.dirname(work), "src")
    roots = {"N1": os.path.join(src, "needed1"), "N2": os.path.join(src, "needed2")}
    labels = {"N1": "Archive A: WhatsApp Chat with Needed",
              "N2": "Archive B: Document from Needed 2"}

    inventory = json.load(open(os.path.join(work, "inventory.json"), encoding="utf-8"))
    pages = json.load(open(os.path.join(work, "pdf_pages.json"), encoding="utf-8"))
    ocr = load_jsonl(os.path.join(work, "ocr_results.jsonl"))
    ocr_by_key = {r["key"]: r for r in ocr}

    unique_pdf = {}
    for row in pages:
        unique_pdf.setdefault(row["sha256"], row)

    frag_dir = os.path.join(out, "logs", "processing", "pdf_rows")
    os.makedirs(frag_dir, exist_ok=True)
    for token in [t.strip() for t in args.redo.split(",") if t.strip()]:
        removed = 0
        for name in os.listdir(frag_dir):
            if name.startswith(token):
                os.remove(os.path.join(frag_dir, name))
                removed += 1
        print("redo %s -> %d fragment(s) cleared" % (token, removed), flush=True)
    text_root = os.path.join(out, "pages", "text")
    os.makedirs(text_root, exist_ok=True)
    image_root = os.path.join(out, "diagrams", "originals", "pdf")

    started = time.time()
    for n, (sha, meta) in enumerate(sorted(unique_pdf.items()), 1):
        frag_path = os.path.join(frag_dir, sha[:16] + ".json")
        if os.path.exists(frag_path):
            cached = json.load(open(frag_path, encoding="utf-8"))
            for row in cached["pages"]:
                if not os.path.exists(os.path.join(text_root, row["page_id"] + ".txt")):
                    with open(os.path.join(text_root, row["page_id"] + ".txt"),
                              "w", encoding="utf-8") as fh:
                        fh.write(row.pop("text_body", ""))
                row.pop("text_body", None)
            print("[%d/%d] cached %s" % (n, len(unique_pdf), meta["file"]), flush=True)
            continue

        path = os.path.join(roots[meta["archive"]], meta["file"])
        doc = pymupdf.open(path)
        frag = {"sha256": sha, "file": meta["file"], "pages": [],
                "questions": [], "subquestions": [], "equations": [],
                "tables": [], "diagrams": []}
        for pno in range(doc.page_count):
            page = doc[pno]
            native = page.get_text("text")
            key = page_key(meta["archive"], sha, pno + 1)
            rec = ocr_by_key.get("pdf:%s:p%d" % (sha[:16], pno + 1))
            if len("".join(native.split())) >= 40:
                text, source = native, "native_text_layer"
            elif rec and rec.get("text"):
                text, source = rec["text"], "ocr_rapidocr"
            else:
                text, source = native, "native_text_thin"
            with open(os.path.join(text_root, key + ".txt"), "w", encoding="utf-8") as fh:
                fh.write(text)

            frag["pages"].append({
                "page_id": key, "archive": meta["archive"], "file": meta["file"],
                "sha256": sha, "page": pno + 1, "pages_in_file": doc.page_count,
                "width_pt": round(page.rect.width, 1),
                "height_pt": round(page.rect.height, 1),
                "embedded_images": len(page.get_images(full=True)),
                "text_source": source, "text_chars": len(text.strip()),
                "inspection_status": "inspected_text", "visual_review": "pending",
                "ocr_confidence": (round(rec.get("mean_score"), 4)
                                   if rec and rec.get("mean_score") else None),
                "text_body": text,
            })

            base = {"page_id": key, "archive": meta["archive"], "file": meta["file"],
                    "page": pno + 1,
                    "assignment_id": "A-%s-%s" % (meta["archive"], sha[:12]),
                    "text_source": source}
            q, s, e = scan_text(text, dict(base, origin="rule_numbered_line",
                                           verification="unverified_rule_match"))
            frag["questions"] += q
            frag["subquestions"] += s
            frag["equations"] += e

            if args.tables and source == "native_text_layer":
                try:
                    found = page.find_tables()
                    for ti, table in enumerate(found.tables):
                        frag["tables"].append({
                            "table_id": "T-%s-%02d" % (key, ti + 1),
                            "page_id": key, "archive": meta["archive"],
                            "file": meta["file"], "page": pno + 1,
                            "bbox": [round(v, 1) for v in table.bbox],
                            "rows": table.row_count, "cols": table.col_count,
                            "cells_extracted": len(list(table.extract())),
                            "verification": "detected_unverified",
                        })
                except Exception as exc:
                    frag["tables"].append({
                        "table_id": "T-%s-error" % key, "page_id": key,
                        "archive": meta["archive"], "file": meta["file"],
                        "page": pno + 1, "error": "%s: %s" % (type(exc).__name__, exc),
                        "verification": "not_recovered",
                    })

            if not args.no_images:
                dest_dir = os.path.join(image_root, sha[:12])
                for i, info in enumerate(page.get_image_info(xrefs=True)):
                    xref = info.get("xref") or 0
                    if not xref:
                        # Inline image: no object to extract, so keep a rendered
                        # crop of the exact region instead of dropping it.
                        os.makedirs(dest_dir, exist_ok=True)
                        crop_path = os.path.join(dest_dir, "p%03d_i%02d_inline.png"
                                                 % (pno + 1, i + 1))
                        try:
                            clip = pymupdf.Rect(info.get("bbox", page.rect))
                            page.get_pixmap(clip=clip, dpi=200).save(crop_path)
                            frag["diagrams"].append({
                                "visual_id": "V-%s-i%02d" % (key, i + 1),
                                "page_id": key, "archive": meta["archive"],
                                "file": meta["file"], "page": pno + 1,
                                "xref": None,
                                "bbox": [round(v, 1) for v in clip],
                                "extraction": "stored_rendered_inline",
                                "image_path": os.path.relpath(crop_path, out),
                                "category": "unclassified", "labels": [],
                                "caption": None,
                                "verification": "extracted_awaiting_visual_review",
                            })
                        except Exception as exc:
                            frag["diagrams"].append({
                                "visual_id": "V-%s-i%02d" % (key, i + 1),
                                "page_id": key, "archive": meta["archive"],
                                "file": meta["file"], "page": pno + 1,
                                "xref": None, "extraction": "inline_render_failed",
                                "error": "%s: %s" % (type(exc).__name__, exc),
                                "verification": "not_extracted",
                            })
                        continue
                    os.makedirs(dest_dir, exist_ok=True)
                    dest = None
                    for ext in ("png", "jpeg", "jpg", "jpx", "tiff"):
                        cand = os.path.join(dest_dir, "x%05d.%s" % (xref, ext))
                        if os.path.exists(cand):
                            dest = cand
                            break
                    if dest is None:
                        try:
                            data = doc.extract_image(xref)
                            if len(data["image"]) > MAX_IMAGE_BYTES:
                                frag["diagrams"].append({
                                    "visual_id": "V-%s-i%02d" % (key, i + 1),
                                    "page_id": key, "archive": meta["archive"],
                                    "file": meta["file"], "page": pno + 1,
                                    "xref": xref, "extraction": "skipped_huge",
                                    "verification": "not_extracted",
                                })
                                continue
                            dest = os.path.join(dest_dir,
                                                "x%05d.%s" % (xref, data["ext"]))
                            with open(dest, "wb") as fh:
                                fh.write(data["image"])
                        except Exception as exc:
                            frag["diagrams"].append({
                                "visual_id": "V-%s-i%02d" % (key, i + 1),
                                "page_id": key, "archive": meta["archive"],
                                "file": meta["file"], "page": pno + 1,
                                "xref": xref, "extraction": "failed",
                                "error": "%s: %s" % (type(exc).__name__, exc),
                                "verification": "not_extracted",
                            })
                            continue
                    frag["diagrams"].append({
                        "visual_id": "V-%s-i%02d" % (key, i + 1),
                        "page_id": key, "archive": meta["archive"],
                        "file": meta["file"], "page": pno + 1,
                        "xref": xref,
                        "bbox": [round(v, 1) for v in info.get("bbox", (0, 0, 0, 0))],
                        "width_px": info.get("width"), "height_px": info.get("height"),
                        "extraction": "stored",
                        "image_path": os.path.relpath(dest, out),
                        "category": "unclassified", "labels": [], "caption": None,
                        "verification": "extracted_awaiting_visual_review",
                    })

                # Some pages hold images only inside nested XObjects, so no
                # extractable image object is reported. Keep a rendered page
                # image so the visual content is still preserved.
                if not any(d["page_id"] == key for d in frag["diagrams"]):
                    os.makedirs(dest_dir, exist_ok=True)
                    fallback = os.path.join(dest_dir, "p%03d_page_render.png"
                                            % (pno + 1))
                    if not os.path.exists(fallback):
                        page.get_pixmap(dpi=150).save(fallback)
                    frag["diagrams"].append({
                        "visual_id": "V-%s-page" % key, "page_id": key,
                        "archive": meta["archive"], "file": meta["file"],
                        "page": pno + 1, "xref": None,
                        "bbox": [round(v, 1) for v in page.rect],
                        "extraction": "stored_page_render_fallback",
                        "image_path": os.path.relpath(fallback, out),
                        "category": "page_with_nested_images", "labels": [],
                        "caption": None,
                        "verification": "extracted_awaiting_visual_review",
                    })
        doc.close()
        frag["pages"] = frag["pages"]
        json.dump(frag, open(frag_path, "w", encoding="utf-8"), ensure_ascii=False)
        print("[%d/%d] %s pages=%d questions=%d visuals=%d %.0fs" % (
            n, len(unique_pdf), meta["file"], len(frag["pages"]),
            len(frag["questions"]), len(frag["diagrams"]),
            time.time() - started), flush=True)

    # ---------- collect PDF fragments ---------------------------------------
    page_rows, question_rows, subq_rows = [], [], []
    table_rows, equation_rows, diagram_rows = [], [], []
    for sha in sorted(unique_pdf):
        frag_path = os.path.join(frag_dir, sha[:16] + ".json")
        if not os.path.exists(frag_path):
            continue
        frag = json.load(open(frag_path, encoding="utf-8"))
        for row in frag["pages"]:
            row.pop("text_body", None)
            if row.get("text_path") is None:
                row["text_path"] = os.path.join("pages", "text", row["page_id"] + ".txt")
            page_rows.append(row)
        question_rows += frag["questions"]
        subq_rows += frag["subquestions"]
        equation_rows += frag["equations"]
        table_rows += frag["tables"]
        diagram_rows += frag["diagrams"]

    # ---------- photographs ---------------------------------------------------
    seen_photo = set()
    for row in inventory:
        if not row["ext"].startswith(".jp"):
            continue
        sha = row["sha256"]
        key = photo_key(row["archive"], sha)
        if sha in seen_photo:
            page_rows.append({
                "page_id": key, "archive": row["archive"], "file": row["rel"],
                "sha256": sha, "page": None, "pages_in_file": 1,
                "width_pt": None, "height_pt": None, "embedded_images": 1,
                "text_source": "duplicate_of_earlier_photo", "text_chars": 0,
                "text_path": None, "inspection_status": "duplicate_recorded",
                "visual_review": "pending", "ocr_confidence": None,
            })
            continue
        seen_photo.add(sha)
        rec = ocr_by_key.get("img:%s" % sha[:16])
        text = (rec or {}).get("text") or ""
        with open(os.path.join(text_root, key + ".txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
        page_rows.append({
            "page_id": key, "archive": row["archive"], "file": row["rel"],
            "sha256": sha, "page": None, "pages_in_file": 1,
            "width_pt": None, "height_pt": None, "embedded_images": 1,
            "text_source": "ocr_rapidocr" if text else "ocr_empty",
            "text_chars": len(text.strip()),
            "text_path": os.path.join("pages", "text", key + ".txt"),
            "inspection_status": "inspected_text", "visual_review": "pending",
            "ocr_confidence": (round(rec.get("mean_score"), 4)
                               if rec and rec.get("mean_score") else None),
        })
        diagram_rows.append({
            "visual_id": "V-%s-whole" % key, "page_id": key,
            "archive": row["archive"], "file": row["rel"], "page": None,
            "xref": None, "bbox": None, "extraction": "original_kept_in_place",
            "image_path": os.path.join("src", "needed1" if row["archive"] == "N1"
                                       else "needed2", row["rel"]),
            "category": "photographed_page", "labels": [], "caption": None,
            "verification": "extracted_awaiting_visual_review",
        })
        q, s, e = scan_text(text, {
            "page_id": key, "archive": row["archive"], "file": row["rel"],
            "page": None, "assignment_id": "A-%s-%s" % (row["archive"], sha[:12]),
            "text_source": "ocr_rapidocr", "origin": "rule_numbered_line_ocr",
            "verification": "unverified_ocr_line"})
        question_rows += q
        subq_rows += s
        equation_rows += e

    # ---------- per-file manifest --------------------------------------------
    page_index = {}
    for p in page_rows:
        page_index.setdefault(p["sha256"], []).append(p)
    q_by_page, d_by_page = {}, {}
    for q in question_rows:
        q_by_page[q["page_id"]] = q_by_page.get(q["page_id"], 0) + 1
    for d in diagram_rows:
        d_by_page[d["page_id"]] = d_by_page.get(d["page_id"], 0) + 1

    manifests = {"N1": [], "N2": []}
    for row in inventory:
        prs = page_index.get(row["sha256"], [])
        qn = sum(q_by_page.get(p["page_id"], 0) for p in prs)
        dn = sum(d_by_page.get(p["page_id"], 0) for p in prs)
        manifests[row["archive"]].append({
            "file_id": "F-%s-%s" % (row["archive"], row["sha256"][:12]),
            "archive": row["archive"], "archive_label": labels[row["archive"]],
            "name": row["rel"], "ext": row["ext"], "size": row["size"],
            "sha256": row["sha256"],
            "pages": prs[0]["pages_in_file"] if prs else None,
            "embedded_images": sum(p["embedded_images"] or 0 for p in prs),
            "has_native_text": any(p["text_source"] == "native_text_layer" for p in prs),
            "ocr_required": row["ext"].startswith(".jp") or any(
                p["text_source"] == "ocr_rapidocr" for p in prs),
            "tables_or_diagrams_present": dn > 0,
            "assignments_or_questions_present": qn > 0,
            "question_candidates": qn, "visual_elements": dn,
            "processing_status": "inspected" if prs else "inventoried",
            "transcription_status": ("text_stored" if any(p["text_chars"] for p in prs)
                                     else "no_text"),
            "verification_status": "unverified",
            "output_location": "pages/text/" if prs else None,
        })

    write_jsonl(os.path.join(out, "manifests", "archive_a_manifest.jsonl"),
                manifests["N1"])
    write_jsonl(os.path.join(out, "manifests", "archive_b_manifest.jsonl"),
                manifests["N2"])
    write_jsonl(os.path.join(out, "manifests", "combined_manifest.jsonl"),
                manifests["N1"] + manifests["N2"])

    # ---------- assignments ---------------------------------------------------
    assignment_rows = []
    for row in manifests["N1"] + manifests["N2"]:
        if row["ext"] != ".pdf":
            continue
        assignment_rows.append({
            "assignment_id": "A-%s-%s" % (row["archive"], row["sha256"][:12]),
            "archive": row["archive"], "source_file": row["name"],
            "title_from_filename": os.path.splitext(os.path.basename(row["name"]))[0],
            "subject": None, "chapter": None, "topic": None,
            "instructions": None, "pages": row["pages"],
            "question_candidates": row["question_candidates"],
            "marks_present": None, "date_or_exam_info": None,
            "reconstruction_status": "single_file_pending_transcription_review",
            "classification_status": "unresolved",
            "verification": "unverified",
        })

    # ---------- text exports (WhatsApp chat exports) --------------------------
    text_rows = []
    for row in inventory:
        if row["ext"] != ".txt":
            continue
        raw = open(os.path.join(roots[row["archive"]], row["rel"]),
                   encoding="utf-8", errors="replace").read()
        refs = sorted(set(FILE_REF_RE.findall(raw)))
        text_rows.append({
            "export_id": "X-%s-%s" % (row["archive"], row["sha256"][:12]),
            "archive": row["archive"], "file": row["rel"],
            "chars": len(raw), "lines": raw.count("\n") + 1,
            "attachment_references": refs,
            "attachment_reference_count": len(refs),
            "media_omitted_markers": raw.count("<Media omitted>"),
            "verification": "parsed_attachment_names_unverified",
        })

    write_jsonl(os.path.join(out, "questions", "question_inventory.jsonl"), question_rows)
    write_jsonl(os.path.join(out, "questions", "subquestion_inventory.jsonl"), subq_rows)
    write_jsonl(os.path.join(out, "diagrams", "diagram_inventory.jsonl"), diagram_rows)
    write_jsonl(os.path.join(out, "tables", "table_inventory.jsonl"), table_rows)
    write_jsonl(os.path.join(out, "mathematics", "equation_inventory.jsonl"),
                equation_rows)
    write_jsonl(os.path.join(out, "assignments", "assignment_inventory.jsonl"),
                assignment_rows)
    write_jsonl(os.path.join(out, "pages", "page_inventory.jsonl"), page_rows)
    write_jsonl(os.path.join(out, "text_exports", "text_export_inventory.jsonl"),
                text_rows)

    counts = {
        "archive_entries": len(inventory),
        "archive_a_entries": sum(1 for r in inventory if r["archive"] == "N1"),
        "archive_b_entries": sum(1 for r in inventory if r["archive"] == "N2"),
        "unique_pdf_contents": len(unique_pdf),
        "pdf_pages_inspected": sum(1 for p in page_rows if p["page"]),
        "photographs_unique": len(seen_photo),
        "photograph_duplicate_records": sum(
            1 for p in page_rows if p["text_source"] == "duplicate_of_earlier_photo"),
        "page_records": len(page_rows),
        "pages_with_text": sum(1 for p in page_rows if p["text_chars"]),
        "pages_without_text": sum(1 for p in page_rows if not p["text_chars"]),
        "question_candidates": len(question_rows),
        "subquestion_candidates": len(subq_rows),
        "visual_elements": len(diagram_rows),
        "images_stored": sum(1 for d in diagram_rows if d["extraction"] == "stored"),
        "images_skipped_huge": sum(1 for d in diagram_rows
                                   if d["extraction"] == "skipped_huge"),
        "images_failed": sum(1 for d in diagram_rows if d["extraction"] == "failed"),
        "tables_detected": sum(1 for t in table_rows if "error" not in t),
        "table_errors": sum(1 for t in table_rows if "error" in t),
        "tables_detection_enabled": args.tables,
        "equation_candidates": len(equation_rows),
        "assignments_catalogued": len(assignment_rows),
        "text_exports": len(text_rows),
        "runtime_seconds": round(time.time() - started, 1),
    }
    os.makedirs(os.path.join(out, "evaluations", "completeness"), exist_ok=True)
    json.dump(counts, open(os.path.join(out, "evaluations", "completeness",
                                        "inventory_counts.json"), "w"), indent=1)
    print(json.dumps(counts, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
