#!/usr/bin/env python3
"""shite-thot-fata: synth SFX (whoosh/pop/tick/crack), soft original background music (synth pad + gentle piano), SFX track, and the final audio mix.
Voice -16 LUFS, music ~-31 LUFS with ducking under the voice. Output: mix.wav"""
import json, os, subprocess
import numpy as np, soundfile as sf

BASE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
TOTAL = json.load(open(os.path.join(BASE, "words.json")))["total"]
N = int((TOTAL + 0.2) * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(7)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
# C major, soft: Cmaj7, Am7, Fmaj7, G(add9) - 4 s each
chords = [[48, 55, 59, 64], [45, 52, 55, 60], [41, 48, 52, 57], [43, 50, 55, 62]]
pad = np.zeros(N)
CH = 4.0
for k in range(int(TOTAL / CH) + 1):
    c = chords[k % 4]; st = int(k * CH * SR); ln = int((CH + 1.5) * SR)
    seg = np.arange(ln) / SR
    env = np.minimum(seg / 1.2, 1) * np.clip((CH + 1.5 - seg) / 1.5, 0, 1)
    tone = sum(np.sin(2 * np.pi * hz(m) * seg) + 0.5 * np.sin(2 * np.pi * hz(m) * 1.003 * seg + 1.0) +
               0.15 * np.sin(2 * np.pi * hz(m + 12) * seg) for m in c)
    e = min(N, st + ln); pad[st:e] += (tone * env)[: e - st]
# gentle piano arpeggio, one note per beat
pia = np.zeros(N)
for b in range(int(TOTAL) + 1):
    c = chords[int(b / CH) % 4]; m = [c[1] + 12, c[2] + 12, c[3] + 12, c[2] + 12][b % 4]
    st = int(b * SR); ln = int(2.5 * SR); seg = np.arange(ln) / SR
    env = np.exp(-seg * 2.2) * np.minimum(seg / 0.01, 1)
    note = (np.sin(2 * np.pi * hz(m) * seg) + 0.3 * np.sin(4 * np.pi * hz(m) * seg) + 0.1 * np.sin(6 * np.pi * hz(m) * seg)) * env
    e = min(N, st + ln); pia[st:e] += note[: e - st]
music = pad / np.abs(pad).max() * 0.6 + pia / np.abs(pia).max() * 0.35
# simple one-pole lowpass for warmth
from scipy.signal import butter, lfilter
b_, a_ = butter(2, 2500 / (SR / 2)); music = lfilter(b_, a_, music)
fade = np.ones(N); fl = int(1.5 * SR); fade[:int(0.8 * SR)] = np.linspace(0, 1, int(0.8 * SR)); fade[-fl:] = np.linspace(1, 0, fl)
music *= fade
music = np.stack([music, np.roll(music, 240)], 1)
sf.write(os.path.join(BASE, "music.wav"), (music / np.abs(music).max() * 0.5).astype(np.float32), SR)


# --- synth SFX (original, generated here) ---
def _sfx():
    d = {}
    n = int(0.45 * SR); tt = np.arange(n) / SR
    noise = rng.standard_normal(n)
    from scipy.signal import butter as _b, lfilter as _l
    lo = _l(*_b(2, 1800 / (SR / 2)), noise); env = np.sin(np.pi * tt / tt[-1]) ** 2
    d["whoosh"] = lo * env / np.abs(lo).max() * 0.5
    n = int(0.12 * SR); tt = np.arange(n) / SR
    d["pop"] = np.sin(2 * np.pi * (900 - 4000 * tt) * tt) * np.exp(-tt * 40) * 0.6
    n = int(0.05 * SR); tt = np.arange(n) / SR
    d["tick"] = np.sin(2 * np.pi * 2500 * tt) * np.exp(-tt * 120) * 0.6
    n = int(0.35 * SR); tt = np.arange(n) / SR
    cr = rng.standard_normal(n) * np.exp(-tt * 14)
    for k in (0.0, 0.05, 0.11): cr[int(k * SR):int(k * SR) + 300] *= 3
    d["crack"] = _l(*_b(2, [400 / (SR / 2), 5000 / (SR / 2)], btype="band"), cr); d["crack"] /= np.abs(d["crack"]).max() / 0.7
    return d
SFXD = _sfx()

# SFX track
sfx = np.zeros((N, 2))
for name, at, vol in json.load(open(os.path.join(BASE, "sfx.json"))):
    x = np.repeat(SFXD[name][:, None], 2, 1)
    s = int(max(at, 0) * SR); e = min(N, s + len(x)); sfx[s:e] += x[: e - s] * vol
sf.write(os.path.join(BASE, "sfx.wav"), sfx.astype(np.float32), SR)

def run(c): subprocess.run(c, check=True, cwd=BASE)
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", "voice.wav", "-ar", str(SR), "-ac", "2",
     "-af", "loudnorm=I=-16:TP=-2:LRA=11", "voice_n.wav"])
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", "music.wav", "-af", "loudnorm=I=-31:TP=-9:LRA=7", "-ar", str(SR), "music_n.wav"])
fc = ("[1:a]asplit=2[sc][vo];"
      "[0:a][sc]sidechaincompress=threshold=0.03:ratio=4:attack=80:release=600:makeup=1[md];"
      "[2:a]volume=0.55[fx];"
      "[vo][md][fx]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.89[out]")
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", "music_n.wav", "-i", "voice_n.wav", "-i", "sfx.wav",
     "-filter_complex", fc, "-map", "[out]", "-ar", str(SR), "mix.wav"])
print("mix.wav ok")
