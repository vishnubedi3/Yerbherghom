from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
DRAFT_DIR = ROOT / "eval" / "reference_drafts"
DRAFT_DIR.mkdir(parents=True, exist_ok=True)

GT = {}

GT["IMG-20260725-WA0012.jpg"] = """3. (A) Constant speed in a circle is accelerated motion.
   (R) Direction changes continuously. (1)

4. (A) Speedometer Measures instantaneous speed.
   (R) Average speed is total distance/total time (1)

5. A student runs from the ground floor to the fourth floor of a school building to collect a book
   and then comes down to their classroom on the second floor. If the height of each floor is 3 m,
   find: (i) the total vertical distance travelled, and
   (ii) Their displacement from the starting point. (2)

6. A car starts from rest and its velocity reaches 24 m s-1 in 6 s. Find the average acceleration and
   the distance travelled in these 6 s. (2)

                                   OR

   Under what condition(s) is the
   (i) magnitude of average velocity of an object equal to its average speed?
   (ii) magnitude of average velocity of an object zero while its average speed is not zero?

7. Rohan studies science from 6 PM to 7:30 PM at home. Consider the tip of the minute's hand of
   the wall clock. During the given time interval,

what is its: (i) distance travelled, (ii) displacement, (iii) speed, and (iv) velocity. The length of the
minute's hand is 7 cm. (4)
"""

GT["IMG-20260725-WA0013.jpg"] = """MCQs

Q1 (c)
Q2 (b)
Q3 (b)
Q4 (b)
Q5 (c)
Q6 (b)
Q7 (c)
Q8 (b)
Q9 (b)
Q10 (b)
Q11 (b)
Q12 (c)
Q13 (b)
Q14 (b)
Q15 (a) x (b)
Q16 (c)
Q17 (b)
Q18 (c)
Q19 (a)
Q20 (b)
Q21 (c)
Q22 (b)
Q23 (c)
Q24 (a)
Q25 (b)
Q26 (b)
Q27 (c)
Q28 (a)
Q29 (c)
Q30 (c)
Q31 (b)
Q32 (b)
Q33 (a)
Q34 (c)
Q35 (b)
Q36 (c)
Q37 (b)
Q38 (c)
Q39 (b)
Q40 (b)
Q41 (b)
Q42 (b)
Q43 (a)
Q44 (c)
Q45 (a) x (b)
Q46 (c)
Q47 (b)
Q48 (a)
Q49 (c)
Q50 (b)
"""

GT["IMG-20260908-WA0005.jpg"] = GT["IMG-20260725-WA0013.jpg"]

GT["IMG-20261128-WA0035.jpg"] = """Example 2. Atomic number of aluminium is 13 and mass number is 27. What type of ion will be formed by it and how will you represent it ? Calculate the number of electrons, protons and neutrons in the ion formed. What will be the valency of aluminium ?
"""

GT["IMG-20261128-WA0033.jpg"] = """Q. 10. Bromine occurs in nature mainly in the form of two isotopes 79/35 Br and 81/35 Br. If the abundance of 79/35 Br isotope is 49.7% and that of 81/35 Br isotope is 50.3%, calculate the average atomic mass of bromine.
(NCERT Book Question)
"""

GT["IMG-20261128-WA0032.jpg"] = """Q. 11. An element X has two isotopes 10/5 X and 12/5 X. If the abundance of 10/5 X is 20% and that of 12/5 X is 80%, calculate the average atomic mass of element X.
"""

GT["IMG-20261128-WA0036.jpg"] = """STRUCTURE OF THE ATOM

PROBLEMS BASED ON

Example 1. Atomic number of sodium is 11 and mass number is 23. What
type of ion will be formed by it and how will you represent it ? Calculate the
number of electrons, protons and neutrons in the ion formed. What will be
the valency of sodium ?
of Na = 11
"""

GT["IMG-20260820-WA0000.jpg"] = """Sample Problem 3.

Bromine occurs in nature mainly in the form of two isotopes 79/35 Br and 81/35 Br. If the abundance of 79/35 Br isotope is 49.7% and that of 81/35 Br isotope is 50.3%, calculate the average atomic mass of bromine.

(NCERT Book Question)

digit in the symbol of an isotope represents its mass (which is the same
"""

GT["IMG-20261120-WA0041.jpg"] = """KINGDOM : PLANTAE

Classification of Kingdom Plantae is as follows :

Plant body is not well differentiated -> 1. THALLOPHYTA
Plant body is differentiated
  Plants do not possess vascular tissue (i.e., Xylem and phloem) -> 2. BRYOPHYTA
  Plants possess vascular tissues (i.e., Xylem and phloem)
    Plants do not produce seeds -> 3. PTERIDOPHYTA
    Plants produce seeds
      Plants bear naked seeds -> 4. GYMNOSPERMS
      Plants bear seeds inside fruits -> 5. ANGIOSPERMS
"""

