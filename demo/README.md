# demo/ — experiments (not part of the video workflow)

- `soldier-short/`: first full render with the 3D Animation kit ("The Soldier Who Never Left", 19 s, ElevenLabs voice; picture time-warped to the new voice with `warp.py` + `render_warp.mjs`).
- `style-demos/`: the same 8 s story (a soldier guards a bridge for 30 years) in 9 styles, silent, plus a comparison reel with pros/cons. Used on 2026-12-02 to decide the final setup: keep 2D Animation (Animated Story + ReachMora merged), 3D Animation, presets Kagoj and Rong; drop Stickman Story, Chalk and Khata.
  - `html/`: HTML styles (presets, stickman, documentary), `tools/render_html.mjs` renders them frame by frame.
  - `tools/aivxer_demo.py`: the Animated Story clip; `tools/gen_stickman.py` needs the removed `categories/stickman-story/` (git history) to rebuild.
  - Rendered frames and MP4s are not committed.
