#!/usr/bin/env python3
"""Stage the 496 missing sealed-archive questions for review into main_integration/.

Placement rules (Step 2, owner's rules):
  - every placed question goes into main's exact chapter folder under Grade 9th/
  - into an existing set when the source page/sheet matches that set, taking the
    next free Question NN.md number
  - when no existing set fits, into a new set folder inside the same chapter,
    grouped by source paper/book/page/topic (never one set per question)
  - records that fit no chapter or set are staged under main_integration/UNPLACED/
    with the reason (not copied to main)
  - duplicate guard: first six distinctive words of the prompt are searched as
    a phrase in all main files and in the target set; a hit goes to
    REVIEW_DUPLICATES.csv and the record is not placed
  - files use main's plain format: prompt text only, no headings/front matter/
    source note/marks; options as the target set uses them; tables as Markdown

Outputs:
  main_integration/Grade 9th/<Chapter>/<Set>/Question NN.md
  main_integration/UNPLACED/<record_id>.md
  main_integration/MANIFEST.csv
  main_integration/REVIEW_DUPLICATES.csv
  main_integration/NEW_SETS.md

Usage: python3 tools/stage_main_integration.py
"""
import collections
import csv
import glob
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import match_archive_to_main as M  # noqa: E402

MAIN_REF = "f34cfc3"

CH_CELL = "Cell: The Building Block of Life"
CH_TIS = "Tissues in Action"
CH_MOT = "Describing Motion Around Us"
CH_FOR = "How Forces Affect Motion"
CH_ATM = "Atomic Foundations of Matter"
CH_JOU = "Journey Inside the Atom"
CH_REP = "Reproduction: How Life Continues"
CH_MIX = "Exploring Mixtures and their Separation"
CH_PAT = "Patterns in Life: Diversity and Classification"
CH_WOR = "Work, Energy and Simple Machines"

STOP = set(
    "the a an of in on to and or is are was were what which why how do does "
    "for with by as at from that this be can if it its into when where who "
    "whom whose will would should could may might not no".split()
)

# Reworded / exact-stem duplicates found by reading both sides in Step 2.
MANUAL_DUPLICATES = {
    "N2-pdf-d5a6f7def893-p021-Q02":
        ("Grade 9th/How Forces Affect Motion/Chapter 6 Question Bank/MCQs/Question 01.md",
         "same question as MCQs Q01 'The SI unit of force is'"),
    "N2-pdf-d5a6f7def893-p021-Q05":
        ("Grade 9th/How Forces Affect Motion/Chapter 6 Question Bank/Theory/Question 25.md",
         "same question as Theory Q25 'Define one newton of force'"),
    "N2-pdf-d5a6f7def893-p021-Q15":
        ("Grade 9th/How Forces Affect Motion/Chapter 6 Question Bank/Theory/Question 21.md",
         "same question as Theory Q21 'Why does a boat move backward when a person jumps from it?'"),
    "N2-pdf-d5a6f7def893-p021-Q19":
        ("Grade 9th/How Forces Affect Motion/Important Questions Assignment/Question 11.md",
         "same question as Important Questions Assignment Q11 'How does a gun recoil when a bullet is fired?'"),
    "N1-img-23b5db12e320-Q71":
        ("Grade 9th/Journey Inside the Atom/Textbook Questions/Higher Order Thinking Skills/Question 71.md",
         "same question as HOTS Q71 'Find the symbol 31/15 P'"),
    "N1-pdf-328598681de2-p004-Q29":
        ("Grade 9th/Journey Inside the Atom/Half-Yearly Examination Set One/Question 05.md",
         "same question reworded: main Q05 asks the Rutherford observations, nucleus and Bohr limitation"),
    "N1-pdf-328598681de2-p005-Q39":
        ("Grade 9th/How Forces Affect Motion/Half-Yearly Examination Set One/Question 05.md",
         "same question reworded: main Q05 asks Newton's second law, F=ma and the acceleration-mass graph"),
}

