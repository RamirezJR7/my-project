# Category: 2D Animation (লম্বা 2D ভিডিও)

**What:** long-form 2D animated YouTube video, **16:9**, 3-15 min, in **Bangla or English**. Flat ink-on-paper cartoon with round-head puppet characters, night lighting, pop-in labels, stamps, documents, charts, counters and a polaroid ending.
**Trigger (user):** "2D animation video banao <topic>", "animated story video banao <topic>", "2D animation video", "business story video", "cartoon golpo" (long).
**For shorts (Reels/Shorts, 9:16) use [`../3d-animation/`](../3d-animation/) instead.**

## Where the code is
The engine and the full workflow live in the uploadable skill **[`account-skills/2d-animation/`](../../account-skills/2d-animation/)**:
- `SKILL.md`: the step-by-step workflow (topic → script → voiceover → storyboard → render → sound → MP4) and both languages.
- `engine/`: the Python renderer (`python3 -m engine <command> <project>`).
- `references/story-format.md`: every shot kind and field of `story.json`.
- `examples/`: `marshmallow` (English, 2:20), `bridge-guard-bn` and `bridge-guard-en` (same story in Bangla and English).

It is a **merge** of two kits that had almost the same look (user decision, 2026-12-02):
| From | What we kept |
|---|---|
| ReachMora 2D Long-Form (uploaded kit) | the base: `story.json` storyboard (no drawing code per video), shot library, sets, props, timing, music + SFX, render |
| aivxer "Claude 2D Animation Long Form" (the old `animated-story` category) | puppet look, **thick sleeves + trousers + shoes** (user's choice, see `legs_before_after.jpg`), **Bangla text** with HarfBuzz shaping (Atma / Galada fonts) |
| New | `"lang": "bn"` / `"en"`, Bangla digits on counters, Bangla sentence split (`।`) and timing, a `bridge` set |

Characters are free to add: every video gets its own cast (hair, outfit colour, glasses, beard, hat).

## Our rules on top of the skill (JR channel)
- **JR anti-copy:** small light centre logo (~12 % width, 7 %), corner watermark fixed top-left with a TV-channel-style intro (spins in, settles) and 3 short idents (~25/50/75 %), still in between (user 2026-12-04; it used to jump 3-5 times), JR logo on scene objects when it fits (optional, 0-4 per video), subscribe card in long videos (~30 % and ~65 %) and follow card on the last line, **both animated** (user 2026-12-04; `tools/jr_brand/anim_cards.py`, run automatically by `finish.py`). Same rules for long explainers (16:9). Tools: `tools/jr_brand/`.
- **No empty areas in the frame (user rule, 2026-12-04):** fill big blank parts of the frame (a bare wall, empty floor or sky) with things that fit the place and the era (furniture, posters, shelves, plants, windows, background people, vehicles, shop signs). Check this on every contact sheet. Details: skill Hard rules + 3.4.
- **Every scene looks different (user rule, 2026-12-02):** each scene of the story happens in its own place or a clearly changed setting (different location, time of day day/dusk/night, weather, props, camera angle or distance). Never keep one backdrop or one frame for the whole video (e.g. the bKash video looked like one template); the art style stays the same throughout. **Time of day follows the story:** night if the scene happens at night, day if it happens in the day; no forced mix and no default.
- Workflow and brand rules: [`.claude/skills/jr-motion/SKILL.md`](../../.claude/skills/jr-motion/SKILL.md) (topic comes from the user, JR watermark, Follow card). The finished MP4 goes to the user as a file; the user puts it in the Drive "YouTube" folder.
- Voice: **Claude makes it with Gemini** (`tools/gemini_tts.py`, male voice, user's style; jr-motion Step 3). If Gemini cannot, the user gets the script and uploads. The free Coqui Bangla voice is only for timing tests (user: "audio bhalo na").
- Script for business/story topics: `script_guide_business_story.pdf` (hook → setup → mechanism → conflict → turning point → payoff; never invent quotes, numbers or motives).
- No brand logos or mascots (a generic "COLA" bottle, not a real brand).

## Files here
- `script_guide_business_story.pdf`: script guide for animated business-story videos.
- `legs_before_after.jpg`: thin vs thick limbs (user picked thick).
- `original-aivxer/`: the original aivxer skill (`source/`) and our first Bangla demo build (`demo/`, the Coke 5¢ teaser). Kept for credit and reference only; new videos use `account-skills/2d-animation/`.

## Channel
- 2D/3D Animation video upload hoy **notun YouTube channel @JR7WhatIf** e (explainer purono @AR_RAMIREZ7 e). Details: jr-motion section 0.
