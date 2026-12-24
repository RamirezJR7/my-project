# Category: Documentary Video (ডকুমেন্টারি / তদন্ত ভিডিও)

**Trigger:** user "documentary video banao <topic>" / "investigation video" / "documentary style" bolle ei category.
**Kon topic e:** itihash, rohossho, scam/tech/business er asol golpo, boro ghotona: jekhane tarikh, jayga, praman ache.
**Workflow:** `jr-motion` skill er step 1-6. Style + editorial niyom: ei file + `source/SKILL.md` (user er dewa "OP AI Documentary Style" guide), `source/references/style-guide.md`.
**Standard (user er siddhanto, 2026-11-30): `documentary_demo_v2.mp4` er moto-i shob documentary.** Rong (teal + cream + lal) user er pochondo. Animation protibar aro realistic korar cheshta: flat cartoon/2D sepia insert ar na.

- **YouTube channel (user, 2026-12-24): purono channel @AR_RAMIREZ7** (`JR_YT=@AR_RAMIREZ7`; kone handle bar, follow/subscribe card, post e ei handle).

## Format
- Default long YouTube 16:9 (1920x1080 build, final `jr-motion` er moto). Short chaile 9:16 e same look (card/map boro, ek frame e ek jinish).
- **Environment:** `my-project-video` (CLAUDE.md "Environment" dekho).

## Video er gothon (protita video te ei layer gulo ghuriye)
1. **3D reconstruction (three.js)** jekhane ghotona dekhate hobe (jahaj, gari, building, plane, durghotona): asol 3D jinish, aloy-chhaya, fog, raat/din, camera dolly + halka handheld drift, dhakka e shake + flash + tukro (debris). Kone **"3D RECONSTRUCTION · NOT FOOTAGE"**.
2. **Evidence board (3D perspective):** board 3D te ghure dhoke (rotationY + blur → shthir); card upor theke ure eshe pore (rotationX/Y, z), upore thakle chhaya boro + halka, porle chhoto + gara; ek tana camera push/pan, halka tilt.
3. **Asol map:** Natural Earth coastline (`tools/bake_map.mjs`), desh gulo ekta ekta pop-in, great-circle route lal line e draw, route e marker chole, tarikh ticker, ghotonar jaygay lal circle + X + tag. Hate-anka map na. Satellite/tile pele (bake-basemap) aro bhalo.
4. **Case notes / document:** procedural kagoj (`tools/make_textures.py`: fibre, dag, gara kinara), chhera kinara (clip-path), typewriter mono; underline/circle thik shobder upore (span er bhitore, hishab kore).
5. **Number:** counter (shonkha count up) + bar chart + STAMP (1-2 ta per video, slam + shake).
6. **Transition:** board theke 3D e jete map er jaygay zoom-in → kalo fade → 3D; 3D theke board e swing-in. Kalo fade 0.25-0.6 s.
7. **Shesh (THESIS):** mono line e lal strike ("UNSINKABLE") → Bangla serif uttor, lal "।", pichone halka kalo band.

## Look
- **Rong:** board gara teal `#16282A` (felt texture), cream `#EAE3D2`, sepia; **lal `#D0312D` shudhu** route, circle, underline, suto, pin, stamp e. 3D raat: shomudro `#021017` (Lambert, specular na: specular dile sada jhapsha dag hoy), chad + tara, fog `#0a1419`.
- **Font:** typewriter mono (FreeMono Bold) label/notes; bold serif (Caladea Bold) year/shonkha; Bangla serif (Noto Serif Bengali 800, npm `@fontsource/noto-serif-bengali`) thesis/key line.
- **Lekha:** label English mono (documentary look); key line/thesis Bangla. Voice thakle subtitle `jr-motion` niyome.
- **Texture:** film grain (seed 12/s), vignette. JR watermark upore-bame.
- **Sound (effect asol record kora, whoosh/thud khub norom: `jr-motion` Step 4):** `source/scripts/sound_bed.py` (drone, whoosh, typing, thud, engine); voice sobcheye upore, music/effect niche (`jr-motion` niyom).

## Chobi kothay theke (krom onujayi; dorkar hole jekhan theke paro, user er niyom 2026-11-30)
1. **User er dewa / Drive** e rakha chobi.
2. **Wikimedia Commons** public-domain archival chobi (asol ghotonar chobi): file page e license dekho, "PUBLIC DOMAIN · <source>" credit chhoto kore.
3. **Unsplash** (MCP `search_photos` → `download_asset`): asol jayga/jinish/texture; NOAA/sarkari chobi o thake. Photographer credit chhoto kore.
4. **3D / procedural** (three.js, SVG, texture) jekhane chobi nai.
5. **AI image** (user ChatGPT/Gemini te banaben, tumi prompt dao; ElevenLabs credit chobi te na): shudhu illustration, kone **"AI IMAGE"**; asol chobi/document er moto dekhabe na.
- Download host block hole (`request blocked`): get_environment → update_environment e host chao; deny hole user ke host er naam bolo (Settings → environment → Allowed domains). Bakita 3D/procedural e chalao.

## Shotto niyom (guide theke, mandatory)
- Tottho bananu na: tarikh, shonkha, naam jachai kora. Shondeho hole "dabi kora hoy" / "report onujayi".
- Banano chobi/3D kokhono "asol chobi/footage/document" hishebe na: label dao ("3D RECONSTRUCTION", "SCHEMATIC", "AI IMAGE"). Nakol document/screenshot/quote na.
- Lal suto/circle/underline/pin er position hishab kore (card_anchor, span), chokhe anda na. Snapshot e check.

## User er niyom jeté (guide er bodle)
Guide e Hindi voice + OP AI brand. Amra: **Bangla voice, JR watermark, amader Follow card**.

## Build
- **`demo_build_v2.py` (standard):** `ship3d` (three.js scene + overlay tag/thesis), `board1` (map), `board2` (notes + number), `grain`. Chalate: `tools/` e `npm i three@0.149.0 d3-geo@3.1.0 topojson-client@3.1.0 world-atlas@2.0.2`, `node tools/bake_map.mjs map.json`, `python3 tools/make_textures.py <out>/assets/img`, tarpor `WORK=<folder> MAP=<map.json> OUT=<out> python3 demo_build_v2.py`. Notun topic e 3D jinish, map view (`bake_map.mjs` er `view`/`P`), card lekha bodlao.
- three.js render software GL e dhire (~3 s/frame): age `snapshot` diye kayekta frame dekho, tarpor full render background e.
- `demo_build.py` (v1, flat board) shudhu reference; `source/scripts/` user er guide er Python engine (reference).
- Demo: `documentary_demo_v2.mp4` (25.6 s, Titanic). Video repo te rakha hoy na.
- Reference frame: `reference_ww1_frames.jpg` (user er WW1 presentation video: desh pop-in map, 3D object, chhera kagoj, card fly-in).

## Porer bar aro bhalo korar list (user: "ekhonkar jonno ok, aro bhalo hote parto")
- Asol archival chobi board e (Commons/Unsplash) + parallax cutout (samne-pichone layer alada nora).
- 3D model aro detail (lifeboat, deck rail, dhoa, pani chhitano), shomudre chader jhilik.
- Map e satellite/relief texture.
