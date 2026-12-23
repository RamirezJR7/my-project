---
name: 2d-animation
version: 1.20
description: "2D Animation: make a long-form 2D animated YouTube video (16:9, 3-15 min) in Bangla or English, in a flat ink-on-paper cartoon style with round-head puppet characters, moody night light, pop-in labels, stamps, documents, charts, counters and a polaroid ending. Turns a topic into a script, then the user's voiceover into a finished 1080p MP4 with music and SFX, all drawn in code (skia-python + ffmpeg). Use for any long animated story / business / history / psychology video in Bangla (বাংলা) or English. Trigger when the user says '2D animation banao', '2d animation video banao', 'long 2D', 'animated story video banao' or asks for a long 2D animated video. Not for short vertical videos (use 3d-animation) or a plain 'video banao' explainer."
---

# 2D Animation (Bangla + English)

Topic → script → voiceover → finished **16:9** MP4. You never write drawing code for a normal video: you write a **`story.json`** storyboard (shot kinds + fields) and the engine in `engine/` times it to the voiceover and renders it.

One skill, two languages. Everything is the same except the text:

| | Bangla (`"lang": "bn"`) | English (`"lang": "en"`) |
|---|---|---|
| On-screen text | Bangla labels, stamps, tags, cards, captions (HarfBuzz shaping, so conjuncts like ক্ষ, ন্ত are correct) | English, hand-lettered |
| Fonts | Atma Bold (labels), Galada (typed cards, polaroid), Baloo Da 2 (fallback) | Kalam, Permanent Marker, Caveat Brush |
| Numbers on screen | Bangla digits (৩০, ১২,০০০) automatically | 30, 12,000 |
| Script | `script.txt` in Bangla; sentences end with `।` `?` `!` | English; `.` `?` `!` |
| Timing | pause alignment: sentences matched to the voice's pauses by dynamic programming (the offline ASR model is English-only) | ASR word timing (sherpa-onnx Parakeet), pause fallback |
| Voice | Gemini male voice (`tools/gemini_tts.py`, see below) | Gemini male voice |

Ask once which language if the user didn't say. Default: the language the user writes in.

## Hard rules
- **Every scene looks different (user rule, 2026-12-02):** each scene of the story happens in its own place or a clearly changed setting (different location, time of day day/dusk/night, weather, props, camera angle or distance). Never keep one backdrop or one frame for the whole video (e.g. the bKash video looked like one template); the art style stays the same throughout. **Time of day follows the story:** night if the scene happens at night, day if it happens in the day; no forced mix and no default. Pick the place the story needs: Bangladesh sets (`factory`, `shopfront`, `village`, `bank`, `busstand`), office/home/street/bridge, and **add a new set when the story needs a place that doesn't exist yet** (school, hospital, bazar, rice field, river ghat, tea stall, rickshaw road...). Use `cam` for framing.
- **No empty areas in the frame (user rule, 2026-12-04):** big blank parts of the frame (a bare wall, empty floor, empty sky, a plain background around a small character) look unfinished. Fill them with things that fit the place and the era: furniture, posters, shelves, plants, windows, background people, vehicles, shop signs, street details. Keep the subject clear and the labels and subtitles readable.
- **Original characters only.** Copy the *style*, never another channel's characters, logos or videos. Real people are generic puppets with a name card, never a likeness. No brand mascots or logos.
- **Facts:** check every fact, date and number you add with a web search. Never invent statistics for charts or counters. Say which facts you could not check. Claims about companies: "the company says"; allegations are not proof.
- **Never edit the voice.** The picture follows the voiceover. Silent chapter cards shift it later; they never cut it.
- **Look before the long render:** contact sheets of every shot, fix problems, then one full render.
- You can't hear audio or watch video: verify with alignment numbers, frame checks and loudness readings, and ask the user to watch once for timing.
- Keep the user informed with a task list; long renders take a while.

## Step 1: Topic and length
- The user gives the topic. If they ask for ideas, research on vidIQ when available (outliers, trending, keyword demand), read `references/ideas-and-scripts.md` and give 5-8 numbered ideas that suit 2D animation (title, hook line, payoff, why it performs, best length, fact status).
- Length: ask with one question: **3 min / 5 min / 10 min / 15 min** (best length first, "(Recommended)").

