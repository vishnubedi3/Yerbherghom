import json, unicodedata
from pathlib import Path

ROOT = Path("/workspace/chats/dc0d7f4b594c6d8f0f08289b")
GT_DIR = ROOT / "eval" / "ground_truth"
OCR_DIR = ROOT / "eval" / "indra_output"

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
for gt_path in sorted(GT_DIR.iterdir()):
    img=gt_path.name
    ref=norm(gt_path.read_text(encoding="utf-8"))
    hyp=norm((OCR_DIR/(img+".txt")).read_text(encoding="utf-8"))
    cd=levenshtein(ref,hyp)
    cer=cd/max(1,len(ref))*100
    wd=levenshtein(ref.split(),hyp.split())
    wer=wd/max(1,len(ref.split()))*100
    results.append({"image":img,"archive":archive_of.get(img,"?"),"refC":len(ref),"ocrC":len(hyp),"dist":cd,"cer":cer,"acc":100-cer,"wer":wer})
    print(f"{img} [{archive_of.get(img)}] refC={len(ref)} ocrC={len(hyp)} dist={cd} CER={cer:.2f}% acc={100-cer:.2f}% WER={wer:.2f}%")

# aggregates including extras
def agg(recs):
    td=tr=wd=wr=0
    for r in recs: td+=r["dist"]; tr+=r["refC"]; wd+=r["wer"]*r["refC"]/100 if False else 0
    # recompute word dist separately not stored; approximate using stored wer*words? skip
    cer=td/max(1,tr)*100
    return len(recs),tr,td,cer,100-cer

recs1=[r for r in results if r["archive"]=="A1"]
recs2=[r for r in results if r["archive"]=="A2"] + [{"image":e+"(dup)","archive":"A2","refC":next(x["refC"] for x in results if x["image"]==e),"ocrC":next(x["ocrC"] for x in results if x["image"]==e),"dist":next(x["dist"] for x in results if x["image"]==e),"cer":next(x["cer"] for x in results if x["image"]==e),"acc":next(x["acc"] for x in results if x["image"]==e),"wer":next(x["wer"] for x in results if x["image"]==e)} for e in extras]
recs_all=recs1+recs2
for label,recs in [("Archive1",recs1),("Archive2",recs2),("Combined",recs_all)]:
    n,tr,td,cer,acc=agg(recs)
    print(f"\n=== {label} === n={n} refC={tr} dist={td} CER={cer:.2f}% acc={acc:.2f}%")
