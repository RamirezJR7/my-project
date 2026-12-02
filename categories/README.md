# Video categories

Every category has its own folder with a `README.md` (look, rules, where the code is).
No category named ("video banao <topic>") = the normal **explainer** from `jr-motion` (preset 1 · Kagoj or 2 · Rong).

| Category | Folder | Format | Language | Trigger (user says) | Engine |
|---|---|---|---|---|---|
| **Long 2D** | `long-2d/` | 16:9, 3-15 min (YouTube) | Bangla / English | "long 2D video banao <topic>", "animated story video banao <topic>" | skill `account-skills/long-2d-video/` (skia, Python) |
| **Short 3D** | `short-3d/` | 9:16, 20-60 s (Reels/Shorts) | Bangla / English | "short 3D video banao <topic>", "3D short" | skill `account-skills/short-3d-video/` (three.js) |
| Stickman Motivation | `stickman-motivation/` | 9:16 or 16:9 | Bangla | "stickman motivation video banao <topic>" | HyperFrames (`demo_build.py`) |
| Documentary | `documentary/` | 16:9 (9:16 possible) | Bangla | "documentary video banao <topic>" | HyperFrames + three.js (`demo_build_v2.py`) |

Removed (user decision, 2026-12-02): **Stickman Story** (didn't like it; still in git history). **Animated Story** was merged into **Long 2D**.

Adding a category: new folder + `README.md` + a row in this table + a line in `../CHANGELOG.md`.
