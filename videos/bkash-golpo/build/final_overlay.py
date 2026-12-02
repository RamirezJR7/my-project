"""video.mp4 + mix.wav -> final MP4 with JR anti-copy overlays: centre logo (13%), moving small watermark (every 10 s), follow card on the last line."""
import os, sys, subprocess, json
sys.path.insert(0, "/home/user/my-project/account-skills/2d-animation")
from engine import render as R
P, OUT = sys.argv[1], sys.argv[2]; OV = os.path.dirname(P) + "/ovl"
R.setup(P); tl = R._G["tl"]; TFC = round(tl.sent_span(105)[0] - 0.15, 2)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{P}/work/video.mp4"], capture_output=True, text=True).stdout)
X = "if(eq({p},0),48,if(eq({p},1),48,560))"; Y = "if(eq({p},0),40,if(eq({p},1),470,34))"
p, q = "mod(floor(t/10),3)", "mod(floor(t/10)+2,3)"; u = "min(mod(t,10),1)"; s = f"({u}*{u}*(3-2*{u}))"
xe = f"{X.format(p=q)}+({X.format(p=p)}-{X.format(p=q)})*{s}"; ye = f"{Y.format(p=q)}+({Y.format(p=p)}-{Y.format(p=q)})*{s}"
fc = (f"[1]format=rgba,colorchannelmixer=aa=0.13[c];[2]format=rgba,colorchannelmixer=aa=0.55[s];"
      f"[3]format=rgba,fade=in:st={TFC}:d=0.4:alpha=1[f];"
      f"[0][c]overlay=(W-w)/2:(H-h)/2:enable='lt(t,{TFC})'[a];"
      f"[a][s]overlay=x='{xe}':y='{ye}':eval=frame:enable='lt(t,{TFC})'[b];"
      f"[b][f]overlay=0:0:enable='gte(t,{TFC})'[v]")
cmd = ["ffmpeg", "-v", "error", "-y", "-i", f"{P}/work/video.mp4", "-loop", "1", "-i", f"{OV}/wm_center.png", "-loop", "1", "-i", f"{OV}/wm_small.png",
       "-loop", "1", "-t", str(dur), "-i", f"{OV}/follow_card.png", "-i", f"{P}/work/mix.wav", "-filter_complex", fc, "-map", "[v]", "-map", "4:a",
       "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT]
print("follow card at", TFC, "of", dur); subprocess.run(cmd, check=True); print("final ->", OUT)