# Existing-set placement by page (or page + question rule).
PAGE_EXISTING = {
    "N1-pdf-e4836138d271-p001": (CH_TIS, "Assignment Three",
        "same source 1785577608795_ANIMAL TISSUE.pdf: 29 of 48 records already match Assignment Three"),
    "N1-pdf-f50bf0b4d8a7-p017": (CH_CELL, "Assignment Two",
        "same source iesc102 (1).pdf: page Q01 matches Assignment Two"),
    "N1-pdf-f50bf0b4d8a7-p020": (CH_CELL, "Assignment Two",
        "same source iesc102 (1).pdf: page records match Assignment Two"),
    "N1-pdf-0f66406ea4b1-p019": (CH_MOT, "Chapter 4 Question Bank/MCQs",
        "same source Class 9 - Physics - Motion - Class Notes.pdf: 11 page records match MCQs"),
    "N1-pdf-0f66406ea4b1-p020": (CH_MOT, "Chapter 4 Question Bank/MCQs",
        "same source Class 9 - Physics - Motion - Class Notes.pdf: 14 page records match MCQs"),
    "N1-pdf-0f66406ea4b1-p023": (CH_MOT, "Chapter 4 Question Bank/Short Answer",
        "same source Class 9 - Physics - Motion - Class Notes.pdf: 33 page records match Short Answer"),
    "N1-pdf-0f66406ea4b1-p024": (CH_MOT, "Chapter 4 Question Bank/Numericals",
        "same source Class 9 - Physics - Motion - Class Notes.pdf: 14 page records match Numericals"),
    "N1-pdf-0f66406ea4b1-p025": (CH_MOT, "Chapter 4 Question Bank/Numericals",
        "same source Class 9 - Physics - Motion - Class Notes.pdf: 16 page records match Numericals"),
    "N1-pdf-0f66406ea4b1-p026": (CH_MOT, "Chapter 4 Question Bank/Numericals",
        "same source Class 9 - Physics - Motion - Class Notes.pdf: 14 page records match Numericals"),
    "N1-img-9a55bc6dfdc7": (CH_MOT, "PA-01 2026-27 Set B",
        "same source IMG-20260725-WA0012.jpg: 4 page records match PA-01 Set B"),
    "N2-pdf-d5a6f7def893-p012": (CH_FOR, "Chapter 6 Question Bank/MCQs",
        "same source Chapter - 8 Force and Laws of Motion.pdf: 14 page records match MCQs"),
    "N2-pdf-d5a6f7def893-p014": (CH_FOR, "Chapter 6 Question Bank/MCQs",
        "same source Chapter - 8 Force and Laws of Motion.pdf: 16 page records match MCQs"),
    "N2-pdf-d5a6f7def893-p015": (CH_FOR, "Chapter 6 Question Bank/Assertion Reason",
        "same source Chapter - 8 Force and Laws of Motion.pdf: 5 page records match Assertion Reason"),
    "N2-pdf-d5a6f7def893-p016": (CH_FOR, "Chapter 6 Question Bank/Theory",
        "same source Chapter - 8 Force and Laws of Motion.pdf: 17 page records match Theory"),
    "N2-pdf-d5a6f7def893-p018": (CH_FOR, "Chapter 6 Question Bank/Numericals",
        "same source Chapter - 8 Force and Laws of Motion.pdf: 23 page records match Numericals"),
    "N2-pdf-d5a6f7def893-p019": (CH_FOR, "Chapter 6 Question Bank/Additional Numericals",
        "same source Chapter - 8 Force and Laws of Motion.pdf: 16 page records match Additional Numericals"),
    "N1-pdf-8b9cb34460cc-p013": (CH_ATM, "Textbook Questions and Activities/Don't Miss Out",
        "source ch9.pdf page 13: matched page record is in Don't Miss Out"),
    "N1-pdf-8b9cb34460cc-p038": (CH_ATM, "Textbook Questions and Activities/Activities/Activity 9.2",
        "source ch9.pdf page 38 section Activity 9.2; matched page record is in Activity 9.2"),
    "N1-pdf-328598681de2-p001": (CH_TIS, "Half-Yearly Examination Set One",
        "source New Doc 09-25-2026 16.02.pdf page 1: 6 page records match Tissues Half-Yearly Examination Set One"),
    "N1-pdf-328598681de2-p003": (CH_MIX, "Half-Yearly Examination Set One",
        "source New Doc 09-25-2026 16.02.pdf page 3: 6 page records match Exploring Mixtures Half-Yearly Set One"),
    "N3-img-e9a99443ae51": (CH_REP, "Textbook Additional Questions",
        "judgement: Pradeep SCIENCE: BIOLOGY 10 page 3/54 Revision Exercise; same book/chapter as pages 3/37-3/38 that match Textbook Additional Questions 21/21"),
    "N3-img-3d036b9c7cbc": (CH_REP, "Textbook Additional Questions",
        "judgement: Pradeep SCIENCE: BIOLOGY 10 page 3/53 Additional MCQs; same book/chapter as pages 3/37-3/38 that match Textbook Additional Questions 21/21"),
    "N3-img-aa9b4978c42c": (CH_REP, "Textbook Additional Questions",
        "judgement: Pradeep SCIENCE: BIOLOGY 10 page 3/54 Additional MCQs; same book/chapter as pages 3/37-3/38 that match Textbook Additional Questions 21/21"),
}

