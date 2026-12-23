# shite-thot-fata (Reels/Shorts 9:16, preset 1 · Kagoj)

- Topic: শীতে ঠোঁট আর হাত-পা ফাটে কেন? (schedule run 2026-12-16, user approved topic 4)
- Voice: Gemini `gemini-3.8-flash-tts`, Charon, full style, `--chunk paragraph` (7 requests), 138.0 s. Not in repo.
- `align.py`: pause-based line/word timing inside each Gemini paragraph span -> `words.json` (line starts checked by Gemini transcription: 29/29 match).
- `build.py`: HyperFrames project in `hf/` (18 scenes + follow card, captions). Object photos: ElevenLabs seedream-5.5 grid + birefnet cutout (not in repo).
- `mix.py`: synth SFX, original synth music, final mix (voice -16 LUFS, music ~-31 LUFS, ducked).
- Corner JR logo: `anim_cards.py` (JR_WM_ONLY) intro + idents at 25/50/75 %, overlaid at finish (`brand_windows.json`).
- Channel: explainer -> @AR_RAMIREZ7.
- **v2 (2026-12-23, user feedback):** loud noise at the end of every paragraph (13.7, 36.3, 53.8, 77.1, 105.2, 127, 137.9 s) removed. Cause: WAV metadata of the Gemini answer played as sound. `fix_voice.py` rebuilds `voice.wav` from the cached clips at the same positions, then `mix.py`; the picture is the v1 stream, unchanged.
