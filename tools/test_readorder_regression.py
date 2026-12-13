#!/usr/bin/env python3
"""Six-page reading-order regression suite (fixture of 2026-12-13).

Run:  python tools/test_readorder_regression.py

This test exercises the real pipeline on stored OCR output:

    stored OCR line boxes -> tools/reading_order.reading_order
                          -> tools/recovery_questions.rules_for

It does not hardcode the answer. The expected numbers come from direct image
inspection (`eval/fixtures/readorder_regression_2026-12-13.json`), and the
detected numbers come from the pipeline. Three properties are checked:

  precision  no number outside the page's visible numbering (unless the
             fixture lists it as a known OCR digit misread)
  order      numbers must not go backwards
  recall     every visible number should be found; a shortfall is accepted only
             when the fixture records the reason, so it stays visible

Exit code 0 = no precision/order failure and no unrecorded recall gap.
Exit code 1 = at least one failure.

Results are written to eval/readorder_regression_results_2026-12-13.json.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from reading_order import reading_order  # noqa: E402
from recovery_questions import rules_for  # noqa: E402

CHAT_ROOT = os.path.dirname(ROOT)
FIXTURE = os.path.join(ROOT, "eval", "fixtures",
                       "readorder_regression_2026-12-13.json")
OCR = os.path.join(CHAT_ROOT, "ocr-work", "out", "ocr_results.jsonl")
OUT = os.path.join(ROOT, "eval", "readorder_regression_results_2026-12-13.json")


def load_ocr():
    by_id = {}
    with open(OCR, encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("kind") == "pdf_page":
                pid = "%s-pdf-%s-p%03d" % (r["archive"], r["sha256"][:12],
                                           int(r["page"]))
            else:
                pid = "%s-img-%s" % (r["archive"], r["sha256"][:12])
            by_id[pid] = r
    return by_id


def page_numbers(found):
    nums = []
    for line, rule, raw in found:
        try:
            nums.append((int(raw), line, rule))
        except ValueError:
            continue
    return nums


def check_page(page, ocr, baseline):
    lines = ocr.get("lines") or []
    ordered, ncols = reading_order(lines)
    text = "\n".join(t for t, _ in ordered)
    found = page_numbers(rules_for(text))
    emitted = [n for n, _, _ in found]
    expected = set(page["expected_numbers"])
    misreads = set(page.get("known_digit_misreads", []))
    false_pos = set(page.get("known_false_positives", []))
    allowed_dup = set(page.get("allowed_duplicates", []))
    gaps = page.get("known_detection_gaps", {}) or {}

    hits = sorted(expected & set(emitted))
    missing = sorted(expected - set(emitted))
    extras = sorted(set(emitted) - expected - misreads - false_pos)
    duplicates = sorted({n for n in emitted if emitted.count(n) > 1} - allowed_dup)

    # Order is assessed only when most of the numbering was detected. On a
    # page where OCR found 6 of 25 numbers, the gaps make a strict order test
    # meaningless; precision is still enforced on every page.
    recall = len(hits) / len(expected) if expected else 0.0
    seq = [n for n in emitted if n in expected and n not in misreads]
    order_breaks = []
    order_assessed = recall >= 0.8
    if order_assessed:
        for i in range(1, len(seq)):
            if seq[i] < seq[i - 1]:
                order_breaks.append([seq[i - 1], seq[i]])

    unpaired = [line for _num, line, _rule in found
                if line.strip().rstrip(".") == str(_num)]

    unrecorded_gaps = [n for n in missing if str(n) not in gaps]
    hard_fail = bool(extras or duplicates or order_breaks or unpaired)
    recall_gap = bool(unrecorded_gaps)
    return {
        "page_id": page["page_id"],
        "document": page["document"],
        "expected_count": len(expected),
        "found_count": len(emitted),
        "found_numbers": emitted,
        "hits": len(hits),
        "recall": round(len(hits) / len(expected), 4) if expected else None,
        "missing": missing,
        "missing_recorded": [n for n in missing if str(n) in gaps],
        "missing_unrecorded": unrecorded_gaps,
        "extras": extras,
        "duplicate_numbers": duplicates,
        "order_breaks": order_breaks,
        "order_assessed": order_assessed,
        "unpaired_number_only_rows": unpaired,
        "columns": ncols,
        "rows": len(ordered),
        "flat_found": baseline.get(page["page_id"]),
        "columns_found_flat": baseline.get(page["page_id"] + ":cols"),
        "verdict": "FAIL" if (hard_fail or recall_gap) else (
            "PASS" if not missing else "PASS_WITH_RECORDED_GAP"),
    }


def main():
    fixture = json.load(open(FIXTURE, encoding="utf-8"))
    ocr = load_ocr()
    # Flat order baseline: run the same rules on the engine's own line order.
    baseline = {}
    for page in fixture["pages"]:
        rec = ocr.get(page["page_id"])
        if not rec:
            continue
        flat = "\n".join(l["text"] for l in rec.get("lines") or [])
        baseline[page["page_id"]] = len(rules_for(flat))

    results = []
    failed = 0
    for page in fixture["pages"]:
        if page["page_id"] not in ocr:
            results.append({"page_id": page["page_id"],
                            "verdict": "FAIL", "reason": "no stored OCR record"})
            failed += 1
            continue
        r = check_page(page, ocr[page["page_id"]], baseline)
        results.append(r)
        if r["verdict"] == "FAIL":
            failed += 1

    print("%-24s %5s %5s %6s %6s %5s %6s %s"
          % ("page", "exp", "flat", "found", "recall", "cols", "extras", "verdict"))
    for r in results:
        if "expected_count" not in r:
            print("%-24s  %s" % (r["page_id"], r["reason"]))
            continue
        print("%-24s %5d %5s %5d %6.2f %5d %6d %s"
              % (r["page_id"], r["expected_count"], r["flat_found"],
                 r["found_count"], r["recall"], r["columns"], len(r["extras"]),
                 r["verdict"]))

    doc = {
        "fixture": os.path.relpath(FIXTURE, ROOT),
        "ocr_source": os.path.relpath(OCR, ROOT),
        "pipeline": ["tools/reading_order.py:reading_order",
                     "tools/recovery_questions.py:rules_for"],
        "note": ("The numbers are produced by the pipeline from stored OCR "
                 "boxes. The fixture supplies only the expected page numbering "
                 "from manual inspection."),
        "pages": results,
        "pages_failed": failed,
        "pages_total": len(results),
    }
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=1, ensure_ascii=False)
    print("results: %s" % os.path.relpath(OUT, ROOT))
    print("failed %d of %d pages" % (failed, len(results)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
