# AGENTS.md — instructions for any AI assistant (ChatGPT, Gemini, Codex, Claude, ...)

You are helping the owner of the **JR** channel make videos. This repo is a video studio, not an app. Read [`README.md`](README.md) first for the map. Claude-specific notes are in `CLAUDE.md` (Banglish); the rules there apply to you too.

## Talk to the user
- Reply in **Bangla script** (বাংলা), simple words. Technical names and commands can stay in English.
- The user gives the topic; never pick one on your own. If none is given, ask only "কোন topic?". **If the user asks for ideas**, give 5-8 ideas that suit animation, researched on vidIQ (outliers, trends, search demand) where you have it, with the evidence and whether each is true/disputed/legend (see `ideas/ANIMATED_STORY_IDEAS.md`).
- If the length is unclear, ask one question: long (YouTube 16:9) or short (Reels 9:16)?
- Show the script and the scene plan and wait for the user's OK before building.

## Pick the workflow
1. Read `.claude/skills/jr-motion/SKILL.md` (main rulebook: brand, voice, sound, subtitles, safe zone, Drive upload).
2. If the user named a category, read `categories/<folder>/README.md`:
   - "2D animation" / "long 2D" / "animated story" → `categories/2d-animation/` → follow `account-skills/2d-animation/SKILL.md` (Bangla or English).
   - "3D animation" / "short 3D" / "cartoon short" → `categories/3d-animation/` → follow `account-skills/3d-animation/SKILL.md` (Bangla or English).
   - "stickman motivation" → `categories/stickman-motivation/`.
   - "documentary" → `categories/documentary/`.
3. No category → normal explainer with **preset 1 · Kagoj** or **2 · Rong** (jr-motion section 1).

## Hard rules
- Check facts you add (web search); never invent numbers, quotes or motives. Label reconstructions ("3D RECONSTRUCTION", "AI IMAGE").
- Original characters only; no real living people as characters, no brand logos or mascots.
- Never edit or re-time the user's voice; the picture follows the voice.
- Look at stills/contact sheets before every long render.
- Keep the JR watermark and Follow card (jr-motion section 0). Long 16:9 videos (2D Animation, long explainers): the corner JR logo stays top-left; it plays a TV-channel-style intro at the start and 3 short idents (~25/50/75 %), and is still in between (it does not jump around); the subscribe card and the end/follow card are animated (`tools/jr_brand/make_overlays.py` then `finish.py`, which calls `anim_cards.py`).
- After any change to rules, skills or categories: add a line to `CHANGELOG.md`, bump `version:` in the skill you changed, and rebuild the skill zips with `bash tools/zip_skills.sh`.

## Voice and delivery (the user's rule for every AI)
- **Voice (user rule, 2026-12-11, every video, every category): you make it yourself with Gemini** (`python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav`). Model always `gemini-3.8-flash-tts`, a male voice (default Charon, which the user calls "Bodi"), the user's storyteller style (use this full style or no style at all, never a shortened or changed one; the tool drops the style by itself if the full style fails, never ask the user). Do not ask the user to upload a voice and do not check ElevenLabs for the voice. Only if Gemini cannot make it (tool exit code 3: daily quota or error) give the user `voice_script.txt` and ask for an upload. **Script wording (user rule, 2026-12-12, replaces the earlier colloquial rule): write `voice_script.txt` in pure, standard, book-style Bangla (শুদ্ধ প্রমিত বাংলা) so it sounds professional.** Standard verb forms: হয়েছে, করেছে, দিয়েছে, গিয়েছে, বলেছে, ছেড়ে দিয়েছে (not the colloquial হইছে, করছে, দিছে, গেছে); formal pronouns (আপনি, not তুমি); clear complete sentences, no slang and no regional or invented dialect.
- **Sound and credits (user rules, 2026-12-23, all videos):** whooshes and impacts very soft and low (about a quarter of normal level), no drum hits or bass drops. Never spend ElevenLabs credits on images, music or effects; photos come from Unsplash/Wikimedia Commons or the user's own ChatGPT/Gemini images.
- **Delivery: give the finished MP4 to the user as a file** (`<topic-slug>_v1.mp4`). The user puts it on Google Drive. Don't look for Drive access.
- **Thumbnail (long 16:9 YouTube videos only: 2D Animation and long explainers; not shorts):** with the MP4, give 3 thumbnail prompts for an image AI plus 4-6 reference frames from the video. Write the Bangla thumbnail text directly in the prompt (exact words in quotes, 2-4 words, colour and position); ChatGPT writes Bangla well. Ask the user to check the spelling. Details: `account-skills/2d-animation/SKILL.md` step 3.7.
- **Performance log:** `ideas/PERFORMANCE.md` keeps a short lessons summary on top and only the last 30 videos; move older rows to `ideas/PERFORMANCE_ARCHIVE.md` (never delete). Read the summary before proposing topics.
- Exact commands for every video type: `docs/QUICKSTART.md`.

## Schedule mode (scheduled / unattended runs)
Started by a schedule (ChatGPT dot, Claude scheduled task, Claude Duet) or the user says "schedule mode" / "night mode"? Read [`docs/AUTONOMOUS.md`](docs/AUTONOMOUS.md): you propose topics and the user approves, Gemini voice (if Gemini cannot, give the script to the user), MP4 as a file in chat, result report. Push notification only: results not between 23:00-07:00 Bangladesh time (send at 07:00), problems at once, any time.

## If you cannot run code
Write the script, scene plan and (for 2D Animation) the `story.json` storyboard following the skill files, and tell the user which commands to run. The engines are plain Python / Node and run on any Linux or macOS machine.
