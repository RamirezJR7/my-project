"""mix.py voice music.wav sfx.wav -> mix_raw.wav
Music = 50 % of the voice's gated RMS (-6 dB). SFX = 50 % gated RMS, peaks capped at 0.7x voice peak.
No ducking, no compression: the voice is untouched."""
import sys, subprocess, wave, numpy as np
SR = 48000
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def grms(x, gate_db=-40):
    w = int(0.05 * SR); n = len(x) // w
    r = np.sqrt((x[: n * w].reshape(n, w) ** 2).mean(1) + 1e-12)
    keep = r[20 * np.log10(r) > 20 * np.log10(r.max()) + gate_db]
    return np.sqrt((keep ** 2).mean())
db = lambda a: 20 * np.log10(a)
v, m, s = (load(p) for p in sys.argv[1:4])
N = len(v); m = np.pad(m, (0, max(0, N - len(m))))[:N]; s = np.pad(s, (0, max(0, N - len(s))))[:N]
rv = grms(v)
m *= 0.5 * rv / grms(m)
gs = 0.5 * rv / grms(s); s *= gs
pk = 0.7 * np.abs(v).max()
if np.abs(s).max() > pk: s *= pk / np.abs(s).max()
print(f"voice gated RMS {db(rv):.1f} dBFS | music {db(grms(m)) - db(rv):+.1f} dB vs voice | sfx {db(grms(s)) - db(rv):+.1f} dB vs voice, peak {db(np.abs(s).max()) - db(np.abs(v).max()):+.1f} dB vs voice peak")
mix = (v + m + s).astype(np.float32)
with wave.open("mix_raw.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(4 // 2); w.setframerate(SR)
    g = 0.98 / max(1.0, np.abs(mix).max())  # one linear gain only if it would clip
    w.writeframes((mix * g * 32767).astype(np.int16).tobytes())
print("mix_raw.wav", len(mix) / SR, "s, safety gain", round(g, 3))
