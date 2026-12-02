# GEMINI.md

Gemini CLI loads this file automatically. All rules for any AI are in AGENTS.md (imported below); the repo map is in README.md and the exact commands are in docs/QUICKSTART.md.

@./AGENTS.md

Short version:
- Reply in Bangla script. The user gives the topic; never pick one on your own. If they ask for ideas, give 5-8 animation-friendly ideas (vidIQ research where available).
- "video banao <topic>" → explainer (`.claude/skills/jr-motion/SKILL.md`, preset 1 · Kagoj or 2 · Rong).
- "2D animation video banao <topic>" (also "long 2D", "animated story") → `account-skills/2d-animation/SKILL.md` (16:9 long, Bangla or English).
- "3D animation video banao <topic>" (also "short 3D", "cartoon short") → `account-skills/3d-animation/SKILL.md` (9:16 short, Bangla or English).
- Voice: the user uploads it (make one only if they ask). Final: give the MP4 to the user as a file; they put it on Google Drive.
