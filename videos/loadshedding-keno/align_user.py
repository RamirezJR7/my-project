#!/usr/bin/env python3
"""Line timing for an uploaded voice: DP over pauses (expected length from characters, strong preference for long pauses).
Usage: align_user.py voice.wav voice_script.txt out.json"""
import json, re, subprocess, sys
wav, scr, out = sys.argv[1:4]
paras=[[l.strip() for l in p.split("\n") if l.strip()] for p in open(scr).read().split("\n\n") if p.strip()]
lines=[(pi,l) for pi,p in enumerate(paras) for l in p]
D=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",wav]))
err=subprocess.run(["ffmpeg","-i",wav,"-af","silencedetect=n=-40dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
sil=list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)",err)],[float(x) for x in re.findall(r"silence_end: ([\d.]+)",err)]))
lead=sil[0][1] if sil and sil[0][0]<0.05 else 0.0
tail=sil[-1][0] if sil and abs(sil[-1][1]-D)<0.08 else D
cand=[s for s in sil if s[0]>lead+0.5 and s[1]<tail-0.5]
def norm(x): return re.sub(r"[^ঀ-৿]","",x)
w=[len(norm(l))+5*len(re.findall(r"[,।!?:]",l[:-1])) for _,l in lines]
n=len(lines); m=len(cand)
inner=sum(b-a for a,b in cand)
rate=(tail-lead-inner*0.85)/sum(w)
starts=[lead]+[c[1] for c in cand]; ends=[c[0] for c in cand]+[tail]
INF=float("inf"); best=[[INF]*(m+2) for _ in range(n+1)]; back=[[None]*(m+2) for _ in range(n+1)]
best[0][0]=0
for k in range(1,n+1):
    rng=[m+1] if k==n else range(1,m+1)
    for j in rng:
        for i in range(0,j):
            if best[k-1][i]==INF: continue
            d=ends[j-1]-starts[i]; e=w[k-1]*rate
            if d<0.3: continue
            if d>3.5*e+2: continue
            cost=((d-e)/max(e,1.0))**2*2.0
            if j<=m:
                p=cand[j-1][1]-cand[j-1][0]; cost-=4.0*min(p,1.6)
                # pauses skipped inside the line cost a bit (long inner pauses are unlikely)
            c=best[k-1][i]+cost
            # inner pauses inside this line
            ins=sum(max(0,(cand[q][1]-cand[q][0])-0.55) for q in range(i,j-1)) if j-1>i else 0
            c+=3.0*ins
            if c<best[k][j]: best[k][j]=c; back[k][j]=i
segs=[]; k=n; j=m+1
while k>0:
    i=back[k][j]; segs.append((starts[i],ends[j-1])); j=i; k-=1
segs=segs[::-1]
res=[{"i":idx,"para":pi,"text":l,"start":round(a,3),"end":round(b,3),"cps":round(len(norm(l))/(b-a),1)} for idx,((pi,l),(a,b)) in enumerate(zip(lines,segs))]
json.dump({"total":D,"lines":res},open(out,"w"),ensure_ascii=False,indent=1)
cps=[r["cps"] for r in res]; print("lines",len(res),"cps min/max",min(cps),max(cps))
for r in res:
    if r["cps"]<6 or r["cps"]>16: print("check",r["i"],r["cps"],r["start"],r["end"],r["text"][:30])
