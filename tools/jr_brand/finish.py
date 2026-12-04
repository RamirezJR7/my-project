"""Final JR mux for a 2D Animation long video (16:9):
video.mp4 + mix.wav -> MP4 with the JR anti-copy layer:
  - centre JR logo, small (~12 % width) and very light (7 %), whole video
  - small JR watermark (55 %) fixed top-left: intro animation at the start (spins in, settles) and 3 short TV-style idents
    (~25/50/75 %), still in between (user, 2026-12-04; it used to jump to new spots 3-5 times)
  - subscribe card (bottom-right, 4 s) at the given times (default ~30 % and ~65 % of the video): animated
    (subscribe_anim.mov from anim_cards.py: pops in, cursor clicks, bell rings, slides out); PNG slide-in as fallback
  - follow card from the start of the last line(s) to the end: animated (follow_anim.mp4), PNG fade-in as fallback
Usage: python3 tools/jr_brand/finish.py <project P> <overlay dir> <out.mp4> [--follow-sentence N] [--subscribe 95,240] [--png-cards]
(make_overlays.py first; it saves question.txt, and finish.py then builds the animated cards with tools/jr_brand/anim_cards.py)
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
# corner watermark (user rule, 2026-12-04): fixed top-left; an intro at the start (spins in, settles) and 3 TV-style idents
# (~25 %, 50 %, 75 %); still in between. Old still-only look: --png-cards.
xe = "48"; ye = "40"
if os.path.exists(f"{OV}/question.txt") and "--png-cards" not in sys.argv:  # animated cards, end card as long as the tail
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "anim_cards.py"), OV,
                    open(f"{OV}/question.txt").read(), f"{dur - TFC + 0.5:.2f}"], check=True)
SUBA = os.path.exists(f"{OV}/subscribe_anim.mov") and "--png-cards" not in sys.argv; FOLA = os.path.exists(f"{OV}/follow_anim.mp4") and "--png-cards" not in sys.argv
WMA = os.path.exists(f"{OV}/wm_intro.mov") and "--png-cards" not in sys.argv
WIN = ([(0.0, 2.4)] + [(round(dur * f, 2), 1.8) for f in (.25, .5, .75) if dur * f + 2 < TFC]) if WMA else []
still_on = f"lt(t,{TFC})" + "".join(f"*not(between(t,{a},{a + d}))" for a, d in WIN)
fc = (f"[1]format=rgba,colorchannelmixer=aa=0.07[c];[2]format=rgba,colorchannelmixer=aa=0.55[s];"
      + (f"[3]setpts=PTS-STARTPTS+{TFC}/TB[f];" if FOLA else f"[3]format=rgba,fade=in:st={TFC}:d=0.4:alpha=1[f];")
      + f"[0][c]overlay=(W-w)/2:(H-h)/2:enable='lt(t,{TFC})'[a];[a][s]overlay=x='{xe}':y='{ye}':enable='{still_on}'[b]")
last = "b"
if WMA:
    fc += f";[6]setpts=PTS-STARTPTS,format=rgba,colorchannelmixer=aa=1[wi];[b][wi]overlay=0:0:eof_action=pass:enable='lt(t,2.4)'[b0]"
    idents = WIN[1:]
    if idents: fc += f";[7]split={len(idents)}" + "".join(f"[wd{k}]" for k in range(len(idents)))
    last = "b0"
    for k, (a, d) in enumerate(idents):
        fc += f";[wd{k}]setpts=PTS-STARTPTS+{a}/TB[we{k}];[{last}][we{k}]overlay=0:0:eof_action=pass:enable='between(t,{a},{a + d})'[bw{k}]"; last = f"bw{k}"
if SUBA and subs: fc += f";[4]split={len(subs)}" + "".join(f"[sa{k}]" for k in range(len(subs)))
for k, t0 in enumerate(subs):
    if SUBA:  # animated clip, placed bottom-right
        fc += f";[sa{k}]setpts=PTS-STARTPTS+{t0}/TB[sb{k}];[{last}][sb{k}]overlay=x=W-w-20:y=H-h-20:eof_action=pass:enable='between(t,{t0},{t0 + 4})'[u{k}]"
    else:  # slide in from the right over 0.35 s, hold, slide out
        sx = f"W-w-40+if(lt(t,{t0}+0.35),(1-(t-{t0})/0.35)*(w+60),if(gt(t,{t0}+3.65),((t-{t0}-3.65)/0.35)*(w+60),0))"
        fc += f";[{last}][4]overlay=x='{sx}':y=H-h-50:eval=frame:enable='between(t,{t0},{t0 + 4})'[u{k}]"
    last = f"u{k}"
fc += f";[{last}][f]overlay=0:0:eof_action=repeat:enable='gte(t,{TFC})'[v]"
fol_in = ["-i", f"{OV}/follow_anim.mp4"] if FOLA else ["-loop", "1", "-t", str(dur), "-i", f"{OV}/follow_card.png"]
sub_in = ["-i", f"{OV}/subscribe_anim.mov"] if SUBA else ["-loop", "1", "-i", f"{OV}/subscribe_card.png"]
cmd = ["ffmpeg", "-v", "error", "-y", "-i", f"{P}/work/video.mp4", "-loop", "1", "-i", f"{OV}/wm_center_v2.png", "-loop", "1", "-i", f"{OV}/wm_small.png",
       *fol_in, *sub_in, "-i", f"{P}/work/mix.wav", *(["-i", f"{OV}/wm_intro.mov", "-i", f"{OV}/wm_ident.mov"] if WMA else []),
       "-filter_complex", fc, "-map", "[v]", "-map", "5:a", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT]
print(f"follow card at {TFC}s ({'animated' if FOLA else 'png'}), subscribe at {subs} ({'animated' if SUBA else 'png'}), of {dur:.1f}s"); subprocess.run(cmd, check=True); print("final ->", OUT)
