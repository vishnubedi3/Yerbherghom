#!/usr/bin/env python3
"""Check record consistency against data JSON and page text.

For every record in work001/<archive>/records/<page_id>.jsonl:
1. Compare stem, statements, subparts and options with the same question
   object in the data JSON for that page.
2. Check that stem, statements and subparts appear in pages/<page_id>.txt,
   and compare option text with the option lines that the matching question
   block in pages/<page_id>.txt holds.

Usage:
  python3 tools/check_record_consistency.py
"""
import glob
import json
import os
import re
import sys
import unicodedata
from collections import defaultdict

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUESTION_START = re.compile(
    r"^\s*(?:(?:[A-Za-z][A-Za-z -]*)\s+)?(?:Q\s*)?(\d+)\s*(?:\.+|\))\s*")
OPTION_LINE = re.compile(r"^\s*\(([A-Za-z])\)\s*(.*)$")


def norm(value):
    if value is None:
        return ""
    text = unicodedata.normalize("NFKC", str(value))
    text = (text.replace("\u2019", "'").replace("\u2018", "'")
            .replace("\u201c", '"').replace("\u201d", '"'))
    return re.sub(r"\s+", " ", text).strip()


def parse_blocks(body):
    blocks = []
    current = None
    for line in body.splitlines():
        match = QUESTION_START.match(line)
        if match and not OPTION_LINE.match(line):
            if current:
                blocks.append(current)
            current = {"num": int(match.group(1)), "lines": [line]}
        elif current is not None:
            current["lines"].append(line)
    if current:
        blocks.append(current)
    parsed = []
    for block in blocks:
        text = norm(" ".join(block["lines"]))
        options = defaultdict(set)
        for line in block["lines"]:
            match = OPTION_LINE.match(line)
            if match:
                options[match.group(1).lower()].add(norm(match.group(2)))
        parsed.append({"num": block["num"], "text": text, "opts": options})
    return parsed


def text_list(value):
    if not value:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [v for v in value.values() if isinstance(v, str)]
    return [v for v in value if isinstance(v, str)]


