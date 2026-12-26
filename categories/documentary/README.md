# Category: Documentary Video (ডকুমেন্টারি / তদন্ত ভিডিও)

**Trigger:** user "documentary video banao <topic>" / "investigation video" / "documentary style" bolle ei category.
**Kon topic e:** itihash, rohossho, scam/tech/business er asol golpo, boro ghotona: jekhane tarikh, jayga, praman ache.
**Workflow:** `jr-motion` skill er step 1-6. Style + editorial niyom: ei file + `source/SKILL.md` (user er dewa "OP AI Documentary Style" guide), `source/references/style-guide.md`.
**Standard (user er siddhanto, 2026-12-26): "Ek-tana camera" style** (user er dewa 2nd reference video, `references/REFERENCES.md` REF-02, ar tar prompt). Purono style (`documentary_demo_v2`: teal board, card fly-in, protita scene alada) **ar standard na**; shudhu 3D rakha hoyeche, kintu **3D joto ta possible realistic** (Blender Cycles, niche "3D").

- **YouTube channel (user, 2026-12-24): purono channel @AR_RAMIREZ7** (`JR_YT=@AR_RAMIREZ7`; kone handle bar, follow/subscribe card, post e ei handle).

## Format
- **Shob shomoy long video, kom pokkhe 8 minute (user er niyom, 2026-12-26, shudhu documentary):** YouTube 16:9, 1920x1080. Script ~850 shobdo, protita 60-90 s e notun proshno ba twist.
- **60 fps (user er niyom, 2026-12-26):** `desk3d/warp60.py` diye.
- **Age demo, tarpor final (user er niyom, 2026-12-26):** ~40 s er asol maner demo (voice, sur, 60 fps shoho) + puro script + scene plan → user er OK → tarpor-i final render.
- Short chaile 9:16 e same look (card/map boro, ek frame e ek jinish).
- **Environment:** `my-project-video` (CLAUDE.md "Environment" dekho).

## Style (protita video te; user er prompt theke)
1. **Ek duniya, ek camera.** Puro video ekta-i boro jayga (raater desk, boro map, ghor); camera ek tane ek station theke onno station e jay. **Cut na, slide na, fade diye scene bodol na.** Glide, push in, pull back; shuru/shesh norom (ease), **kokhono purapuri thame na** (thamleo halka drift), khub halka haat-er kapuni.
   - **Camera: 3D look (user er niyom, 2026-12-26, v2 er soja camera dekhar por; shudhu documentary):** prothom video-r (v1) moto **3D angle** main: samne theke ~50° niche takano, 40-42 mm lens, jinisher uchchota, chhaya, jhapsha pechon dekha jay. Ek-i kona shob shomoy na: station theke station e kona (45°-75°) ar pash bodlao, typewriter/boi er jonno nichu kona (~15°), map er moto jinish e majhe majhe prai soja. **Puro video soja upor theke (v2) na**: user er kache v1 er look bhalo legeche.
2. **Druto move e motion blur**, station e pouchhe focus. Film grain, norom glow, vignette shob shomoy.
3. **Ek line = ek hero.** Ek shomoy ekta jinish-i alo ar focus e; baki shob andhokar/jhapsha. Beshi jinish na, shajano na.
4. **Protita kotha screen e ek bar-i.** Ek-i lekha duibar na, label e line er kotha abar na.
5. **Asol chobi ar kagoj jinisher moto pore:** shada border er print, typewriter caption, upor theke pore halka bounce, chhaya shoho. **Kagoj er baki lekha o asol chhapa/typewriter lekha (user er niyom, 2026-12-26: dhushor rekha/dash na).** Hero bakko-r ashepashe oi document er **nijer asol shobdo** (web search e milao), chhoto ar halka; onek dure/jhapsha line gulo te shudhu okkhor er moto akar (`desk3d/pages.py` `soft()`), jeno banano bakko keu asol bole na pore. Asol patar gothon (journal er naam, tarikh, section number) rakho. Dorkari bakko-ta shobcheye boro ar gara.
6. **Boro lekha:** phone e 1 second e pora jay. Shal/naam spaced serif ba typewriter; key line Bangla.
7. **Lal pencil er circle/underline** thik shobder upore, jinisher gaye anka (kagojer texture e), upore bhasha na. Accent rong ektai: lal `#C62420`.
8. **Rong diye mood:** norom gorom lamp alo = manusher golpo; thanda nil = baki shomoy / byartho / opekkha; bortoman = phone er alo.
9. **Kichu ghotar muhurto thik beat e** (voice er shobdo; voice na thakle music/sound): alo jola, chobi pora, circle shesh hoa.
10. **Shesh:** camera pechone uthe puro duniya ek shathe dekhay, tarpor follow card.

**Kaj er krom (mandatory):** age **beat table** (shomoy → line → ek hero → screen er lekha) user ke dekhao, OK nao → 2-4 ta still + chhoto motion namuna → puro render. Final render er age protita beat er still ar protita camera move er frame-shari dekho: bhir, ekta-r upore ekta, jhaki thakle thik koro.

