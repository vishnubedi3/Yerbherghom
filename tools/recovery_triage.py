#!/usr/bin/env python3
"""Rank the unresolved pages by measured evidence and say what each needs.

Usage:
  python tools/recovery_triage.py --out OUT [--md FILE] [--top 20]

Reads OUT/unresolved/unresolved_pages.jsonl (from recovery_unresolved.py) and
the preserved page image of each entry. It measures the image, not the OCR
text, so the rank does not depend on a confidence score that is already known
to be wrong for handwriting.

Evidence per page, all measured here:
  ink_fraction        share of dark pixels (0 = blank page)
  ink_bands           runs of rows that carry ink (a lower bound on text lines)
  contrast            standard deviation of the grey image (0-255 scale)
  sharpness           variance of the 3x3 Laplacian (higher = less blur)
  min_dimension       shorter side of the stored image in pixels
  mean_ocr_score      mean RapidOCR line score, where one was recorded
  text_chars          characters in the stored text
  text_usability      existing readability ratio

Readiness score (0-100, higher = easier to read) uses only those numbers:
  typed page 55, handwritten/degraded 15
  + 20 * text_usability
  + 10 * min(contrast / 60, 1)
  + 10 * min(sharpness / 300, 1)
  +  5 * min(min_dimension / 1600, 1)

Output:
  OUT/unresolved/triage.jsonl        every unresolved page, ranked
  OUT/unresolved/triage.csv          the same, one line per page, for a sheet
  OUT/unresolved/triage_summary.json group counts and top pages
  FILE (--md)                        short Markdown report
"""
import argparse
import csv
import json
import os
import sys

import numpy as np
import pymupdf

UNRESOLVED = ("text_unusable", "candidate_rules_did_not_match", "no_text")


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def image_metrics(path):
    """Measure grey level, contrast, sharpness and ink on a stored page image."""
    pix = pymupdf.Pixmap(path)
    if pix.n != 1:
        pix = pymupdf.Pixmap(pymupdf.csGRAY, pix)
    orig_w, orig_h = pix.width, pix.height
    while pix.width > 600:
        pix.shrink(1)
    arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    grey = arr.astype(np.float32) / 255.0
    ink = float((grey < 0.55).mean())
    row_ink = (grey < 0.55).mean(axis=1)
    bands = 0
    above = row_ink > 0.02
    for i in range(1, len(above)):
        if above[i] and not above[i - 1]:
            bands += 1
    if above[0]:
        bands += 1
    contrast = float(grey.std() * 255.0)
    core = grey[1:-1, 1:-1]
    lap = (grey[:-2, 1:-1] + grey[2:, 1:-1] + grey[1:-1, :-2]
           + grey[1:-1, 2:] - 4 * core)
    sharpness = float(lap.var() * 255.0 * 255.0)
    return {
        "stored_width": orig_w, "stored_height": orig_h,
        "min_dimension": min(orig_w, orig_h),
        "ink_fraction": round(ink, 4), "ink_bands": int(bands),
        "contrast": round(contrast, 1), "sharpness": round(sharpness, 1),
    }


def ocr_scores(path):
    """Mean and count of recorded OCR line scores, if this page has any."""
    best = {}
    for row in load_jsonl(path):
        sha = (row.get("sha256") or "")[:12]
        key = (row.get("archive"), sha, row.get("page"))
        scores = [l.get("score") for l in row.get("lines") or [] if l.get("score")]
        if scores:
            best[key] = (float(np.mean(scores)), len(scores))
    return best


def readiness(kind, metrics, text_usability):
    score = 55.0 if kind == "typed_or_printed_page" else 15.0
    score += 20.0 * max(0.0, min(1.0, text_usability or 0.0))
    score += 10.0 * min(metrics["contrast"] / 60.0, 1.0)
    score += 10.0 * min(metrics["sharpness"] / 300.0, 1.0)
    score += 5.0 * min(metrics["min_dimension"] / 1600.0, 1.0)
    return round(min(100.0, score), 1)


