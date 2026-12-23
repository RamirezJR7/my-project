---
name: 3d-animation
version: 1.21
description: "3D Animation: make a vertical (9:16) animated cartoon short, 20 s to just under 3 min (length follows the topic), in Bangla or English: flat 2D bean-head cartoon characters in a colourful inked 3D world (three.js) with gliding cameras and depth of field. Writes the script, then turns the user's voiceover into a finished MP4 with music and SFX at half the voice level. Use for any cartoon short or Reels/Shorts story video in Bangla (বাংলা) or English. Trigger when the user says '3D animation banao', '3d animation video banao', '3D short banao', 'short 3D', 'cartoon short banao'. Not for long videos (use 2d-animation) or a plain 'video banao' explainer."
---

# 3D Animation (Bangla + English): idea → script → voiceover → finished MP4

**Use this for shorts only (20 s to just under 3 min, the Reels/Shorts limit).** It is the most expensive style per second (each new world is code, and CPU WebGL renders at ~2-5 s per frame), so long 16:9 videos use the 2D Animation skill instead.
**Length follows the topic (user 2026-12-03):** if the topic needs more time than the length asked for to be explained clearly, say so and give the honest length (e.g. "this needs about 2.5 min"); never squeeze a big topic into 1 min. The AI-town video was asked as "up to 1 min" and became 2.5 min after the user asked "why only 1 min?". A 3 min short is ~5,400 frames: about 40-60 min with 4 render processes (4.8).

## Language (one skill, two languages)
Everything is identical except the words:
| | Bangla | English |
|---|---|---|
| Script | everyday Bangla, ~3 words/s (20 s ≈ 60 words), numbers as words, sentences end with `।` `?` `!` | ~3.7 words/s (20 s ≈ 75 words) |
| Diegetic text (signs, carved messages) | Bangla via the `TEXT` table in `story.js`, font BnSerif (Noto Serif Bengali) / BnSans (Baloo Da 2); drawn word by word so letters stay joined | English, DejaVu Serif |
| Render | `LANG_VIDEO=bn node render.mjs ...` (page gets `?lang=bn`) | `node render.mjs ...` |
| Timing | `timing.py` splits at `।` and counts Bangla syllables (pause-based alignment) | whisper if installed, else pause-based |
| Voice | Gemini male voice (`tools/gemini_tts.py`) | Gemini male voice |

Ask once which language if the user didn't say (default: the language they write in). The same project can be rendered in both languages if the voice and `TEXT` are given for each.

The look: flat 2D bean-head cartoon characters (canvas-drawn "cards" with plum outlines) in a colourful 3D world with black ink outlines, painted textures, depth-of-field and gliding cameras. The output is 1080x1920, 30 fps, exactly as long as the voiceover. The user's voice is unchanged (except the over-limit option in Rules). The music bed and SFX are synthesized and sit at **50 % of the voice level**. Proven on "The Soldier Who Never Left" (19.7 s, 8 shots), in English and Bangla.

