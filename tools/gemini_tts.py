#!/usr/bin/env python3
"""Gemini (Google AI Studio) text-to-speech -> .wav   (default voice engine for every video)

Key: environment variable GEMINI_API_KEY (my-project-video environment). Standard library only.
Model: ALWAYS gemini-3.8-flash-tts (user rule, 2026-12-11). Voice: male (default Charon, which the user calls "Bodi").

Usage:
  python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav            # full style, per line
  python3 tools/gemini_tts.py --text "নমস্কার" -o out.wav --voice Charon
  python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav --chunk paragraph   # fewer requests

voice_script.txt: one spoken line per line, a blank line between paragraphs.
Pauses are real silence added here: 1 s after every line, 2 s between paragraphs.
Also writes <out>.lines.json (start/end second of every line, for scene timing).

Style is sent as "Director's Notes" + "Transcript". Putting the style in front of the text
directly makes the model READ it aloud, and systemInstruction is rejected by this model.
Fallback if a clip looks like the style was read aloud or the full style is refused:
full style -> no style (user rule: the user's full style or no style at all, never a shortened or changed style). Exit codes: 0 ok, 3 Gemini could not make the voice
(quota/error: then give the script to the user, see CLAUDE.md), 2 bad usage.
"""
import argparse, array, base64, hashlib, json, os, sys, time, urllib.request, urllib.error, wave

API = "https://generativelanguage.googleapis.com/v1beta"
MODEL = "gemini-3.8-flash-tts"
RATE = 24000
DEFAULT_VOICE = "Charon"  # male; the user calls it "Bodi" (user rule, 2026-12-15)
FULL_STYLE = ("Speak like a real Bangladeshi storyteller talking to a friend, not reading. "
              "Conversational Dhaka Bangla, slightly slow pace, natural rise and fall in pitch, "
              "curious tone on questions, excited on surprising facts. "
              "Pause 1 second after every line and 2 seconds between paragraphs.")
STYLES = [("full", FULL_STYLE), ("none", "")]  # user rule: full style or none, no shortened version
# Clean Bangla speech is 0.06-0.09 s per letter. The style read aloud adds 12-20 s of English at the start of the clip
# (2026-12-26: 7 of 8 paragraph clips), so a clip longer than this is not the script alone.
MAX_SEC = lambda chars: 0.10 * chars + 5


class QuotaDay(Exception):
    pass


def pcm_of(data):
    """Raw 16-bit mono samples of an API answer. The API may send a whole WAV file: its header and trailing
    metadata chunks are not sound (played as samples they are a loud burst at both ends of every clip)."""
    if data[:4] != b"RIFF" or data[8:12] != b"WAVE":
        return data
    i, pcm = 12, None
    while i + 8 <= len(data):
        cid, n = data[i:i + 4], int.from_bytes(data[i + 4:i + 8], "little")
        body = data[i + 8:i + 8 + n]
        if cid == b"fmt ":
            fmt, ch, rate, bits = (int.from_bytes(body[a:b], "little") for a, b in ((0, 2), (2, 4), (4, 8), (14, 16)))
            if (ch, rate, bits) != (1, RATE, 16) or fmt not in (1, 0xFFFE):
                raise SystemExit(f"Gemini onno format dilo: format {fmt}, {ch} ch, {rate} Hz, {bits} bit")
        elif cid == b"data":
            pcm = body
        i += 8 + n + (n & 1)
    if pcm is None:
        raise SystemExit("Gemini er WAV e data nai")
    return pcm