# New-set placement: key is (page_id, optional question set) -> chapter, set path, set evidence.
SCI_ADV = "Science at Advanced Level"
SCI_ADV_PAGES = {
    "N1-pdf-d677b1e84ed8-p007": (CH_MOT, "units and measurement textbook questions"),
    "N1-pdf-d677b1e84ed8-p008": (CH_MOT, "units and measurement textbook questions"),
    "N1-pdf-d677b1e84ed8-p009": (CH_MOT, "units and measurement textbook questions"),
    "N1-pdf-d677b1e84ed8-p014": (CH_MOT, "frame of reference, vectors and motion textbook questions"),
    "N1-pdf-d677b1e84ed8-p015": (CH_MOT, "vectors and motion numericals"),
    "N1-pdf-d677b1e84ed8-p023": (CH_MOT, "acceleration due to gravity and gravitation"),
    "N1-pdf-d677b1e84ed8-p018": (CH_FOR, "inertial frame and pseudo force"),
    "N1-pdf-d677b1e84ed8-p025": (CH_WOR, "torque, turning effect and machines"),
    "N1-pdf-d677b1e84ed8-p027": (CH_WOR, "gears and simple machines"),
    "N1-pdf-d677b1e84ed8-p030": (CH_WOR, "pulleys and simple machines"),
    "N1-pdf-d677b1e84ed8-p032": (CH_WOR, "conservative force and energy"),
    "N1-pdf-d677b1e84ed8-p039": (CH_JOU, "cathode rays, canal rays and discovery of subatomic particles"),
    "N1-pdf-d677b1e84ed8-p040": (CH_JOU, "Chadwick and the neutron"),
    "N1-pdf-d677b1e84ed8-p042": (CH_JOU, "hydrogen spectrum and Rutherford/Bohr models"),
    "N1-pdf-d677b1e84ed8-p043": (CH_JOU, "Rutherford model limitation and Bohr model"),
    "N1-pdf-d677b1e84ed8-p046": (CH_ATM, "octet rule and chemical bonding"),
    "N1-pdf-d677b1e84ed8-p048": (CH_ATM, "metallic bonding"),
    "N1-pdf-d677b1e84ed8-p049": (CH_ATM, "electron-sea model and properties of metals"),
    "N1-pdf-d677b1e84ed8-p054": (CH_MIX, "separation of mixtures: distillation and chromatography"),
    "N1-pdf-d677b1e84ed8-p055": (CH_MIX, "separation of mixtures: fractional distillation and chromatography"),
    "N1-pdf-d677b1e84ed8-p068": (CH_CELL, "microscopes and cell observation"),
    "N1-pdf-d677b1e84ed8-p069": (CH_CELL, "Rhoeo and cheek cell slide preparation"),
    "N1-pdf-d677b1e84ed8-p071": (CH_PAT, "biotechnology and microorganisms"),
    "N1-pdf-d677b1e84ed8-p079": (CH_PAT, "microbial growth, contamination and sterilization"),
    "N1-pdf-d677b1e84ed8-p082": (CH_PAT, "biotechnology, microbes and fermenters"),
    "N1-pdf-d677b1e84ed8-p083": (CH_PAT, "biotechnology in food, medicine and environment"),
    "N1-pdf-d677b1e84ed8-p084": (CH_PAT, "fermenter conditions and genetic engineering"),
}

