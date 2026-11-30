# Category: Documentary Video (ডকুমেন্টারি / তদন্ত ভিডিও)

**Trigger:** user "documentary video banao <topic>" / "investigation video" / "documentary style" bolle ei category.
**Kon topic e:** itihash, rohossho, scam/tech/business er asol golpo, boro ghotona: jekhane tarikh, jayga, praman ache.
**Workflow:** `jr-motion` skill er step 1-6. Style + editorial niyom: ei file + `source/SKILL.md` (user er dewa "OP AI Documentary Style" guide, 2026-11-30), `source/references/style-guide.md`, `source/references/engine-guide.md`.

## Look (evidence board)
- **Ek tana camera** ekta boro board er upor (world 4000x2600): dhire push/pull/pan, halka tilt; hard cut na.
- **Card:** halka ghurano (±2-8°), naram chhaya, paper border: chobi card, map card, case notes (typewriter kagoj), counter card.
- **Rong:** gara teal `#16282A` board, cream `#EAE3D2`, sepia; **lal `#D0312D` shudhu** circle, underline, suto (string), pin, stamp e.
- **Font:** typewriter mono (FreeMono Bold) label/notes e; bold serif (Caladea Bold) year/shonkha e; Bangla serif (Noto Serif Bengali 800) thesis e. File: `assets/fonts/` (npm `@fontsource/noto-serif-bengali`).
- **Beat:** YEAR_CARD (dim + boro serif year), NAME_TAG (kalo tape label type hoy + lal leader line), MAP_PIN + lal route, CONNECT (lal suto pin theke pin), HIGHLIGHT/underline, circle, COUNTER, STAMP (1-2 ta, shake shoho), NETWORK_REVEAL (pull out, shob dekha jay), THESIS (mono line e lal strike → Bangla serif uttor, lal "।").
- **Vintage 2D insert:** jekhane asol chobi nai (dhakka, durghotona): sepia kagoj, kalo kali, 12 fps (on twos) nora, boiling line, grain, scratch, flicker, iris in/out, impact e flash + frame jump. Kone **"ILLUSTRATIVE RECONSTRUCTION"**.
- **Texture:** grain (seed 12/s), vignette.
- **Sound:** `source/scripts/sound_bed.py` (drone + whoosh, typing, thud, projector clatter); voice thakle voice sobcheye upore, music niche (`jr-motion` niyom).

## Realistic animation (v2, user er feedback 2026-11-30: "aro realistic, onnora onek sundor banay")
User er reference: classroom e WW1 presentation (frame: `reference_ww1_frames.jpg`): lal Europe map desh dhore dhore ashe, 3D plane, chhera kagoj, flag card ure eshe pore, cutout chobi parallax. Rong thik chhilo; animation aro "asol" chai. Tai:
- **3D reconstruction (three.js), flat cartoon na:** asol 3D jinish (jahaj, iceberg), raater shomudro (dheu vertex animation), tara, chad, fog, jahajer jalano janala (raat e alo), camera dolly/handheld drift, dhakka e shake + flash + borofer tukro. Label "3D RECONSTRUCTION · NOT FOOTAGE". HyperFrames e `hf-seek` er time diye render (runtimes niyom), three@0.149 `three.min.js`.
- **Asol map:** Natural Earth coastline (npm `world-atlas` + `d3-geo`, `tools/bake_map.mjs` e bake), desh gulo ekta ekta pop-in (reference er moto), great-circle route, route e jahaj marker chole, tarikh ticker. Fake hate-anka map na.
- **Card 3D te:** perspective e upor theke ure eshe pore (rotationX/Y, z), chhaya upore thakle boro + halka, porle chhoto + gara; motion blur shuru te. Board puro 3D swing kore dhoke.
- **Texture:** procedural kagoj (fibre, dag, kinara gara) ar board felt (`tools/make_textures.py`), chhera kagojer kinara (clip-path), film grain.
- **Shomudro:** specular reflection dile sada jhapsha dag hoy; Lambert material, gara rong `#021017`.
- **Chobi:** asol archival chobi shobcheye bhalo (Wikimedia Commons public domain). Ei environment e Commons/Unsplash image host block thakle 3D/procedural; AI image dile "AI IMAGE" label.

## Shotto niyom (guide theke, mandatory)
- Tottho bananu na: tarikh, shonkha, naam jachai kora. Shondeho hole bolo "dabi kora hoy" / "report onujayi".
- Banano chobi kokhono "asol chobi/document" hishebe dekhabe na: chobi card e "ILLUSTRATION", map e "SCHEMATIC MAP", reconstruction e "ILLUSTRATIVE RECONSTRUCTION". Nakol document/screenshot/quote na.
- Lal suto/circle/underline er position **hishab kore** (card_anchor), chokhe anda na.

## User er niyom jeté (guide er bodle)
Guide e Hindi voice + English label + OP AI brand. Amra: **Bangla voice, JR watermark, amader Follow card**; label English mono cholbe (documentary look), thesis/key line Bangla serif e.

## Build
- `demo_build.py`: HyperFrames demo (Titanic, 21 s, 16:9): `board` composition (camera keys `CAM`, card, map, notes, counter, strings, thesis) + `vint` composition (vintage insert). `card_anchor()` diye exact pin/suto. Sound: `python3 -I source/scripts/sound_bed.py doc/cues.json doc/assets/sfx/bed.wav`.
- `source/scripts/board_engine.py`, `vintage_engine.py`: user er guide er Python/OpenCV engine (reference; cv2 lage). Amra HyperFrames e banai.
- Demo output: `documentary_demo_v1.mp4` (flat board).
- **v2:** `demo_build_v2.py` (three.js jahaj + 3D board + asol map). Chalate: `WORK=<folder> MAP=<map.json> OUT=<out> python3 demo_build_v2.py`; age `tools/` e `npm i three@0.149.0 d3-geo@3.1.0 topojson-client@3.1.0 world-atlas@2.0.2`, `node tools/bake_map.mjs map.json`, `python3 tools/make_textures.py <out>/assets/img`. Output `documentary_demo_v2.mp4` (25.6 s). Video repo te rakha hoy na.
