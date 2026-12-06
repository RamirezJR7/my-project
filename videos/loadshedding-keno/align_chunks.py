#!/usr/bin/env python3
"""Line timing inside each TTS chunk: Gemini (audio understanding) gives rough line start/end + a content check,
then every boundary snaps to the nearest pause. Writes OUT/align_c{gi}.json. Usage: align_chunks.py OUT [chunks]"""
import base64, json, os, re, sys, subprocess, urllib.request
OUT=sys.argv[1]; ONLY=[int(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else None
paras=[[l.strip() for l in p.split("\n") if l.strip()] for p in open(f"{OUT}/voice_script.txt").read().split("\n\n") if p.strip()]
GROUPS=[[0],[1],[2],[3,4],[5,6],[7,8],[9,10,11]]
def ask(wav,lines):
    num="\n".join(f"{i+1}. {l}" for i,l in enumerate(lines))
    prompt=("This Bangla audio reads the numbered script lines below, in order. For EVERY line give the time in seconds where its first word "
            "starts and where its last word ends. Also say if any word of the script is missing or any extra words are spoken. "
            'Return JSON only: {"lines":[{"n":1,"start":0.0,"end":0.0}],"problems":"none or a short list"}\n\n'+num)
    body={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/wav","data":base64.b64encode(open(wav,"rb").read()).decode()}},{"text":prompt}]}],
          "generationConfig":{"responseMimeType":"application/json"}}
    req=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent",data=json.dumps(body).encode(),
        headers={"x-goog-api-key":os.environ["GEMINI_API_KEY"],"Content-Type":"application/json"})
    r=json.load(urllib.request.urlopen(req,timeout=600)); return json.loads(r["candidates"][0]["content"]["parts"][0]["text"])
for gi,g in enumerate(GROUPS):
    if ONLY is not None and gi not in ONLY: continue
    wav=f"{OUT}/chunks/c{gi}.wav"; lines=[l for p in g for l in paras[p]]
    res=ask(wav,lines)
    err=subprocess.run(f"ffmpeg -i '{wav}' -af silencedetect=n=-42dB:d=0.12 -f null -",shell=True,capture_output=True,text=True).stderr
    sil=list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)",err)],[float(x) for x in re.findall(r"silence_end: ([\d.]+)",err)]))
    res["sil"]=sil; res["text"]=lines
    json.dump(res,open(f"{OUT}/align_c{gi}.json","w"),ensure_ascii=False,indent=1)
    print(gi,len(lines),len(res["lines"]),"|",res.get("problems"),flush=True)
