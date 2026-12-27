#!/usr/bin/env python3
"""Validate the question archive records under work001/.

Rules:
- Only these statuses are allowed: AI_VERIFIED_COMPLETE, RECOVERY_REQUIRED,
  DUPLICATE_OF_N1, NON_QUESTION_NOTES, retired_non_question.
- Only AI_VERIFIED_COMPLETE may enter the completed archive.
- Every record has a unique id, source file, page id, question number and
  stem (or subparts).
- An AI_VERIFIED_COMPLETE record must record the page-image check.
- A RECOVERY_REQUIRED record must state what is missing.
- Duplicate option labels are an error unless a check_note explains them.
- No record may hold an answer or worked-solution field.
- Every record file must have its page text file, and the manifest totals must
  match the records on disk.
- Non-question notes must not be numbered questions.
- Every record must match its question object in data/<page_id>.json and the
  page text in pages/<page_id>.txt (stem, statements, subparts, option
  labels and option text where the page text holds the option lines). This
  check lives in tools/check_record_consistency.py.
"""
import glob
import importlib.util
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
ALLOWED = {"AI_VERIFIED_COMPLETE", "RECOVERY_REQUIRED", "DUPLICATE_OF_N1",
           "NON_QUESTION_NOTES", "retired_non_question"}
FORBIDDEN_FIELDS = {"answer", "answers", "answer_key", "solution", "worked_solution"}


def main():
    errors = []
    records = 0
    by_status = {}
    pages = 0
    for archive in ("N1", "N2", "N3"):
        base = os.path.join(ROOT, archive)
        if not os.path.isdir(base):
            continue
        manifest_path = os.path.join(base, "manifest.json")
        manifest = {}
        if os.path.exists(manifest_path):
            manifest = json.load(open(manifest_path, encoding="utf-8"))
        rec_files = sorted(glob.glob(os.path.join(base, "records", "*.jsonl")))
        seen_ids = set()
        counted = {}
        for rf in rec_files:
            pid = os.path.basename(rf)[:-6]
            if not os.path.exists(os.path.join(base, "pages", pid + ".txt")):
                errors.append("missing page text for %s" % pid)
            page_count = 0
            for ln, line in enumerate(open(rf, encoding="utf-8"), 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except Exception as exc:
                    errors.append("%s:%d bad JSON: %s" % (rf, ln, exc))
                    continue
                records += 1
                page_count += 1
                rid = rec.get("record_id")
                if not rid or rid in seen_ids:
                    errors.append("%s:%d bad or duplicate record_id %r" % (rf, ln, rid))
                seen_ids.add(rid)
                st = rec.get("status")
                if st not in ALLOWED:
                    errors.append("%s:%d status %r not allowed" % (rf, ln, st))
                by_status[st] = by_status.get(st, 0) + 1
                for field in FORBIDDEN_FIELDS:
                    if field in rec:
                        errors.append("%s:%d forbidden answer field %s" % (rf, ln, field))
                for field in ("archive", "source_file", "source_sha256", "page_id", "question_number"):
                    if rec.get(field) in (None, ""):
                        errors.append("%s:%d missing %s" % (rf, ln, field))
                if rec.get("archive") != archive:
                    errors.append("%s:%d archive mismatch" % (rf, ln))
                if rec.get("page_id") != pid:
                    errors.append("%s:%d page_id mismatch" % (rf, ln))
                if st == "AI_VERIFIED_COMPLETE":
                    if rec.get("page_image_checked") is not True:
                        errors.append("%s:%d verified record without page image check" % (rf, ln))
                    if not rec.get("check_method"):
                        errors.append("%s:%d verified record without check_method" % (rf, ln))
                    if not (rec.get("stem") or rec.get("subparts")):
                        errors.append("%s:%d verified record without stem" % (rf, ln))
                if st == "DUPLICATE_OF_N1" and not rec.get("duplicate_of"):
                    errors.append("%s:%d DUPLICATE_OF_N1 without duplicate_of" % (rf, ln))
                if st == "RECOVERY_REQUIRED" and not rec.get("check_note"):
                    errors.append("%s:%d RECOVERY_REQUIRED without check_note" % (rf, ln))
                if st in ("NON_QUESTION_NOTES", "retired_non_question") and rec.get("question_number"):
                    errors.append("%s:%d non-question record has a question number" % (rf, ln))
                opts = rec.get("options")
                if opts:
                    if not isinstance(opts, dict):
                        errors.append("%s:%d options not an object" % (rf, ln))
                    else:
                        vals = [v for v in opts.values() if v is not None]
                        if any(not str(v).strip() for v in vals):
                            errors.append("%s:%d empty option text" % (rf, ln))
                        if len(vals) != len(set(vals)) and not rec.get("check_note"):
                            errors.append("%s:%d duplicate option text without check_note" % (rf, ln))
                if isinstance(rec.get("source_region_bbox"), list) and len(rec["source_region_bbox"]) != 4:
                    errors.append("%s:%d bad bbox" % (rf, ln))
            counted[pid] = page_count
            pages += 1
        if manifest:
            m_pages = manifest.get("pages", [])
            if len(m_pages) != len(rec_files):
                errors.append("%s manifest page count %d != record files %d" % (archive, len(m_pages), len(rec_files)))
            for p in m_pages:
                if counted.get(p["page_id"]) != p["question_count"]:
                    errors.append("%s manifest count mismatch on %s" % (archive, p["page_id"]))
            mt = manifest.get("totals", {})
            if mt.get("pages") != len(rec_files):
                errors.append("%s manifest total pages mismatch" % archive)
            if mt.get("questions") != sum(counted.values()):
                errors.append("%s manifest total questions mismatch" % archive)
    # Consistency check: records against data JSON and page text.
    repo_root = os.path.dirname(ROOT)
    checker_path = os.path.join(repo_root, "tools", "check_record_consistency.py")
    try:
        spec = importlib.util.spec_from_file_location("check_record_consistency", checker_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        consistency_errors, _stats = module.check(repo_root)
        for error in consistency_errors:
            errors.append("consistency: " + error)
    except Exception as exc:
        errors.append("consistency check failed to run: %s" % exc)
    print("pages=%d records=%d" % (pages, records))
    print("statuses=" + json.dumps(by_status, sort_keys=True))
    if errors:
        print("FAIL: %d error(s)" % len(errors))
        for e in errors[:50]:
            print("  " + e)
        return 1
    print("PASS: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