SOF_CHAPTER = {
    "MOT": [15, 16],
    "FOR": [12, 14, 17, 19, 20, 46],
    "WOR": [11, 47],
    "JOU": [23, 25, 30, 32],
    "ATM": [26, 28, 31, 48],
    "MIX": [24, 27, 29],
    "CELL": [33, 34, 35],
    "TIS": [36, 37, 38, 39, 50],
    "PAT": [40, 41, 42, 49],
    "REP": [43, 45],
}
SOF_Q2CH = {q: ch for ch, qs in SOF_CHAPTER.items() for q in qs}
SOF_UNPLACED_REASON = {
    **{q: "SOF logical reasoning question: no logical-reasoning chapter exists under Grade 9th/"
          for q in range(1, 11)},
    13: "SOF sound question: main has no sound chapter",
    18: "SOF sound question: main has no sound chapter",
    21: "SOF light/reflection question: main has no light chapter",
    22: "SOF light/reflection question: main has no light chapter",
    44: "SOF diseases question: no main chapter covers diseases/health",
}
CH_CONST = {
    "MOT": CH_MOT, "FOR": CH_FOR, "WOR": CH_WOR, "JOU": CH_JOU,
    "ATM": CH_ATM, "MIX": CH_MIX, "CELL": CH_CELL, "TIS": CH_TIS,
    "PAT": CH_PAT, "REP": CH_REP,
}


def render_record(rec, inline_options=True):
    """Plain main-style text: stem, statements, subparts, table, options,
    figure reference. No headings, source note, marks or answers."""
    lines = []
    stem = str(rec.get("stem") or "").strip()
    if stem:
        lines.append(stem)
    if rec.get("statements"):
        for s in rec["statements"]:
            lines.append(str(s).strip())
    if rec.get("subparts"):
        for s in rec["subparts"]:
            t = str(s).strip()
            t = re.sub(r"\s*\(\d+(?:\.\d+)?(?:\s*\+\s*\d+(?:\.\d+)?)?\)\s*$", "", t)
            lines.append(t)
    table = rec.get("table")
    if table:
        if lines:
            lines.append("")
        rows = [[str(c).strip() for c in row] if isinstance(row, list) else [str(row).strip()]
                for row in table]
        if rows:
            ncol = max(len(r) for r in rows)
            rows = [r + [""] * (ncol - len(r)) for r in rows]
            lines.append("| " + " | ".join(rows[0]) + " |")
            lines.append("|" + "|".join(["---"] * ncol) + "|")
            for r in rows[1:]:
                lines.append("| " + " | ".join(r) + " |")
    opts = rec.get("options")
    if opts:
        items = []
        if isinstance(opts, dict):
            for k in sorted(opts):
                items.append("(%s) %s" % (k.lower(), str(opts[k]).strip()))
        elif isinstance(opts, list):
            for i, v in enumerate(opts):
                items.append("(%s) %s" % ("abcd"[i] if i < 4 else str(i), str(v).strip()))
        if items:
            if inline_options and lines:
                lines[-1] = lines[-1] + " " + " ".join(items)
            else:
                lines.extend(items)
    if rec.get("figure_reference"):
        if lines:
            lines.append("")
        lines.append("Figure: " + str(rec["figure_reference"]).strip())
    return "\n".join(lines).strip() + "\n"


