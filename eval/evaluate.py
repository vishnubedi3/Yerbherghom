import json, unicodedata, os
from pathlib import Path

ROOT = Path("/workspace/chats/dc0d7f4b594c6d8f0f08289b")
GT_DIR = ROOT / "eval" / "ground_truth"
OCR_DIR = ROOT / "eval" / "ocr_output"

def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    # strip trailing whitespace per line, but keep line structure
    lines = [ln.rstrip() for ln in s.split("\n")]
    s = "\n".join(lines).strip("\n")
    return s

def levenshtein(a, b):
    # returns (distance, S, D, I) approximated via standard DP backtracking
    # We only need distance for CER; S/D/I split not strictly required but nice.
    # Standard Levenshtein distance.
    if a == b:
        return 0
    la, lb = len(a), len(b)
    if la == 0:
        return lb
    if lb == 0:
        return la
    # use two rows
    prev = list(range(lb + 1))
    cur = [0] * (lb + 1)
    for i in range(1, la + 1):
        cur[0] = i
        ai = a[i-1]
        for j in range(1, lb + 1):
            cost = 0 if ai == b[j-1] else 1
            cur[j] = min(prev[j] + 1, cur[j-1] + 1, prev[j-1] + cost)
        prev, cur = cur, prev
    return prev[lb]

def wer(ref, hyp):
    rw = ref.split()
    hw = hyp.split()
    return levenshtein(rw, hw), len(rw)

# archive assignment
archive_of = {
    "IMG-20260725-WA0012.jpg": "Archive1",
    "IMG-20260725-WA0013.jpg": "Archive1",
    "IMG-20260908-WA0005.jpg": "Archive1",
    "IMG-20261128-WA0035.jpg": "Archive1",
    "IMG-20261128-WA0033.jpg": "Archive1",
    "IMG-20261128-WA0032.jpg": "Archive1",
    "IMG-20261128-WA0036.jpg": "Archive1",
    "IMG-20260820-WA0000.jpg": "Archive1",
    "IMG-20261120-WA0041.jpg": "Archive1",
    "IMG-20260724-WA0035.jpg": "Archive2",
    "IMG-20260824-WA0001.jpg": "Archive2",
    "IMG-20261025-WA0016.jpg": "Archive2",
}

# archive2 also includes duplicates of WA0012 and WA0013 (same files, same OCR)
archive2_extras = ["IMG-20260725-WA0012.jpg", "IMG-20260725-WA0013.jpg"]

results = []
for name in sorted(GT_DIR.glob("*.txt")):
    img = name.stem + ".jpg" if False else name.name.replace(".txt","") if name.name.endswith(".txt") else name.name
    # name is like IMG-...jpg.txt? No, we saved as IMG-...jpg (with .jpg in filename). Check.
    pass

# ground truth files are named IMG-....jpg (no .txt). Let's list.
gt_files = sorted(GT_DIR.iterdir())
print("GT files:", [p.name for p in gt_files])

for gt_path in gt_files:
    img_name = gt_path.name  # e.g. IMG-...jpg
    ref = norm(gt_path.read_text(encoding="utf-8"))
    ocr_path = OCR_DIR / (img_name + ".json")
    d = json.load(open(ocr_path))
    inp = d["inputs"][0]
    hyp = norm(inp["text"])
    # char level
    cd = levenshtein(ref, hyp)
    cer = cd / max(1, len(ref)) * 100
    # word level
    wd, nw = wer(ref, hyp)
    wer_pct = wd / max(1, nw) * 100
    acc = 100 - cer
    arch = archive_of.get(img_name, "?")
    results.append({
        "image": img_name, "archive": arch,
        "ref_chars": len(ref), "ocr_chars": len(hyp),
        "char_dist": cd, "cer": cer, "char_acc": acc,
        "word_dist": wd, "ref_words": nw, "wer": wer_pct,
        "line_count": inp["line_count"],
    })
    print(f"{img_name} [{arch}] refC={len(ref)} ocrC={len(hyp)} dist={cd} CER={cer:.2f}% acc={acc:.2f}% WER={wer_pct:.2f}%")

# Save per-image results
import json as J
(ROOT/"eval"/"per_image_results.json").write_text(J.dumps(results, indent=2))

