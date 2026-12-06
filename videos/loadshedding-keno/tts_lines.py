#!/usr/bin/env python3
"""Gemini TTS per line (voice 'bodi'), trim, then join with 1 s after each line and 2 s between paragraphs.
Out: voice/NNN.wav, voice.wav, lines.json (start/end of every line). Key: GEMINI_API_KEY."""
import base64, json, os, sys, subprocess, urllib.request, urllib.error, time, concurrent.futures as cf
API="https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent"
MODEL=os.environ.get("TTS_MODEL","gemini-3.8-flash-tts"); VOICE=os.environ.get("TTS_VOICE","bodi")
STYLE=("Speak like a real Bangladeshi storyteller talking to a friend, not reading. Conversational Dhaka Bangla, "
       "slightly slow pace, natural rise and fall in pitch, curious tone on questions, excited on surprising facts.")
OUT=sys.argv[1] if len(sys.argv)>1 else "."
paras=[[l.strip() for l in p.split("\n") if l.strip()] for p in open(os.path.join(OUT,"voice_script.txt")).read().split("\n\n") if p.strip()]
os.makedirs(f"{OUT}/voice",exist_ok=True)
def tts(i,line,prev,nxt):
    fn=f"{OUT}/voice/{i:03d}.wav"
    if os.path.exists(fn) and os.path.getsize(fn)>2000: return fn
    prompt=f"{STYLE}\nSay only the following Bangla line, exactly as written, nothing else:\n{line}"
    body={"contents":[{"parts":[{"text":prompt}]}],"generationConfig":{"responseModalities":["AUDIO"],
          "speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":VOICE}}}}}
    for att in range(6):
        try:
            req=urllib.request.Request(API%MODEL,data=json.dumps(body).encode(),headers={"x-goog-api-key":os.environ["GEMINI_API_KEY"],"Content-Type":"application/json"})
            r=json.load(urllib.request.urlopen(req,timeout=300))
            d=[p["inlineData"] for p in r["candidates"][0]["content"]["parts"] if "inlineData" in p][0]
            pcm=base64.b64decode(d["data"]); open(fn+".pcm","wb").write(pcm)
            subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar","24000","-ac","1","-i",fn+".pcm",
              "-af","silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse",
              fn],check=True); os.remove(fn+".pcm")
            ok,heard=check(fn,line)
            if ok: return fn
            print("mismatch",i,att,"|",heard[:120],flush=True); os.rename(fn,fn+f".bad{att}")
        except Exception as e:
            print("retry",i,att,str(e)[:200],flush=True); time.sleep(20*(att+1))
    raise SystemExit(f"line {i} failed")
import difflib,re
def norm(x): return re.sub(r"[^\u0980-\u09FFa-zA-Z]","",x)
def check(fn,line):
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",fn]))
    cps=len(line)/d
    b64=base64.b64encode(open(fn,"rb").read()).decode()
    body={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/wav","data":b64}},{"text":"Transcribe this Bangla audio exactly, in Bangla script. Output only the transcript."}]}]}
    for att in range(4):
        try:
            req=urllib.request.Request(API%"gemini-3.5-flash",data=json.dumps(body).encode(),headers={"x-goog-api-key":os.environ["GEMINI_API_KEY"],"Content-Type":"application/json"})
            r=json.load(urllib.request.urlopen(req,timeout=120)); heard=r["candidates"][0]["content"]["parts"][0]["text"].strip(); break
        except Exception as e: time.sleep(10*(att+1)); heard=""
    ratio=difflib.SequenceMatcher(None,norm(line),norm(heard)).ratio()
    extra=len(norm(heard))>1.25*len(norm(line))+4
    ok = ratio>=0.72 and not extra and 4.5<=cps<=17
    open(fn+".qa","w").write(json.dumps({"ratio":round(ratio,2),"cps":round(cps,1),"heard":heard},ensure_ascii=False))
    return ok, f"r={ratio:.2f} cps={cps:.1f} {heard}"
flat=[(pi,l) for pi,p in enumerate(paras) for l in p]
jobs=[]
with cf.ThreadPoolExecutor(3) as ex:
    for i,(pi,l) in enumerate(flat):
        prev=flat[i-1][1] if i else ""; nxt=flat[i+1][1] if i+1<len(flat) else ""
        jobs.append(ex.submit(tts,i,l,prev,nxt))
    for j in jobs: j.result()
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
t=0.6; info=[]; lst=open(f"{OUT}/voice/list.txt","w")
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t","1","-c:a","pcm_s16le",f"{OUT}/voice/s1.wav"])
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t","2","-c:a","pcm_s16le",f"{OUT}/voice/s2.wav"])
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t","0.6","-c:a","pcm_s16le",f"{OUT}/voice/s0.wav"])
lst.write("file 's0.wav'\n")
for i,(pi,l) in enumerate(flat):
    d=dur(f"{OUT}/voice/{i:03d}.wav"); info.append({"i":i,"para":pi,"start":round(t,3),"end":round(t+d,3),"text":l})
    lst.write(f"file '{i:03d}.wav'\n"); t+=d
    last_in_para = i+1==len(flat) or flat[i+1][0]!=pi
    gap=2 if last_in_para and i+1<len(flat) else 1
    lst.write(f"file 's{gap}.wav'\n"); t+=gap
lst.close()
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{OUT}/voice/list.txt","-c:a","pcm_s16le",f"{OUT}/voice.wav"],check=True)
json.dump(info,open(f"{OUT}/lines.json","w"),ensure_ascii=False,indent=1)
print("total",round(t,1),"s; lines",len(flat))
