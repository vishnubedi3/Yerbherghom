#!/usr/bin/env python3
"""Stage the 496 missing sealed-archive questions for review into main_integration/.

Placement rules (Step 2, owner's rules):
  - every placed question goes into main's exact chapter folder under Grade 9th/
  - into an existing set when the source page/sheet matches that set, taking the
    next free Question NN.md number
  - when no existing set fits, into a new set folder inside the same chapter,
    grouped by source paper/book/page/topic (never one set per question)
  - all 496 records are placed under Grade 9th/; every new set is named in the
    chapter's Assignment style and continues the main Assignment numbering
  - duplicate guard: first six distinctive words of the prompt are searched as
    a phrase in all main files; a hit is noted in MANIFEST.csv and
    REVIEW_DUPLICATES.csv, and the record is placed by owner ruling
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
CH_SND = "Sound Waves: Characteristics and Applications"
CH_LGT = "Light: Mirrors and Lenses"
CH_HLT = "Health: The Ultimate Treasure"
CH_LOG = "Logical Reasoning"

# Every new set is renamed to the chapter's Assignment style. The order below
# is the existing order of the new sets in each chapter.
SCI_ADV = "Science at Advanced Level"
SOF_SET = "SOF ISO Set-A Level-1"
NEW_SET_ASSIGN = {
    (CH_ATM, "Practice Exercise 3A"): "Assignment Four",
    (CH_ATM, SOF_SET): "Assignment Five",
    (CH_ATM, SCI_ADV): "Assignment Six",
    (CH_ATM, "Textbook Questions and Activities/Activities/Activity 9.3"): "Assignment Seven",
    (CH_ATM, "Textbook Questions and Activities/Activities/Activity 9.4"): "Assignment Eight",
    (CH_CELL, SOF_SET): "Assignment Five",
    (CH_CELL, SCI_ADV): "Assignment Six",
    (CH_MOT, SOF_SET): "Assignment One",
    (CH_MOT, SCI_ADV): "Assignment Two",
    (CH_MIX, "End-of-Chapter Questions"): "Assignment Four",
    (CH_MIX, "Pradeep Textbook MCQs"): "Assignment Five",
    (CH_MIX, "Problems for Practice"): "Assignment Six",
    (CH_MIX, SOF_SET): "Assignment Seven",
    (CH_MIX, SCI_ADV): "Assignment Eight",
    (CH_FOR, SOF_SET): "Assignment One",
    (CH_FOR, SCI_ADV): "Assignment Two",
    (CH_JOU, SOF_SET): "Assignment Six",
    (CH_JOU, SCI_ADV): "Assignment Seven",
    (CH_JOU, "Textbook Questions/Multiple Choice Questions"): "Assignment Eight",
    (CH_PAT, SOF_SET): "Assignment Seven",
    (CH_PAT, SCI_ADV): "Assignment Eight",
    (CH_REP, "Assignment Five - Reproduction MCQs"): "Assignment Five",
    (CH_REP, "End-of-Chapter Questions"): "Assignment Six",
    (CH_REP, "MTG Question Bank"): "Assignment Seven",
    (CH_REP, SOF_SET): "Assignment Eight",
    (CH_TIS, "End-of-Chapter Questions"): "Assignment Five",
    (CH_TIS, SOF_SET): "Assignment Six",
    (CH_WOR, SOF_SET): "Assignment One",
    (CH_WOR, SCI_ADV): "Assignment Two",
}
OLD_BY_NEW = {(ch, new): old for (ch, old), new in NEW_SET_ASSIGN.items()}


def new_set_name(ch, old):
    return NEW_SET_ASSIGN.get((ch, old), old)


NCERT_SOUND = (
    "Current NCERT Exploration, Grade 9, Chapter 10 'Sound Waves: Characteristics "
    "and Applications' (production and characteristics of sound waves); previous NCERT "
    "Science, Class IX, Chapter 12 'Sound'.")
NCERT_LIGHT = (
    "Current NCERT Curiosity, Grade 8, Chapter 10 'Light: Mirrors and Lenses' "
    "(plane mirrors and laws of reflection); previous NCERT Science, Class X, Chapter 10 "
    "'Light - Reflection and Refraction'.")
NCERT_HEALTH = (
    "Current NCERT Curiosity, Grade 8, Chapter 3 'Health: The Ultimate Treasure' "
    "(communicable diseases); previous NCERT Science, Class IX, Chapter 13 "
    "'Why Do We Fall Ill' (bacterial diseases and transmission through contaminated "
    "food and water).")
NCERT_LOGICAL = (
    "No NCERT Science chapter covers logical reasoning; chapter named after the SOF ISO "
    "Set-A Level-1 paper section 'LOGICAL REASONING' (page 1, Q1-Q10).")
NCERT_NONMETAL = (
    "Previous NCERT Science, Class IX, Chapter 2 'Is Matter Around Us Pure?' (metals "
    "and non-metals); current NCERT Curiosity, Grade 7, Chapter 4 'The World of "
    "Metals and Non-metals' (properties of metals and non-metals); current Grade 9 "
    "chapter successor: Exploring Mixtures and their Separation, Chapter 5.")

# The 14 records held for duplicate review, placed by owner ruling.
DUP_PLACE = {
    "N1-img-23b5db12e320-Q60": (CH_JOU, "Assignment Eight",
        "source IMG-20260818-WA0002.jpg textbook MCQs Q60; belongs with Q61-Q70 in Assignment Eight; duplicate-review placed by owner ruling"),
    "N1-img-23b5db12e320-Q71": (CH_JOU, "Textbook Questions/Higher Order Thinking Skills",
        "source IMG-20260818-WA0002.jpg; main HOTS holds Q71-Q75; duplicate-review placed by owner ruling"),
    "N1-img-51eb12d9be02-Q43": (CH_MIX, "Assignment Five",
        "source Pradeep Chemistry page 2/48 Q43; same source as Assignment Five (Pradeep MCQs); duplicate-review placed by owner ruling"),
    "N1-img-a910200a2986-Q12": (CH_CELL, "PA-01 2026-27 Set B",
        "source IMG-20260725-WA0005.jpg PA-01 Set B paper; same paper as PA-01 2026-27 Set B; duplicate-review placed by owner ruling"),
    "N1-img-d24e07afc605-Q08": (CH_MIX, "Assignment Five",
        "source Pradeep Chemistry page 2/45 Q8; same source as Assignment Five (Pradeep MCQs); duplicate-review placed by owner ruling"),
    "N1-pdf-328598681de2-p004-Q29": (CH_JOU, "Half-Yearly Examination Set One",
        "source New Doc 09-25-2026 16.02.pdf page 4 Q29; same paper as Journey Half-Yearly Set One; duplicate-review placed by owner ruling"),
    "N1-pdf-328598681de2-p005-Q39": (CH_FOR, "Half-Yearly Examination Set One",
        "source New Doc 09-25-2026 16.02.pdf page 5 Q39; same paper as How Forces Half-Yearly Set One; duplicate-review placed by owner ruling"),
    "N1-pdf-d588c71178ea-p022-Q15": (CH_ATM, "Textbook Questions and Activities/Exercise",
        "source iesc109.pdf page 22 Q15; same Exercise set as main Exercise Q15; duplicate-review placed by owner ruling"),
    "N1-pdf-e4836138d271-p001-Q22": (CH_TIS, "Assignment Three",
        "source 1785577608795_ANIMAL TISSUE.pdf page 1 Q22; same source as Assignment Three; duplicate-review placed by owner ruling"),
    "N2-pdf-d5a6f7def893-p021-Q02": (CH_FOR, "Previous Year Chapter/Previous Year Questions",
        "source Chapter - 8 Force and Laws of Motion.pdf page 21 Q2; same PYQ page as Previous Year Questions; duplicate-review placed by owner ruling"),
    "N2-pdf-d5a6f7def893-p021-Q05": (CH_FOR, "Previous Year Chapter/Previous Year Questions",
        "source Chapter - 8 Force and Laws of Motion.pdf page 21 Q5; same PYQ page as Previous Year Questions; duplicate-review placed by owner ruling"),
    "N2-pdf-d5a6f7def893-p021-Q15": (CH_FOR, "Previous Year Chapter/Previous Year Questions",
        "source Chapter - 8 Force and Laws of Motion.pdf page 21 Q15; same PYQ page as Previous Year Questions; duplicate-review placed by owner ruling"),
    "N2-pdf-d5a6f7def893-p021-Q19": (CH_FOR, "Previous Year Chapter/Previous Year Questions",
        "source Chapter - 8 Force and Laws of Motion.pdf page 21 Q19; same PYQ page as Previous Year Questions; duplicate-review placed by owner ruling"),
    "N3-img-56b3d5124c21-Q39": (CH_REP, "Assignment Five",
        "source IMG-20261201-WA0004.jpg Rudraksha Reproduction 50 MCQs Q39; same sheet as Assignment Five; duplicate-review placed by owner ruling"),
}

# Figure crops from the archive source images. Keys are record ids.
FIGURE_CROPS = {
    "N3-img-b0be9d3046f7-Q25": {
        "source": os.path.join(ROOT, "..", "archives", "src", "needed3", "IMG-20261211-WA0003.jpg"),
        "box": (145, 795, 440, 1000),
        "alt": "Diagram of reproductive parts with labels A, B, C, D, E, F and Embryo sac"},
    "N3-img-b0be9d3046f7-Q26": {
        "source": os.path.join(ROOT, "..", "archives", "src", "needed3", "IMG-20261211-WA0003.jpg"),
        "box": (145, 1150, 440, 1320),
        "alt": "Seed diagram with parts labelled A, B and C"},
    "N3-img-3d036b9c7cbc-Q19": {
        "source": os.path.join(ROOT, "..", "archives", "src", "needed3", "IMG-20261202-WA0004.jpg"),
        "box": (80, 744, 435, 826),
        "alt": "Seed diagram with parts labelled A, B and C"},
    # N1-pdf-1bcf5a296b5b-p022-Q15: iesc105_copy.pdf is not present in the workspace;
    # no source page image exists here, so its text description stays.
}
FIGURE_LINKS = {
    # Q39 uses the graph asset already used by main's Half-Yearly Set One Q05.
    "N1-pdf-328598681de2-p005-Q39": (
        "Acceleration-mass graph", "../../Assets/Half-Yearly-Exam-Page-5.jpg"),
}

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

CH_CONST = {
    "MOT": CH_MOT, "FOR": CH_FOR, "WOR": CH_WOR, "JOU": CH_JOU,
    "ATM": CH_ATM, "MIX": CH_MIX, "CELL": CH_CELL, "TIS": CH_TIS,
    "PAT": CH_PAT, "REP": CH_REP,
}


def render_record(rec, inline_options=True, figure_md=None):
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
    if figure_md:
        if lines:
            lines.append("")
        lines.append(figure_md)
    elif rec.get("figure_reference"):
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


def ncert_for(rec):
    rid = rec["record_id"]
    pg = rec["page_id"]
    q = qnum(rec)
    if pg.startswith("N1-pdf-133b1ba52438"):
        if 1 <= q <= 10:
            return NCERT_LOGICAL
        if q in (13, 18):
            return NCERT_SOUND
        if q in (21, 22):
            return NCERT_LIGHT
        if q == 44:
            return NCERT_HEALTH
    if rid == "N1-img-2643cc5737f6-Q14":
        return NCERT_NONMETAL
    return ""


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
            return (CH_JOU, new_set_name(CH_JOU, "Textbook Questions/Multiple Choice Questions"),
                    "same source page heading 'Multiple Choice Questions (MCQs) - Questions Based on High Order Thinking Skills'; Q60-Q70 are the page MCQs",
                    "no existing Journey set holds textbook MCQs; new set for the textbook MCQ page", "")
    if pg in ("N1-pdf-8b9cb34460cc-p039", "N1-pdf-8b9cb34460cc-p040", "N1-pdf-8b9cb34460cc-p042"):
        act = "Activity 9.3" if pg.endswith("p039") else "Activity 9.4"
        old = "Textbook Questions and Activities/Activities/" + act
        return (CH_ATM, new_set_name(CH_ATM, old),
                "source ch9.pdf page section: %s" % act,
                "main Activities has Activity 9.1 and 9.2 only; this page belongs to %s" % act, "")
    if pg.startswith("N1-pdf-133b1ba52438"):
        if q in SOF_Q2CH:
            ch = CH_CONST[SOF_Q2CH[q]]
            return (ch, new_set_name(ch, SOF_SET),
                    "source SOF ISO.pdf Set-A Level-1 Q%d: chapter from question topic" % q,
                    "SOF ISO olympiad paper grouped by chapter into one Assignment set", "")
        if 1 <= q <= 10:
            return (CH_LOG, "Assignment One",
                    "source SOF ISO.pdf page 1 section LOGICAL REASONING Q%d; new chapter Logical Reasoning" % q,
                    "no main chapter holds logical reasoning; all 10 SOF logical reasoning questions grouped here", "")
        if q in (13, 18):
            return (CH_SND, "Assignment One",
                    "source SOF ISO.pdf page 2 Q%d (sound); new chapter Sound Waves: Characteristics and Applications" % q,
                    "no main chapter holds sound; the two sound questions grouped here", "")
        if q in (21, 22):
            return (CH_LGT, "Assignment One",
                    "source SOF ISO.pdf page 3 Q%d (plane mirrors/light); new chapter Light: Mirrors and Lenses" % q,
                    "no main chapter holds light; the two light questions grouped here", "")
        if q == 44:
            return (CH_HLT, "Assignment One",
                    "source SOF ISO.pdf page 5 Q44 (bacterial diseases); new chapter Health: The Ultimate Treasure",
                    "no main chapter holds diseases/health; the diseases question placed here", "")
        return "", "", "", "", "SOF question topic has no matching chapter"
    if pg in SCI_ADV_PAGES:
        ch, topic = SCI_ADV_PAGES[pg]
        return (ch, new_set_name(ch, SCI_ADV),
                "source Science at Advanced Level Grade 9 page %s: %s" % (pg.rsplit("-p", 1)[-1], topic),
                "Science at Advanced Level textbook grouped by chapter into one Assignment set", "")
    if pg == "N1-img-97d85b4315f7":
        return (CH_MIX, new_set_name(CH_MIX, "Problems for Practice"),
                "source IMG-20260621-WA0025.jpg printed page 2/11 heading 'PROBLEMS FOR PRACTICE': solution-concentration numericals",
                "no existing Exploring Mixtures set comes from this source page; all 9 page questions grouped here", "")
    if pg in ("N1-img-d24e07afc605", "N1-img-74fb7be7f9cb", "N1-img-d7d9d4de16ff", "N1-img-51eb12d9be02"):
        return (CH_MIX, new_set_name(CH_MIX, "Pradeep Textbook MCQs"),
                "source Pradeep's Science: Chemistry page 2/%s, 'Is Matter Around Us Pure?' Additional Questions MCQs" % {
                    "N1-img-d24e07afc605": "45", "N1-img-d7d9d4de16ff": "46",
                    "N1-img-74fb7be7f9cb": "47", "N1-img-51eb12d9be02": "48"}[pg],
                "existing Exploring Mixtures sets are school worksheets/notes/previous-year sets, not this Pradeep textbook MCQ bank; all four pages grouped here", "")
    if pg.startswith("N1-pdf-a0d1f9b22e6b"):
        return (CH_TIS, new_set_name(CH_TIS, "End-of-Chapter Questions"),
                "source iesc103.pdf new NCERT Tissues end-of-chapter 'Revise, Reflect, Refine' pages 17-19",
                "main Tissues has no end-of-chapter set; all 14 missing end-of-chapter questions grouped here", "")
    if pg.startswith("N1-pdf-1bcf5a296b5b"):
        return (CH_MIX, new_set_name(CH_MIX, "End-of-Chapter Questions"),
                "source iesc105_copy.pdf new NCERT Exploring Mixtures end-of-chapter 'Revise, Reflect, Refine' pages 90-93",
                "main Exploring Mixtures has no end-of-chapter set; all 14 missing end-of-chapter questions grouped here", "")
    if pg.startswith("N1-pdf-e00c130dbb0b"):
        return (CH_REP, new_set_name(CH_REP, "End-of-Chapter Questions"),
                "source iesc111.pdf new NCERT Reproduction end-of-chapter 'Revise, Reflect, Refine' pages 18-19",
                "main Reproduction has no end-of-chapter set; all 12 missing end-of-chapter questions grouped here", "")
    if pg == "N3-img-56b3d5124c21":
        return (CH_REP, new_set_name(CH_REP, "Assignment Five - Reproduction MCQs"),
                "source IMG-20261201-WA0004.jpg Rudraksha Academy Science Assignment Topic: Reproduction, 50 MCQs",
                "main Reproduction has Assignment One-Four from other papers; this separate 50-MCQ sheet grouped here", "")
    if pg == "N3-img-b0be9d3046f7":
        return (CH_REP, new_set_name(CH_REP, "MTG Question Bank"),
                "source IMG-20261211-WA0003.jpg MTG CBSE Question Bank Science Class-10: reproduction chapter questions",
                "main Reproduction has no MTG question-bank set; this source page grouped here", "")
    if pg == "N3-img-40ce8c712919":
        return (CH_ATM, new_set_name(CH_ATM, "Practice Exercise 3A"),
                "source IMG-20261210-WA0003.jpg printed 'Practice Exercise 3A' page 3/40: law of conservation of mass and constant composition",
                "main Atomic Foundations has no set from Practice Exercise 3A; all 3 page questions grouped here", "")
    if pg == "N1-img-2643cc5737f6":
        return (CH_MIX, "Previous Year Chapter/Assignment One",
                "isolated textbook non-metals Q14 (IMG-20260921-WA0013.jpg); chapter already holds metals/non-metals questions in Previous Year Chapter/Assignment One Q13 and Assignment Two Q37-Q38; continues numbering",
                "", "")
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
    for rec in missing:
        rid = rec["record_id"]
        dup_reason = ""
        dup_path = ""
        if rid in MANUAL_DUPLICATES:
            dup_path, why = MANUAL_DUPLICATES[rid]
            dup_reason = "manual review: " + why
        else:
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
                dup_path = "; ".join(hits[:3])
                dup_reason = "first six distinctive prompt words found in main"
        if dup_reason:
            stem_start = " ".join(str(rec.get("stem") or "").split())[:60]
            if not stem_start and rec.get("subparts"):
                stem_start = " ".join(str(rec["subparts"][0]).split())[:60]
            review_rows.append({
                "record_id": rid, "page_id": rec["page_id"],
                "question_number": rec.get("question_number", ""),
                "stem start": stem_start,
                "main path": dup_path,
                "reason": dup_reason})
        if rid in DUP_PLACE:
            ch, setp, ev = DUP_PLACE[rid]
            new_reason, un_reason = "", ""
        else:
            ch, setp, ev, new_reason, un_reason = place(rec)
        if ch and setp:
            placed.append({"rec": rec, "ch": ch, "set": setp, "ev": ev,
                           "new_reason": new_reason,
                           "dup_reason": dup_reason, "dup_path": dup_path})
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
        for x in items:
            start += 1
            rec = x["rec"]
            rid = rec["record_id"]
            fn = "Question %02d.md" % start
            rel = "main_integration/%s/%s" % (folder, fn)
            full = os.path.join(ROOT, rel)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            figure_md = None
            if rid in FIGURE_CROPS:
                cfg = FIGURE_CROPS[rid]
                if os.path.exists(cfg["source"]):
                    from PIL import Image
                    im = Image.open(cfg["source"])
                    crop = im.crop(cfg["box"])
                    fig_name = "Question %02d Figure.png" % start
                    crop.save(os.path.join(os.path.dirname(full), fig_name))
                    url = fig_name.replace(" ", "%20")
                    figure_md = "![%s](%s)" % (cfg["alt"], url)
            elif rid in FIGURE_LINKS:
                alt, url = FIGURE_LINKS[rid]
                figure_md = "![%s](%s)" % (alt, url)
            with open(full, "w", encoding="utf-8") as fh:
                fh.write(render_record(rec, inline_options=inline, figure_md=figure_md))
            manifest.append({
                "record_id": rid,
                "sealed_page": rec["page_id"],
                "chapter_path": "Grade 9th/" + ch,
                "set_path": folder,
                "new_file_name": fn,
                "evidence": x["ev"],
                "placement": "existing set" if exists_on_main else "new set",
                "duplicate_check": "duplicate-review placed" if x["dup_reason"] else "clean",
                "duplicate_main_path": x["dup_path"],
                "duplicate_note": x["dup_reason"],
                "ncert_reference": ncert_for(rec),
            })
            if not exists_on_main:
                src = OLD_BY_NEW.get((ch, setp))
                if not src:
                    src = SOF_SET if ch in (CH_SND, CH_LGT, CH_HLT, CH_LOG) else setp
                ent = new_sets.setdefault(folder, {
                    "chapter": ch, "set": setp, "source": src,
                    "why": x["new_reason"], "records": []})
                ent["records"].append(rid)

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
            "duplicate_note": "",
            "ncert_reference": ncert_for(rec),
        })
    un_dir = os.path.join(ROOT, "main_integration", "UNPLACED")
    if os.path.isdir(un_dir) and not os.listdir(un_dir):
        os.rmdir(un_dir)

    manifest.sort(key=lambda r: (
        {"existing set": 0, "new set": 1, "unplaced": 2}[r["placement"]],
        r["set_path"], r["new_file_name"]))
    with open(os.path.join(ROOT, "main_integration", "MANIFEST.csv"), "w",
              newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=[
            "record_id", "sealed_page", "chapter_path", "set_path",
            "new_file_name", "evidence", "placement", "duplicate_check",
            "duplicate_main_path", "duplicate_note", "ncert_reference"])
        w.writeheader()
        w.writerows(manifest)

    path_by_rid = {r["record_id"]: r["set_path"] + "/" + r["new_file_name"]
                   for r in manifest if r["placement"] != "unplaced"}
    review_rows.sort(key=lambda r: r["record_id"])
    for r in review_rows:
        r["new path"] = path_by_rid.get(r["record_id"], "")
        r["status"] = "placed by owner ruling" if r["new path"] else "not placed"
    with open(os.path.join(ROOT, "main_integration", "REVIEW_DUPLICATES.csv"), "w",
              newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=[
            "record_id", "page_id", "question_number", "stem start",
            "main path", "reason", "new path", "status"])
        w.writeheader()
        w.writerows(review_rows)

    with open(os.path.join(ROOT, "main_integration", "NEW_SETS.md"), "w", encoding="utf-8") as fh:
        fh.write("# New Assignment sets created by Step 2 staging\n\n")
        fh.write("Every new set uses the chapter's Assignment naming style and continues "
                 "after the highest Assignment number already on main. The Source line "
                 "shows the old source-based name and where the set came from.\n\n")
        for folder in sorted(new_sets):
            ent = new_sets[folder]
            fh.write("## %s\n\n" % folder)
            fh.write("- Chapter: `Grade 9th/%s`\n" % ent["chapter"])
            fh.write("- Set: `%s`\n" % ent["set"])
            fh.write("- Source: `%s`\n" % ent["source"])
            fh.write("- Why no existing set fits: %s\n" % ent["why"])
            fh.write("- Files: %d\n" % len(ent["records"]))
            fh.write("- Record ids: %s\n\n" % ", ".join(ent["records"]))

    staged = [r for r in manifest if r["placement"] in ("existing set", "new set")]
    print("STAGED placed=%d (existing=%d new=%d) UNPLACED=%d DUPLICATE_REVIEW_PLACED=%d total=%d" % (
        len(staged),
        sum(1 for r in staged if r["placement"] == "existing set"),
        sum(1 for r in staged if r["placement"] == "new set"),
        sum(1 for r in manifest if r["placement"] == "unplaced"),
        len(review_rows),
        len(staged) + sum(1 for r in manifest if r["placement"] == "unplaced")))
    bych = collections.defaultdict(lambda: collections.Counter())
    for r in manifest:
        ch = r["chapter_path"].replace("Grade 9th/", "") if r["chapter_path"] else "UNPLACED"
        bych[ch][r["placement"]] += 1
    for ch in sorted(bych):
        c = bych[ch]
        print("  %-50s existing=%d new=%d unplaced=%d total=%d" % (
            ch, c["existing set"], c["new set"], c["unplaced"], sum(c.values())))
    print("placed duplicate-review records:")
    for r in review_rows:
        print("  ", r["record_id"], "->", r.get("new path", ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
