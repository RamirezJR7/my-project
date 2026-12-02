# my-project: JR motion video studio

**বাংলায় এক লাইনে:** এই repo শুধু JR channel এর ভিডিও বানানোর জন্য। Claude (বা অন্য AI) কে এই repo দিয়ে বলুন **"video banao <topic>"** (বা "long 2D video banao …", "short 3D video banao …")। AI script আর scene plan দেখাবে, আপনি OK বললে voice, build, render করে Google Drive এ রাখবে।

This repository holds everything needed to make videos for the **JR** channel (Bangla first, English possible): rules, brand, styles, code engines, references and history. It is not a software product. Any AI assistant (Claude, ChatGPT, Gemini, Codex...) or person can follow it; AI-specific notes are in [`AGENTS.md`](AGENTS.md) (all AIs) and [`CLAUDE.md`](CLAUDE.md) (Claude, in Banglish).

## What kind of video? (pick one)

| You want | Say | Format | Language | How it is made |
|---|---|---|---|---|
| A normal explainer (tips, science, "keno hoy?") | `video banao <topic>` | 9:16 short or 16:9 long | Bangla | [`jr-motion`](.claude/skills/jr-motion/SKILL.md) workflow, style **preset 1 · Kagoj** or **2 · Rong** (HTML + GSAP via HyperFrames) |
| A long animated story (business, history, psychology) | `long 2D video banao <topic>` | 16:9, 3-15 min | Bangla / English | [`categories/long-2d`](categories/long-2d/) → skill [`account-skills/long-2d-video`](account-skills/long-2d-video/) (Python + skia) |
| A short cartoon story for Reels/Shorts | `short 3D video banao <topic>` | 9:16, 20-60 s | Bangla / English | [`categories/short-3d`](categories/short-3d/) → skill [`account-skills/short-3d-video`](account-skills/short-3d-video/) (three.js in headless Chromium) |
| A life-lesson stickman video | `stickman motivation video banao <topic>` | short or long | Bangla | [`categories/stickman-motivation`](categories/stickman-motivation/) |
| A documentary / investigation | `documentary video banao <topic>` | 16:9 | Bangla | [`categories/documentary`](categories/documentary/) |

The user always gives the topic; the AI never picks one. Every video: script + scene plan → user OK → voice (ElevenLabs) → build → preview → render → Google Drive. Details and brand rules (JR watermark, Follow card, subtitles, safe zones, music levels) are in [`jr-motion`](.claude/skills/jr-motion/SKILL.md).

## Repository map

```
.claude/skills/jr-motion/SKILL.md   main rulebook: brand, workflow, presets, voice, sound, Drive (Banglish)
account-skills/                     skills for upload to claude.ai (Settings → Capabilities → Skills)
  long-2d-video/  (+ .zip)          Long 2D: SKILL.md + engine/ (Bangla + English)
  short-3d-video/ (+ .zip)          Short 3D: SKILL.md + kit/ (Bangla + English)
  jr-style-video/ (+ .zip)          older account skill (kept as is; jr-motion wins inside this repo)
categories/                         one folder per video category: look, rules, where the code is
  README.md                         category index
  long-2d/  short-3d/  stickman-motivation/  documentary/
references/                         reference videos (REFERENCES.md), style board, research PDFs, demo frames
assets/brand/                       JR logo, profile photo (Follow card)
ideas/                              IDEAS.md (user's topic list), PERFORMANCE.md (views → next decisions)
videos/                             source of finished videos (one folder per video)
demo/                               experiments and comparisons (not part of the workflow)
tools/zip_skills.sh                 rebuild the skill zips after editing account-skills/
CHANGELOG.md                        version history of this setup (update it on every change)
```

## Where files live
- **Code and rules:** this repo.
- **Videos and reference videos:** Google Drive, folder "Claude video project" (ids in `CLAUDE.md`). Finished files: long → "YouTube", short → "Facebook". Video files are not committed here.

## Environment (for an AI running in the cloud)
Python 3 + numpy, ffmpeg, Node 22+, Playwright Chromium. Long 2D also needs `skia-python` (and `libegl1` on Linux); its `scripts/setup.sh` installs everything. Short 3D needs nothing from the network: three.js and fonts are vendored. Voices come from ElevenLabs (connector or the user's upload).

## Conventions
- Language in chat with the user: Bangla script. On-screen text: Bangla (English allowed in Long 2D / Short 3D when the user asks).
- Versions: every change to rules or skills gets a `CHANGELOG.md` entry; skills carry `version:` in their front matter.
- Output names: `<topic-slug>_v1.mp4`, then `_v2`, `_v3`; never delete old versions.