def load_missing():
    recs = {}
    for f in glob.glob(os.path.join(ROOT, "work001", "N*", "records", "*.jsonl")):
        with open(f, encoding="utf-8") as fh:
            for line in fh:
                r = json.loads(line)
                if r["status"] == "AI_VERIFIED_COMPLETE":
                    recs[r["record_id"]] = r
    tab = {r["record_id"]: r for r in csv.DictReader(
        open(os.path.join(ROOT, "main_integration", "archive_vs_main.csv"), encoding="utf-8"))}
    rev = {r["record_id"]: r for r in csv.DictReader(
        open(os.path.join(ROOT, "main_integration", "AMBIGUOUS_REVIEW.csv"), encoding="utf-8"))}
    out = []
    for rid, r in sorted(recs.items()):
        c = tab[rid]["class"]
        if c == "NO_MATCH" or (c == "AMBIGUOUS" and rev[rid]["decision"] == "DISTINCT_QUESTION"):
            out.append(r)
    return out


def qnum(rec):
    q = rec.get("question_number")
    try:
        return int(q)
    except (TypeError, ValueError):
        return 9999


def place(rec):
    """Return (chapter, set_path, evidence, new_set_reason, unplaced_reason)."""
    rid = rec["record_id"]
    pg = rec["page_id"]
    q = qnum(rec)
    if pg in PAGE_EXISTING:
        ch, s, ev = PAGE_EXISTING[pg]
        return ch, s, ev, "", ""
    if pg == "N2-pdf-d5a6f7def893-p017":
        if "Theory" in (rec.get("section") or ""):
            return (CH_FOR, "Chapter 6 Question Bank/Theory",
                    "same source page 17 section 'Theory Questions For Practice'; 8 page records match Theory", "", "")
        return (CH_FOR, "Chapter 6 Question Bank/Numericals",
                "same source page 17 section 'Topic wise Numericals'; 19 page records match Numericals", "", "")
    if pg == "N2-pdf-d5a6f7def893-p021":
        return (CH_FOR, "Previous Year Chapter/Previous Year Questions",
                "same source page 21 'Previous Year Questions': 8 page records already match Previous Year Questions; Q12 is a PYQ numerical from that page", "", "")
    if pg == "N1-img-9a6a36005a32":
        return (CH_FOR, "Practice Questions One",
                "same source IMG-20260921-WA0017.jpg: 6 page records match How Forces Practice Questions One; Q20 is the last Force-section numerical (Q1-10 Motion, Q11-20 Force)", "", "")
    if pg == "N1-img-23b5db12e320":
        if q == 73:
            return (CH_JOU, "Textbook Questions/Higher Order Thinking Skills",
                    "same source IMG-20260818-WA0002.jpg: Q72 matches HOTS and main HOTS holds Q71-75; Q73 is the next HOTS question", "", "")
        if 60 <= q <= 70:
            return (CH_JOU, "Textbook Questions/Multiple Choice Questions",
                    "same source page heading 'Multiple Choice Questions (MCQs) - Questions Based on High Order Thinking Skills'; Q60-Q70 are the page MCQs",
                    "no existing Journey set holds textbook MCQs; new sibling set under Textbook Questions next to Higher Order Thinking Skills", "")
    if pg in ("N1-pdf-8b9cb34460cc-p039", "N1-pdf-8b9cb34460cc-p040", "N1-pdf-8b9cb34460cc-p042"):
        act = "Activity 9.3" if pg.endswith("p039") else "Activity 9.4"
        return (CH_ATM, "Textbook Questions and Activities/Activities/" + act,
                "source ch9.pdf page section: %s" % act,
                "main Activities has Activity 9.1 and 9.2 only; this page belongs to %s" % act, "")
    if pg.startswith("N1-pdf-133b1ba52438"):
        if q in SOF_Q2CH:
            ch = CH_CONST[SOF_Q2CH[q]]
            return (ch, "SOF ISO Set-A Level-1",
                    "source SOF ISO.pdf Set-A Level-1 Q%d: chapter from question topic" % q,
                    "SOF ISO olympiad paper has no existing set in any chapter; grouped by chapter", "")
        return "", "", "", "", SOF_UNPLACED_REASON.get(q, "SOF question topic has no matching chapter")
    if pg in SCI_ADV_PAGES:
        ch, topic = SCI_ADV_PAGES[pg]
        return (ch, SCI_ADV,
                "source Science at Advanced Level Grade 9 page %s: %s" % (pg.rsplit("-p", 1)[-1], topic),
                "Science at Advanced Level textbook has no existing set in any chapter; grouped by chapter", "")
    if pg == "N1-img-97d85b4315f7":
        return (CH_MIX, "Problems for Practice",
                "source IMG-20260621-WA0025.jpg printed page 2/11 heading 'PROBLEMS FOR PRACTICE': solution-concentration numericals",
                "no existing Exploring Mixtures set comes from this source page; all 9 page questions grouped here", "")
    if pg in ("N1-img-d24e07afc605", "N1-img-74fb7be7f9cb", "N1-img-d7d9d4de16ff", "N1-img-51eb12d9be02"):
        return (CH_MIX, "Pradeep Textbook MCQs",
                "source Pradeep's Science: Chemistry page 2/%s, 'Is Matter Around Us Pure?' Additional Questions MCQs" % {
                    "N1-img-d24e07afc605": "45", "N1-img-d7d9d4de16ff": "46",
                    "N1-img-74fb7be7f9cb": "47", "N1-img-51eb12d9be02": "48"}[pg],
                "existing Exploring Mixtures sets are school worksheets/notes/previous-year sets, not this Pradeep textbook MCQ bank; all four pages grouped here", "")
    if pg.startswith("N1-pdf-a0d1f9b22e6b"):
        return (CH_TIS, "End-of-Chapter Questions",
                "source iesc103.pdf new NCERT Tissues end-of-chapter 'Revise, Reflect, Refine' pages 17-19",
                "main Tissues has no end-of-chapter set; all 14 missing end-of-chapter questions grouped here", "")
    if pg.startswith("N1-pdf-1bcf5a296b5b"):
        return (CH_MIX, "End-of-Chapter Questions",
                "source iesc105_copy.pdf new NCERT Exploring Mixtures end-of-chapter 'Revise, Reflect, Refine' pages 90-93",
                "main Exploring Mixtures has no end-of-chapter set; all 14 missing end-of-chapter questions grouped here", "")
    if pg.startswith("N1-pdf-e00c130dbb0b"):
        return (CH_REP, "End-of-Chapter Questions",
                "source iesc111.pdf new NCERT Reproduction end-of-chapter 'Revise, Reflect, Refine' pages 18-19",
                "main Reproduction has no end-of-chapter set; all 12 missing end-of-chapter questions grouped here", "")
    if pg == "N3-img-56b3d5124c21":
        return (CH_REP, "Assignment Five - Reproduction MCQs",
                "source IMG-20261201-WA0004.jpg Rudraksha Academy Science Assignment Topic: Reproduction, 50 MCQs",
                "main Reproduction has Assignment One-Four from other papers; this separate 50-MCQ sheet is grouped as Assignment Five", "")
    if pg == "N3-img-b0be9d3046f7":
        return (CH_REP, "MTG Question Bank",
                "source IMG-20261211-WA0003.jpg MTG CBSE Question Bank Science Class-10: reproduction chapter questions",
                "main Reproduction has no MTG question-bank set; this source page grouped here", "")
    if pg == "N3-img-40ce8c712919":
        return (CH_ATM, "Practice Exercise 3A",
                "source IMG-20261210-WA0003.jpg printed 'Practice Exercise 3A' page 3/40: law of conservation of mass and constant composition",
                "main Atomic Foundations has no set from Practice Exercise 3A; all 3 page questions grouped here", "")
    if pg == "N1-img-2643cc5737f6":
        return "", "", "", "", "one isolated textbook non-metals question (IMG-20260921-WA0013.jpg); no source-matching set exists and a one-question new set is not allowed"
    return "", "", "", "", "no existing set or chapter mapping found for source %s" % rec["source_file"]