## Rules
- **Every scene looks different (user rule, 2026-12-02):** each scene of the story happens in its own place or a clearly changed setting (different location, time of day day/dusk/night, weather, props, camera angle or distance). Never keep one backdrop or one frame for the whole video (e.g. the bKash video looked like one template); the art style stays the same throughout. **Time of day follows the story:** night if the scene happens at night, day if it happens in the day; no forced mix and no default.
- **No empty areas in the frame (user rule, 2026-12-04):** big blank parts of the frame (a bare wall, flat grass, empty sky or floor) look unfinished. Fill them with things that fit the place: posters, shelves, plants, people in the background, vehicles, birds, wires, shop signs, furniture. Keep the subject clear and the subtitle strip (y 920-1340) readable. dhaka-bhumikompo v1 had bare walls in the lift and stove shots, flat grass around the map, and empty sky and field in the street shot.
- **JR logo in the scene (JR channel):** in 2-4 shots put the channel logo (`tools/jr_brand/jr_logo.png`) on a real object (a sign, poster, crate, bus or wall) as a textured plane; paint it straight on the surface or fill a picture frame with it (no black box needed); keep the centre watermark small and light (~12 % width, 7 % opacity); the corner JR watermark stays fixed top-left for the whole short (it does not move). **Corner-logo animation only 1-2 times (user 2026-12-05):** a TV-style intro at the start (glitch build, shine, @handle bar), plus one ident at ~50 % only when the short is 60 s or longer; still in between. Make the clips with `JR_WM_ONLY=1 JR_WM_W=108 JR_WM_TOP=80 python3 tools/jr_brand/anim_cards.py brand/wmanim` (+ `ffmpeg -i brand/wmanim/wm_intro.mov brand/wmanim/wm_intro/%03d.png`, same for `wm_ident`) and composite every frame with `python3 tools/jr_brand/brand_short.py frames frames_final <total_frames> <follow_card_start_s>`.
- Stories, characters and shots are always original. Never recreate another creator's video shot for shot. Offer an original take on the same idea instead.
- No real, named living people as characters, and no brand mascots or logos, **except** when the story is about those brands or teams and the user asks (user 2026-12-03: AI models as "players" wear jerseys in their own colour with their logo, e.g. Claude orange + Claude mark). Draw a simplified mark yourself (`teamLogo` in `roman.js`), never paste official artwork, and add "the animation is a dramatisation" to the post text.
- **Captions on, 3D Animation only (JR channel, user 2026-12-02; other categories keep the jr-motion subtitle style):** one word at a time: only the word being spoken is on screen (small pop-in), synced to the voice; no full lines. Big (~6-7 % of frame height), shrink only for a very long word, above the bottom 30 % safe zone. Tool: `tools/jr_brand/subtitles_short.py`.
- Never edit or re-time the voice. The picture is timed to it, and every visual reaction lands 0-3 frames before its word.
  - **One exception, voice over the limit (user 2026-12-03):** if the upload is longer than the platform allows (Reels/Shorts: 3 min), ask with AskUserQuestion before anything else: the user re-records a shorter take / you tighten it / cut lines from the script. If they pick "you tighten it": shorten every pause longer than 0.4 s to 0.4 s (ffmpeg `silencedetect` −35 dB, 0.3 s; 10 ms fades), then `atempo` up to 1.12 (pitch unchanged) until it fits, never cut a word, keep the original file, and check each line's first word with a transcription (ElevenLabs `creative_transcribe_audio`). AI-town: 3:52 → 2:55 this way.
- **Audio levels:** the music bed sits at 50 % of the voice level (−6 dB, gated RMS). SFX sit at 50 % or slightly less, with peaks capped so no hit pokes out over the narration. Always mix with `mix.py`, never by hand. Use no ducking or compression that would change this ratio; only one linear gain plus a peak limiter goes on the whole mix.
- **Clothes, hair and roles (jr-motion rules, all videos):** clothes match the story's era (history → that period's dress, current events → modern clothes) and each character's role (players → team-colour jersey + logo, researchers → lab coats); hems stay plain (no cut coat tails, no odd skirts). Hair is never the same for everyone (`castLook`), and women look like women (long/tied hair, lashes, light blush).
- Keep the user informed with a task list. **Send a character sheet and wait for the user's OK before the shot stills (4.4)**, then a stills contact sheet before the long render.

## Stage 1: Intake (always first)
If an audio file is already attached, skip to Stage 4. If a script was also given, use it for the timing.
Otherwise ask one AskUserQuestion (or plain text if that tool is missing): **"Where are you starting from?"**
- **Voiceover ready** (they uploaded one): use it, plus the script text if they have it (the script makes the timing exact). Go to Stage 4 when it arrives.
- **I have a script, need the voiceover**: tighten the script per Stage 3 if needed, make the voice yourself with Gemini (see Stage 3), then go to Stage 4.
- **Need video ideas and a script**: go to Stage 2.
Also ask the target length if they haven't said. The default is 20-30 s; anything up to just under 3 min is allowed when the topic needs it (see "Length follows the topic").

## Stage 2: 10 video ideas
Give 5-8 ideas in one reply (research on vidIQ when available: outliers, trending, keyword demand), numbered, and ask the user to reply with a number (or "more"). Each idea gets:
- **Title** (5-8 words, curiosity-driven, e.g. "The Soldier Who Never Left").
- **Hook line**: the first spoken sentence, a paradox stated as fact ("A man sold the Eiffel Tower. Twice.").
- **The twist** in one line (the ironic payoff that ends the video).
- **Why it animates well**: the 2-3 big visual moments (a collapse, a reveal, a chase).
- **True or legend**: say plainly whether it is documented history, a disputed account or folklore.

