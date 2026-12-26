---
name: jr-video-studio
description: "JR Video Studio: make every kind of video for the JR channel, in Bangla or English, from topic to finished MP4 with voice, music, sound effects, subtitles and JR branding. Covers explainers (long 16:9 or short 9:16), long 2D animated stories, 3D cartoon shorts, stickman motivation and documentary videos. Use whenever the user says 'video banao', 'video banabo', 'ভিডিও বানাও', '2D animation', '3D animation', 'animated story', 'cartoon short', 'Reels', 'stickman motivation' or 'documentary video', asks for a video idea, script, scene plan, title or thumbnail for the JR channel, or names JR Video Studio. Replaces the older skills jr-style-video, 2d-animation and 3d-animation."
metadata:
  version: "1.4"
---

# JR Video Studio

One skill for all JR videos. This file holds the shared rules and says which guide to open. **Open only the guide for the video being made**; the others only cost usage.

If the `my-project` repo is attached to the session, its files are newer: follow its `CLAUDE.md` and use this skill only where the repo is silent.

## 1. Start

1. Reply in **Bangla script**, simple words. Technical names can stay in English.
2. The user gives the topic. With no topic, ask only "কোন topic?". Give 5-8 ideas only when asked (`ideas/`, plus vidIQ if connected).
3. Pick the row:

| The user wants | Shape | Read, in this order |
|---|---|---|
| Plain "video banao", explainer, "keno hoy" | 16:9 long or 9:16 short | `jr-motion/GUIDE.md` |
| 2D animation, long 2D, animated story | 16:9 | `categories/2d-animation/README.md`, `account-skills/2d-animation/GUIDE.md` |
| 3D animation, short 3D, cartoon short | 9:16 | `categories/3d-animation/README.md`, `account-skills/3d-animation/GUIDE.md` |
| Stickman motivation | 9:16 | `categories/stickman-motivation/README.md` (code: `videos/baba-261/build/`) |
| Documentary | see its README | `categories/documentary/README.md` |

   For any row but the first, open `jr-motion/GUIDE.md` section 0 (brand, accounts, watermark, follow card) when you reach branding. If only the length is unclear, ask one question: long 16:9 or short 9:16?
4. Before running any tool, copy the skill to a writable folder and work there. All paths in the guides are relative to that folder:
   ```bash
   cp -r <this skill's folder> ~/jr-studio && cd ~/jr-studio
   ```
   Commands for each video type are in `docs/QUICKSTART.md`. Put video projects outside it, e.g. `~/shorts/<slug>`.

## 2. Order of work (every video)

1. Script + title + scene plan → **wait for the user's OK**.
2. Characters: show a character sheet → **wait for the OK**.
3. Voice → timing → build → look at stills → short preview when the guide asks for one.
4. Full render, checks, then deliver.

A fix request changes only the part the user named and becomes `_v2`, `_v3`. Never overwrite an older version.

## 3. Shared rules

- **Facts:** check every number and cause you add with a web search. If it can't be confirmed, leave the number out. Never invent quotes or motives. Dangerous work (mains electricity) gets a "do not do this yourself" line.
- **Script:** pure standard Bangla (শুদ্ধ প্রমিত: হয়েছে, করেছে, দিয়েছে), address the viewer as আপনি, no slang. Strong hook in the first 2-3 seconds, no intro or greeting, and a story that follows cause and effect to a complete ending. It must not stop suddenly.
- **Voice:** make it with `python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav` (model `gemini-3.8-flash-tts`, male voice Charon). Use the user's full style or none, never a shortened one. It needs `GEMINI_API_KEY` in the environment; never print, save or ask for the key in chat. If the tool exits with code 3, or there is no key, give the user `voice_script.txt` and ask for a voice upload. If the user uploads a voice, use that.
- **Sound effects are real recordings** (switch, door, footsteps, water), never synthesized ticks or scrapes. Find them with vidIQ `vidiq_sound_effect_search` (`includeAudioUrls: true`, download at once, host `mcp.vidiq.com`). If nothing fits, use another real sound or leave the moment silent. Don't repeat one sound rapidly. Ask before anything that costs credits. The voice always stays clearly on top of music and effects.
- **Soft hits (user 2026-12-23, all videos):** every whoosh and impact is very soft and low: about a quarter of the normal effect level, highs cut (low-pass around 700 Hz). No drum-like thuds, hard hits or bass drops; for a dramatic moment (blackout, black card) use a gentle power-down or fade, or silence.
- **ElevenLabs credits:** never spend them on images, music or effects; ElevenLabs is for voice only, and only if the user asks. Photos of real objects come from Unsplash or Wikimedia Commons, or the user makes them in ChatGPT/Gemini from a prompt you write. Cut backgrounds locally (`rembg`) and paint out brand logos. No paid or watermarked stock.
- **Subtitles, safe zone, watermark, follow card:** as the chosen guide says. 3D shorts show one word at a time, stickman videos small English capitals, the rest the large two-line subtitle.
- **Pictures:** original characters, no emoji, no photographer names on screen, never edit the user's photo.
- **Channel:** explainers, documentaries and stickman motivation videos go to YouTube `@AR_RAMIREZ7`; 2D and 3D Animation go to `@JR7WhatIf`. Facebook "Abdur Rahman" and Instagram `@ramirez.jr77` are the same for all.
- **Delivery:** `<topic-slug>_v1.mp4` as a file, with title, short description and a pinned-comment question. No hashtags unless asked. Long 16:9 videos also get 3 thumbnail prompts and 4-6 reference frames. The user puts files on Google Drive.
- **New rule from the user:** ask where it applies (3D only, 2D only, all videos, or this video) before writing it down.

If two files disagree: the user's latest message, then this file, then the category README, then the guide.

## 4. Check before showing a video

1. Does each word, object and subtitle appear when it is spoken?
2. Is anything cropped, off screen, under the platform buttons or over the subtitle?
3. Is the subtitle readable on a phone, and the spelling right?
4. Is the voice clean, with no burst or click between lines, and never buried by music?
5. Is there a scene that is empty, frozen or repeated?
6. Is the JR logo there and the channel handle right?

Say plainly what you could not check, such as listening to the audio.

## 5. If code cannot run here

Rendering needs Python, Node, ffmpeg and headless Chromium. Without them, still deliver the script, scene plan, title, description and, for 2D, the `story.json`, and tell the user the render needs a session that can run code.

## 6. What is inside

- `jr-motion/`: main rulebook and explainer workflow. `categories/`: look and rules per category.
- `account-skills/`: the 2D engine and the 3D kit. `tools/`: Gemini voice, JR logo and follow/subscribe cards. `assets/brand/`: logo and photo.
- `videos/shite-thot-fata/`: worked explainer example (layout, timing, branding, fonts). Its object photos and voice are not included, so copy it as a template and add the new topic's own; its `mix.py` makes synthesized effects, so replace those with real recordings. `videos/baba-261/`: worked stickman example. `videos/internet-7-din/REPORT.md`: what a posted short taught us.
- `references/`: notes on reference videos and research. `ideas/`: idea lists and past view counts; read the summary in `ideas/PERFORMANCE.md` before proposing topics.
- `docs/AUTONOMOUS.md`: only when the user says "schedule mode" or "night mode". `AGENTS.md`: the same rules for other AIs.

Finished videos and the code of other past videos are not here; the code is in the GitHub repo.
