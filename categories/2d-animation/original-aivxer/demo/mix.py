"""Audio: Bangla narration + soft original music (aivxer synth kit) + SFX, ducked, -> mix.wav (48 kHz)."""
import os, sys, numpy as np, soundfile as sf
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import audiolib as A
from demo import CUE, SHOT, L, END, FLASH

SR = A.SR; N = int(SR * (END + 0.5))
voice = np.zeros((N, 2)); vmono = np.zeros(N)
for k, t in CUE.items():
    s, sr = sf.read(f"{HERE}/audio/{k}.wav"); d = A.voice_chain(s, sr, True)
    wet = np.stack([fftconvolve(d, A.IRN[:, ch])[:len(d) + 8000] for ch in (0, 1)], 1)
    dry = np.zeros_like(wet); A.place(dry, d, 0, 1.0, 0.0)
    A.place(voice, dry + wet * 0.05, t)
    i = int(t * SR); vmono[i:i + len(d)] += d[:max(0, N - i)]

# ---------------- music: soft, same original progression (A minor), muted under the black card
hz = A.hz; bpm = 100; beat = 60 / bpm; e8 = beat / 2; bar = 4 * beat
music = np.zeros((N + SR * 2, 2))
prog = [(45, [57, 60, 64]), (41, [53, 57, 60]), (38, [50, 53, 57]), (40, [52, 56, 59])]
walk = [[0, 3, 7, 3], [0, 4, 7, 4], [0, 3, 7, 10], [0, 4, 7, 11]]
motifs = [[76, None, 75, 76, None, 72, None, None], [None, 69, None, 72, 71, None, 69, None], [77, None, 76, 74, None, 72, None, 74], [None, 71, 72, None, 76, None, 80, None]]
card0, card1 = SHOT["card"]; t = 0.0; bi = 0
while t < END:
    root, ch = prog[bi % 4]
    if not (t + bar * .5 > card0 and t < card1 - .1):
        A.place(music, A.accordion([hz(n) for n in ch], bar * .98, 0.05), t, 1.0, -0.2)
        for i, off in enumerate(walk[bi % 4]): A.place(music, A.bass(hz(root + off), beat * .95, .5), t + i * beat, 1.0, 0.0)
        for i in (1, 3): A.place(music, A.pluck(hz(ch[0] + 12), .2, .16) + A.pluck(hz(ch[1] + 12), .2, .16) + A.pluck(hz(ch[2] + 12), .2, .16), t + i * beat, 1.0, 0.25)
        for i, n in enumerate(motifs[bi % 4]):
            if n: A.place(music, A.vibes(hz(n), .8, .13), t + i * e8, 1.0, -0.3 + .08 * i)
        for i in range(8): A.place(music, A.brush(.05 if i % 2 == 0 else .03), t + i * e8, 1.0, 0.3)
    t += bar; bi += 1
music = music[:N]; tt = np.arange(N) / SR
g = np.ones(N); g[(tt > card0 - .05) & (tt < card1)] = 0.0; g = A.lp(g, 10, 1)
music *= g[:, None]; music *= np.minimum(1, tt / .4)[:, None]
music *= np.where(tt > FLASH, np.clip(1 - (tt - FLASH) / .08, 0, 1), 1)[:, None]
for n, pan in ((45, 0), (57, -.3), (64, .3), (68, .1), (72, -.1)): A.place(music, A.vibes(hz(n), 1.8, .2) + A.pluck(hz(n), 1.8, .18, 4), FLASH, 1.0, pan)
music *= np.minimum(1, np.clip((END + .3 - tt) / 1.2, 0, 1))[:, None]

# ---------------- SFX on every visible action
sfx = np.zeros((N, 2)); P = lambda x, t, g=.6, pan=0.0: A.place(sfx, x, t, g, pan)
for nm in ("prices", "table", "polaroid"): P(A.whoosh(.5), SHOT[nm][0] - .3, .45)
s0 = SHOT["street"][0]
for i in range(5): P(A.step(), s0 + .15 + i * .29, .5, -.5 + i * .15)
P(A.popfx(), CUE["n1"] + 3.15, .7, .3)
P(A.paper(), SHOT["prices"][0] + .05, .8, -.3); P(A.popfx(380), SHOT["prices"][0] + .45, .6, .2)
P(A.popfx(), CUE["n2"], .6)
for i in range(40): P(A.tick(), CUE["n2"] + .25 + i * .06, .45, .2)
P(A.thud(), CUE["n3"] + .2, .9, -.3); P(A.thud(), CUE["n3"] + .75, .9, .3)
for k_, pan in ((1.4, -.4), (1.75, .4), (2.6, 0)): P(A.popfx(360), CUE["n3"] + k_, .6, pan)
P(A.popfx(), CUE["n4"] + 1.6, .7, .3); P(A.ding(), CUE["n4"] + 2.2, .6, -.1)
P(A.boom(), card0, .8)
P(A.popfx(300), CUE["n6"] + 1.0, .5, .3)
for i in range(6): P(A.step(), CUE["n7"] - .1 + i * .27, .45, -.6 + i * .1)
P(A.popfx(), CUE["n7"] + 1.5, .6, -.3)
P(A.paper(), SHOT["table"][0] + .08, .8, -.4); P(A.paper(), CUE["n8"] + .9, .7, .4)
P(A.thud(True), CUE["n8"] + 1.5, 1.0); P(A.scribble(.5), CUE["n9"] + 1.6, .7, -.1); P(A.popfx(), CUE["n9"] + 2.1, .6, .3)
P(A.shutter(), FLASH, 1.0); P(A.scribble(.45), FLASH + .55, .7, -.2)
sfx += (A.lp(A.rng.standard_normal(N), 400) * 0.004)[:, None]

env = A.lp(np.abs(vmono), 5, 1); env /= env.max() + 1e-9
duck = (1 - 0.65 * np.clip(env * 3.2, 0, 1))[:, None]
mix = voice * 1.0 + music * 0.22 * duck + sfx * 0.5
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
sf.write(f"{HERE}/mix_raw.wav", mix.astype(np.float32), SR); print("mix", round(N / SR, 2))
