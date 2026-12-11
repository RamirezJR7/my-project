# Category: 3D Animation (ছোট 3D ভিডিও)

**What:** vertical cartoon short, **9:16**, 20 s to just under 3 min (length follows the topic; user 2026-12-03), in **Bangla or English**. Flat 2D bean-head cartoon characters in a colourful inked 3D world (three.js) with gliding cameras, depth of field, painted textures, music and SFX at half the voice level.
**Trigger (user):** "3D animation video banao <topic>", "3D short", "cartoon short", "Reels cartoon".
**Shorts only.** It costs the most per second (each new 3D world is new code; CPU WebGL renders at ~3-5 s per frame, so 20 s ≈ 30-60 min). Long videos use [`../2d-animation/`](../2d-animation/).

## Where the code is
The kit and the full workflow live in the uploadable skill **[`account-skills/3d-animation/`](../../account-skills/3d-animation/)**:
- `SKILL.md`: intake → script → voiceover → timing → shot plan → world → cast → motion → look check → sound → render → finish, in Bangla and English.
- `kit/engine/`: three.js renderer (`main.js`), painted textures (`paint.js`), cast (`roman.js` on the `toon.ts` Pen library: Roman outfits plus modern suits, team jerseys with logos, 14 hair styles, women's look, `castLook`), motion helpers, Bangla fonts.
- `kit/tools/`: `setup.sh`, `timing.py`, `render.mjs`, `shot.mjs` (character sheets), `sheet.py`, `mix.py`, `finish.sh`.
- `kit/example/soldier/`: "The Soldier Who Never Left" (19.7 s, 8 shots). `?lang=bn` (or `LANG_VIDEO=bn`) renders the Bangla text version.
- `kit/vendor/`: three.js r160 and `toon.ts`, so setup needs no network.

## Language
All on-screen words live in the `TEXT` table of the project's `story.js` (`TEXT.en`, `TEXT.bn`). Bangla is drawn as whole words so conjuncts stay joined. The voice is recorded per language (ElevenLabs).

## Our rules on top of the skill (JR channel)
- **JR anti-copy:** small light centre logo (~12 % width, 7 %), corner watermark that stays fixed top-left for the whole video (3D shorts only; user 2026-12-02) and animates TV-style only 1-2 times: intro at the start, plus one ident at the middle when the short is 60 s or longer (user 2026-12-05; tool `tools/jr_brand/brand_short.py`), JR logo on scene objects when it fits (optional, 0-4 per video), follow card on the last line. Tools: `tools/jr_brand/` (9:16 follow card: `make_overlays_short.py <dir> "line 1|line 2"`).
- **Every scene looks different (user rule, 2026-12-02):** each scene of the story happens in its own place or a clearly changed setting (different location, time of day day/dusk/night, weather, props, camera angle or distance). Never keep one backdrop or one frame for the whole video (e.g. the bKash video looked like one template); the art style stays the same throughout. **Time of day follows the story:** night if the scene happens at night, day if it happens in the day; no forced mix and no default.
- **No empty areas in the frame (user rule, 2026-12-04):** fill big blank parts of the frame (a bare wall, flat grass, empty sky or floor) with things that fit the place (posters, shelves, plants, background people, vehicles, birds, wires, shop signs). Check this on every still. Details: skill Rules + 4.6.
- Workflow and brand rules: [`.claude/skills/jr-motion/SKILL.md`](../../.claude/skills/jr-motion/SKILL.md) (topic from the user, JR watermark, Follow card, 9:16 safe zone). The voice is made with Gemini (jr-motion Step 3); the finished MP4 goes to the user as a file and the user puts it in the Drive "Facebook" folder.
- Story and characters always original; no real living people; no brand logos unless the story is about those brands/teams and the user asks (simplified hand-drawn marks, e.g. AI models as players in their colour + logo; user 2026-12-03).
- **Characters (user 2026-12-03):** clothes match the era and the role, plain hems; hair varies (never one style for all); women look like women. Show the character sheet and get the OK before rendering.
- **Voice over 3 min:** ask first (re-record / Claude tightens pauses to 0.4 s + up to 1.12x / cut lines); details in the skill's Rules.

## Demos
- `demo/soldier-short/`: the first full render of the example (English voice, time-warped to a new ElevenLabs voiceover).
- `demo/style-demos/`: the 9-style comparison (3D Animation is clip 9).

## Channel
- 2D/3D Animation video upload hoy **notun YouTube channel @JR7WhatIf** e (explainer purono @AR_RAMIREZ7 e). Details: jr-motion section 0.
