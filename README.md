# my-project: JR motion video studio

**বাংলায় এক লাইনে:** এই repo শুধু JR channel এর ভিডিও বানানোর জন্য। Claude (বা অন্য AI) কে এই repo দিয়ে বলুন **"video banao <topic>"** (বা "2D animation video banao …", "3D animation video banao …")। AI script আর scene plan দেখাবে, আপনি OK বললে AI নিজেই Gemini দিয়ে voice বানায় (না পারলে script দেয়, আপনি voice দেন), তারপর build আর render করে final MP4 ফাইল আপনাকে দেবে, আপনি নিজে Google Drive এ রাখবেন।

This repository holds everything needed to make videos for the **JR** channel (Bangla first, English possible): rules, brand, styles, code engines, references and history. It is not a software product. Any AI assistant (Claude, ChatGPT, Gemini, Codex...) or person can follow it:
- [`AGENTS.md`](AGENTS.md): rules for every AI (Codex reads it automatically). [`GEMINI.md`](GEMINI.md) imports it for Gemini CLI. [`CLAUDE.md`](CLAUDE.md): Claude (Banglish).
- [`docs/QUICKSTART.md`](docs/QUICKSTART.md): the exact commands for every video type.
- Voice and delivery for other AIs: **the AI makes the voice with Gemini** ([`tools/gemini_tts.py`](tools/gemini_tts.py), `gemini-3.8-flash-tts`, male voice, `GEMINI_API_KEY`); if Gemini cannot, the AI gives the script to the user to record. **The AI gives back the MP4 file, the user puts it on Drive.** (ElevenLabs only if the user asks: [`tools/tts_elevenlabs.py`](tools/tts_elevenlabs.py).)

## What kind of video? (pick one)

| You want | Say | Format | Language | How it is made |
|---|---|---|---|---|
| A normal explainer (tips, science, "keno hoy?") | `video banao <topic>` | 9:16 short or 16:9 long | Bangla | [`jr-motion`](.claude/skills/jr-motion/SKILL.md) workflow, style **preset 1 · Kagoj** or **2 · Rong** (HTML + GSAP via HyperFrames) |
| A long animated story (business, history, psychology) | `2D animation video banao <topic>` | 16:9, 3-15 min | Bangla / English | [`categories/2d-animation`](categories/2d-animation/) → skill [`account-skills/2d-animation`](account-skills/2d-animation/) (Python + skia) |
| A short cartoon story for Reels/Shorts | `3D animation video banao <topic>` | 9:16, 20 s - 3 min (topic onujayi) | Bangla / English | [`categories/3d-animation`](categories/3d-animation/) → skill [`account-skills/3d-animation`](account-skills/3d-animation/) (three.js in headless Chromium) |
| A life-lesson stickman video | `stickman motivation video banao <topic>` | short (60-75 s) | Bangla voice, English subtitle | [`categories/stickman-motivation`](categories/stickman-motivation/) |
| A documentary / investigation | `documentary video banao <topic>` | 16:9 | Bangla | [`categories/documentary`](categories/documentary/) |

The user gives the topic; the AI never picks one on its own (if the user asks for ideas, it gives 5-8 animation-friendly ideas researched on vidIQ). Every video: script + scene plan → user OK → **the AI makes the voice with Gemini** → build → preview → render → **MP4 given to the user as a file** (the user puts it on Google Drive). Details and brand rules (JR watermark, Follow card, subtitles, safe zones, music levels) are in [`jr-motion`](.claude/skills/jr-motion/SKILL.md).

## Repository map

```
.claude/skills/jr-motion/SKILL.md   main rulebook: brand, workflow, presets, voice, sound, Drive (Banglish)
account-skills/                     skills for upload to claude.ai (Settings → Capabilities → Skills)
  jr-video-studio/ (+ .zip)        JR Video Studio: one skill with everything; zip built by tools/build_studio.sh
  2d-animation/  (+ .zip)          2D Animation: SKILL.md + engine/ (Bangla + English)
  3d-animation/ (+ .zip)          3D Animation: SKILL.md + kit/ (Bangla + English)
  jr-style-video/ (+ .zip)          older account skill (kept as is; jr-motion wins inside this repo)
categories/                         one folder per video category: look, rules, where the code is
  README.md                         category index
  2d-animation/  3d-animation/  stickman-motivation/  documentary/
references/                         reference videos (REFERENCES.md), style board, research PDFs, demo frames
assets/brand/                       JR logo, profile photo (Follow card)
ideas/                              IDEAS.md (user's topic list), PERFORMANCE.md (views → next decisions)
videos/                             source of finished videos (one folder per video)
demo/                               experiments and comparisons (not part of the workflow)
tools/zip_skills.sh                 rebuild the skill zips after editing account-skills/
tools/gemini_tts.py                Gemini voice (default for every video): male, user's style, exact pauses, line timing
tools/tts_elevenlabs.py             ElevenLabs voice with an API key (only if the user asks), optional word timestamps
docs/QUICKSTART.md                  exact commands per video type
docs/AUTONOMOUS.md                  schedule mode: rules for scheduled/unattended agents (dot, Duet, Claude tasks)
docs/CLAUDE_PROJECT.md              text to paste into a claude.ai Project (making videos without Claude Code)
AGENTS.md · GEMINI.md · CLAUDE.md   instructions for AIs
CHANGELOG.md                        version history of this setup (update it on every change)
```

## Where files live
- **Code and rules:** this repo.
- **Videos and reference videos:** Google Drive, folder "Claude video project" (ids in `CLAUDE.md`). Finished files: long → "YouTube", short → "Facebook". Video files are not committed here.

## Environment (for an AI running in the cloud)
Python 3 + numpy, ffmpeg, Node 22+, Playwright Chromium. 2D Animation also needs `skia-python` (and `libegl1` on Linux); its `scripts/setup.sh` installs everything. 3D Animation needs nothing from the network: three.js and fonts are vendored. Voices come from Gemini (`GEMINI_API_KEY`); the user's upload is the fallback.

## Conventions
- Language in chat with the user: Bangla script. On-screen text: Bangla (English allowed in 2D Animation / 3D Animation when the user asks).
- Versions: every change to rules or skills gets a `CHANGELOG.md` entry; skills carry `version:` in their front matter.
- Output names: `<topic-slug>_v1.mp4`, then `_v2`, `_v3`; never delete old versions.
