#!/usr/bin/env python3
"""Gemini TTS in chunks (free tier = ~10 requests/day/model), voice 'bodi'.
Each chunk = whole paragraphs; split into lines at the longest pauses; then rebuild with exactly
1 s after each line and 2 s between paragraphs. Out (in OUT dir): chunks/, lines/NNN.wav, voice.wav, lines.json
Usage: python3 tts_chunks.py OUT [model] [chunk numbers to (re)make, e.g. 0,3]"""
import base64, json, os, sys, subprocess, urllib.request, difflib, re
OUT=sys.argv[1]; MODEL=sys.argv[2] if len(sys.argv)>2 else "gemini-3.8-flash-lite-tts"
ONLY=[int(x) for x in sys.argv[3].split(",")] if len(sys.argv)>3 else None
VOICE="bodi"; KEY=os.environ["GEMINI_API_KEY"]
STYLE=("Speak like a real Bangladeshi storyteller talking to a friend, not reading. Conversational Dhaka Bangla, "
       "slightly slow pace, natural rise and fall in pitch, curious tone on questions, excited on surprising facts. "
       "Pause about 1 second after every line and 2 seconds between paragraphs. Say only the script text below, nothing else.")
paras=[[l.strip() for l in p.split("\n") if l.strip()] for p in open(f"{OUT}/voice_script.txt").read().split("\n\n") if p.strip()]
GROUPS=[[0],[1],[2],[3,4],[5,6],[7,8],[9,10,11]]
assert sorted(sum(GROUPS,[]))==list(range(len(paras))), len(paras)
os.makedirs(f"{OUT}/chunks",exist_ok=True); os.makedirs(f"{OUT}/lines",exist_ok=True)
def post(model,body):
    req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),
        headers={"x-goog-api-key":KEY,"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(req,timeout=600))
def sh(c): return subprocess.run(c,shell=True,check=True,capture_output=True,text=True)
def dur(f): return float(sh(f"ffprobe -v error -show_entries format=duration -of csv=p=0 '{f}'").stdout)
for gi,g in enumerate(GROUPS):
    fn=f"{OUT}/chunks/c{gi}.wav"
    if (ONLY is None and os.path.exists(fn)) or (ONLY is not None and gi not in ONLY): continue
    text="\n\n".join("\n".join(paras[p]) for p in g)
    r=post(MODEL,{"contents":[{"parts":[{"text":STYLE+"\n\n"+text}]}],"generationConfig":{"responseModalities":["AUDIO"],
        "speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":VOICE}}}}})
    pcm=base64.b64decode([p["inlineData"] for p in r["candidates"][0]["content"]["parts"] if "inlineData" in p][0]["data"])
    open(fn+".pcm","wb").write(pcm); sh(f"ffmpeg -y -loglevel error -f s16le -ar 24000 -ac 1 -i '{fn}.pcm' '{fn}'"); os.remove(fn+".pcm")
    print("chunk",gi,round(dur(fn),1),"s",flush=True)
# split every chunk at the (n-1) longest pauses
lines=[]; k=0
for gi,g in enumerate(GROUPS):
    fn=f"{OUT}/chunks/c{gi}.wav"; L=[(p,l) for p in g for l in paras[p]]; n=len(L); D=dur(fn)
    out=sh(f"ffmpeg -i '{fn}' -af silencedetect=n=-42dB:d=0.25 -f null - 2>&1 || true").stdout
    out=subprocess.run(f"ffmpeg -i '{fn}' -af silencedetect=n=-42dB:d=0.25 -f null -",shell=True,capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]; se=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
    sil=[(a,b) for a,b in zip(ss,se)]
    lead=sil[0][1] if sil and sil[0][0]<0.05 else 0.0
    tail=sil[-1][0] if sil and abs(sil[-1][1]-D)<0.05 else D
    inner=[s for s in sil if s[0]>lead+0.3 and s[1]<tail-0.3]
    if len(inner)<n-1: print("!! chunk",gi,"pauses",len(inner),"< needed",n-1); sys.exit(2)
    cut=sorted(sorted(inner,key=lambda s:s[1]-s[0],reverse=True)[:n-1])
    bounds=[lead]+[x for a,b in cut for x in (a,b)]+[tail]
    segs=[(bounds[2*i],bounds[2*i+1]) for i in range(n)]
    # sanity: char share vs time share
    ch=[len(l) for _,l in L]; tt=[b-a for a,b in segs]
    for (p,l),(a,b),c in zip(L,segs,ch):
        f=f"{OUT}/lines/{k:03d}.wav"
        sh(f"ffmpeg -y -loglevel error -i '{fn}' -ss {a-0.04:.3f} -to {b+0.06:.3f} -af afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse '{f}'")
        lines.append({"i":k,"para":p,"chunk":gi,"dur":round(b-a+0.1,3),"cps":round(c/(b-a),1),"text":l}); k+=1
    print("chunk",gi,"cps",[round(c/t,1) for c,t in zip(ch,tt)],flush=True)
# rebuild with exact gaps
sh(f"ffmpeg -y -loglevel error -f lavfi -i anullsrc=r=24000:cl=mono -t 1 -c:a pcm_s16le '{OUT}/lines/s1.wav'")
sh(f"ffmpeg -y -loglevel error -f lavfi -i anullsrc=r=24000:cl=mono -t 2 -c:a pcm_s16le '{OUT}/lines/s2.wav'")
sh(f"ffmpeg -y -loglevel error -f lavfi -i anullsrc=r=24000:cl=mono -t 0.5 -c:a pcm_s16le '{OUT}/lines/s0.wav'")
t=0.5; lst=["file 's0.wav'"]
for j,x in enumerate(lines):
    d=dur(f"{OUT}/lines/{x['i']:03d}.wav"); x["start"]=round(t,3); x["end"]=round(t+d,3); t+=d; lst.append(f"file '{x['i']:03d}.wav'")
    gap=2 if j+1<len(lines) and lines[j+1]["para"]!=x["para"] else 1; lst.append(f"file 's{gap}.wav'"); t+=gap
open(f"{OUT}/lines/list.txt","w").write("\n".join(lst)+"\n")
sh(f"ffmpeg -y -loglevel error -f concat -safe 0 -i '{OUT}/lines/list.txt' -c:a pcm_s16le '{OUT}/voice.wav'")
json.dump(lines,open(f"{OUT}/lines.json","w"),ensure_ascii=False,indent=1); print("TOTAL",round(t,1))