## 3D (joto ta possible realistic)
- **Jinish asol scan kora (2026-12-26 theke):** kath, boi, cha er cup, chashma, ghori, camera, daba: Poly Haven CC0 (`desk3d/get_assets.py`, `props.py`), asol map e (1 unit = 10 cm). Desk khali rakhbe na: hero-r pashe 1-3 ta jinish, halka jhapsha, golper jug er shathe mile. Pechon ekdom kalo na: boi er shari/ghori norom gorom alo te.
- **Blender Cycles, code diye** (`pip install bpy`, Python 3.13; `desk3d/`): path tracing, asol lens er depth of field, motion blur, asol kach er refraction (magnifying glass). three.js shudhu preview te; final 3D te na.
- **Alo:** ghorer HDRI khub kom (0.03-0.05) + ekta asol source (lamp, phone, janala) + pechone thanda rim. Sob jaygay soman alo dile nokol lage.
- **Material:** shob kinara bevel, roughness ek rokom na, normal map (CC0 `@pmndrs/assets`), khub halka bump. Bump/normal beshi hole plastic lage. Kagoj ektu beka, kinar ektu utha.
- **Focus:** hero te; samne-pichone jhapsha. Lens 40-50 mm, jinisher kachhakachhi.
- Druto glide er pothe desk ekdom kalo rakhbe na: halka nil alo dao, noile ~1 s khali kalo screen lage. Kagoj porar shomoy camera-r khub kachh diye na jay (puro frame dheke fele).
- Typewriter dekhale **shotti type koro**: ek ek okkhor, carriage bame sore, key nichu hoy, protita okkhor er nijer shobdo; camera carriage er shathe sore.
- Kagoj ar kach-er jinish er moddhe faka rakho (kagoj desk er niche dhuke gele kach er bhitor desh dekha jay, 2026-12-26 e hoyechilo).
- AgX "Medium High Contrast". ~8 sample + OIDN denoise; 1280x720 e ~10 s/frame (4 core). Age 320x180 e puro camera path dekho (~1 min), tarpor background e render.
- Desk chara onno jayga (jahaj, gari, building) o ek-i niyom e: Blender, asol alo, asol map (bump/roughness).
- Banano ghotona/jayga dekhale kone **"3D RECONSTRUCTION · NOT FOOTAGE"** (ba "RECREATION").
- **Map (user er niyom, 2026-12-26, shudhu documentary): golpe kono jayga joruri hole map dekhabe.** Asol map desk er upore bichhano; age puro map, tarpor camera soja neme jay oi shohor e, lal pencil er circle thik naam er upore, tarpor uthe porer jinish e.
  - Purono asol map (America): USGS historical map, public domain: `https://prd-tnm.s3.amazonaws.com/?list-type=2&prefix=StagedProducts/Maps/HistoricalTopo/PDF/<STATE>/250000/` (cloud theke khola jay; `pdftoppm -r 225`). Golper juger edition nao; pashapashi sheet jora diye rong milao.
  - Onno desh ba duniya: Natural Earth (`tools/bake_map.mjs`). Hate-anka na.

## Look
- **Rong:** gara walnut/kalo, cream kagoj, sepia print, gorom lamp (~3000 K), thanda nil chhaya; lal shudhu circle/underline/suto te.
- **Font:** Special Elite (typewriter: caption, typed page), EB Garamond (chapa kagoj, shal), Noto Serif Bengali 800 (key line), Noto Sans Bengali 700 (phone screen). Bangla font e "?" na thakle latin subset theke nao.
- **Lekha:** label English; key line/thesis Bangla. **Voice default e thakbe** (`tools/gemini_tts.py`; user "voice sara" bolle na). Subtitle niche, je shobdo bola hocche sheta gorom rong e; **print er caption er upore subtitle na:** chobi bame thakle subtitle dan pashe (bochhor er niche), 2 line soman kore; joruri line ta subtitle na hoye desk er upore boro lekha hoy (ek kotha duibar na).
- JR watermark upore-bame + majhe khub halka logo (`jr-motion`).
- **Sound:** asol record kora (vidIQ search, free): lamp switch, kagoj, pencil, typewriter; ghorer raat er norom shobdo; whoosh khub norom. `jr-motion` Step 4.

## Chobi collect kora mandatory (user er niyom, 2026-12-26, shudhu documentary)
Golpe je manush, jayga ba jinish er kotha ache tar **asol chobi collect kortei hobe** (niche er krom onujayi, license milao). **Na pele user er kache chao:** kon chobi, keno, kemon. Chobi chara scene khali rakhbe na, onno jinisher chobi diye chaliye dibe na.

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
- **`desk3d/` (standard, 2026-12-26):** Blender duniya code. `textures.py` (print, chapa kagoj, typed page, phone screen, lal circle), `world.py` (desk, lamp, magnifier, phone, camera path, alo), `typewriter.py`, `render.py` (still / quick path / final frame). Chalano: `desk3d/README.md`.
- Purono (reference): `demo_build_v2.py` (three.js + evidence board), `demo_build.py`, `source/scripts/`, `reference_ww1_frames.jpg`. Map er jonno `tools/bake_map.mjs` ekhono kaje lage.
- Video repo te rakha hoy na.

## Porer bar aro bhalo korar list
- Lamp er alor rekha (volume), typewriter er typebar nora, kagoj er kinar er chhera/dag.