# Aggregate per archive (including archive2 extras as duplicates)
def agg(img_list):
    tot_dist = 0; tot_ref = 0; tot_wdist = 0; tot_wref = 0
    for r in results:
        if r["image"] in img_list:
            tot_dist += r["char_dist"]; tot_ref += r["ref_chars"]
            tot_wdist += r["word_dist"]; tot_wref += r["ref_words"]
    cer = tot_dist / max(1, tot_ref) * 100
    wer = tot_wdist / max(1, tot_wref) * 100
    return tot_dist, tot_ref, cer, 100-cer, tot_wdist, tot_wref, wer

arch1_imgs = [r["image"] for r in results if r["archive"]=="Archive1"]
arch2_imgs = [r["image"] for r in results if r["archive"]=="Archive2"] + archive2_extras

# For extras, find corresponding result
extra_results = {r["image"]: r for r in results}
for ex in archive2_extras:
    r = extra_results[ex]
    # append a virtual result tagged Archive2
    results.append({"image": ex+" (archive2 copy)", "archive": "Archive2",
        "ref_chars": r["ref_chars"], "ocr_chars": r["ocr_chars"],
        "char_dist": r["char_dist"], "cer": r["cer"], "char_acc": r["char_acc"],
        "word_dist": r["word_dist"], "ref_words": r["ref_words"], "wer": r["wer"],
        "line_count": r["line_count"]})

# recompute aggregates from a clean list
arch1_list = [r["image"] for r in results if r["archive"]=="Archive1" and "(archive2 copy)" not in r["image"]]
arch2_list = [r["image"] for r in results if r["archive"]=="Archive2"]

# For aggregation by image name, extras have same name as original; map carefully.
# Build aggregate manually using result records.
def agg_records(recs):
    td=tr=wd=wr=0
    for r in recs:
        td+=r["char_dist"]; tr+=r["ref_chars"]
        wd+=r["word_dist"]; wr+=r["ref_words"]
    cer = td/max(1,tr)*100
    wer = wd/max(1,wr)*100
    return len(recs), tr, td, cer, 100-cer, wd, wr, wer

recs1 = [r for r in results if r["archive"]=="Archive1" and "(archive2 copy)" not in r["image"]]
recs2 = [r for r in results if r["archive"]=="Archive2"]
recs_all = recs1 + recs2

print("\n=== AGGREGATE Archive1 ===")
n,tr,td,cer,acc,wd,wr,wer = agg_records(recs1)
print(f"n={n} refChars={tr} dist={td} CER={cer:.2f}% acc={acc:.2f}% WER={wer:.2f}%")
print("=== AGGREGATE Archive2 ===")
n,tr,td,cer,acc,wd,wr,wer = agg_records(recs2)
print(f"n={n} refChars={tr} dist={td} CER={cer:.2f}% acc={acc:.2f}% WER={wer:.2f}%")
print("=== AGGREGATE Combined ===")
n,tr,td,cer,acc,wd,wr,wer = agg_records(recs_all)
print(f"n={n} refChars={tr} dist={td} CER={cer:.2f}% acc={acc:.2f}% WER={wer:.2f}%")

summary = {
    "archive1": {"n": len(recs1), "ref_chars": sum(r["ref_chars"] for r in recs1), "dist": sum(r["char_dist"] for r in recs1), "cer": sum(r["char_dist"] for r in recs1)/max(1,sum(r["ref_chars"] for r in recs1))*100},
    "archive2": {"n": len(recs2), "ref_chars": sum(r["ref_chars"] for r in recs2), "dist": sum(r["char_dist"] for r in recs2), "cer": sum(r["char_dist"] for r in recs2)/max(1,sum(r["ref_chars"] for r in recs2))*100},
}
summary["combined"] = {"n": len(recs_all), "ref_chars": sum(r["ref_chars"] for r in recs_all), "dist": sum(r["char_dist"] for r in recs_all), "cer": sum(r["char_dist"] for r in recs_all)/max(1,sum(r["ref_chars"] for r in recs_all))*100}
(ROOT/"eval"/"summary.json").write_text(json.dumps(summary, indent=2))
(ROOT/"eval"/"all_results.json").write_text(json.dumps(results, indent=2))
