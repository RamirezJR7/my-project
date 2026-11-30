# Category: Stickman Story Video (স্টিকম্যান গল্প ভিডিও)

**Trigger:** user "stickman story video banao <topic>" / "golper video" / "stickman golpo" bolle ei category.
**Kon topic e:** ghotona/golpo diye bujhano: office/school/ghorer golpo, "ki hoy jodi", desh/manusher ajob niyom, mojar ghotona.
**Workflow:** `jr-motion` skill er step 1-6 (script → scene plan OK → voice → build → preview → render). Shudhu style ei file theke.

## Look (user er dewa reference video, 2026-11-30)
- Frame sheet: `reference_frames.png` (asol video chat e upload: 1080x1920, 30 fps, 60 s, English voice; Drive e rakhle id ekhane likho).
- **Character:** **shada stickman** (matha `#FFFFFF`→`#F2F2F2`, halka dhushor `#C9CCD3` chhaya), boro gol matha, mota kalo outline (`#15131c`, ~7 px), chikon haat-pa. **Chokh ache** (shada gol + kalo moni, pitpit kore), mukh bhab bodlay: hashi, **dat-ber-kora hashi** (gol corner er dater box), bhoy (dheu mukh, boro chokh, ghamer fota). Kapor: shirt/suit (bos: suit + lal tie + pakha chul).
- **Poribesh:** rongin 3D-angle room (perspective e deyal-chhad-mejhe): sobuj brick deyal, nil tile mejhe, shada chhad tile, ghori, calendar, dorja, desk/drawer, janala diye holud rod. Mota kalo outline shob jinishe, gradient + vignette.
- **Camera:** protita scene e dhire push-in/zoom-out, close-up e boro mukh, dhakka te screen kape, flash.
- **Subtitle:** shobdo-dhore-dhore, ExtraBold shada + mota kalo outline (`-webkit-text-stroke`), je shobdo bola hocche sheta holud `#FFD84D`. 1-2 line, frame er majhe (safe zone: niche theke 30% er upore).
- **Golpo-r gothon:** hook (ajob ghotona) → ki hoy, step by step (protita line e notun scene) → twist → sheshe proshno/CTA. Voiceover thake (Bangla, `jr-motion` voice table).
- **Sound:** whoosh scene change e, pop, ghorir tick, button chapa; norom music (`jr-motion` niyom).
- JR watermark upore-bame (`jr-motion` section 0).

## Build
- `demo_build.py`: demo (office → bos → lal button). Rig: `man(pid, "worker"|"boss")`, chokh pitpit `blink()`, room/desk SVG. `OUT=<folder> python3 demo_build.py` → HyperFrames project; assets (fonts, gsap, logo, sfx) ager video theke copy koro.
- Demo output: `stickman_demo_v1.mp4` (12 s). Video repo te rakha hoy na.
