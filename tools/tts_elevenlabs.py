#!/usr/bin/env python3
"""ElevenLabs text-to-speech without the Claude connector (for any AI or person with an API key).

usage:
  export ELEVENLABS_API_KEY=...            # from elevenlabs.io → Profile → API keys (never commit it)
  python3 tools/tts_elevenlabs.py voice_script.txt voice.mp3 [--voice <voice_id>] [--model eleven_multilingual_v2]
          [--speed 1.0] [--stability 0.5] [--timestamps words.json]

- Default voice: Tazim (Bangla, the channel default, yBrGXLW1RaXDUjUf3kQi). Other voices: see jr-motion's voice table.
- --timestamps also saves ElevenLabs' character timing and a word list [{w, s, e}] (good for Bangla, where the
  offline speech model can't time words).
- Uses only the Python standard library. Each run costs ElevenLabs credits: don't loop it to "retry".
"""
import argparse, base64, json, os, sys, urllib.request, urllib.error

ap = argparse.ArgumentParser()
ap.add_argument("script"); ap.add_argument("out")
ap.add_argument("--voice", default="yBrGXLW1RaXDUjUf3kQi")
ap.add_argument("--model", default="eleven_multilingual_v2")
ap.add_argument("--speed", type=float, default=1.0)
ap.add_argument("--stability", type=float, default=0.5)
ap.add_argument("--timestamps")
a = ap.parse_args()

key = os.environ.get("ELEVENLABS_API_KEY")
if not key: sys.exit("set ELEVENLABS_API_KEY first (elevenlabs.io → Profile → API keys)")
text = open(a.script, encoding="utf-8").read().strip()
body = {"text": text, "model_id": a.model, "voice_settings": {"stability": a.stability, "similarity_boost": 0.75, "speed": a.speed}}
path = f"/v1/text-to-speech/{a.voice}" + ("/with-timestamps" if a.timestamps else "") + "?output_format=mp3_44100_128"
req = urllib.request.Request("https://api.elevenlabs.io" + path, data=json.dumps(body).encode(),
                             headers={"xi-api-key": key, "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=300) as r: data = r.read()
except urllib.error.HTTPError as e:
    sys.exit(f"ElevenLabs error {e.code}: {e.read().decode(errors='replace')[:400]}")

if not a.timestamps:
    open(a.out, "wb").write(data); print("saved", a.out); sys.exit()

j = json.loads(data)
open(a.out, "wb").write(base64.b64decode(j["audio_base64"]))
al = j.get("alignment") or {}
chars, st, en = al.get("characters", []), al.get("character_start_times_seconds", []), al.get("character_end_times_seconds", [])
words, cur = [], None
for ch, s, e in zip(chars, st, en):
    if ch.isspace():
        if cur: words.append(cur); cur = None
        continue
    if cur is None: cur = {"w": "", "s": s, "e": e}
    cur["w"] += ch; cur["e"] = e
if cur: words.append(cur)
json.dump({"alignment": al, "words": words}, open(a.timestamps, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("saved", a.out, "and", a.timestamps, f"({len(words)} words)")
