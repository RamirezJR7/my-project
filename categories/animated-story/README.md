# Category: Animated Story Video (2D কার্টুন গল্প / বিজনেস গল্প)

**Trigger:** user "animated story video banao <topic>" / "2D animation video" / "business story video" / "cartoon golpo" bolle ei category. `jr-motion` er normal explainer eo character/golpo-r drishyo lagle ei kit use kora jay (SKILL.md section 1 dekho).
**Kon topic e:** company/founder er golpo, scam, business er bhitorer niyom, itihash, "keno emon hoy" — jekhane manush, taka, chukti, shohor ache.
**Source (user er dewa, 2026-11-30):**
- `source/SKILL.md` + `source/examples/eiffel_tower/`: "Claude 2D Animation Long Form" skill (made by **aivxer**; credit line rakhte hobe). skia-python e code diye anka, ffmpeg render, free tool.
- `script_guide_business_story.pdf`: animated business-story channel er script guide (research, 7 min script, gothon, animation plan).

## Look (aivxer style bible, `source/SKILL.md` e puro)
- **Ink:** ek rong er mota outline (#18161B, ~6 px) shob jinishe.
- **Character:** boro gol matha (ghar nai), pill shorir, kathi pa, ink-line haat + gol hat; matha-r niche shokto-kinar chhaya; dot chokh (chhoto highlight), bhuru, chhoto mukh; 3/4 turn. Bhab: dot / half (smug) / wide (shock) / closed; mukh smile / smirk / flat / o / mid / open; gham, jhilik. **Protita video te notun character** (chul, chosma, suit rong, tupi); real manush = generic puppet + naam card, chehara copy na.
- **Nora-chora:** pose bodlay overshoot (`back()`), notun pose/shot e squash, idle bob, ~2.3 s e pitpit, voice er jore mukh khole (3 frame dhore), hatar cycle.
- **Camera:** protita shot e 5-10% push-in, table shot e halka ghora, whip transition (horizontal blur), stamp e shake.
- **Alo:** set flat e anka → upore navy andhokar multiply → lamp/janala/spill er norom gorto (`night()`), bulb e glow, cone, chhaya, bloom, vignette.
- **Set:** ghono jinish: janala (raater shohor), porda, ghori, calendar, chhobi, desk lamp, phone, rug, desk. Raat palette: navy akash, holud janala, lamp gold.
- **Info graphic jogoter bhitore:** khobor er kagoj + lal marker gol, document, taka, price tag, stamp, counter, map + dotted route.
- **Lekha:** lime/cream hate-lekha label (mota ink stroke) pop-in; kalo card e shada hate-lekha shobdo-dhore; naam card (dark box + gold bar); location tag niche-bame.
- **Shesh:** camera flash → polaroid freeze (tilt), lal marker gol, hate-lekha payoff line.
- **Sound:** compressed voice, music voice er niche (duck) ar kalo card e chup + low boom; pop-in e pop, whip e whoosh, kagoj, payer shobdo, shutter, marker scribble.

## Amader adaptation (Bangla)
- **Bangla lekha:** skia `textlayout` (HarfBuzz) diye — juktakkhor thik bose (`demo/demo.py` er `bn()`, `pop_label`, `bn_tag`, `bn_lower_third`, `bn_stamp`). Font: **Atma Bold** (hate-lekha label), **Galada** (kalo card), Baloo Da 2; Google Fonts GitHub theke `~/vid/fonts/`.
- **Voice:** final video te ElevenLabs Bangla voice (`jr-motion` voice table: Tazim/Nawwab...). Free **Coqui VITS Bengali** (sherpa-onnx) shudhu timing test er jonno; **user er feedback (2026-11-30): audio bhalo na** — user ke dekhano video te kokhono na, shob somoy ElevenLabs. Kokoro (skill er default) Bangla pare na.
- Brand logo/mascot anka na: generic bottle/product ("COLA"), naam card e real naam.
- JR watermark + Follow card (`jr-motion` section 0) final video te jog koro.

## Script (PDF guide theke, Bangla channel e)
- Golpo: hook (sotti, nirdishto ghotona/birodh) → setup (dorkari background) → business mechanism (ke taka dey, ke pay, shubidha/durbolota; udahoron) → conflict + escalation → turning point + fol → payoff (central proshner uttor, mone rakhar moto shesh). ~30 s por por chhoto dui-character skit.
- **Bananu jabe na:** quote, dialogue, motive, shonkha, source. Company dabi = "company bole". Allegation ≠ prমান. Taka: tarikh + unit.
- Bad: "Welcome back", "Today we're diving into", "You won't believe", "changed everything", "Only time will tell"; faltu cliffhanger.
- Voiceover e animation direction na; chobi chara-o bujha jay.
- Sathe dao: title + 2 alternative, length check (shobdo/min), animation plan (10-14 sequence), thumbnail 3 option, tottho + source list.

## Build (`demo/`)
- Setup (ekbar): `pip install --break-system-packages skia-python sherpa-onnx soundfile scipy numpy`; `apt-get install -y libegl1` (skia er jonno); font gulo `~/vid/fonts/` e (Google Fonts GitHub raw); Bangla draft voice: `~/models/vits-coqui-bn-custom_female` (sherpa-onnx GitHub release `tts-models`).
- Files: `lib.py`, `kit3.py` (aivxer character + alo kit, path patch kora), `base.py` (example er set/prop function, timeline chara), `audiolib.py` (voice chain, music synth, SFX), `tts_bn.py` (line → wav + `lines.json`), `demo.py` (timeline, Bangla text, shot gulo, render), `mix.py` (audio).
- Chalano: `python3 tts_bn.py` → `python3 demo.py stills 4,12,...` (contact sheet dekho) → `python3 demo.py render 0 2 & python3 demo.py render 1 2` → `python3 demo.py join` → `python3 mix.py` → ffmpeg mux + loudnorm (voice -16 LUFS).
- Render: 2 CPU e ~1 min video = 8-15 min.
- **User er feedback (2026-11-30): animation "jos", pochondo hoyeche; audio bhalo hoyni (free voice).**
- **Haat (user er feedback):** patla ink line na — jamar hata-r moto mota tube (outline + suit rong), hat r=17; jinish dhorle hater mutho jinisher upore (angul dag shoho). `kit3.py` e fix kora.
- **Pa (user er OK, 2026-11-30):** haater moto mota pant er nol (outline + suit er gara rong, `pants` key diye bodlano jay) + chhoto juta (`shoe`). `kit3.THICK_LEGS = True` (default). Tulona: `legs_before_after.jpg`.
- Demo: `animated_story_demo_v2.mp4` (haat fix); v1 (43 s, 16:9): "কোকের দাম ৭০ বছর ৫ সেন্টে আটকে ছিল কেন?" (part 1 teaser). Video repo te rakha hoy na.
