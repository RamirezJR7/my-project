"""Remove the loud ~0.16 s artifact Gemini TTS appends to every clip (positive DC buzz after a short silence),
then 10 ms fades at clip edges. Timing unchanged: the burst is replaced by silence of the same length.
usage: python3 tools/gemini_clean_voice.py voice.wav voice.lines.json out.wav"""
import sys, json, wave, numpy as np
src, lj, out = sys.argv[1:4]
w = wave.open(src); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
L = json.load(open(lj)); n = 0
for l in L:
    e = min(len(x), int(round(l['end'] * sr))); s0 = int(round(l['start'] * sr))
    while e < len(x) and e < int(round(l['end'] * sr)) + int(0.008 * sr) and x[e] != 0: e += 1   # times are rounded to 10 ms
    # the artifact: the last ~0.16 s, loud with a positive DC offset, after >=20 ms of silence
    ms = sr // 1000
    for c in range(e - 185 * ms, e - 100 * ms, ms):
        gap = x[c - 20 * ms:c]
        if np.abs(gap).max() < 600 and x[c:e].mean() > 1500:
            x[c:e] = 0; n += 1; e = c; break
    f = int(0.010 * sr)
    x[e - f:e] *= np.linspace(1, 0, f); a0 = max(0, s0 - int(0.006 * sr)); x[a0:a0 + 2 * f] *= np.linspace(0, 1, 2 * f)
with wave.open(out, 'wb') as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.clip(x, -32768, 32767).astype(np.int16).tobytes())
print('removed bursts:', n, 'of', len(L))
