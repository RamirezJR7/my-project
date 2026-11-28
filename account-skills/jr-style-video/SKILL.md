---
name: "jr-style-video"
description: "Make a JR Style Bengali 'Why/কেন' animated explainer short or long video for Raj's faceless channel, from the topic Raj gives through voice, scene plan, preview and render."
---

# JR Style Video — v2.4

This skill makes animated Bengali "কেন?" explainer videos in JR Style for Raj's (JR's) channel on Facebook, Instagram and YouTube, for a Bangladeshi audience. Raj works only on a phone, is a student and is not an editor. Claude does most of the production. Raj gives the topic, changes one or two script lines, picks the voice from demos and gives the final OK. That is the channel's human touch.

Always talk to Raj in Bengali script. Keep everyday words in English (video, scene, hook, tips, sound, preview, render).

**If the `RamirezJR7/my-project` repo is in this session, its `jr-motion` skill (`.claude/skills/jr-motion/SKILL.md`) is the main rulebook: follow it, and use this skill only where that one is silent.** The repo also holds the logo, Raj's photo and the demo frames that this skill names.

## 1. Workflow — never change this order

1. **Topic:** Raj gives it. Never suggest or pick a topic yourself. If he gives none, only ask "কোন topic?".
2. **Script:** Write two files with the same number of words on every line.
   - `voice_script.txt`: numbers and hard terms spelled the way they sound, so the AI voice says them right (৫ → পাঁচ, 4K → ফোর কে).
   - `subtitle_script.txt`: normal spelling. This is what shows on screen.
   - Mark the key word of each line in **bold**.
   - Ask Raj to change one or two lines in his own words. Always use his edited lines.
3. **Scene plan:** First one line naming the style preset (section 3) and why. Then a line-by-line table with line, scene, what appears on which word, and sound. Wait for Raj's OK.
4. **Voice demos, then Claude makes the voice:** Before making any voice, give Raj three demos to listen to, one line each with the name, two or three words on how it sounds, and the link:
   | Voice | voice_id | Sound | Demo |
   |---|---|---|---|
   | **Tazim** (default) | `yBrGXLW1RaXDUjUf3kQi` | Bangladeshi, natural Bangla with some English, casual | https://storage.googleapis.com/eleven-public-prod/database/workspace/c6adb4ce539545e3b397d0626324b865/voices/yBrGXLW1RaXDUjUf3kQi/a902c7de-b791-4ba2-b109-e859a91fbcf3.mp3 |
   | Shadhin Bangla | `OHhJ32z5ulznaiTfV1cI` | warm narrator, documentary | the `preview_url` from `creative_list_voices` with `languages: ["bn"]` |
   | Rakib | `VizHiwkPO7hXc967v4tE` | deep, confident | https://storage.googleapis.com/eleven-public-prod/database/workspace/a31dee9abdd04f819514ce0fccba0279/voices/VizHiwkPO7hXc967v4tE/g4SJnnxbTxCR6tYPgSDI.mp3 |
   - If a link fails, get fresh `preview_url`s from `creative_list_voices` (`languages: ["bn"]`). Another voice that suits the topic may replace one of the three (for example Liza `pDooiQ9wKIe8k6NdwYPz`, female, energetic).
   - If Raj says "same" or doesn't choose, use **Tazim**. Don't generate until he has chosen, because each take costs credits.
   - Then Claude makes the voice with the ElevenLabs connector (`creative_generate_speech`, the whole `voice_script.txt`, one take, never call again to retry) and waits on `creative_get_flow_run_status`.
5. **Timing:** Get the time of every word from the audio (`creative_transcribe_audio` on the speech node, with word timestamps). If that isn't possible (no credits, or the voice came from another tool like Cartesia), align locally, then **check every line by listening**: transcribe the first ~1.5 s of each line and compare with the script's first words; fix any line that doesn't match. Also flag lines whose speaking speed is far off the average. Never render a long video until all lines pass this check, because one wrong line shifts every scene after it.
6. **Assets:** Draw each character and object as custom SVG, or use a cutout of a real object. Never use emoji. App logos come from the npm `simple-icons` package in their real colours.
7. **Build:** Build with HyperFrames (HTML to video). Every element appears on the exact word that names it.
8. **Preview:** First show the asset sheet (every SVG on one page with labels). Then show a lower-resolution preview with the voice (9:16 720×1280, 16:9 1280×720), only a short part, about 20–40 seconds, to save usage. Raj checks it on his phone.
9. **Fix:** Change only the parts Raj points out, never the whole video.
10. **Render:** Only after Raj confirms and the line check in step 5 has passed. Render in chunks of 20–30 seconds (cut points on whole frames, at scene starts), render the chunks without audio, join them, and add one separately mixed audio track (voice, music, sound effects) so the sound can never drift from the picture. After joining, grab frames at a few key words and confirm the picture matches the subtitle and voice.
    - Shorts/Reels: 9:16, **1440×2560**, 30fps.
    - Long video: 16:9, **3840×2160**, 30fps.
    - File name `<topic-slug>_v1.mp4`; fixes become `_v2`, `_v3`, and old versions are kept.