def classify(kind, metrics, text_chars, text_usability, text_source=None, is_pdf=True):
    """Return (effort group, required actions, one-line note).

    is_pdf separates a page rendered from a PDF (a 150 dpi render exists and a
    higher dpi render is possible) from a stored photograph (only the copy on
    disk exists).
    """
    if metrics.get("image_missing"):
        return ("image_missing",
                ["re-run recovery_unresolved.py to render the page image"],
                "No preserved page image on disk. Re-run the unresolved step "
                "before any reading is attempted.")
    if not is_pdf and metrics["min_dimension"] < 200:
        return ("check_crop_or_fragment",
                ["find the full page that this image was cut from"],
                f"Narrow strip, not a full page: {metrics['stored_width']}x"
                f"{metrics['stored_height']} px with {text_chars} characters and "
                f"{metrics['ink_bands']} ink band(s). Find the uncropped page "
                "before OCR is tried again.")
    if metrics["ink_fraction"] < 0.02 and metrics["ink_bands"] >= 4:
        return ("faint_page_needs_contrast_boost",
                ["increase contrast and binarise the image",
                 "then OCR or transcribe the enhanced copy"],
                f"Faint page: {metrics['ink_fraction'] * 100:.2f} % dark pixels over "
                f"{metrics['ink_bands']} ink bands, contrast "
                f"{metrics['contrast']:.0f}/255. Enhance contrast and binarise "
                "before the next OCR pass, and keep the original beside it.")
    if metrics["ink_fraction"] < 0.005 and metrics["ink_bands"] <= 3 \
            and text_chars < 120:
        return ("verify_near_blank",
                ["open the preserved image and confirm it holds no content"],
                f"Almost no ink: {metrics['ink_fraction'] * 100:.2f} % dark pixels "
                f"in {metrics['ink_bands']} ink band(s) and only {text_chars} "
                "characters of text. Check the image before spending OCR or "
                "transcription effort on it.")
    if kind == "typed_or_printed_page":
        if is_pdf and text_source == "native_text_layer" and text_chars < 400 \
                and (text_usability or 0) < 0.5:
            return ("render_300dpi_and_reocr",
                    ["render the PDF page at 300 dpi",
                     "OCR the page image with a layout-aware printed-text engine"],
                    "The text layer holds only a header or footer ("
                    f"{text_chars} characters, usability {text_usability:.2f}); "
                    f"the content sits in the page images, {metrics['ink_bands']} "
                    "ink bands wide. OCR the 300 dpi render, not the text layer.")
        if text_chars >= 200 and (text_usability or 0) >= 0.5:
            return ("manual_question_check",
                    ["read the preserved image against the stored text"],
                    f"Typed page with {text_chars} readable characters "
                    f"(usability {text_usability:.2f}) and {metrics['ink_bands']} ink "
                    "bands. No handwriting. Read the text and confirm which "
                    "questions the rule missed.")
        if not is_pdf:
            return ("photo_reocr_with_preprocess",
                    ["re-OCR the stored photograph with upscaling, deskew and "
                     "binarisation"],
                    f"Photograph with {text_chars} characters stored (usability "
                    f"{text_usability:.2f}) at {metrics['stored_width']}x"
                    f"{metrics['stored_height']} px. There is no PDF page to "
                    "re-render. Re-OCR this image after upscaling and deskew.")
        return ("render_300dpi_and_reocr",
                ["render the PDF page at 300 dpi",
                 "OCR with a layout-aware printed-text engine"],
                f"Typed page, but only {text_chars} characters stored "
                f"(usability {text_usability:.2f}). The 150 dpi render is "
                f"{metrics['stored_width']}x{metrics['stored_height']} px. Render at "
                "300 dpi and OCR again with line layout kept.")
    if metrics["min_dimension"] < 700 or metrics["contrast"] < 25:
        if is_pdf:
            need = ("The scan itself is faint or small. A higher dpi render of "
                    "this PDF will not add detail; a sharper original is needed.")
        else:
            need = ("The photograph is small or faint and it is the only copy. "
                    "Ask for a retake of this page.")
        return ("poor_source_needs_better_copy",
                ["find a sharper original or retake the photograph",
                 "handwriting-capable vision model or human transcription"],
                f"Handwritten and weakly captured: {metrics['stored_width']}x"
                f"{metrics['stored_height']} px, contrast {metrics['contrast']:.0f}/255, "
                f"sharpness {metrics['sharpness']:.0f}. {need}")
    return ("vision_or_human_transcription",
            ["handwriting-capable vision model or human transcription"],
            f"Handwritten, adequate capture: {metrics['stored_width']}x"
            f"{metrics['stored_height']} px, contrast {metrics['contrast']:.0f}/255, "
            f"{metrics['ink_bands']} ink bands. The page image is usable. "
            "Transcribe from the image, not from the OCR text.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--md")
    ap.add_argument("--top", type=int, default=20)
    args = ap.parse_args()

    out = os.path.abspath(args.out)
    un = os.path.join(out, "unresolved")
    rows = load_jsonl(os.path.join(un, "unresolved_pages.jsonl"))
    if not rows:
        print("no unresolved pages found", file=sys.stderr)
        return 1
    pages = {p["page_id"]: p for p in
             load_jsonl(os.path.join(out, "pages", "page_inventory.jsonl"))}
    scores = ocr_scores(os.path.join(os.path.dirname(out), "ocr-work", "out",
                                     "ocr_results.jsonl"))

    triaged = []
    missing = 0
    for row in rows:
        page = pages.get(row["page_id"], {})
        path = os.path.join(out, row["image_path"]) if row.get("image_path") else None
        if not path or not os.path.exists(path):
            missing += 1
            metrics = {"stored_width": 0, "stored_height": 0, "min_dimension": 0,
                       "ink_fraction": 0.0, "ink_bands": 0, "contrast": 0.0,
                       "sharpness": 0.0, "image_missing": True}
        else:
            metrics = image_metrics(path)
        key = (row["archive"], (page.get("sha256") or "")[:12], row.get("page"))
        mean_score, n_lines = scores.get(key, (None, 0))
        kind = row["page_kind"]
        usability = row.get("text_usability") or 0.0
        is_pdf = bool(row.get("page"))
        effort, actions, note = classify(kind, metrics, row.get("text_chars") or 0,
                                         usability, row.get("text_source"), is_pdf)
        triaged.append({
            "page_id": row["page_id"], "archive": row["archive"], "file": row["file"],
            "page": row.get("page"), "medium": "pdf_page" if is_pdf else "photograph",
            "status": row["status"], "reason": row["reason"],
            "page_kind": kind, "effort": effort,
            "readiness_score": readiness(kind, metrics, usability),
            "text_source": row.get("text_source"),
            "text_chars": row.get("text_chars"), "text_usability": row.get("text_usability"),
            "mean_ocr_score": None if mean_score is None else round(mean_score, 3),
            "ocr_lines": n_lines, **metrics,
            "required_to_read": actions, "note": note,
            "image_path": row.get("image_path"), "text_path": row.get("text_path"),
        })

    triaged.sort(key=lambda r: (-r["readiness_score"], r["page_id"]))
    for i, row in enumerate(triaged, 1):
        row["rank"] = i

    csv_path = os.path.join(un, "triage.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=[
            "rank", "readiness_score", "page_kind", "effort", "page_id", "file",
            "page", "status", "text_chars", "text_usability", "mean_ocr_score",
            "ocr_lines", "min_dimension", "contrast", "sharpness", "ink_fraction",
            "ink_bands", "required_to_read", "note"], extrasaction="ignore")
        writer.writeheader()
        for row in triaged:
            flat = dict(row)
            flat["required_to_read"] = "; ".join(row["required_to_read"])
            writer.writerow(flat)

    with open(os.path.join(un, "triage.jsonl"), "w", encoding="utf-8") as fh:
        for row in triaged:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    def group(field):
        counts = {}
        for row in triaged:
            counts[row[field]] = counts.get(row[field], 0) + 1
        return dict(sorted(counts.items(), key=lambda kv: -kv[1]))

    summary = {
        "pages": len(triaged),
        "images_missing": missing,
        "by_page_kind": group("page_kind"),
        "by_medium": group("medium"),
        "by_status": group("status"),
        "by_effort": group("effort"),
        "by_effort_and_kind": {},
        "by_file": [{"file": f, "archive": a, "pages": n} for (f, a), n in
                    sorted(file_counts(triaged).items(), key=lambda kv: -kv[1])[:20]],
        "readiness": {
            "typed_median": median([r["readiness_score"] for r in triaged
                                    if r["page_kind"] == "typed_or_printed_page"]),
            "handwritten_median": median([r["readiness_score"] for r in triaged
                                          if r["page_kind"] == "handwritten_or_degraded_scan"]),
        },
        "top": {kind: [{"rank": r["rank"], "page_id": r["page_id"],
                        "readiness_score": r["readiness_score"],
                        "effort": r["effort"]}
                       for r in triaged if r["page_kind"] == kind][:args.top]
                for kind in ("typed_or_printed_page", "handwritten_or_degraded_scan")},
    }
    for kind in summary["top"]:
        for entry in summary["top"][kind]:
            entry["rank_in_kind"] = summary["top"][kind].index(entry) + 1
    for row in triaged:
        group_key = f"{row['page_kind']}|{row['effort']}"
        summary["by_effort_and_kind"][group_key] = \
            summary["by_effort_and_kind"].get(group_key, 0) + 1
    json.dump(summary, open(os.path.join(un, "triage_summary.json"), "w"),
              indent=1)

    if args.md:
        write_markdown(args.md, triaged, summary, args.top)
    print(json.dumps({k: summary[k] for k in ("pages", "by_page_kind", "by_effort",
                                              "readiness")}, indent=1))
    return 0


