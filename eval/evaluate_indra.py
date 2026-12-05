import argparse, json, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "eval" / "reference_drafts"
OCR_DIR = ROOT / "eval" / "indra_output"
MANIFEST = REF_DIR / "manifest.json"

parser = argparse.ArgumentParser(description="Compare Indra OCR output with reference drafts.")
parser.add_argument("--allow-provisional", action="store_true", help="Compute diagnostic metrics against unverified reference drafts; results cannot certify acceptance.")
args = parser.parse_args()
if not MANIFEST.is_file():
    raise SystemExit("Missing reference manifest. Run eval/make_gt.py first.")
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
if not manifest.get("human_verified", False) and not args.allow_provisional:
    raise SystemExit("BLOCKED: reference drafts are not human-verified. Re-run with --allow-provisional for diagnostic metrics only; no pass can be certified.")

def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = s.replace("\r\n","\n").replace("\r","\n")
    lines = [ln.rstrip() for ln in s.split("\n")]
    return "\n".join(lines).strip("\n")

def levenshtein(a,b):
    if a==b: return 0
    la,lb=len(a),len(b)
    if la==0: return lb
    if lb==0: return la
    prev=list(range(lb+1)); cur=[0]*(lb+1)
    for i in range(1,la+1):
        cur[0]=i; ai=a[i-1]
        for j in range(1,lb+1):
            cost=0 if ai==b[j-1] else 1
            cur[j]=min(prev[j]+1, cur[j-1]+1, prev[j-1]+cost)
        prev,cur=cur,prev
    return prev[lb]

archive_of = {
    "IMG-20260725-WA0012.jpg":"A1","IMG-20260725-WA0013.jpg":"A1","IMG-20260908-WA0005.jpg":"A1",
    "IMG-20261128-WA0035.jpg":"A1","IMG-20261128-WA0033.jpg":"A1","IMG-20261128-WA0032.jpg":"A1",
    "IMG-20261128-WA0036.jpg":"A1","IMG-20260820-WA0000.jpg":"A1","IMG-20261120-WA0041.jpg":"A1",
    "IMG-20260724-WA0035.jpg":"A2","IMG-20260824-WA0001.jpg":"A2","IMG-20261025-WA0016.jpg":"A2",
}
extras=["IMG-20260725-WA0012.jpg","IMG-20260725-WA0013.jpg"]

results=[]
for gt_path in sorted(REF_DIR.glob("*.jpg.txt")):
    img=gt_path.name[:-4]
    ref=norm(gt_path.read_text(encoding="utf-8"))
    hyp=norm((OCR_DIR/(img+".txt")).read_text(encoding="utf-8"))
    cd=levenshtein(ref,hyp)
    cer=cd/max(1,len(ref))*100
    wd=levenshtein(ref.split(),hyp.split())
    wer=wd/max(1,len(ref.split()))*100
    results.append({"image":img,"archive":archive_of.get(img,"?"),"refC":len(ref),"ocrC":len(hyp),"dist":cd,"cer":cer,"acc":100-cer,"word_dist":wd,"ref_words":len(ref.split()),"wer":wer,"word_acc":100-wer})
    print(f"{img} [{archive_of.get(img)}] CER={cer:.2f}% char_acc={100-cer:.2f}% WER={wer:.2f}% word_acc={100-wer:.2f}%")

# Aggregates include the two duplicate source copies documented in the archive inventory.
def agg(recs):
    td = sum(r["dist"] for r in recs)
    tr = sum(r["refC"] for r in recs)
    wd = sum(r["word_dist"] for r in recs)
    wr = sum(r["ref_words"] for r in recs)
    cer = td / max(1, tr) * 100
    wer = wd / max(1, wr) * 100
    return {"n": len(recs), "ref_chars": tr, "char_distance": td, "cer": cer,
            "char_accuracy": 100-cer, "ref_words": wr, "word_distance": wd,
            "wer": wer, "word_accuracy": 100-wer}

recs1 = [r for r in results if r["archive"] == "A1"]
by_image = {r["image"]: r for r in results}
recs2 = [r for r in results if r["archive"] == "A2"] + [dict(by_image[e], image=e+" (archive2 copy)", archive="A2") for e in extras]
recs_all = recs1 + recs2
aggregates = {"archive1": agg(recs1), "archive2": agg(recs2), "combined": agg(recs_all)}
for label, key in [("Archive1", "archive1"), ("Archive2", "archive2"), ("Combined", "combined")]:
    m = aggregates[key]
    print(f"\n=== {label} === n={m['n']} CER={m['cer']:.2f}% char_acc={m['char_accuracy']:.2f}% WER={m['wer']:.2f}% word_acc={m['word_accuracy']:.2f}%")
per_image_pass = all(r["cer"] <= 4.0 and r["wer"] <= 4.0 for r in results)
aggregate_pass = all(aggregates[k]["cer"] <= 4.0 and aggregates[k]["wer"] <= 4.0 for k in aggregates)
if not manifest.get("human_verified", False):
    acceptance = "BLOCKED_UNVERIFIED_REFERENCES"
elif per_image_pass and aggregate_pass:
    acceptance = "PASS"
else:
    acceptance = "FAIL"
print("\nACCEPTANCE:", acceptance)
