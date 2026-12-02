# GEMINI.md

Gemini CLI loads this file automatically. All rules for any AI are in AGENTS.md (imported below); the repo map is in README.md and the exact commands are in docs/QUICKSTART.md.

@./AGENTS.md

Short version:
- Reply in Bangla script. The user gives the topic; never pick one.
- "video banao <topic>" → explainer (`.claude/skills/jr-motion/SKILL.md`, preset 1 · Kagoj or 2 · Rong).
- "2D animation video banao <topic>" (also "long 2D", "animated story") → `account-skills/2d-animation/SKILL.md` (16:9 long, Bangla or English).
- "3D animation video banao <topic>" (also "short 3D", "cartoon short") → `account-skills/3d-animation/SKILL.md` (9:16 short, Bangla or English).
- No Claude connectors here: make the voice with `tools/tts_elevenlabs.py` (needs `ELEVENLABS_API_KEY`) or ask the user to upload it, and give the finished MP4 as a file (the user uploads it to Google Drive).