What makes an idea "perfect" for this format:
- One surprising story with a physical cause and effect you can show.
- A clear everyman character, stakes that escalate, and a twist in the last line.
- A setting that can be built from simple 3D shapes plus cartoon cards (towns, bridges, ships, castles, deserts, labs, palaces).
- Mix the 10 across eras and themes: ancient, medieval, 1800s, modern, science, animals, inventions, disasters, weird laws, lucky accidents.
- For anything presented as true, verify the key facts with a web search before offering it. Don't present a viral legend as fact. If the user wants it anyway, frame it as "legend says".
- No real living people as the butt of a joke, nothing graphic and nothing political.

## Stage 3: Script (after they pick)
Write the narration only (no stage directions in the spoken text), sized at about 3.7 words/s in English (20 s ≈ 75 words, 30 s ≈ 110, 60 s ≈ 220) or about 3 words/s in Bangla (20 s ≈ 60, 30 s ≈ 90, 60 s ≈ 180). **For 1.5-3 min Bangla scripts size at ~2.4 words/s** (2.5 min ≈ 360 words, 3 min ≈ 430): real voiceovers pause more on long scripts (AI-town: 419 words came back as 3:52 with pauses), and ask for short pauses in the recording tips. Formula:
1. **Hook** (sentence 1, no setup): the absurd fact.
2. **Setting** in 1-2 lines: when, where, who, a concrete detail.
3. **Escalation**, 2-4 beats, each bigger. Others doubt or mock. Use one exaggeration joke.
4. **Mystery or pivot**: "But when..." / "You see," introduces the real mechanism, often with an everyday analogy.
5. **Twist / payoff**: short, ironic, and the last words of the video.
Use plain spoken English (or everyday Bangla, no full English sentences), short sentences, and numbers written as words. Never describe what the viewer already sees.