def check(repo_root=None):
    repo_root = repo_root or REPO_ROOT
    work = os.path.join(repo_root, "work001")
    data_by_pid = {}
    pages_by_pid = {}
    for archive in ("N1", "N2", "N3"):
        for path in glob.glob(os.path.join(work, archive, "data", "*.json")):
            data_by_pid[os.path.basename(path)[:-5]] = path
        for path in glob.glob(os.path.join(work, archive, "pages", "*.txt")):
            pages_by_pid[os.path.basename(path)[:-4]] = path

    errors = []
    stats = {
        "records_checked": 0,
        "data_mismatches": 0,
        "page_text_stem_mismatches": 0,
        "page_text_statements_mismatches": 0,
        "page_text_subparts_mismatches": 0,
        "page_text_option_mismatches": 0,
        "option_lines_checked": 0,
        "option_lines_not_in_page_text": 0,
        "pages_without_question_block": 0,
    }

    for record_file in sorted(glob.glob(os.path.join(work, "N*", "records", "*.jsonl"))):
        page_id = os.path.basename(record_file)[:-6]
        records = [json.loads(line) for line in open(record_file, encoding="utf-8") if line.strip()]
        if not records:
            continue
        if page_id not in data_by_pid:
            errors.append("%s: missing data file" % page_id)
            continue
        if page_id not in pages_by_pid:
            errors.append("%s: missing page text file" % page_id)
            continue
        data = json.load(open(data_by_pid[page_id], encoding="utf-8"))
        questions = data.get("questions", [])
        if len(questions) != len(records):
            errors.append("%s: record count %d != data question count %d"
                          % (page_id, len(records), len(questions)))
        data_by_num = defaultdict(list)
        for question in questions:
            data_by_num[question.get("n")].append(question)
        used = set()

        page_text = open(pages_by_pid[page_id], encoding="utf-8").read()
        body = page_text.split("--- PRINTED QUESTIONS ---", 1)[1] if "--- PRINTED QUESTIONS ---" in page_text else page_text
        blocks = parse_blocks(body)
        if not blocks:
            stats["pages_without_question_block"] += 1

        for record in records:
            stats["records_checked"] += 1
            rid = record.get("record_id")
            number = record.get("question_number")

            # 1. Match with the data question object.
            candidates = data_by_num.get(number, [])
            data_q = None
            for question in candidates:
                if id(question) not in used and question.get("printed_label") == record.get("printed_label"):
                    data_q = question
                    break
            if data_q is None:
                for question in candidates:
                    if id(question) not in used:
                        data_q = question
                        break
            if data_q is None:
                stats["data_mismatches"] += 1
                errors.append("%s: no matching data question for number %r" % (rid, number))
                continue
            used.add(id(data_q))
            for field in ("stem", "statements", "subparts", "options"):
                rec_value = record.get(field) or None
                data_value = data_q.get(field) or None
                if rec_value != data_value:
                    stats["data_mismatches"] += 1
                    errors.append("%s: data mismatch in %s" % (rid, field))

            # 2. Check against the page text.
            stem = norm(record.get("stem"))
            if stem and stem not in norm(body):
                stats["page_text_stem_mismatches"] += 1
                errors.append("%s: stem not found in page text" % rid)
            for text in text_list(record.get("statements")):
                if norm(text) and norm(text) not in norm(body):
                    stats["page_text_statements_mismatches"] += 1
                    errors.append("%s: statement not found in page text: %s" % (rid, norm(text)[:80]))
            for text in text_list(record.get("subparts")):
                if norm(text) and norm(text) not in norm(body):
                    stats["page_text_subparts_mismatches"] += 1
                    errors.append("%s: subpart not found in page text: %s" % (rid, norm(text)[:80]))

            # Match the question block in the page text.
            block = None
            for candidate in blocks:
                if candidate["num"] == number and stem and stem in candidate["text"]:
                    block = candidate
                    break
            if block is None:
                for candidate in blocks:
                    if stem and stem in candidate["text"]:
                        block = candidate
                        break
            if block is None:
                for candidate in blocks:
                    if candidate["num"] == number:
                        block = candidate
                        break
            if block is None:
                errors.append("%s: no question block in page text" % rid)
                continue
            for key, value in (record.get("options") or {}).items():
                if value is None:
                    continue
                label = str(key).lower()
                if label not in block["opts"]:
                    stats["option_lines_not_in_page_text"] += 1
                    continue
                stats["option_lines_checked"] += 1
                expected = norm(value)
                values = block["opts"][label]
                found = expected in values
                if not found:
                    match = re.match(r"^\(?[A-Za-z][\).]\s*(.*)$", expected)
                    if match and match.group(1).strip() in values:
                        found = True
                if not found:
                    stats["page_text_option_mismatches"] += 1
                    errors.append("%s: option %s text differs from page text: %r vs %r"
                                  % (rid, key, expected, sorted(values)))
    return errors, stats


def main():
    errors, stats = check()
    print("records_checked=%d data_mismatches=%d "
          "page_text_stem_mismatches=%d page_text_statements_mismatches=%d "
          "page_text_subparts_mismatches=%d page_text_option_mismatches=%d "
          "option_lines_checked=%d option_lines_not_in_page_text=%d "
          "pages_without_question_block=%d"
          % (stats["records_checked"], stats["data_mismatches"],
             stats["page_text_stem_mismatches"], stats["page_text_statements_mismatches"],
             stats["page_text_subparts_mismatches"], stats["page_text_option_mismatches"],
             stats["option_lines_checked"], stats["option_lines_not_in_page_text"],
             stats["pages_without_question_block"]))
    if errors:
        print("FAIL: %d mismatch(es)" % len(errors))
        for error in errors[:50]:
            print("  " + error)
        return 1
    print("PASS: all records match data and page text")
    return 0


if __name__ == "__main__":
    sys.exit(main())