## Step 2: Script
Follow `references/ideas-and-scripts.md`: about 150 words/min in English (3 min ≈ 450 words) and about 120-130 words/min in Bangla. Structure: hook (a true, specific surprising fact, no setup) → setup → mechanism (who pays, who gains, an everyday example) → conflict and escalation → turning point → payoff (answers the central question). Re-hook every 60-90 s.
- Plain spoken language, short sentences, no stage directions in the spoken text.
- **Numbers as words** in the spoken script (Bangla: "৩০" → "ত্রিশ"; English: "30" → "thirty"). On-screen labels keep digits.
- **Bangla:** everyday Bangla, English only for single words people really say (phone, data, company). No full English sentences.
- Avoid: "Welcome back", "Today we're diving into", "You won't believe", "changed everything", "only time will tell"; fake cliffhangers; invented quotes, dialogue, motives or numbers.
1. Make a project folder (`~/long2d/<slug>/` or the user's working folder). Save `script.txt`, one paragraph per line; chapter-card titles on their own line starting with `# `.
2. `python3 -m engine sentences <P>` prints the numbered sentences, word count and estimated length. Adjust to within ±5 % of the target.
3. Reply with: the spoken script in one copyable block (without `#` lines), word count and length, chapter titles, a 3-5 line visual plan (characters, key scenes, ending), facts checked / not checked, and the voice note below. Then make the voice yourself (Gemini) and go on to the build.

**Voice (user rule, 2026-12-11, every video, every category): you make it yourself with Gemini** (`python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav`). Model always `gemini-3.8-flash-tts`, a male voice (default Charon, which the user calls "Bodi"), the user's storyteller style (use this full style or no style at all, never a shortened or changed one; the tool drops the style by itself if the full style fails, never ask the user). Do not ask the user to upload a voice and do not check ElevenLabs for the voice. Only if Gemini cannot make it (tool exit code 3: daily quota or error) give the user `voice_script.txt` and ask for an upload. **Script wording (user rule, 2026-12-12, replaces the earlier colloquial rule): write `voice_script.txt` in pure, standard, book-style Bangla (শুদ্ধ প্রমিত বাংলা) so it sounds professional.** Standard verb forms: হয়েছে, করেছে, দিয়েছে, গিয়েছে, বলেছে, ছেড়ে দিয়েছে (not the colloquial হইছে, করছে, দিছে, গেছে); formal pronouns (আপনি, not তুমি); clear complete sentences, no slang and no regional or invented dialect. The tool writes `voice.wav` and `voice.lines.json`. If the user uploads a voice anyway, use theirs.

## Step 3: Build (after the voiceover arrives) — work through without stopping
### 3.0 Setup (once per session)
- Find this skill folder: `find / -name SKILL.md -path "*2d-animation*" 2>/dev/null`. Call it `<skill>`; treat it as read-only.
- `bash <skill>/scripts/setup.sh` installs skia-python, numpy, scipy, soundfile, sherpa-onnx and the English speech model (~460 MB from GitHub). On Linux skia also needs `libEGL.so.1` (`apt-get install -y libegl1`). If the model download fails, timing falls back to pause detection (say so).
- Run every command from the skill folder: `cd <skill> && python3 -m engine <command> <P>`.

### 3.1 Voiceover → timing
- Copy the voice (`voice.wav` from Gemini, or the user's upload) to `<P>/voice.<ext>`. Several parts: `python3 -m engine join <P> part1.mp3 part2.mp3 ...` → `voice.wav`.
- `python3 -m engine align <P>` → `timing.json`. English reports `method=asr matched=NN%` (85 %+ is normal; below 70 % the recording differs from `script.txt`: ask for the final text). Bangla reports `method=pauses` (v1.9: sentence ends are chosen among the voice's pauses by syllables, commas and pause length; the old `fallback` drifted by whole sentences). Check the plan; if you can, spot-check a few lines with a Bangla speech-to-text. A counter's count takes `dur` (1.3 s) from its cue: cue a word *before* the number (or set `dur` ~0.8) so the number is complete when it is spoken.

### 3.2 Storyboard (`<P>/story.json`)
Read `references/story-format.md` fully and look at `examples/marshmallow/story.json` (English) and `examples/bridge-guard-bn/story.json` (Bangla). Run `python3 -m engine sentences <P>`, then write `story.json`:
- `"lang": "bn"` or `"en"`, `title`, `mood`.
- `cast`: 2-4 original characters with distinct silhouettes and colours. **Characters can be added freely** — give each a new look (hair, outfit colour, glasses, beard, hat).
- `shots`: cover every sentence once, in order, one shot per 3-8 s (3 min ≈ 35 shots, 15 min ≈ 170). Rotate world shots and graphics; every number on screen; a close-up reaction after big claims; tags and name cards; chapter cards; a polaroid ending.
- Cue mid-shot events with **words from that shot's sentences** (`"at": "ত্রিশ"` / `"at": "fortune"`).
- Bangla labels: 1-4 words, short. Long Bangla words are wide: keep labels ≤ 12 letters per line.
- 10-15 min videos: write the shots one chapter at a time and run `plan` after each chunk.

### 3.3 Plan check
`python3 -m engine plan <P>` prints the shot table and warnings (uncovered sentences, cue words not found, shots under 6 frames). Fix every warning. Split shots longer than ~10 s; merge fragments under 1.5 s.

### 3.4 Look check
`python3 -m engine stills <P>` → `<P>/work/sheet_N.jpg` (24 shots per sheet; closer look: `--shots 3,8 --fracs .2,.6,.95`). Look at every sheet (`--fracs .2,.9` to see both the start and the end of each shot): an empty paper/table at the start of a counter, icon, chart or table shot (cue its first item on the first word of the line; the opening shot too), big empty areas in the frame (bare wall, floor or sky: add fitting props or background details), labels over faces (move `x`/`y`), text too long, characters off frame (`x` 250-1670), the same kind twice in a row, empty graphics. Send the sheet(s) with a one-line summary, then render without waiting.

### 3.5 Render
`python3 -m engine render <P>` **in the background**; check progress every few minutes (`[done/total] ... ETA`). It uses all cores but one, renders shots in parallel and resumes after an interruption. 1080p ≈ 3-4 min of rendering per minute of video on 8 cores; 3-4x that on 2 cores. If 1080p would take over ~60-90 min, offer `--res 720` (pass the same `--res` to `render`, `audio`, `final`). Fix a few shots later: `render <P> --shots 12,13`.

### 3.6 Sound + final
- **Realistic sound effects (user 2026-12-23, all videos):** use real recorded effects (vidIQ `vidiq_sound_effect_search`, free; download straight away) instead of the engine's synthesized ones. Put them in `<P>/sfx/` named after the event (`whoosh.wav`, `step.wav`, `tick.wav`, `pop.wav`, `boom.wav`...; any other name also works in a shot's `sfx` list). With that folder the engine uses only those files, and a name without a file stays silent. Do not commit the files.
- **Soft hits (user 2026-12-23, all videos):** every whoosh and impact is very soft and low: about a quarter of the normal effect level, highs cut (low-pass around 700 Hz). No drum-like thuds, hard hits or bass drops; for a dramatic moment (blackout, black card) use a gentle power-down or fade, or silence. The engine does this by itself for `whoosh`, `boom`, `thud`, `sting` and `rumble`.
- `python3 -m engine audio <P>`: original music from `mood`, SFX from the shot events, voice untouched, mastered to about -14 to -15 LUFS. Music should read about -18 to -21 dB under the voice (`--music-db -20` for quieter, `--mood calm` to change style).
- `python3 -m engine final <P>` → `<P>/out/<title>.mp4`. Or `python3 -m engine all <P>` once the storyboard is written.

- **JR channel (this repo):** the follow card is a full black card from the last question line to the end: cue the `polaroid` on an earlier line so it is seen. Instead of `final`, run `python3 tools/jr_brand/make_overlays.py <P>/brand "<comment question>"` and `python3 tools/jr_brand/finish.py <P> <P>/brand <P>/out/<slug>_v1.mp4` from the repo root: light centre logo, corner watermark fixed top-left with an intro animation and 3 short TV-style idents (user 2026-12-04), animated subscribe card (long videos) and animated follow card on the last line (the button turns into ✓ "ফলো করা হয়েছে" after the click) (`finish.py` builds them with `tools/jr_brand/anim_cards.py` from the question saved by `make_overlays.py`; `--png-cards` = old still cards).

### 3.7 Verify and deliver
- `ffprobe`: 1920x1080, 30 fps, duration = voice + chapter cards + ~1 s. Still check: no 0.4 s window where (almost) nothing moves, apart from the end card (freezedetect is too coarse on flat paper; compare frames 0.4 s apart).
- Pull 6-8 frames at cue moments and look: label up, stamp landed, mouth moving, Bangla text joined correctly.
- **Thumbnail (user rule, 2026-12-04):** with the MP4, give 3 thumbnail prompts for ChatGPT (or another image AI) plus 4-6 reference frames pulled from the video (full 1920x1080 PNG: the strongest character close-up, the key object, a crowd or place, a split/versus idea). Each prompt: 16:9 1280x720, "flat 2D cartoon in the exact style of the reference images" (thick ink outline, round-head puppets), which refs to upload, one clear idea, big faces. **Put the Bangla text straight into the prompt** (ChatGPT writes Bangla well): 2-4 words per line, exact text in quotes, colour and position, "spelled correctly, thick bold Bangla letters with a black outline". Tell the user to check the spelling (ি/ী/ু-kar, conjuncts). No real people, logos or real banknote designs. Recommend one, and remind: make the thumbnail before upload.
- Deliver the MP4 **to the user as a file** (they keep it / upload it to Drive themselves) with the length, a few lines on the shots, unchecked facts, and an offer of fixes by shot number. Ask the user to watch once for timing.

## Engine map
- `engine/kit.py`: colours, easing, ink shapes, **text (`label`, `text_w`, `draw_text`: Latin with skia fonts, Bangla with HarfBuzz)**, `num()` (Bangla digits), lighting (`night()`), grade + bloom, the puppet `draw_char()` (outfits, hair, hats, expressions, arm poses, walk cycle, **thick sleeves + trousers + shoes**; `RM_THIN_LIMBS=1` for thin ink limbs).
- `engine/sets.py`: `bridge`, office, home, street, skyline, board, table, void, black, map, and the Bangladesh sets factory, shopfront, village, bank, busstand, and farm, press (money printing), mango, and (v1.13) palm (khejur grove with sap pots; `skirt`), palmtop (one palm crown close up), hospital, pigfarm, kitchen (clay chula), and (v1.16, earthquake) dhaka (packed street; `crack`, `damaged`, `flyover`, `rickshaws`, `signs`), lane (narrow old-Dhaka alley; `blocked`, `truck`), rubble (collapsed building; `shop`, `ambulance`), plates / platemap (earth cross-section, three plates from above; `locked`, `arrows`, `names`), soil (`stage` pond/built/liquefy), classroom (`board`, `desks`), bedroom, stairs (lift + stairwell), field (open ground), flat (city kitchen with gas stove) (night/dusk/day). Add a set as `set_<name>(c, o)` returning `floor`, `ambient`, `lights`, `bulbs`, `spots`, and register it in `SETS`.
- `engine/props.py`: documents and icons (`ic_name(c, t, o)`, register in `ICONS`). `engine/fx.py`: labels, stamps, tags, lower thirds, typed cards, bubbles, badges.
- `engine/shots.py`: shot kinds (`KINDS`); a new kind subclasses `Shot` (`world()`, `over()`, `screen()`).
- `engine/timing.py`: sentence split (`.?!।`), ASR alignment, pause fallback, Bangla syllable estimate. `engine/timeline.py`, `engine/render.py`, `engine/audio.py`.
- **Performance:** keep full-frame gradients, blurs and blend modes in the per-shot caches (`Shot.prepare()`); per-frame drawing = vector shapes and axis-aligned blits. Bangla paragraphs are cached.

**Style bible:** one near-black ink line (#18161B, 6 px at 1080p) on everything; flat fills with one hard shadow; poses snap with overshoot; every shot slowly pushes in; navy night with warm lamp pools, or a cream-paper day; lime and cream hand-lettering with a thick ink stroke; red marker rings and stamps; black chapter cards with white handwriting; polaroid ending.

---
*2D Animation merges "ReachMora 2D Long-Form" (made by ReachMora) and the "Claude 2D Animation Long Form" character kit (by aivxer), with Bangla support added. Keep these credits when sharing. Details: `CREDITS.md`.*