Then reply with:
- The script in a copyable block, with the word count and estimated length.
- A one-paragraph visual plan (the shots you'll animate).
- **Voice (user rule, 2026-12-11, every video, every category): you make it yourself with Gemini** (`python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav`). Model always `gemini-3.8-flash-tts`, a male voice (default Charon, which the user calls "Bodi"), the user's storyteller style (use this full style or no style at all, never a shortened or changed one; the tool drops the style by itself if the full style fails, never ask the user). Do not ask the user to upload a voice and do not check ElevenLabs for the voice. Only if Gemini cannot make it (tool exit code 3: daily quota or error) give the user `voice_script.txt` and ask for an upload. **Script wording (user rule, 2026-12-12, replaces the earlier colloquial rule): write `voice_script.txt` in pure, standard, book-style Bangla (শুদ্ধ প্রমিত বাংলা) so it sounds professional.** Standard verb forms: হয়েছে, করেছে, দিয়েছে, গিয়েছে, বলেছে, ছেড়ে দিয়েছে (not the colloquial হইছে, করছে, দিছে, গেছে); formal pronouns (আপনি, not তুমি); clear complete sentences, no slang and no regional or invented dialect. The tool writes `voice.wav` and `voice.lines.json`. If the user uploads a voice anyway, use theirs.
- Then go on to the build; do not ask the user for a voiceover.
Keep the final script text. It drives the timing in Stage 4, so no speech recognition is needed. If they recorded a changed version, ask for the final text.

## Stage 4: Build the video (after the voice exists)
Do everything from here without stopping, except one stop for the character sheet OK (4.4). Ask otherwise only if the timing cannot be resolved.

### 4.0 Get the kit
The code kit ships **inside this skill folder** at `kit/` (engine, tools, worked example, Bangla fonts, plus vendored three.js r160 and the `toon.ts` Pen library from github.com/mromidev/claude-animated-shorts, both MIT). Locate the folder with `find / -name SKILL.md -path "*3d-animation*" 2>/dev/null` and treat its `kit/` as read-only.

Then run `bash <skill>/kit/tools/setup.sh ~/shorts/<slug>`. It copies the engine and tools into the project, installs the vendored three.js, strips the types from `toon.ts` with Node 22 `module.stripTypeScriptTypes`, and links Playwright. No network is needed. If the vendored files are missing, it falls back to npm or a git clone.
- Requirements: Node 22.6+, Python 3 with numpy + Pillow, ffmpeg, and Playwright with Chromium (`npm i -g playwright && npx playwright install chromium` if missing).
- If package registries are blocked, git over GitHub usually works. Never disable TLS or route around the proxy.
- Chromium: use the pre-installed Playwright browser with `--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`. That gives CPU WebGL at about 3-10 s per frame.

### 4.1 Timing
Run `python3 timing.py voice.mp3 script.txt --out work`. **Gemini voice (`voice.lines.json` exists): always add `--lines voice.lines.json`**, so each paragraph clip is aligned on its own and no phrase slips into the next paragraph (without it, bijoy-dibos-1971_v1 had pictures and captions 2-6 s behind the voice).
- Gemini voice made before 2026-12-16 (setup v2.65) ends every clip with a ~0.16 s buzz (a click at each cut): run `python3 tools/gemini_clean_voice.py voice.wav voice.lines.json voice_clean.wav` first. `tools/gemini_tts.py` now strips it itself.
- With whisper or faster-whisper installed, it uses word timestamps.
- Otherwise it aligns script phrases (split at punctuation) to silence-detected speech segments, with a DP that matches syllables to duration and penalises sentence ends inside a segment and long gaps inside a phrase.
- With no ASR and no script, ask for the script. Claude cannot hear audio.
- Check `work/phrases.json`: pauses should fall at sentence ends. Total frames = round(duration × 30).

### 4.2 Shot plan (`work/PLAN.md` before code)
Make one row per shot: frames, words, setting, light, camera move, characters/poses/expressions, effects and SFX cue.
- Frame 0 is already the hook image.
- Usually one shot per phrase. Merge tiny phrases into the next shot.
- Illustrate every sentence literally. Props carry the jokes.
- Vary shot sizes: hook MCU → wide reveal → two-shot → insert close-up on the key object → reaction close-up → environment move for the payoff.
- Use light for beats: day for normal, golden for decline or drama, night-blue for explanation. A time jump gets a 6-frame white flash.
- The twist line gets a sting (music stops, low hit, push-in with roll). The last shot's physical payoff lands on the final word.

### 4.3 World (`web/main.js`)
Keep the engine sections: toon materials, ink contract, `add`/`tbox`, sky, lights, cards, render targets/post, `applyLight`, `drawActors`, `swapForNd`, `renderFrame`. Replace the example world between `// ---------- world ----------` and `// ---------- cards ----------`, plus the story parts of `worldState()`.
- Build from primitives with painted canvas textures (`paint.js`: planks, beams, rotten wood, stone, moss/ivy, grass, dirt, plaster, roof tiles, marble, banners, carved text). Write new painters in the same flat-with-dark-seams style.
- Use `tbox` for constant texel density, a 2-step toon gradient, and fog = horizon colour.
- Background: hills (half-buried spheres), mountains (cones + snow caps), cypress/pine trees, distant houses, painted cloud billboards.
- Set pieces (collapses, falls, doors) are pivoted groups driven by 0..1 progress from `worldAt(f)`, with eased and staggered parts.
- Curved diegetic text uses planar UVs. Check it isn't mirrored.
- **All on-screen words go in `TEXT` in `story.js`** (`TEXT.en`, `TEXT.bn`), never hard-coded in a painter. Painters take the lines as an argument (see `helmetInside(reveal, lines)` in `paint.js`). Bangla must be drawn as whole words (`isBn()`): per-letter drawing breaks conjuncts.

### 4.4 Cast (`web/roman.js` → `web/toon.js`)
- `romanFront(p, outfitKey, opts)` draws on a 600x1000 design canvas with soles at y=975. The card is 2.25 m tall, so 1 unit = 0.00225 m.
- Add outfits to `OUTFITS` (tunic/cape/armor/helmet/hair/cap/beard/apron/dress/toga) and new headgear and props in the same style.
- Arm poses: hang, spear, point, up, wave, hip, belly, temple (+swirl), lift, reach (+lift), cheek, shield, cross, thumb.
- Expressions: the toon.ts FACE set plus snore, stubborn, squint. Extend FACE for more.
- **Modern cast options** (all optional, old outfits unchanged):
  - `suit: true`: modern office suit (jacket in `tunic`, `shirt`, `tie` or a pin, lapels, `pants`, `shoe`); plain hems. `coat` adds the long lab-coat V.
  - `jersey: true`: sports/team kit: jersey in `tunic` with darker side panels, `trim` collar/stripes/cuffs, short sleeves, `pants` (track pants with a trim stripe), `shoe` (white trainers), `logo` on the chest: `"claude" | "grok" | "gemini" | "gpt"` (simplified marks), any 1-3 letters (e.g. `"FCB"`), or a function `(p, x, y, r, u) => {...}`.
  - `female: true`: lashes, light blush, slimmer shoulders. `hairStyle`: men `crop | spiky | quiff | curly | buzz | sidepart | headband | cap`, women `long | pony | bun | bob | braids | curlyLong`.
  - `castLook(v, teamOffset)` returns `{ hairStyle, hair, female }` so a crowd never shares one haircut (every 4th, `v % 4 === 1`, is a woman). Example: `{ jersey: true, tunic: "#d9774f", trim: "#fbf1e3", pants: "#3b2f2c", shoe: "#f4f2ec", logo: "claude", skin, ...castLook(v, 0) }`.
- Rebuild after edits with `cat web/toonbase.js web/roman.js > web/toon.js`.
- **Character sheet before anything else is rendered (user 2026-12-03):** draw every character (each team/role, men and women, every hair style used, the named heroes) on a test page and shoot it with `node shot.mjs test.html stills/cast.png 2400 1200` (2D canvas cards via `T.romanFront` / your cast file; add a 2x close-up row of faces, hair, clothes and logos). Send it and wait for the user's OK. On AI-town, clothes and hair were changed twice after the render had started, and each change meant re-rendering every frame.
- Billboards turn on yaw only, get a contact blob and an alpha-tested shadow, and are never inked by the world pass.
- Build card keys from `q()`-rounded values (so the canvas redraws only on visible change).
- A detached part (e.g. a lifted helmet) is its own card, aligned with `headCenter(seed)`: y = DECK + (partY − hc) × 0.00225.

### 4.5 Motion: smooth and alive (`web/motion.js`)
- **Cameras**: `camFromKeys(keys, f, {kicks})`. Use smootherstep glides (18-45 f), `easeOut` for reveals and whips, and `path` via-points (Catmull-Rom) for curved moves. Every hold creeps and nothing is static for 4+ frames. Use 3-5° rolls on drama and 7-frame flip-shakes on impacts.
- **Continuity**: prefer continuous moves (pull back from a close-up into the wide, rack focus, crane through the deck, push into an object). Hard cut only on place or time jumps, with a flash.
- **Characters never freeze**: apply `idle(f, seed)` to every card, `blinkAt` blinks, and head bobs on stressed words.
- **Actions**: anticipation → `back` overshoot → `spring` settle. A stamp is a 2-frame dip + dust puff + kick. Laughs are an alternating tilt + bob.
- **Secondary motion**: banner cloth waves, leaves/dust/drips/Zzz effect cards, flowing water. Something always moves.
- **Walks**: `walk()` gives distance + step phase. Feet planted, bob 3-7 %.
- **Lens**: DOF on close-ups and mediums (cInf 8-14 px), focus on the eyes. Wides are sharp. Racks take ~14 f.

### 4.6 Look check (before the full render)
Render stills at each shot's middle plus the transitions and key actions: `node render.mjs stills/a "5,40,..."` (Bangla: prefix `LANG_VIDEO=bn`) then `python3 sheet.py stills/a stills/sheet_a.jpg`. Look at the sheet and fix these traps:
- **Narrow vertical frame**: horizontal half-width = d·tan(hfov/2), with hfov = 2·atan(tan(vfov/2)·0.5625). At 4 m and fov 40 that is ±0.8 m, so stage characters in depth.
- Railings or posts across faces (camera inside the rail or ~2.5 m up). The camera path through houses, roofs or bushes. Foreground props under ~2 m away. The hero hidden behind a pillar.
- Mirrored text. A detached-part card offset the wrong way.
- **Labels and name tags never cover a face:** put them above the head (AI-town: "অপরাধ: ০" sat on Claude's face at y 1.34; fixed at 1.66 with a smaller scale) and below the top 14 % line. Long labels must fit their card (shrink the font when the text is wider than ~480 px) or break into two lines with `\n`; big words go in the y 920-1340 strip or above it, never in the bottom 30 %.
- Extrude material groups: 0 = caps, 1 = sides+top.
- Missing ink: debug the edge-only output. Ink radius ~2.5 px at 1080. The sky counts as far depth, not a card.
- **Glitch check (user 2026-12-03, AI-town v1 shipped with 7 visible glitches):** make a sheet of every shot's start, middle and end frame (not only the middle) and check each of these before the render:
  - **Nothing inside anything.** A character card standing inside a table, desk, bed or wall footprint is cut by it: keep every character at least 0.4 m outside the prop's footprint (AI-town: voters at z −12.45 inside a table spanning −13.6..−12.4). Give a table a front cloth when people stand behind it, so they read as *behind* it.
  - **Random placement needs a spacing check.** Houses, crates or trees scattered with `rng()` must be rejection-sampled: no two closer than their radii, clear of landmarks, and clear of the paths that walking characters take in the shots where they are visible (AI-town mini town: houses inside houses).
  - **Texture size matches the close-up.** A canvas seen full-frame needs ≥1024 px on its long side (draw with `g.scale(k, k)` and keep the coordinates). A 256 px calendar looked blurry at 00:21.
  - **Symbols drawn by hand get their own look.** ✓, ❌, arrows and icons: render one still close and check the strokes (AI-town: a stray third stroke turned ❌ into ✱).
  - **Speech bubbles, "?", "!" and name tags sit above the head or beside it, never on it**, and slightly nearer the camera (~0.3 m) with a higher `order`, so the two cards do not z-fight. If the head reaches the frame top, tilt the camera or put the bubble beside the head; a bubble half out of frame is also a glitch.
  - **No empty areas (user 2026-12-04).** On every still, look for big blank parts of the frame (bare wall, flat floor, empty sky or grass) and add fitting set dressing before the render.
  - **Devices and props are complete.** A laptop has keys and a touchpad, a phone has a screen, a door has a handle. A flat grey slab reads as missing.
Send the sheet to the user with a one-line shot summary, then start the full render.

### 4.7 Sound (`audio.py` → stems → `mix.py`)
**Realistic sound effects (user 2026-12-23, all videos):** use real recorded effects, not the synths in `audio.py`. Find them with a sound library (vidIQ `vidiq_sound_effect_search`, free; download the WAVs into `sfx/` straight away) and place them on the cue table. If no fitting recording exists, use another real sound or leave the moment silent. Never repeat one sound rapidly (16 fast ticks for street lamps and a synthetic door scrape were rejected). Do not commit the files.
**Soft hits (user 2026-12-23, all videos):** every whoosh and impact is very soft and low: about a quarter of the normal effect level, highs cut (low-pass around 700 Hz). No drum-like thuds, hard hits or bass drops; for a dramatic moment (blackout, black card) use a gentle power-down or fade, or silence. Lower these cues in `audio.py` before `mix.py`.
Rewrite the cue table for the story; the synths are only for the music bed. `audio.py` writes only stems (`music.wav`, `sfx.wav`).
- Music: a soft, calm bed (piano, pad, light plucks; no hard kick or snare). It stops at the twist line, then a low drone continues.
- SFX on events (in frames/30): soft whooshes on big moves, a soft tap on stamps, a low rumble on collapses, scrape on metal, ting on reveals, sting on the twist, creaks, snap, splash, snore, leaves, water ambience.
- Mix with `python3 mix.py voice.mp3 music.wav sfx.wav`. It sets music to exactly 50 % of the voice's gated RMS (−6 dB) and SFX to 50 % with peaks capped at 0.7× the voice peak. It prints the measured levels: confirm music shows −6.0 dB vs voice and SFX is at or below that.
- Lock picture timing before making sound. Any timing change means re-running audio.py and mix.py.

### 4.8 Render + finish
- Run `node render.mjs frames "0-<N-1>"` (Bangla: `LANG_VIDEO=bn node render.mjs ...`) with Bash `run_in_background`, watched by a Monitor loop that reports progress and catches errors or process exit. `RESUME=1` continues after an interruption. Don't run heavy Python at the same time on small machines.
- **4 CPUs → 4 processes (AI-town: ~135 frames/min vs ~80 with 2):** `render.mjs` skips a frame that already exists at the moment it reaches it (with `RESUME=1`), so run two forward halves plus the same halves backwards, and they meet in the middle with no double work: `RESUME=1 node render.mjs frames "0-M"`, `RESUME=1 node render.mjs frames "M+1-<N-1>"`, `RESUME=1 node render.mjs frames "$(seq M -1 M/2 | paste -sd,)"`, `RESUME=1 node render.mjs frames "$(seq <N-1> -1 <N-1-M/2> | paste -sd,)"`. Check with `top` that the CPUs are busy before adding more.
- Run `bash finish.sh "Title"`. It measures the mix and applies one linear gain to about −14 LUFS plus a −1 dBFS peak limiter, encodes H.264 CRF 17 + AAC, runs freeze/black and loudness QA, and writes `out/qa_sheet.jpg`. Look at the sheet. Frozen spans ≥0.4 s or black frames need a fix.
- **Fixing glitches after delivery (partial re-render, `_v2`):** keep the old `frames/` and `frames_final/`. Fix the code, render 3 sample frames per shot (start, middle, end) and diff them against the old frames with PIL. Any shot whose samples differ is re-rendered **whole**, never half a shot. `cp -al frames frames_v2`, delete those shots' frames, then render them with `RESUME=1` (4 processes); the same for `frames_final_v2`, re-running only those ranges through the per-frame brand/subtitle compositor (AI-town: `brand.py frames_v2 frames_final_v2 a b`); then `FR=frames_final_v2 bash finish.sh "<slug>_v2"`. Delete before writing: the copies are hard links, so writing into an existing file would change v1 too. AI-town v2: 27 of 50 shots, 2780 frames, ~25 min.
- Deliver the MP4 **to the user as a file** (SendUserFile or a download; they keep it / upload it to Drive themselves) and a few lines on what each shot shows. Offer captions, tweaks, or the next idea from the list.

## Engine gotchas (kept in the kit; keep them if rebuilding)
- `#include <fog_vertex>` / `<fog_fragment>` go on their own lines.
- The final pass writes `linearToOutputTexel(...)` (render targets are linear HalfFloat).
- The normal+depth pass swaps materials per mesh: world → normal/depth, cards → alpha-tested mask (rgb 0, a = depth), blobs/clouds/sky hidden, water → flat normal. Fog and shadows are off during it.
- Ink goes on the near side of depth jumps only. Creases come from the normal dot. Card neighbours are skipped. Ink fades at ~140-520 m.
- DOF: 48 taps with a per-sample CoC test (no foreground bleed).
- The sun comes from az/el per light preset. The shadow camera is centred on each shot's action.

## Architecture (reference for editing the kit)
- `web/index.html` loads `main.js` (ES module) over a local HTTP server.
- `main.js`: renderer, toon materials, world, cards (1200x2000 CanvasTexture planes, origin at soles), passes colour (RT samples 4) → normal/depth → ink+grade (saturation, gain/lift, vignette, flash) → DOF to screen. It exposes `window.renderFrame(f)` and `window.ready`.
- `story.js` exports SHOTS, `shotAt`, `camAt`, `dofAt`, LIGHTS/`lightFor`, `worldAt`, `actorsAt(f, T)`, `fxAt(f, T)`. All are pure functions of the frame.
- `render.mjs`: Playwright → `renderFrame(f)` → `toDataURL('image/jpeg', .95)` → `frames/f0000.jpg`. `shot.mjs`: screenshot of any test page in `web/` (character sheets).
- `mix.py`: gated-RMS level lock (music and SFX at 50 % of the voice). `finish.sh`: linear loudness gain, limiter, encode, QA.
- Characters: the Pen API from mromidev/claude-animated-shorts `templates/bridge/toon.ts`, extended in the same module scope by the cast file.
---
*3D Animation is built on the cartoon-short-kit and github.com/mromidev/claude-animated-shorts (MIT): toon.ts, look values and readability rules. Bangla support added for JR. Details: `CREDITS.md`.*