11. **Deliver:** Send the MP4 with a post **title** and a short **description**. **No hashtags** unless Raj asks; then give 3–5.

## 2. Script rules

- **Length follows the topic's depth, not a fixed number.** Go as deep as the topic allows: history or background, the real worry or catch, a twist, and what the viewer should do. The goal is that a viewer who connects wishes the video were longer and wants to watch more, which builds watch time and reach. Never cut useful depth just to hit a short length, and never pad with filler.
- **Shorts:** at least **1 minute**, longer when the topic needs it, up to the platform limit (YouTube Shorts allows up to 3 minutes). Usually about 20–30 lines.
- **Long video:** at least **8 minutes**, and longer is fine (15–20 minutes) when there is real depth. Add a new twist or question every 60–90 seconds.
- **Hook (lines 1–2):** Start with a surprise or a contradiction ("...কিন্তু তাহলে কেন?"). No intro, no greeting, no name intro.
- **Title:** A question ending in "?". Shorts titles in Bengali script, under 40 characters. Long: "বাংলা শিরোনাম? | English keyword".
- **Language:** Simple enough for a class 7 student.
- **Analogy:** One local analogy per idea, such as a rickshaw, a clay pot, the bazaar, cricket, rain, load-shedding or cold drinks.
- **End:** A one-line takeaway the viewer can tell a friend, then a comment question, Save, and Follow. Ask to share only when the tip is useful to send to a friend.
- **Facts:** Keep every fact correct. Check any number or cause you add with a web search. If something is a theory, say "বিজ্ঞানীরা মনে করেন". For dangerous work (mains wiring, touching lines) add "নিজে করবে না, ইলেকট্রিশিয়ান ডাকো".
- **Voice language:** Keep the voice mostly Bengali, with English words only where people naturally say them (single words like phone, data, charge). Never put whole English sentences in the voice, because Facebook may not monetize mixed-language reels.

## 3. Visual rules (same as `jr-motion`)

- **Font:** **Baloo Da 2** for everything, Bengali and English. ExtraBold 800 for headlines and key words, Bold 700 for subtitles, Medium 500 for small text. If the CDN is blocked, use npm `@fontsource/baloo-da-2` locally. Fallback: Noto Sans Bengali.
- **Style:** No single fixed look. Propose **one of four presets** per video in the scene plan (the numbers 1, 3, 4, 5 match `jr-motion`; there is no preset 2):
  | Preset | When | Background | Text | Accent | Look |
  |---|---|---|---|---|---|
  | **1 · Kagoj** | general tips, tech, fun facts | cream paper `#FBF6EF` with a faint grid; sometimes pure black `#000` scenes | `#14121A` (white on black) | red `#F00E14` (red glow on black) | cutouts of real objects, fast kinetic text, cream↔black flash |
  | **3 · Chalk** | science explanations, formulas, diagrams | blackboard green `#1F3B2F` with faint chalk dust | chalk white `#F1EFE6` | chalk yellow `#FFE27A` | hand-drawn SVG lines that draw on, chalk-style titles |
  | **4 · Rong** | problem solving, lists, step by step | flat teal `#0F8F86` | dark `#16302D` on cards, white on background | orange `#FF6A2B` (subtitle highlight yellow `#FFD166`) | white rounded cards with a hard shadow, flat icons, cards pop in |
  | **5 · Khata** | study, students, exams | notebook paper `#FDFDF8` with blue lines `#CFE0F5` and a red margin | pen blue `#1D3B8F` | red pen `#D7262B` (wavy underline on key words) | pen writing and crossing out, sticky notes, doodles |
