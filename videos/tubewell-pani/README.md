# tubewell-pani (Reels/Shorts 9:16, preset 1 · Kagoj)

- Topic: টিউবওয়েলের পানি শীতে গরম কেন? (schedule run 2026-12-04, user approved topic 1)
- Voice: user upload (wav, 80.65 s). Not in repo.
- `align.py`: pause-based line/word timing (no transcribe available) -> `words.json`.
- `build.py`: writes the HyperFrames project in `hf/` (13 scenes + follow card, captions). `mix.py`: original synth music, SFX, final mix (voice -16 LUFS, music ~-31 LUFS, ducked).
- Render: `hf` -> `hyperframes render --resolution portrait-4k --quality delivery`, then ffmpeg scale 1440x2560 + `mix.wav`.
- Channel: explainer -> @AR_RAMIREZ7 (follow card + pill).
