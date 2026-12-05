#!/usr/bin/env python3
"""Gemini (Google AI Studio) text-to-speech -> .wav

Key: environment variable GEMINI_API_KEY (my-project-video environment).
Usage:
  python3 tools/gemini_tts.py --text "নমস্কার" -o out.wav
  python3 tools/gemini_tts.py --file script.txt -o voice.wav --voice Kore --style "calm storytelling"
  python3 tools/gemini_tts.py --list-models
No extra packages needed (standard library only).
"""
import argparse, base64, json, os, sys, urllib.request, urllib.error, wave

API = "https://generativelanguage.googleapis.com/v1beta"


def call(path, body=None):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("GEMINI_API_KEY nai: environment variables e add kore notun session kholo.")
    req = urllib.request.Request(
        f"{API}/{path}",
        data=json.dumps(body).encode() if body is not None else None,
        headers={"x-goog-api-key": key, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Gemini error {e.code}: {e.read().decode()[:500]}")


def tts_models():
    models = call("models?pageSize=1000").get("models", [])
    return [m["name"].split("/", 1)[1] for m in models if "tts" in m["name"]]


def pick_model():
    names = tts_models()
    if not names:
        sys.exit("Kono TTS model pawa jayni.")
    # prefer flash, newest-looking name
    flash = [n for n in names if "flash" in n] or names
    return sorted(flash)[-1]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--text")
    p.add_argument("--file")
    p.add_argument("-o", "--out", default="voice.wav")
    p.add_argument("--voice", default="Kore")
    p.add_argument("--style", default="", help="e.g. 'warm, calm storytelling, in Bangla'")
    p.add_argument("--model", default="auto")
    p.add_argument("--list-models", action="store_true")
    a = p.parse_args()

    if a.list_models:
        print("\n".join(tts_models()))
        return
    text = a.text if a.text else open(a.file, encoding="utf-8").read() if a.file else None
    if not text:
        sys.exit("--text ba --file dao")
    if a.style:
        text = f"Say in a {a.style} voice: {text}"
    model = pick_model() if a.model == "auto" else a.model

    body = {
        "contents": [{"parts": [{"text": text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": a.voice}}},
        },
    }
    res = call(f"models/{model}:generateContent", body)
    for part in res.get("candidates", [{}])[0].get("content", {}).get("parts", []):
        data = part.get("inlineData")
        if data:
            pcm = base64.b64decode(data["data"])
            rate = 24000
            mime = data.get("mimeType", "")
            if "rate=" in mime:
                rate = int(mime.split("rate=")[1].split(";")[0])
            os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
            with wave.open(a.out, "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
            print(f"OK model={model} voice={a.voice} -> {a.out} ({len(pcm)/(2*rate):.1f}s)")
            return
    sys.exit("Audio pawa jayni: " + json.dumps(res)[:500])


if __name__ == "__main__":
    main()
