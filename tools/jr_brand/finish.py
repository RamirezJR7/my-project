"""Final JR mux for a 2D Animation long video (16:9):
video.mp4 + mix.wav -> MP4 with the JR anti-copy layer:
  - centre JR logo, small (~19 % width) and very light (7 %), whole video
  - small JR watermark (55 %) that glides to a new spot every 10 s (top-left -> mid-left -> top)
  - subscribe card (bottom-right, 4 s, slides in) at the given times (default ~30 % and ~65 % of the video)
  - follow card from the start of the last line(s) to the end
Usage: python3 tools/jr_brand/finish.py <project P> <overlay dir> <out.mp4> [--follow-sentence N] [--subscribe 95,240]
"""
import os, sys, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "account-skills", "2d-animation"))
from engine import render as R
def arg(n, d=None): return sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
P, OV, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
R.setup(P); tl = R._G["tl"]; nS = len(tl.S)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{P}/work/video.mp4"], capture_output=True, text=True).stdout)
fs = int(arg("--follow-sentence", nS - 2)); TFC = round(tl.sent_span(fs)[0] - 0.15, 2)
subs = [float(x) for x in arg("--subscribe", f"{dur * .3:.1f},{dur * .65:.1f}").split(",") if x] if dur >= 180 else []
X = "if(eq({p},0),48,if(eq({p},1),48,560))"; Y = "if(eq({p},0),40,if(eq({p},1),470,34))"
p, q = "mod(floor(t/10),3)", "mod(floor(t/10)+2,3)"; u = "min(mod(t,10),1)"; s = f"({u}*{u}*(3-2*{u}))"
xe = f"{X.format(p=q)}+({X.format(p=p)}-{X.format(p=q)})*{s}"; ye = f"{Y.format(p=q)}+({Y.format(p=p)}-{Y.format(p=q)})*{s}"
fc = (f"[1]format=rgba,colorchannelmixer=aa=0.07[c];[2]format=rgba,colorchannelmixer=aa=0.55[s];[3]format=rgba,fade=in:st={TFC}:d=0.4:alpha=1[f];"
      f"[0][c]overlay=(W-w)/2:(H-h)/2:enable='lt(t,{TFC})'[a];[a][s]overlay=x='{xe}':y='{ye}':eval=frame:enable='lt(t,{TFC})'[b]")
last = "b"
for k, t0 in enumerate(subs):  # slide in from the right over 0.35 s, hold, slide out
    sx = f"W-w-40+if(lt(t,{t0}+0.35),(1-(t-{t0})/0.35)*(w+60),if(gt(t,{t0}+3.65),((t-{t0}-3.65)/0.35)*(w+60),0))"
    fc += f";[{last}][4]overlay=x='{sx}':y=H-h-50:eval=frame:enable='between(t,{t0},{t0 + 4})'[u{k}]"; last = f"u{k}"
fc += f";[{last}][f]overlay=0:0:enable='gte(t,{TFC})'[v]"
cmd = ["ffmpeg", "-v", "error", "-y", "-i", f"{P}/work/video.mp4", "-loop", "1", "-i", f"{OV}/wm_center_v2.png", "-loop", "1", "-i", f"{OV}/wm_small.png",
       "-loop", "1", "-t", str(dur), "-i", f"{OV}/follow_card.png", "-loop", "1", "-i", f"{OV}/subscribe_card.png", "-i", f"{P}/work/mix.wav",
       "-filter_complex", fc, "-map", "[v]", "-map", "5:a", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT]
print(f"follow card at {TFC}s, subscribe at {subs}, of {dur:.1f}s"); subprocess.run(cmd, check=True); print("final ->", OUT)
