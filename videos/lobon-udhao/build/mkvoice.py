"""Voice for the short: Gemini Charon, the user's full style. The whole script in ONE request:
one continuous take, no joins. Then: level to -16.5 dB speech RMS, pauses capped at MAXP s (cut inside silence only, 10 ms fades)."""
import sys, os, wave
import numpy as np
sys.path.insert(0, '/home/user/my-project/tools'); import gemini_tts as G
os.makedirs('.gemini_cache', exist_ok=True); pass
MAXP = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6
try: clip, _ = G.synth(open('voice_script.txt', encoding='utf-8').read().strip(), G.DEFAULT_VOICE, '.gemini_cache')
except G.QuotaDay as e: print('QUOTA', e); sys.exit(3)
a = np.frombuffer(clip, np.int16).astype(np.float32); H = 240
f = np.sqrt((a[:len(a) // H * H].reshape(-1, H) ** 2).mean(1)); a *= min(4915 / np.sqrt((f[f > 500] ** 2).mean()), 31500 / abs(a).max())
f = np.sqrt((a[:len(a) // H * H].reshape(-1, H) ** 2).mean(1)); q = f < 160; out = []; pos = 0; i = 0; cuts = 0
fade = np.linspace(1, 0, H, dtype=np.float32)
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        if (j - i) * H / 24000 > MAXP and i > 0 and j < len(q):
            k = int(MAXP * 24000 / 2); s = a[pos:i * H + k].copy(); s[-H:] *= fade; n = j * H - k; a[n:n + H] *= fade[::-1]; out.append(s); pos = n; cuts += 1
        i = j
    else: i += 1
out.append(a[pos:]); v = np.concatenate(out); v[:H] *= fade[::-1]; v[-H:] *= fade
w = wave.open('voice.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(v.astype(np.int16).tobytes()); w.close()
print('raw', len(a) / 24000, 'final', len(v) / 24000, 'long pauses shortened', cuts)
# This take (cache 159af045...) reads the style text aloud for the first 19.5 s, so it was cut there -> 75.31 s:
#   ffmpeg -ss 19.5 -i voice.wav -af afade=t=in:d=0.01 voice_cut.wav
# A new take can differ: transcribe it first, then choose the cut point.