def style_for_set(main_entries_by_folder, chapter, set_path):
    folder = "Grade 9th/%s/%s" % (chapter, set_path)
    files = main_entries_by_folder.get(folder, [])
    inline = 0
    sep = 0
    for text in files[:30]:
        lines = text.splitlines()
        if any(re.search(r"\(a\).*\(b\)", ln) for ln in lines):
            inline += 1
        elif any(ln.strip().startswith("(a)") for ln in lines):
            sep += 1
    if inline + sep == 0:
        return True  # new set: use main's common inline MCQ style
    return inline >= sep


def main():
    missing = load_missing()
    print("missing records:", len(missing))

    main_entries = M.load_main(MAIN_REF)
    main_norm = {}
    by_folder = collections.defaultdict(list)
    main_basenums = {}
    for e in main_entries:
        path = e["path"]
        toks = [t for t in M.tokens(e["text"]) if t not in STOP]
        main_norm[path] = " " + " ".join(toks) + " "
        by_folder[os.path.dirname(path)].append(e["text"])
        m = re.search(r"Question (\d+)\.md$", path)
        if m:
            main_basenums[os.path.dirname(path)] = max(
                main_basenums.get(os.path.dirname(path), 0), int(m.group(1)))

    for d in [os.path.join(ROOT, "main_integration", "Grade 9th"),
              os.path.join(ROOT, "main_integration", "UNPLACED")]:
        if os.path.isdir(d):
            shutil.rmtree(d)

    placed = []
    unplaced = []
    review_rows = []
    seen_review = set()
    for rec in missing:
        rid = rec["record_id"]
        if rid in MANUAL_DUPLICATES:
            path, why = MANUAL_DUPLICATES[rid]
            review_rows.append({
                "record_id": rid, "page_id": rec["page_id"],
                "question_number": rec.get("question_number", ""),
                "stem start": " ".join(str(rec.get("stem") or "").split())[:60]
                or " ".join(str((rec.get("subparts") or [""])[0]).split())[:60],
                "main path": path, "reason": "manual review: " + why})
            seen_review.add(rid)
            continue
        prompt = rec.get("stem") or ""
        if not prompt and rec.get("subparts"):
            prompt = rec["subparts"][0]
        toks = [t for t in M.tokens(prompt) if t not in STOP]
        six = toks[:6]
        phrase = " " + " ".join(six) + " " if len(six) >= 3 else ""
        hits = []
        if phrase:
            for p, nt in main_norm.items():
                if phrase in nt:
                    hits.append(p)
        if hits:
            review_rows.append({
                "record_id": rid, "page_id": rec["page_id"],
                "question_number": rec.get("question_number", ""),
                "stem start": " ".join(str(prompt).split())[:60],
                "main path": "; ".join(hits[:3]),
                "reason": "first six distinctive prompt words found in main"})
            seen_review.add(rid)
            continue
        ch, setp, ev, new_reason, un_reason = place(rec)
        if ch and setp:
            placed.append({"rec": rec, "ch": ch, "set": setp, "ev": ev,
                           "new_reason": new_reason})
        else:
            unplaced.append({"rec": rec, "reason": un_reason or ev})

    # Group and number
    by_target = collections.defaultdict(list)
    for p in placed:
        by_target[(p["ch"], p["set"])].append(p)
    manifest = []
    new_sets = {}
    for (ch, setp), items in sorted(by_target.items()):
        folder = "Grade 9th/%s/%s" % (ch, setp)
        inline = style_for_set(by_folder, ch, setp)
        exists_on_main = folder in by_folder
        items.sort(key=lambda x: (x["rec"]["source_file"], x["rec"]["page_id"], qnum(x["rec"])))
        start = main_basenums.get(folder, 0)
        if not exists_on_main and start:
            start = main_basenums.get(folder, 0)
        for x in items:
            start += 1
            rec = x["rec"]
            fn = "Question %02d.md" % start
            rel = "main_integration/%s/%s" % (folder, fn)
            full = os.path.join(ROOT, rel)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w", encoding="utf-8") as fh:
                fh.write(render_record(rec, inline_options=inline))
            manifest.append({
                "record_id": rec["record_id"],
                "sealed_page": rec["page_id"],
                "chapter_path": "Grade 9th/" + ch,
                "set_path": folder,
                "new_file_name": fn,
                "evidence": x["ev"],
                "placement": "existing set" if exists_on_main else "new set",
                "duplicate_check": "clean",
                "duplicate_main_path": "",
            })
            if not exists_on_main:
                ent = new_sets.setdefault(folder, {
                    "chapter": ch, "set": setp,
                    "why": x["new_reason"], "records": []})
                ent["records"].append(rec["record_id"])

    for u in sorted(unplaced, key=lambda x: x["rec"]["record_id"]):
        rec = u["rec"]
        rel = "main_integration/UNPLACED/%s.md" % rec["record_id"]
        full = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(render_record(rec, inline_options=True))
        manifest.append({
            "record_id": rec["record_id"],
            "sealed_page": rec["page_id"],
            "chapter_path": "",
            "set_path": "",
            "new_file_name": rel,
            "evidence": "UNPLACED: " + u["reason"],
            "placement": "unplaced",
            "duplicate_check": "clean",
            "duplicate_main_path": "",
        })

    manifest.sort(key=lambda r: (
        {"existing set": 0, "new set": 1, "unplaced": 2}[r["placement"]],
        r["set_path"], r["new_file_name"]))
    with open(os.path.join(ROOT, "main_integration", "MANIFEST.csv"), "w",
              newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=[
            "record_id", "sealed_page", "chapter_path", "set_path",
            "new_file_name", "evidence", "placement", "duplicate_check",
            "duplicate_main_path"])
        w.writeheader()
        w.writerows(manifest)

    review_rows.sort(key=lambda r: r["record_id"])
    with open(os.path.join(ROOT, "main_integration", "REVIEW_DUPLICATES.csv"), "w",
              newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=[
            "record_id", "page_id", "question_number", "stem start",
            "main path", "reason"])
        w.writeheader()
        w.writerows(review_rows)

    with open(os.path.join(ROOT, "main_integration", "NEW_SETS.md"), "w", encoding="utf-8") as fh:
        fh.write("# New sets created by Step 2 staging\n\n")
        fh.write("Each new set is inside an existing main chapter folder. "
                 "The set exists because no existing set in that chapter "
                 "comes from the same source paper, book, page or topic.\n\n")
        for folder in sorted(new_sets):
            ent = new_sets[folder]
            fh.write("## %s\n\n" % folder)
            fh.write("- Chapter: `Grade 9th/%s`\n" % ent["chapter"])
            fh.write("- Set: `%s`\n" % ent["set"])
            fh.write("- Why no existing set fits: %s\n" % ent["why"])
            fh.write("- Files: %d\n" % len(ent["records"]))
            fh.write("- Record ids: %s\n\n" % ", ".join(ent["records"]))

    staged = [r for r in manifest if r["placement"] in ("existing set", "new set")]
    print("STAGED placed=%d (existing=%d new=%d) UNPLACED=%d REVIEW_DUPLICATES=%d total=%d" % (
        len(staged),
        sum(1 for r in staged if r["placement"] == "existing set"),
        sum(1 for r in staged if r["placement"] == "new set"),
        sum(1 for r in manifest if r["placement"] == "unplaced"),
        len(review_rows),
        len(staged) + sum(1 for r in manifest if r["placement"] == "unplaced") + len(review_rows)))
    bych = collections.defaultdict(lambda: collections.Counter())
    for r in manifest:
        ch = r["chapter_path"].replace("Grade 9th/", "") if r["chapter_path"] else "UNPLACED"
        bych[ch][r["placement"]] += 1
    for ch in sorted(bych):
        c = bych[ch]
        print("  %-50s existing=%d new=%d unplaced=%d" % (
            ch, c["existing set"], c["new set"], c["unplaced"]))
    print("review duplicates:")
    for r in review_rows:
        print("  ", r["record_id"], "->", r["main path"].split(";")[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
