#!/usr/bin/env python3
"""Original soft music (pad + gentle piano, synthesized), SFX (synthesized) and the final mix.
Voice -16 LUFS untouched in timing; music ~-31 LUFS, ducked under the voice; SFX quiet.
Usage: python3 mix.py <voice.wav> <sfx.json> <outdir>  -> outdir/mix.wav"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, lfilter
VOICE, SFXJ, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
SR = 48000; rng = np.random.default_rng(11)
TOTAL = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VOICE]))
N = int((TOTAL + 0.3) * SR); t = np.arange(N) / SR
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
# --- music: Am7 - Fmaj7 - Cmaj7 - G6, 5 s each, soft pad + sparse piano
chords = [[45, 52, 55, 60], [41, 48, 52, 57], [48, 55, 59, 64], [43, 50, 55, 59]]
CH = 5.0; pad = np.zeros(N); pia = np.zeros(N)
for k in range(int(TOTAL / CH) + 1):
    c = chords[k % 4]; st = int(k * CH * SR); ln = int((CH + 2) * SR); seg = np.arange(ln) / SR
    env = np.minimum(seg / 1.5, 1) * np.clip((CH + 2 - seg) / 2, 0, 1)
    tone = sum(np.sin(2 * np.pi * hz(m) * seg) + 0.4 * np.sin(2 * np.pi * hz(m) * 1.004 * seg + 1) for m in c)
    e = min(N, st + ln); pad[st:e] += (tone * env)[: e - st]
for b in range(int(TOTAL / 1.25) + 1):
    if b % 4 == 3: continue
    c = chords[int(b * 1.25 / CH) % 4]; m = [c[2] + 12, c[3] + 12, c[1] + 12][b % 3]
    st = int(b * 1.25 * SR); ln = int(2.5 * SR); seg = np.arange(ln) / SR
    note = (np.sin(2 * np.pi * hz(m) * seg) + 0.25 * np.sin(4 * np.pi * hz(m) * seg)) * np.exp(-seg * 2.4) * np.minimum(seg / 0.01, 1)
    e = min(N, st + ln); pia[st:e] += note[: e - st]
music = lp(pad / np.abs(pad).max() * 0.6 + pia / np.abs(pia).max() * 0.3, 2200)
fade = np.ones(N); fade[: int(1.5 * SR)] = np.linspace(0, 1, int(1.5 * SR)); fade[-int(3 * SR):] = np.linspace(1, 0, int(3 * SR))
music *= fade; music = np.stack([music, np.roll(music, 300)], 1)
sf.write(f"{OUT}/music.wav", (music / np.abs(music).max() * 0.5).astype(np.float32), SR)
# --- sfx
def noise(d): return rng.standard_normal(int(d * SR))
def env_t(d): return np.arange(int(d * SR)) / SR
def whoosh(d=0.5): tt = env_t(d); return lp(noise(d), 1800) * np.sin(np.pi * tt / d) ** 2 * 0.5
def click(): tt = env_t(0.08); return hp(noise(0.08), 2000) * np.exp(-tt * 80)
def stamp(): tt = env_t(0.4); return lp(noise(0.4), 500) * np.exp(-tt * 14) * 1.2 + np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 10)
def tick(): tt = env_t(0.05); return np.sin(2 * np.pi * 2500 * tt) * np.exp(-tt * 120) * 0.6
def boom(): tt = env_t(1.2); return lp(noise(1.2), 300) * np.exp(-tt * 3) * 1.4
def zap(): tt = env_t(0.5); return hp(noise(0.5), 3000) * (np.sin(2 * np.pi * 30 * tt) > 0) * np.exp(-tt * 6) * 0.8
GEN = {"whoosh": whoosh, "click": click, "stamp": stamp, "tick": tick, "boom": boom, "zap": zap}
sfx = np.zeros(N)
for name, at, vol in json.load(open(SFXJ)):
    x = GEN[name](); x = x / (np.abs(x).max() + 1e-9) * vol * 0.5
    s = int(max(at, 0) * SR); e = min(N, s + len(x)); sfx[s:e] += x[: e - s]
sf.write(f"{OUT}/sfx.wav", np.stack([sfx, sfx], 1).astype(np.float32), SR)
def run(c): subprocess.run(c, check=True)
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", VOICE, "-ar", str(SR), "-ac", "2", "-af", "loudnorm=I=-16:TP=-2:LRA=11", f"{OUT}/voice_n.wav"])
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", f"{OUT}/music.wav", "-af", "loudnorm=I=-31:TP=-9:LRA=7", "-ar", str(SR), f"{OUT}/music_n.wav"])
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", f"{OUT}/sfx.wav", "-af", "volume=-14dB", f"{OUT}/sfx_n.wav"])
fc = ("[1:a]asplit=2[sc][vo];[0:a][sc]sidechaincompress=threshold=0.03:ratio=4:attack=80:release=600:makeup=1[md];"
      "[vo][md][2:a]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.89[out]")
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", f"{OUT}/music_n.wav", "-i", f"{OUT}/voice_n.wav", "-i", f"{OUT}/sfx_n.wav",
     "-filter_complex", fc, "-map", "[out]", "-ar", str(SR), f"{OUT}/mix.wav"])
print("mix ok", TOTAL)
