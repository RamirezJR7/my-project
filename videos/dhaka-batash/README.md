# dhaka-batash (Reels/Shorts 9:16, preset 2 · Rong)

- Topic: শীতে ঢাকার বাতাস বিষাক্ত কেন? (schedule run 2026-12-09, user approved topic 1)
- Voice: user upload (wav, 128.85 s; ElevenLabs credits were empty). Not in repo.
- `align.py`: pause-based line/word timing -> `words.json` (whisper model download blocked by the proxy).
- `build.py`: HyperFrames project in `hf/` (22 scenes + follow card, captions). `mix.py`: synth music + SFX + mix.
- `finish.sh`: 4K render -> 1440x2560, corner-logo intro + idents (anim_cards.py wm clips) overlaid, mix muxed, -16 LUFS.
- SFX wavs copied from `videos/cricket-ball-swing/hf/assets/sfx/` (wav is gitignored).
- Channel: explainer -> @AR_RAMIREZ7.
