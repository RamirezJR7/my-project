# Quick start (for any AI or person)

The exact commands for each video type. The rules (what to write, how it must look) are in the files linked at each step; this page is only "what to run". All commands run on Linux or macOS from the repo root unless a step says otherwise.

## 0. One-time setup
```bash
# system: Python 3.10+, Node 22+, ffmpeg, git (+ zip). Linux also: sudo apt-get install -y libegl1
pip install numpy pillow skia-python scipy soundfile sherpa-onnx
npm i -g playwright && npx playwright install chromium     # headless browser for HyperFrames and 3D Animation
# GEMINI_API_KEY for the voice (never commit the key); ELEVENLABS_API_KEY only if the user asks for an ElevenLabs voice
```
Fonts used by the engines ship inside the repo (`account-skills/*/fonts`, `videos/*/hf/assets/fonts`).

## 1. Every video starts the same way
1. The user gives the topic. Read `.claude/skills/jr-motion/SKILL.md` (brand, voice, sound, subtitles, safe zone).
2. Write the script (`voice_script.txt` + `subtitle_script.txt` for explainers; `script.txt` for 2D/3D Animation) and a scene plan. **Wait for the user's OK.**
3. **Voice (user rule, 2026-12-11, every video, every category): you make it yourself with Gemini** (`python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav`). Model always `gemini-3.8-flash-tts`, a male voice (default Charon, which the user calls "Bodi"), the user's storyteller style (use this full style or no style at all, never a shortened or changed one; the tool drops the style by itself if the full style fails, never ask the user). Do not ask the user to upload a voice and do not check ElevenLabs for the voice. Only if Gemini cannot make it (tool exit code 3: daily quota or error) give the user `voice_script.txt` and ask for an upload. **Script wording (user rule, 2026-12-12, replaces the earlier colloquial rule): write `voice_script.txt` in pure, standard, book-style Bangla (শুদ্ধ প্রমিত বাংলা) so it sounds professional.** Standard verb forms: হয়েছে, করেছে, দিয়েছে, গিয়েছে, বলেছে, ছেড়ে দিয়েছে (not the colloquial হইছে, করছে, দিছে, গেছে); formal pronouns (আপনি, not তুমি); clear complete sentences, no slang and no regional or invented dialect. Options: `--voice <male voice>`, `--chunk paragraph` (fewer requests; free tier is 10 requests a day). Output: `voice.wav` + `voice.lines.json` (start/end of every line).
4. Build → stills/preview → user OK → final render (below).
5. Delivery: **give the MP4 to the user as a file** (`<topic-slug>_v1.mp4`); the user puts it on Google Drive.

## 2. Explainer — "video banao <topic>" (preset 1 · Kagoj or 2 · Rong)
HyperFrames (HTML + GSAP compositions rendered by headless Chrome). Worked example: `videos/cricket-ball-swing/`.
```bash
mkdir -p videos/<slug> && cp videos/cricket-ball-swing/build.py videos/<slug>/   # start from the example, rewrite scenes
cd videos/<slug> && python3 build.py                     # writes the HyperFrames project in hf/
cd hf && npx --yes hyperframes@0.9.99 render --quality draft                      # preview
npx --yes hyperframes@0.9.99 render --resolution portrait-4k                      # final (landscape-4k for 16:9)
ffmpeg -i <render>.mp4 -vf scale=1440:2560 -af loudnorm=I=-16:TP=-1.5 -c:v libx264 -crf 17 -c:a aac <slug>_v1.mp4
```
Claude: load the `hyperframes` skill. Other agents: `npx skills add heygen-com/hyperframes` gives the same authoring guide.

## 3. 2D Animation — "2D animation video banao <topic>" (16:9, Bangla or English)
Rules: `account-skills/2d-animation/SKILL.md`, storyboard fields: `account-skills/2d-animation/references/story-format.md`.
```bash
cd account-skills/2d-animation
bash scripts/setup.sh                                   # once: packages + English speech model (~460 MB)
P=~/videos/<slug>; mkdir -p $P                          # project folder: script.txt, voice.mp3
python3 -m engine sentences $P                          # numbered sentences + length
python3 -m engine align $P                              # voice → timing.json (Bangla: pause-based)
# write $P/story.json  ("lang": "bn" or "en"; examples/bridge-guard-bn, examples/marshmallow)
python3 -m engine plan $P                               # fix every WARNING
python3 -m engine stills $P                             # look at $P/work/sheet_*.jpg
python3 -m engine all $P                                # render + music/SFX + mix → $P/out/<title>.mp4 (add --res 720 on slow machines)
```

## 4. 3D Animation — "3D animation video banao <topic>" (9:16, 20 s to under 3 min, Bangla or English)
Rules: `account-skills/3d-animation/SKILL.md`.
```bash
bash account-skills/3d-animation/kit/tools/setup.sh ~/shorts/<slug>   # copies the kit, no network needed
cd ~/shorts/<slug>
python3 timing.py voice.mp3 script.txt --out work      # phrase/word timing (check work/phrases.json)
# rewrite web/story.js (shots, cameras, TEXT.en / TEXT.bn) and the world in web/main.js; cast in web/roman.js
cat web/toonbase.js web/roman.js > web/toon.js         # after any cast edit
node render.mjs stills/a "10,60,120"                    # Bangla: LANG_VIDEO=bn node render.mjs ...
python3 sheet.py stills/a stills/sheet_a.jpg            # look at it
node render.mjs frames "0-<N-1>"                        # full render (~3-5 s/frame); RESUME=1 to continue
python3 audio.py && python3 mix.py voice.mp3 music.wav sfx.wav   # music = 50 % of the voice, SFX ≤ 50 %
bash finish.sh "<title>"                                # -14 LUFS, encode, QA → out/<title>.mp4
```

## 5. Stickman Motivation / Documentary
- Stickman Motivation: read `categories/stickman-motivation/README.md`; copy `videos/baba-261/build/` and follow the Build section there (skia, Python). The old dark style (`old-dark-style.md`, `guide.md`, `demo_build.py`) is only for when the user asks for it.
- Documentary: read `categories/documentary/README.md`; `cd categories/documentary/tools && npm i three@0.149.0 d3-geo@3.1.0 topojson-client@3.1.0 world-atlas@2.0.2 && node bake_map.mjs map.json`, then from `categories/documentary/`: `WORK=<folder> MAP=tools/map.json OUT=<out> python3 demo_build_v2.py` (adapt the 3D object, map view and cards to the topic), then render as in step 2.

## 6. After changing rules or skills
Add a line to `CHANGELOG.md`, bump `version:` in the changed skill, and run `bash tools/zip_skills.sh` so the uploadable zips match.