GT["IMG-20260724-WA0035.jpg"] = """DIFFERENCE BETWEEN SOLUTION, SUSPENSION AND COLLOIDAL SOLUTION.

BASIS OF DIFFERENCES | SOLUTION | SUSPENSION | COLLOIDAL SOLUTION

Nature | Homogeneous | Heterogeneous, Large (> 100nm) | Heterogeneous, Lies in range (10^-7 - 10^-9 m) or (1 - 100nm)
Size of particles | Smaller than 1 nm | [unreadable] | [unreadable]
Visibility | Particles are not visible to naked eyes. | Particles visible to naked eyes. | Not visible to naked eyes but visible under ultra microscope.
Scattering of light | Do not scatter a beam of light. | Scatter a beam of light | Scatter a beam of light called Tyndall effect.
Stability | Particles do not settle down therefore It is stable. | Particles settle down when left undisturbed therefore It is unstable. | Particles do not settle down therefore It is stable.
Filterability | Particles pass through filter paper. | Particles can be separated through filter paper. | Particles Cannot be separated through filtration.
Transparency | Solution is always transparent. | Suspensions are either opaque or translucent. | Colloids are translucent in water.
For example | Sugar in water | Lime water | Milk
"""

GT["IMG-20260824-WA0001.jpg"] = """SKILL-ED GLOBIZENS SCHOOL
Senior Secondary School 10+2(CBSE Affiliated)
HALF YEARLY EXAMINATION DATESHEET (2026-27)
TIMINGS: 7:40AM - 11:00 AM

Grade/Date | I | II | III | IV | V | VI | VII | VIII | IX | X | XI | XII

10-Sep-26: Computer, Computer, Computer, Computer, Sanskrit, Sanskrit, S.St, Sanskrit, English, IT/FM, Core Maths /Bio/History/ B.St., Chemistry/ Account./ Pol Sci.
12-Sep-26: G.K/ Drawing, G.K/ Drawing, G.K./ Reasoning/Drawing, G.K./ Reasoning /Drawing, Computer, G.K./ Reasoning /Drawing, G.K./ Reasoning /Drawing, G.K./ Reasoning/Drawing, IT/FM, English, -, Yoga/CS/ App. Maths/Fine Arts
15-Sep-26: Maths, Maths, English, Maths, S.St, Science, Maths, S.St, Maths, Science, Chemistry/ Account./ Pol Sci., Physics/ Economics/ Psychology
17-Sep-26: Eng-I, Hindi-I, Science, Hindi +Sanskrit, English, Computer, Hindi, Computer, Hindi/ Sanskrit, Hindi/ Sanskrit, Yoga/CS/ App. Maths/Fine Arts, English
19-Sep-26: Hindi-I, Hindi-II, Hindi, Science, Science, S.st, Science, Maths, -, -, English, -
21-Sep-26: EVS, EVS, Maths, S.St, Hindi, English, Computer, Hindi, S.St, Maths, -, Core Maths /Bio/History/ B.St.
23-Sep-26: English-II, Eng-I, S.St, English, Maths, Maths, English, Science, -, -, Physics/ Economics/ Psychology, -
25-Sep-26: Hindi-II, Eng-II, -, -, G.K./ Reasoning /Drawing, Hindi, Sanskrit, English, Science, S.St, -, -

1. All assessments will be conducted offline in the school.
2. Duration for each paper will be 3 hours (as per the school timings).
3. Each exam will be of 80 marks.
4. Kindly clear all your dues till September before the exams by 20 Aug, 2026. (To avoid any strict action by school).

In grade 6 -12 Computer Practical will be taken after exams.
"""

GT["IMG-20261025-WA0016.jpg"] = """Q6 What is power of pump which it takes 10 secs to lift 100 kg of water to a tank at a height of 20 m

t = 20 [struck through] 10 sec
h = 20 m
m = 100 kg
g = 9.8

P = W / t = mgh / t = 100 x 9.8 x 20 / 10

= 19600 / 10 = 1960 W
"""

for name, text in GT.items():
    (DRAFT_DIR / (name + ".txt")).write_text(text, encoding="utf-8")

manifest = {
    "schema_version": 1,
    "reference_status": "provisional_unverified",
    "human_verified": False,
    "acceptance_eligible": False,
    "legacy_reference_directory": "eval/ground_truth",
    "source_image_directories": ["archives/needed1", "archives/needed2"],
    "reference_text_directory": "eval/reference_drafts",
    "notes": [
        "These drafts were transcribed by a prior agent workflow and have not been independently verified against the original source pixels.",
        "The legacy eval/ground_truth/*.jpg files are text references with misleading .jpg suffixes, not image files.",
        "The original source images are expected in the ignored archive extraction directories, not in the tracked repository tree.",
        "Do not use these drafts to certify the 96% character-accuracy and word-accuracy requirement.",
        "Every source image must be reviewed and corrected by a human before this manifest can be changed to human_verified=true."
    ],
    "images": sorted(GT.keys())
}
(DRAFT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
print("wrote", len(GT), "provisional reference drafts; legacy files and archive sources were not modified")
