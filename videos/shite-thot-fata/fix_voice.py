#!/usr/bin/env python3
"""v2: rebuild voice.wav from the cached Gemini clips without the WAV header / metadata bytes that were heard as noise.
Every clip stays at its v1 position (the v1 clip began with the 44-byte header), so picture and captions keep their timing."""
import array, hashlib, json, sys, wave
sys.path.insert(0, "../../tools"); import gemini_tts as g
def fade(pcm, n=192):  # 8 ms in/out, no click
    x = array.array("h"); x.frombytes(pcm)
    for i in range(n): x[i] = int(x[i] * i / n); x[-1 - i] = int(x[-1 - i] * i / n)
    return x.tobytes()
old = wave.open("voice_v1.wav").readframes(10**9)
out = bytearray(len(old))
for sp in json.load(open("voice.lines.json")):
    prompt = f"### DIRECTOR'S NOTES\nStyle: {g.FULL_STYLE}\n\n### TRANSCRIPT\n{sp['text']}"
    raw = open(".gemini_cache/" + hashlib.md5(f"{g.MODEL}|{g.DEFAULT_VOICE}|{prompt}".encode()).hexdigest() + ".pcm", "rb").read()
    pos = old.find(raw[:4000]); assert pos >= 0 and abs(pos / 48000 - sp["start"]) < 0.02
    a = g.pcm_of(raw); k = pos + raw.find(b"data") + 8
    assert old[k:k + len(a)] == a, "speech must be identical to v1"
    out[k:k + len(a)] = fade(a)
w = wave.open("voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(g.RATE); w.writeframes(bytes(out)); w.close()
print("voice.wav ok", len(out) / 48000)
