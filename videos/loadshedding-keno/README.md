# loadshedding-keno (long explainer 16:9, preset 2 · Rong) — work in progress

- Topic: লোডশেডিং কেন হয়? (schedule run 2026-12-06, user approved topic 9). Channel: @AR_RAMIREZ7.
- Script: `voice_script.txt` (numbers as words) + `subtitle_script.txt`; 102 lines, 12 paragraphs, facts checked (web, 2026-12-06).
- Voice: Gemini TTS, voice "bodi" (user's choice), style from the user. Free tier = 10 requests/day/model:
  `gemini-3.8-flash-tts` quota ran out, so `tts_chunks.py` made 7 chunks with `gemini-3.8-flash-lite-tts`.
  The lite model ignores the 1 s / 2 s pause request, so line cuts need word timing (ElevenLabs Scribe; waiting for the user's OK to spend credits).
- `tts_lines.py` (per-line TTS + transcription check) is the better path when quota allows ~110 requests.
- `align_chunks.py` / `split_dp.py`: tried Gemini timestamps and pause-DP for line cuts; both unreliable (kept for reference).
- `lib.py`: flat icon helpers for the build. Audio/video stay out of the repo.