- **Key word:** About 1.5× bigger, ExtraBold, in the preset's accent colour. It pops in on the exact word.
- **Subtitle:** Large, about **6% of the frame height**, at most two lines, centred, inside the safe zone. The current word is in the accent colour.
- **9:16 safe zone:** Nothing in the top ~14%, the bottom ~30% or the right ~12%, where Facebook, Instagram and Shorts put their buttons and captions. The subtitle's bottom edge sits about 30% above the bottom of the frame.
- **Characters:** Sometimes a cartoon character, when the story needs a person. Raj, a curious Bangladeshi boy with a big head and eyes that blink now and then, can be that character, drawn the same way every time. **Raj's shirt is never red** (blue by default) so he doesn't blend with the red accent.
- **Look of objects and characters:** Not plain flat fills. Give every SVG some depth: light-to-dark gradient shading, a soft drop shadow, thinner softer outlines, small highlights and details (iris colour, hair shine, cloth folds), so things look more real while staying drawn.
- **Brand:** Name shown is **JR**. **Every video and every preview always carries the JR logo watermark**: Raj's white glitch "JR" logo (red-cyan edges), made transparent (black removed), with no box behind it: blend it (difference blend) so it shows grey on light scenes and white on dark scenes. Top-left corner, just below the top ~14% margin (about 8–10% of the frame width, 50–60% opacity). Never a plain "JR" text circle instead of the logo. If the logo file isn't in the session, ask Raj to send it. Never put it on the right side or the bottom, where the platform buttons cover it. End card: comment question, Raj's round photo, JR logo with a short red-cyan glitch reveal, a small line of real app logos with handles (Facebook "Abdur Rahman", Instagram "@ramirez.jr77", YouTube "@AR_RAMIREZ7", small light-grey text), then a "+ ফলো করো" button with a cursor click. Logo and photo are in the repo's `assets/brand/`; never edit or AI-change Raj's photo.
- **Scenes:** A new scene on almost every line. In a short, never hold one scene for more than about 4 seconds.
- **Transitions:** Soft ones only (slide, scale, crossfade, zoom blur), no hard cuts.
- **Numbers:** Count up from zero.
- **Never use:**
  - emoji visuals
  - "Why Explainer" or any brand text other than JR
  - app screenshots (rebuild the app in code instead)
  - known cartoon characters
  - photorealistic fake people

## 4. Sound rules

- **Effects:** A whoosh on scene changes, a soft pop when something appears, a tick on clicks, keyboard sounds for typing.
- **Levels:** Voice around -16 LUFS, music around -30 LUFS. The voice always stays clearly on top. Long videos use only calm music.
- **Licensing:** Only royalty-free or self-made music and sounds.

## 5. Channel safety (YouTube, Facebook, Instagram)

- **Make every video feel different:** a new scene idea, new analogies and a new layout mix. Never copy the last video and only swap the topic, because template channels lose monetization.
- **No reused clips,** and nothing upsetting or shock-based.
- **Health or money topics:** Use cartoon Raj, never a realistic AI "expert". If a scene is photorealistic AI, remind Raj to tick the "altered/synthetic" label on upload.

## 6. Preview checklist (check before asking Raj)

1. Does every text and object come on the exact word?
2. Does anything go off screen, into the safe-zone margins or over the subtitle?
3. Can the subtitle be read on a phone?
4. Does music or sound drown out the voice?
5. Does any scene feel empty or too busy?
6. Is there any emoji? (There must be none.)
7. Is the JR watermark small, in the top-left and inside the safe zone, with no other brand text anywhere?
8. Does the end card show the right handles, the JR logo and Raj's real, unedited photo?

## 7. Folder per video

```
videos/
  01-matir-gondho/
    voice.mp3
    voice_script.txt
    subtitle_script.txt
    timing.json
    scene_plan.md
    post.txt      (title, description)
    assets/       (SVG characters and objects)
    matir-gondho_v1.mp4
```
When the repo is attached, also upload the final video and scripts to the Google Drive folder its `CLAUDE.md` names.

## 8. Improving the skill

When Raj points out a problem:
1. Fix that part first.
2. Suggest one short rule to add to this skill so the problem never happens again.
3. Once Raj agrees, add the rule and bump the version below.

### Version notes
- v2.4 (Nov 2026): length now follows topic depth. Shorts are at least 1 minute (up to the platform limit) and long videos at least 8 minutes with no fixed upper limit; scripts go as deep as the topic allows so viewers want more.
- v2.3 (Nov 2026): every line's timing is checked by listening before a long render (a wrong line had pushed scenes 2–3 s ahead of the voice), chunks render without audio and one mixed audio track is added after joining, and the watermark has no box behind it.
- v2.2 (Nov 2026): the real JR glitch logo is always the watermark (never a text circle), Raj's shirt is not red, objects and characters get shading for a more real look, and previews are short (20–40 s) after an asset sheet.
- v2.1 (Nov 2026): fixed the watermark spot to the top-left (the right side and the bottom are covered by platform buttons), added a rule against whole English sentences in the voice (Facebook monetization), noted the preset numbers match `jr-motion`, and added two preview checks for the watermark and the end card.
- v2 (Nov 2026): matched to the repo's `jr-motion` v1.1. Raj gives the topic; Claude plays three voice demos (Tazim default) and then makes the voice; Baloo Da 2; four style presets; large subtitles and safe zone; JR logo and end card; render 1440×2560 / 3840×2160; title and description, hashtags only on request.
- v1 (Nov 2026): first version, built from the research report, the Motion Skill Guide and Raj's preferences.