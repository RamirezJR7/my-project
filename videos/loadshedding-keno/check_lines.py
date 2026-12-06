#!/usr/bin/env python3
"""Line check (jr-motion Step 3): transcribe the first ~1.8 s and last ~1.5 s of every line with Gemini, compare with the script.
Usage: check_lines.py voice.wav lines.json [model] [only idx,...]"""
import base64, json, os, re, subprocess, sys, urllib.request, difflib, time
wav, lj = sys.argv[1], sys.argv[2]; MODEL=sys.argv[3] if len(sys.argv)>3 else "gemini-3.8-flash"
ONLY=[int(x) for x in sys.argv[4].split(",")] if len(sys.argv)>4 else None
L=json.load(open(lj))["lines"]; tmp=os.path.dirname(os.path.abspath(lj))+"/chk"; os.makedirs(tmp,exist_ok=True)
def norm(x): return re.sub(r"[^ঀ-৿]","",x)
def clip(a,b,f): subprocess.run(["ffmpeg","-y","-loglevel","error","-i",wav,"-ss",f"{max(0,a):.3f}","-to",f"{b:.3f}","-ar","16000",f],check=True)
def ask(files):
    parts=[]
    for k,f in enumerate(files):
        parts += [{"text":f"Audio {k+1}:"},{"inline_data":{"mime_type":"audio/wav","data":base64.b64encode(open(f,"rb").read()).decode()}}]
    parts.append({"text":f'There are {len(files)} short Bangla audio pieces. Transcribe each one exactly (Bangla script), even if it is only one or two words or cut off. JSON only: {{"t":["audio 1 text", ...]}} with exactly {len(files)} items.'})
    body={"contents":[{"parts":parts}],"generationConfig":{"responseMimeType":"application/json"}}
    for att in range(4):
        try:
            req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",data=json.dumps(body).encode(),
                headers={"x-goog-api-key":os.environ["GEMINI_API_KEY"],"Content-Type":"application/json"})
            r=json.load(urllib.request.urlopen(req,timeout=300)); t=json.loads(r["candidates"][0]["content"]["parts"][0]["text"])["t"]
            if len(t)==len(files): return t
        except Exception as e: print("retry",str(e)[:120],flush=True); time.sleep(15*(att+1))
    return ["?"]*len(files)
idx=[x["i"] for x in L if ONLY is None or x["i"] in ONLY]
out={}
for s in range(0,len(idx),5):
    grp=idx[s:s+5]; files=[]
    for i in grp:
        x=L[i]; a,b=x["start"],x["end"]
        clip(a-0.05,min(b,a+1.8),f"{tmp}/h{i}.wav"); clip(max(a,b-1.5),b+0.1,f"{tmp}/t{i}.wav"); files += [f"{tmp}/h{i}.wav",f"{tmp}/t{i}.wav"]
    t=ask(files)
    for k,i in enumerate(grp):
        txt=norm(L[i]["text"]); h=norm(t[2*k]); tl=norm(t[2*k+1])
        hs=difflib.SequenceMatcher(None,txt[:len(h)+2],h).ratio() if h else 0
        ts=difflib.SequenceMatcher(None,txt[-len(tl)-2:],tl).ratio() if tl else 0
        out[i]={"head":t[2*k],"tail":t[2*k+1],"hs":round(hs,2),"ts":round(ts,2)}
        flag="" if hs>=0.6 and ts>=0.6 else "  <== CHECK"
        print(i,out[i]["hs"],out[i]["ts"],"|",L[i]["text"][:28],"| H:",t[2*k][:24],"| T:",t[2*k+1][:24],flag,flush=True)
json.dump(out,open(lj.replace(".json","_check.json"),"w"),ensure_ascii=False,indent=1)
