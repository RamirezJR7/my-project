#!/usr/bin/env python3
"""Cut each TTS chunk into its script lines: DP over pauses (expected length from characters, prefers long pauses),
then verify every cut clip with ONE Gemini call per chunk (all clips in one request). Writes OUT/split_c{gi}.json.
Usage: split_dp.py OUT [chunks] [--model M]"""
import base64, json, os, re, sys, subprocess, urllib.request, difflib
OUT=sys.argv[1]; ONLY=[int(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 and not sys.argv[2].startswith("--") else None
MODEL=sys.argv[sys.argv.index("--model")+1] if "--model" in sys.argv else "gemini-3.5-flash"
paras=[[l.strip() for l in p.split("\n") if l.strip()] for p in open(f"{OUT}/voice_script.txt").read().split("\n\n") if p.strip()]
GROUPS=[[0],[1],[2],[3,4],[5,6],[7,8],[9,10,11]]
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
def norm(x): return re.sub(r"[^ঀ-৿]","",x)
def weight(l): return len(norm(l)) + 6*len(re.findall(r"[,।!?:]",l[:-1]))
def dp(sil, D, lines, fixed=None):
    lead = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and abs(sil[-1][1]-D) < 0.06 else D
    cand=[s for s in sil if s[0]>lead+0.4 and s[1]<tail-0.4]
    n=len(lines); w=[weight(l) for l in lines]; rate=(tail-lead)/sum(w)
    m=len(cand); INF=1e18
    # pts: 0=start(lead), 1..m candidates, end
    starts=[lead]+[c[1] for c in cand]; ends=[c[0] for c in cand]+[tail]
    best=[[INF]*(m+1) for _ in range(n+1)]; back=[[-1]*(m+1) for _ in range(n+1)]
    best[0][0]=0
    for k in range(1,n+1):
        for j in range(1,m+2) if k==n else range(1,m+1):
            jj=j if j<=m else m+1
            for i in range(0,jj):
                if best[k-1][i]>=INF: continue
                s=starts[i]; e=ends[jj-1]; d=e-s
                if d<=0.25: continue
                exp=w[k-1]*rate
                cost=((d-exp)/max(exp,0.6))**2
                if jj<=m: cost-=1.2*(cand[jj-1][1]-cand[jj-1][0])
                c=best[k-1][i]+cost
                if k==n and jj!=m+1: continue
                if c<best[k][jj if jj<=m else m]+0 if False else c<(best[k][jj] if jj<=m else INF):
                    pass
                key=jj if jj<=m else m
                if k==n:
                    if c<best[k][m] or back[k][m]==-1 and c<INF: best[k][m]=c; back[k][m]=(i,jj)
                elif c<best[k][jj]: best[k][jj]=c; back[k][jj]=(i,jj)
    # backtrack
    segs=[]; k=n; key=m
    while k>0:
        i,jj=back[k][key]; segs.append((starts[i], ends[jj-1])); key=i; k-=1
    return segs[::-1]
def verify(clips, lines):
    parts=[]
    for i,c in enumerate(clips):
        parts.append({"text":f"Clip {i+1}:"}); parts.append({"inline_data":{"mime_type":"audio/wav","data":base64.b64encode(open(c,"rb").read()).decode()}})
    parts.append({"text":'Transcribe every clip exactly, in Bangla script. Return JSON only: {"clips":["transcript of clip 1","..."]}'})
    req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps({"contents":[{"parts":parts}],"generationConfig":{"responseMimeType":"application/json"}}).encode(),
        headers={"x-goog-api-key":os.environ["GEMINI_API_KEY"],"Content-Type":"application/json"})
    r=json.load(urllib.request.urlopen(req,timeout=600)); return json.loads(r["candidates"][0]["content"]["parts"][0]["text"])["clips"]
os.makedirs(f"{OUT}/seg",exist_ok=True)
for gi,g in enumerate(GROUPS):
    if ONLY is not None and gi not in ONLY: continue
    wav=f"{OUT}/chunks/c{gi}.wav"; lines=[l for p in g for l in paras[p]]; D=dur(wav)
    err=subprocess.run(f"ffmpeg -i '{wav}' -af silencedetect=n=-42dB:d=0.1 -f null -",shell=True,capture_output=True,text=True).stderr
    sil=list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)",err)],[float(x) for x in re.findall(r"silence_end: ([\d.]+)",err)]))
    segs=dp(sil,D,lines)
    clips=[]
    for k,(a,b) in enumerate(segs):
        c=f"{OUT}/seg/c{gi}_{k:02d}.wav"
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",wav,"-ss",f"{max(0,a-0.04):.3f}","-to",f"{b+0.06:.3f}",c],check=True); clips.append(c)
    heard=verify(clips,lines)
    rep=[]
    for k,(l,h) in enumerate(zip(lines,heard+[""]*len(lines))):
        r=difflib.SequenceMatcher(None,norm(l),norm(h)).ratio(); rep.append({"k":k,"seg":segs[k],"ratio":round(r,2),"text":l,"heard":h})
    json.dump({"segs":segs,"rep":rep,"sil":sil},open(f"{OUT}/split_c{gi}.json","w"),ensure_ascii=False,indent=1)
    bad=[x for x in rep if x["ratio"]<0.8]
    print(f"chunk {gi}: {len(lines)} lines, bad {len(bad)}",[(x['k'],x['ratio']) for x in bad],flush=True)
