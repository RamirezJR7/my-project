# Video categories

Every category has its own folder with a `README.md` (look, rules, where the code is).
No category named ("video banao <topic>") = the normal **explainer** from `jr-motion` (preset 1 · Kagoj or 2 · Rong).

| Category | Folder | Format | Language | Trigger (user says) | Engine |
|---|---|---|---|---|---|
| **2D Animation** | `2d-animation/` | 16:9, 3-15 min (YouTube) | Bangla / English | "2D animation video banao <topic>" (also: "long 2D", "animated story") | skill `account-skills/2d-animation/` (skia, Python) |
| **3D Animation** | `3d-animation/` | 9:16, 20 s - 3 min (Reels/Shorts, topic onujayi) | Bangla / English | "3D animation video banao <topic>" (also: "short 3D", "cartoon short") | skill `account-skills/3d-animation/` (three.js) |
| Stickman Motivation | `stickman-motivation/` | 9:16, 60-75 s, one story | Bangla voice, English subtitle | "stickman motivation video banao <topic>" | skia, Python (`videos/baba-261/build/`) |
| Documentary | `documentary/` | 16:9 (9:16 possible) | Bangla | "documentary video banao <topic>" | HyperFrames + three.js (`demo_build_v2.py`) |

Removed (user decision, 2026-12-02): **Stickman Story** (didn't like it; still in git history). **Animated Story** was merged into **2D Animation**.

Adding a category: new folder + `README.md` + a row in this table + a line in `../CHANGELOG.md`.