def request(text, voice):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        sys.exit("GEMINI_API_KEY nai (environment variables e add kore notun session kholo).")
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    for attempt in range(8):
        req = urllib.request.Request(f"{API}/models/{MODEL}:generateContent", data=json.dumps(body).encode(),
                                     headers={"x-goog-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                res = json.load(r)
            for p in res.get("candidates", [{}])[0].get("content", {}).get("parts", []):
                if p.get("inlineData"):
                    return pcm_of(base64.b64decode(p["inlineData"]["data"]))
            return None
        except urllib.error.HTTPError as e:
            msg = e.read().decode()
            if e.code == 429:
                if "per day" in msg.lower() or "PerDay" in msg:
                    raise QuotaDay(msg[msg.find("Please retry"):][:80] or "daily quota")
                time.sleep(25)  # per-minute limit: wait and retry
                continue
            print(f"Gemini error {e.code}: {msg[:200]}", file=sys.stderr)
            return None
    return None


def strip_tail(pcm):
    """Gemini TTS ends every clip with a ~0.16 s loud buzz (positive DC offset) after >=20 ms of silence.
    It sounded like a click/noise at every cut (user 2026-12-16). Drop it, keep the speech."""
    s = array.array("h"); s.frombytes(pcm); n = len(s); ms = RATE // 1000
    for c in range(max(0, n - 185 * ms), max(0, n - 100 * ms), ms):
        gap = s[max(0, c - 20 * ms):c]
        tail = s[c:]
        if gap and max(abs(v) for v in gap) < 600 and sum(tail) / max(1, len(tail)) > 1500:
            return s[:c].tobytes()
    return pcm


def fade(pcm, ms=10):
    s = array.array("h"); s.frombytes(pcm); f = min(len(s) // 2, RATE * ms // 1000)
    for i in range(f):
        k = i / f; s[i] = int(s[i] * k); s[-1 - i] = int(s[-1 - i] * k)
    return s.tobytes()


def trim(pcm, thr=300, keep=0.08):
    s = array.array("h"); s.frombytes(pcm)
    idx = [i for i, v in enumerate(s) if abs(v) > thr]
    if not idx:
        return pcm
    pad = int(RATE * keep)
    a, b = max(0, idx[0] - pad), min(len(s), idx[-1] + pad)
    return s[a:b].tobytes()


def synth(text, voice, cache):
    """One request (with style fallback ladder), cached on disk."""
    ok = lambda pcm: len(pcm) / (2 * RATE) <= MAX_SEC(max(3, len(text)))
    for name, style in STYLES:
        prompt = f"### DIRECTOR'S NOTES\nStyle: {style}\n\n### TRANSCRIPT\n{text}" if style else text
        cp = os.path.join(cache, hashlib.md5(f"{MODEL}|{voice}|{prompt}".encode()).hexdigest() + ".pcm")
        if os.path.exists(cp):
            old = trim(strip_tail(pcm_of(open(cp, "rb").read())))
            if ok(old):
                return fade(old), name
            continue  # an older run kept a clip with the style read aloud: no second request for it
        pcm = request(prompt, voice)
        if pcm:
            open(cp, "wb").write(pcm)
            new = trim(strip_tail(pcm))
            if ok(new):
                return fade(new), name
        print(f"  style '{name}' kaj kore ni (error ba style pora hoyeche), porerta try korchi", file=sys.stderr)
    raise SystemExit(3)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--text"); p.add_argument("--file")
    p.add_argument("-o", "--out", default="voice.wav")
    p.add_argument("--voice", default=DEFAULT_VOICE)
    p.add_argument("--chunk", choices=["line", "paragraph"], default="line")
    p.add_argument("--list-models", action="store_true")
    a = p.parse_args()
    if a.list_models:
        print(MODEL); return
    raw = a.text if a.text else open(a.file, encoding="utf-8").read() if a.file else None
    if not raw or not raw.strip():
        print("--text ba --file dao", file=sys.stderr); sys.exit(2)
    paras = [[l.strip() for l in para.split("\n") if l.strip()] for para in raw.replace("\r", "").split("\n\n")]
    paras = [x for x in paras if x]
    cache = os.path.join(os.path.dirname(os.path.abspath(a.out)), ".gemini_cache")
    os.makedirs(cache, exist_ok=True)
    sil = lambda s: b"\x00\x00" * int(RATE * s)
    pcm, lines, used, n_req = b"", [], set(), 0
    try:
        for pi, para in enumerate(paras):
            units = para if a.chunk == "line" else [" ".join(para)]
            for ui, unit in enumerate(units):
                clip, st = synth(unit, a.voice, cache); used.add(st); n_req += 1
                t0 = len(pcm) / (2 * RATE)
                pcm += clip
                lines.append({"text": unit, "start": round(t0, 2), "end": round(len(pcm) / (2 * RATE), 2)})
                if ui < len(units) - 1:
                    pcm += sil(1.0)
            if pi < len(paras) - 1:
                pcm += sil(2.0)
    except QuotaDay as e:
        print(f"Gemini roj-er limit shesh ({MODEL}): {e}. Script user ke dao.", file=sys.stderr); sys.exit(3)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(pcm)
    json.dump(lines, open(os.path.splitext(a.out)[0] + ".lines.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"OK model={MODEL} voice={a.voice} style={'/'.join(sorted(used))} -> {a.out} ({len(pcm)/(2*RATE):.1f}s, {len(lines)} clips)")


if __name__ == "__main__":
    main()