def file_counts(rows):
    counts = {}
    for row in rows:
        key = (row["file"], row["archive"])
        counts[key] = counts.get(key, 0) + 1
    return counts


def median(values):
    values = sorted(values)
    if not values:
        return None
    mid = len(values) // 2
    if len(values) % 2:
        return values[mid]
    return round((values[mid - 1] + values[mid]) / 2, 1)


def write_markdown(path, rows, summary, top):
    typed = [r for r in rows if r["page_kind"] == "typed_or_printed_page"]
    hand = [r for r in rows if r["page_kind"] == "handwritten_or_degraded_scan"]

    def where(row):
        return (f"p. {row['page']}" if row.get("page") else "photo")

    lines = [
        "# Unresolved page triage — ranked, with what each page needs",
        "",
        f"{summary['pages']} unresolved pages: {len(typed)} typed or printed, "
        f"{len(hand)} handwritten or degraded scans. The rank is a readiness "
        "score built from measured image numbers (ink, contrast, sharpness, "
        "pixel size) and the stored text, not from an OCR confidence claim.",
        "",
        "## Groups",
        "",
        "| Effort group | Pages | What it needs |",
        "|---|---:|---|",
    ]
    needs = {
        "manual_question_check": "A reader compares the image with the stored text. No machine work.",
        "photo_reocr_with_preprocess": "Re-OCR the photograph after upscaling and deskew. No PDF render exists.",
        "render_300dpi_and_reocr": "Re-render at 300 dpi, then printed-text OCR with layout.",
        "vision_or_human_transcription": "Handwriting model or human transcription from the image.",
        "poor_source_needs_better_copy": "A sharper original first. OCR on this copy will not help.",
        "verify_near_blank": "Look at the image. If it holds no content, close the page.",
        "faint_page_needs_contrast_boost": "Enhance contrast, then OCR or transcribe the enhanced copy.",
        "check_crop_or_fragment": "Find the uncropped page before OCR is tried again.",
        "image_missing": "Re-render the page image, then triage it again.",
    }
    for effort, count in summary["by_effort"].items():
        lines.append(f"| `{effort}` | {count} | {needs.get(effort, '')} |")
    lines += [
        "",
        "| Page kind | Effort group | Pages |",
        "|---|---|---:|",
    ]
    for key, count in summary["by_effort_and_kind"].items():
        kind, effort = key.split("|")
        label = "typed" if kind == "typed_or_printed_page" else "handwritten/degraded"
        lines.append(f"| {label} | `{effort}` | {count} |")
    lines += [
        "",
        f"Median readiness score: typed {summary['readiness']['typed_median']}, "
        f"handwritten {summary['readiness']['handwritten_median']} (0-100, higher "
        "is easier).",
        "",
        "## Easiest typed pages (all of them, easiest first)",
        "",
        "| # | Page | File | Where | Score | Chars | Effort |",
        "|---:|---|---|---|---:|---:|---|",
    ]
    for i, r in enumerate(typed[:top], 1):
        lines.append(f"| {i} | `{r['page_id']}` | {r['file']} | {where(r)} | "
                     f"{r['readiness_score']} | {r['text_chars']} | `{r['effort']}` |")
    lines += [
        "",
        f"## Easiest handwritten or degraded pages ({min(top, len(hand))} of {len(hand)})",
        "",
        "| # | Page | File | Where | Score | Px | Contrast | Effort |",
        "|---:|---|---|---|---:|---:|---:|---|",
    ]
    for i, r in enumerate(hand[:top], 1):
        lines.append(f"| {i} | `{r['page_id']}` | {r['file']} | {where(r)} | "
                     f"{r['readiness_score']} | {r['min_dimension']} | "
                     f"{r['contrast']} | `{r['effort']}` |")
    poor = [r for r in rows if r["effort"] == "poor_source_needs_better_copy"]
    if poor:
        lines += [
            "",
            f"## Needs a better copy first ({len(poor)})",
            "",
            "| Page | File | Where | Score | Px | Contrast | Sharpness |",
            "|---|---|---|---:|---:|---:|---:|",
        ]
        for r in poor[:top]:
            lines.append(f"| `{r['page_id']}` | {r['file']} | {where(r)} | "
                         f"{r['readiness_score']} | {r['min_dimension']} | "
                         f"{r['contrast']} | {r['sharpness']} |")
    blank = [r for r in rows if r["effort"] == "verify_near_blank"]
    if blank:
        lines += ["", f"## Almost no ink, check first ({len(blank)})", ""]
        for r in blank[:top]:
            lines.append(f"- `{r['page_id']}` — {r['file']} {where(r)}, "
                         f"{r['ink_fraction']} ink fraction")
    lines += [
        "",
        "## Files that hold the open pages",
        "",
        "The same page set seen by file, so one PDF can be worked through in one "
        "sitting.",
        "",
        "| Archive | File | Unresolved pages |",
        "|---|---|---:|",
    ]
    for entry in summary["by_file"][:15]:
        lines.append(f"| {entry['archive']} | {entry['file']} | {entry['pages']} |")
    lines += [
        "",
        "## Limits",
        "",
        "- The score orders the work. It does not show that a page will be read.",
        "- Contrast and sharpness come from the 150 dpi render or the stored photo, "
        "not from the paper original.",
        "- A high score on a handwritten page still needs a handwriting model or a "
        "person. No engine in this sandbox did that.",
        "",
    ]
    open(path, "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    sys.exit(main())
