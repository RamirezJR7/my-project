# Setup changelog

Protita setup/skill/reference edit e notun version upore add koro. Format: `vX.Y — date — ki bodlalo`.
- Major (X): workflow ba brand e boro poriborton.
- Minor (Y): notun reference, chhoto niyom, voice bodlano.

## v2.78 — 2026-12-26
- User (**shudhu documentary**): **age-r (v1) 3D look e fera** (soja upor-theke camera na), **shob shomoy long, 8+ minute**, **60 fps**, 3D joto realistic toto bhalo, **age demo tarpor final**. `categories/documentary/README.md`.
- `desk3d/`: scan kora asol jinish (Poly Haven CC0: `get_assets.py`, `props.py`) ar 60 fps (`keyframes.py`, `render60.py`, `warp60.py`: ~15% frame render, baki asol 3D hishabe toiri). `warp60.py`: pora chobir charpashe bhuture dag thik. Subtitle print er caption er upore bosbe na. Environment e host: `api.polyhaven.com`, `dl.polyhaven.org`, `cdn.polyhaven.com`, `ambientcg.com`. `jr-video-studio` 1.6; zip notun.

## v2.77 — 2026-12-26
- User (**shudhu documentary**): camera beshirbhag shomoy **soja** (upor theke), baka angle majhe majhe (2-4 bar); jayga joruri hole **asol map** dekhano; golper **asol chobi collect kora mandatory, na pele user er kache chawa**. Voice default e thake, subtitle + desk er lekha voice er shathe. `categories/documentary/README.md`.
- `tools/gemini_tts.py`: Gemini style-er lekha (English) pore felle ekhon dhora pore (clip er length `0.10 s x okkhor + 5 s` er beshi hole bad), purono cache er bhul clip o bad. Age paragraph mode e dhora porto na. Zip notun.

## v2.76 — 2026-12-26
- `desk3d/`: thir drishye 4 frame er 1 ta render, baki gulo asol camera-r hishabe (`holds.py`, `fill.py`, `interp.py`; mean error ~1/255), render ~30% kom. "AI ke abishkar korechhilen" v1 PERFORMANCE e. Studio zip notun.

## v2.75 — 2026-12-26
- User: **documentary te kagoj er baki lekha dhushor rekha na, asol chhapa/typewriter lekha** (document er nijer shobdo, chhoto ar halka). `categories/documentary/README.md` style 5.
- `desk3d/` e puro film er code: `pages.py` (Turing 1950 pata, 1955 prostab okkhor dhore), `post.py` (Bangla line desk er upore, bochhor counter, dhulo, grain), `audio.py` (sur + beat e shobdo), typewriter shotti type kore, shudhu druto frame e motion blur. `jr-video-studio` 1.4; zip notun.

## v2.74 — 2026-12-26
- User: **documentary style bodlano (3D chara shob), ar 3D joto ta possible realistic.** Notun standard "Ek-tana camera": ek duniya, ek camera, cut na; ek line = ek hero; protita kotha ek bar; lal pencil circle kagojer upore; build er age beat table. `categories/documentary/README.md`.
- 3D ekhon Blender Cycles (code diye): `categories/documentary/desk3d/` (desk, lamp, magnifying glass, typewriter, phone, print). three.js shudhu preview te.
- Reference: REF-02 (user er pochonder documentary + tar prompt), REF-03 (user er Pinterest save). `jr-video-studio` 1.3; zip notun.

## v2.73 — 2026-12-24
- User: **Documentary ar Stickman Motivation video purono channel @AR_RAMIREZ7 e jabe** (age shudhu explainer). Kone handle bar, follow pill, follow card, subscribe card, post e ei handle. `jr-motion` 1.38, duita category README, `jr-video-studio` 1.2, `docs/CLAUDE_PROJECT.md`; zip notun.
- Notun video: `videos/then-the-bell-rang/` (stickman motivation, voice chara, English lekha).

## v2.72 — 2026-12-23
- JR Video Studio onno AI er jonno (niyom bodlay nai): `account-skills/jr-video-studio-codex-antigravity.zip` (Codex + Antigravity, `.agents/skills/` folder shoho) ar ChatGPT Project er jonno `account-skills/jr-video-studio/other-ai/` (instructions + ek file e shob niyom). `tools/build_studio.sh` shob ek shathe banay. ChatGPT video/slideshow banay na, shudhu script, voice er lekha, handover (test e kharap slideshow banano r por).

## v2.71 — 2026-12-23
- User OK (shob video): (1) whoosh/dhakka khub norom, dhol/bass-drop na; (2) ElevenLabs credit chobi/music/effect e na, chobi Unsplash/Commons ba user er ChatGPT/Gemini theke. Duita-i account er `jr-style-video` v2.6 e chhilo, repo te chhilo na. Oi skill er shada-kalo stickman character niyom neya hoy nai.
- `jr-motion` 1.37, `2d-animation` 1.20 (engine nijei whoosh/boom/thud/sting/rumble norom kore), `3d-animation` 1.21, `jr-video-studio` 1.1; shob zip notun.

## v2.70 — 2026-12-23
- Notun skill **JR Video Studio** (`account-skills/jr-video-studio/SKILL.md` 1.0 + `.zip`): explainer, 2D, 3D, stickman, documentary shob ek skill e, repo-r moto folder. Zip banay `tools/build_studio.sh` (`zip_skills.sh` o eta chalay); niyom shudhu ager file ei edit hoy, alada copy nai.
- Udahoron: explainer `shite-thot-fata`, stickman `baba-261` (`cricket-ball-swing` purono niyom er, tai zip e nai).
- `jr-style-video` er purono niyom ney nai (ElevenLabs voice, 4 preset, "Raj" character, follow card e chobi, Drive upload). Purono skill gulo repo te ache.

## v2.69 — 2026-12-23
- (kaj 2026-12-16) User: "bijoy dibos kharap" + "sound cut e noise". Karon 1: Gemini TTS protita clip er sheshe ~0.16 s buzz (DC offset) dey → cut e click. `tools/gemini_tts.py` ekhon nije kete fele (+10 ms fade); purono voice er jonno `tools/gemini_clean_voice.py`. Karon 2: `timing.py` paragraph shima mante na → bijoy_v1 e para 1-3 ek phrase pichone (chobi/caption voice theke 2-6 s late). 3d-animation v1.18: `timing.py --lines voice.lines.json` (protita paragraph alada align). bijoy-dibos-1971_v2 (`build/remap.js` frame remap) + dhaka-batash-bish_v2 (noise chara).

## v2.68 — 2026-12-23
- Stickman Motivation er notun default style (user: "etai rakho", `baba-261_v1` dekhe): mukh chara stickman, painterly background, nil raat / ushno flashback, ek video ek golpo, chhoto English ALL CAPS subtitle, soja pith. `categories/stickman-motivation/README.md` notun kore lekha; purono style `old-dark-style.md` (shudhu user chaile). Code: `videos/baba-261/build/`.

## v2.67 — 2026-12-23
- Notun `docs/CLAUDE_PROJECT.md`: claude.ai Project er naam, description ar instructions (Claude Code chara chat theke repo clone kore video banano; voice AI Studio theke user upload kore).

## v2.66 — 2026-12-23
- Sound effect niyom (user, shob video): sound effect realistic, asol record kora; code diye banano shobdo na (`jr-motion` 1.36, `3d-animation` 1.19, `2d-animation` 1.19). Karon: bidyut-lift er 26 s ar 40 s er shobdo user er baje legeche. Zip duita notun.
- Environment `my-project-video` e `mcp.vidiq.com` allow kora holo (asol sound effect download, user OK).
- 2D engine: project er `sfx/` folder e asol shobder file dile shudhu segulo baje (`engine/audio.py`); folder na thakle age er moto.

## v2.65 — 2026-12-23
- Voice noise fix (shob video): Gemini ekhon puro WAV file pathay; `tools/gemini_tts.py` header ar metadata-keo shobdo bhebe bajato, tai protita clip er shuru-sheshe jore noise. Ekhon shudhu asol audio ney (`pcm_of`). Purono cache-o thik hoy.

## v2.64 — 2026-12-18
- 3D Animation (user, test; kaj korle shob video): swipe-away komate hook niyom (frame 0 = shobcheye obak muhurto + 3-5 shobder lekha, line 1 ≤ 12 shobdo shock/proshno, tarikh/itihash diye shuru na, proshno pinned comment e). JR corner logo intro 0 s → 2.5 s (`tools/jr_brand/brand_short.py`, `JR_WM_INTRO_AT`). `categories/3d-animation/README.md`. Bhumikompo topic ar na.

## v2.63 — 2026-12-15
- Voice (user, shob video): `tools/gemini_tts.py` er default voice `Bodi` → **`Charon`** (user Charon ke "Bodi" bolen). CLAUDE.md, AGENTS.md, QUICKSTART, jr-motion v1.35, 2d-animation v1.18, 3d-animation v1.18 e likha; zip abar.

## v2.62 — 2026-12-13
- 2d-animation v1.17: polaroid ending ar "freeze" na (namar por dhire zoom/ghore); audio limiter 0.84 → 0.75 (AAC er por true peak -1 dBTP er niche). dhaka-bhumikompo-long_v2: 8 ta shot e lekha/position fix (fresh review).

## v2.61 — 2026-12-13
- 2d-animation v1.16 (engine, earthquake video `videos/dhaka-bhumikompo-long/`): notun set dhaka, lane, rubble, plates, platemap, soil, classroom, bedroom, stairs, field, flat; 24 ta notun icon (bag, bottle, food, torch, whistle, medicine, powerbank, lift, fire, gasleak, switch, spring, nail, seismo, building, pillow, shelf, mask, knock, pin, helmet, call, desk, crack); shot field `quake` (camera shake + debris + rumble SFX); pose duck/kneel/phone; actor `lie`. story-format.md e likha; zip abar.

## v2.60 — 2026-12-13
- Schedule mode (user, 2026-12-11): scheduled run e Claude **nijer top pick topic** build kore (proposal list + pick tobuo push e jay; user onno topic dile shetay switch). `docs/AUTONOMOUS.md` section 1.
- Niyom (user, shob video): **shudhu final video-r jonno notification.** Deliver er age puro video nije check (1 frame/sec + protita shot er shuru/majh/shesh), ja paowa jay shob fix, abar check, kichu baki na thakle tobe MP4 + **ekta** push. `docs/AUTONOMOUS.md` section 2 + 6. Prothom: khejur-rosh-nipah-3d_v2 (3D short; 2D long version alada, `videos/khejur-rosh-nipah/`).

## v2.59 — 2026-12-12
- **Voice script er bhasha (user): ekdom shuddho, boier bhashay lekha promito Bangla** (হয়েছে, করেছে, দিয়েছে, গিয়েছে, ছেড়ে দিয়েছে; আপনি), jate professional lage. Age er "social media er kothar moto (হইছে/করছে)" niyom **bodol hoyeche**; samner shob video er voice_script e ei niyom. jr-motion v1.34, 2d-animation v1.15, 3d-animation v1.17, CLAUDE/AGENTS/QUICKSTART.

## v2.58 — 2026-12-11
- **Voice niyom (user, prottek video, shob category): Claude nije Gemini diye voice banay** (`tools/gemini_tts.py`): model shobshomoy `gemini-3.8-flash-tts`, male voice (default Bodi, user er pochondo), user er style ("Speak like a real Bangladeshi storyteller... Pause 1 second after every line and 2 seconds between paragraphs") Director's Notes + Transcript format e (style text er age dile model seta pore felto; systemInstruction e 400). 1 s / 2 s pause tool nije silence, `voice.lines.json` e line timing. **Style user er pura-i, noy style chara** (choto/bodlano style kokhono na; pura style kaj na korle style chara Gemini male voice); user ke bolte hobe na. **ElevenLabs voice check/user upload ar na.** Shudhu Gemini na parle (exit 3: roj-er limit/error) `voice_script.txt` user ke dao.
- **Script er bhasha (user):** voice_script social media er kothar moto (হইছে, করছে, দিছে, গেছে; হয়েছে/করেছে na; গিয়া/বদলাইয়া/হইল er moto banano rup na).
- Free tier e `gemini-3.8-flash-tts` e din e 10 request (`--chunk paragraph` e kom request).
- jr-motion v1.33, 2d-animation v1.14, 3d-animation v1.16 (zip abar), CLAUDE/AGENTS/GEMINI/README/QUICKSTART/AUTONOMOUS, category README duita.

## v2.57 — 2026-12-07
- 2D Animation engine (khejur-rosh-nipah video, schedule mode): notun set `palm` (khejur bagan, hanri, `skirt` = bansher skirt), `palmtop` (gachher matha close), `hospital`, `pigfarm`, `kitchen` (mati-r chula); notun icon `bat virus pot glass pig boil camera fruit soap thermo syringe pitha palm`; `list` badge e Bangla number ("১"). 2D skill v1.13, story-format.md, zip.

## v2.56 — 2026-12-05
- JR corner logo animation: intro-r ring ar frame er kinaray kata pore na (radius logo theke frame/canvas er kinara porjonto simito; user: mosha-na-thakle_v2 e bam dike kata chhilo). 9:16 e `JR_WM_TOP=80` (canvas y 196); 16:9 e o ring ar upore kata porbe na. jr-motion v1.32, 3d-animation v1.15.

## v2.55 — 2026-12-05
- JR brand (user): kone JR logo-r TV-style animation **puro brand e (shob video)**; **3D Animation short e shudhu 1-2 bar** (shurute intro; 60 s+ hole majhe 1 ident). Notun `tools/jr_brand/brand_short.py` (3D short er per-frame brand + subtitle + follow card + corner animation); `anim_cards.py` e `JR_WM_ONLY` / `JR_WM_W` (9:16 er jonno shudhu corner clip). jr-motion v1.31, 3d-animation v1.14. Prothom use: mosha-na-thakle_v2.

## v2.54 — 2026-12-05
- `ideas/PERFORMANCE.md`: zimbabwe-taka 14 ghontay 12 view; Shikha update (deshi/chena topic e view, bideshi orthoniti golpo e na; kom view hole impressions/CTR dekho).

## v2.53 — 2026-12-04
- JR brand (user, 2D Animation + long explainer): kone JR watermark ar jayga bodlay na: upore-bame sthir, **TV channel er moto shurute intro animation ar video te aro 3 bar chhoto ident** (~25/50/75%): glitch tukro theke logo, alor jhilik (shine), pashe @handle bar beriye abar dhuke jay. **Subscribe card animation** (pop-in, cursor click → "সাবস্ক্রাইবড", bell, slide out) ar **end/follow card animation** (glitch reveal, ID pop, button pop + click → ✓ "ফলো করা হয়েছে", logo nishwash). Notun `tools/jr_brand/anim_cards.py`; `finish.py` nije chalay (`make_overlays.py` er `question.txt` diye), `--png-cards` = purono. jr-motion v1.30, 2D skill v1.12, 2D category README, AGENTS.md. 3D short aager moto (sthir watermark).

## v2.52 — 2026-12-04
- **Thumbnail niyom (user):** shudhu long video (2D Animation, long explainer; short na): MP4 er shathe 3 ta thumbnail prompt + video theke 4-6 reference frame, **Bangla lekha sorasori prompt e** (ChatGPT Bangla bhalo lekhe), user banan milay. 2D skill v1.11 (3.7), jr-motion v1.29, AGENTS.md (onno AI/ChatGPT er jonno).
- `ideas/PERFORMANCE.md` chhoto rakhar niyom (token): upore "Shikha" summary, table e shesh 30 ta video, purono row notun `ideas/PERFORMANCE_ARCHIVE.md` e (muchbe na). AGENTS.md e pointer.

## v2.51 — 2026-12-04
- 2D Animation skill v1.10 (schedule-mode video "টাকা ছাপিয়ে সবাইকে কোটিপতি" / zimbabwe-taka): notun set `farm` (`dry` = shukno mathe), `press` (takar chhapakhana), `mango` (gram + gachhe am); notun icon `mango`, `bread`, `note` (generic note, Bangla digit), `bundle`. **Bangla timing `method=pauses`**: purono pause fallback 102 tar moddhe 63 ta sentence e voice theke sore jachchhilo; ekhon sentence er shesh voice er pause theke DP diye bachai (syllable, comma, pause er length). Chart er doshomik sonkha Bangla digit e. Counter e `dur`. Niyom: street shot e Bangla `shop` sign (default "CAFE"), JR follow card shesh proshno line theke puro kalo, tai polaroid tar age. Counter/icon/chart shot e camera push beshi ar shoman (graphics e freeze chhilo), icon float beshi. **Counter/icon/chart/table er prothom jinish line er prothom shobde** (na hole faka kagoj 3-7 s, video shuru te o). Zip abar banano.

## v2.50 — 2026-12-04
- Notun tool `tools/gemini_tts.py`: Google AI Studio (Gemini) TTS diye script theke .wav (key: `GEMINI_API_KEY` env, host `generativelanguage.googleapis.com`). Voice niyom ekhono bodlay ni (test stage).

## v2.49 — 2026-12-04
- 2D Animation also gets the user rule **no empty areas in the frame**: big blank walls, floors or sky get props or background details that fit the place and the era, checked on every contact sheet. 2d-animation skill v1.9 (Hard rules + 3.4), category README.

## v2.48 — 2026-12-04
- 3D Animation (user rule): **no empty areas in the frame**. Big blank walls, floors, grass or sky get set dressing that fits the place, and every still is checked for this before the render. Comes from the dhaka-bhumikompo v1 feedback. 3d-animation skill v1.13 (Rules + 4.6 check), category README.

## v2.47 — 2026-12-04
- Channel: **explainer → purono @AR_RAMIREZ7, 2D/3D Animation → notun @JR7WhatIf, main focus YouTube**; card handle channel onujayi (`JR_YT` env). jr-motion v1.28, category README duita.

## v2.46 — 2026-12-04
- `ideas/PERFORMANCE.md`: bKash video (24 ghonta, 1.6k view, 7 like, 0 comment) ar "ki hobe jodi 24 ghonta bidyut na thake" video (1.9k view, 31 like, 2 comment) er number + prothom observation/hypothesis.

## v2.45 — 2026-12-03
- Notun `docs/AUTONOMOUS.md` (**schedule mode**: user je shomoy den shei shomoy AI kaj shuru kore, user kaje/college e ba ghume thakle: ChatGPT dot + Codex, Claude scheduled task, Claude Duet). User er bachai: topic AI prostab kore (2-3 ta, evidence shoho) → user approve ba nijer topic, approve na hole build na; voice ElevenLabs, credit na thakle user er kache voice chay; MP4 chat/app e file (Drive na). Janano shudhu push notification (phone call na): result rat 11-sokal 7 (Asia/Dhaka) er moddhe hole sokal 7 tay, problem/siddhanto lagle shathe shathe je kono shomoy. Script/character sheet AI nije check kore result report e dey; kokhon theme report dibe; "shekhano" = protita bhul skill e niyom hishebe lekha. Copy-paste prompt (dot, Claude). AGENTS.md, CLAUDE.md, README e pointer. Normal chat er niyom aager motoi.

## v2.44 — 2026-12-03
- 3D Animation skill v1.12: user AI-town v1 e 7 ta glitch dhorlen (bari bhetore bari, jhapsha calendar, bhul ❌, table er bhetore player, mathar upor "হ্যাঁ" bubble glitch, keyboard chhara laptop). Render er age **glitch check** list (protita shot er shuru/majh/shesh frame): kichu kichur bhetore na, random jinish e spacing check, close-up texture ≥1024 px, haate aka chinho alada dekha, bubble/"?"/label mathar upore ba pashe, device sompurno. Ar delivery er pore fix hole **ongshik re-render** (shot diff → shudhu bodlano shot puro abar, `cp -al`, v1 oksoto). Zip abar banano.

## v2.43 — 2026-12-03
- AI-town video theke user er shob update repo te (user: "jate onno somoy vul na koro"), user er bachai "jeta jekhane manay":
  - jr-motion v1.27 (shob video): poshak **bhumika onujayi** (player/team → nijer rong er jersey + shohoj logo); build/render er **age character sheet** dekhiye user er OK.
  - 3D Animation skill v1.11: length **20 s - 3 min, topic onujayi** (1 min e chepe dhorbe na; "1min keno?" theke); voice 3 min er beshi hole age proshno (user abar record / Claude chhoto kore: biroti 0.4 s + 1.12x porjonto, kono shobdo kata na / line kata); Bangla 1.5-3 min script ~2.4 shobdo/s; brand logo shudhu topic oi brand niye hole + user chaile; character sheet + OK; label kokhono mukh dhakbe na; 4 process e render (2 shamne + 2 ulto, ~1.7x druto).
  - 3D kit: `roman.js` e modern suit, team jersey + logo (claude/grok/gemini/gpt, je kono 1-3 okkhor, ba nijer function), meyeder chehara, 14 ta chuler style, `castLook()`; notun `tools/shot.mjs` (character sheet). Zip abar banano.
  - README, categories, QUICKSTART: 3D length "20-60 s" → "20 s - 3 min".

## v2.42 — 2026-12-03
- Niyom (user, shob video): character er **chul nana style** (chhele 8 rokom, meye 6 rokom, alada rong); meye character er chul/chehara meyeder moto. jr-motion v1.26.

## v2.41 — 2026-12-03
- Niyom (user, shob video): character er **poshak golper juger** (itihash → sei amoler, ekhonkar ghotona → adhunik suit/shirt). Poshak er nich plain. jr-motion v1.25.

## v2.40 — 2026-12-02
- Niyom (user): kono update er age jiggesh koro **kothay hobe** (3D / 2D / shob / shudhu ei video). CLAUDE.md + jr-motion v1.24.

## v2.39 — 2026-12-02
- Thik (user): ek-shobdo subtitle **shudhu 3D Animation e**. jr-motion (onno shob video) er subtitle aager moto (boro, 2 line, bola shobdo accent e). jr-motion v1.23, 3D skill v1.10.

## v2.38 — 2026-12-02
- Niyom (user): **porer video theke subtitle** (3D Animation o): **ek shomoy ekta shobdo** (je shobdo bola hocche shudhu seta), voice sync; user prothome 'bakko' bolechilen, pore thik korechen: shobdo. Notun tool `tools/jr_brand/subtitles_short.py` (jr-motion v1.22, 3D skill v1.9).

## v2.37 — 2026-12-02
- `make_overlays_short.py` ekhon animated end card er layer o banay (question, logo, ID, button, followed button, cursor): lekha slide in, logo glitch reveal, ID stagger, button pop, cursor click + ripple, button "ফলো করা হলো" hoy (user: end card e animation chai).

## v2.36 — 2026-12-02
- Notun tool `tools/jr_brand/make_overlays_short.py`: 9:16 short er follow card (safe zone er bhitore, ID 3 line e) + watermark PNG. 3D Animation short e use hoy.

## v2.35 — 2026-12-02
- Niyom thik (user): kone JR watermark **3D Animation e sthir**; **2D/long video te aager moto 3-5 bar sore** (jr-motion v1.21, 3D skill v1.8, 2D/3D category README).

## v2.34 — 2026-12-02
- Niyom (user): **kone JR watermark sthir thakleo chole**; 3-4 bar sorano optional (jr-motion v1.20, 3D skill v1.7, 2D/3D category README).
- 3D Animation "জানালা ট্যাক্স" short shuru: voice er age look preview (6 ta frame) user ke dekhano.

## v2.33 — 2026-12-02
- Niyom thik kora (user): **din/raat golpo onujayi** (raat hole raat, din hole din; jor kore mix na). Scene alada howar karon: bKash video ek template er moto dekhacchilo. Bangladesh set er list shuru matro: golpo te notun jayga lagle notun set banao.
- **Scene er jinish e JR optional** (kono video te shob shomoy, kono te majhe majhe; badhyotamulok na).
- **User idea chaile** vidIQ dekhe animation er upojogi 5-8 ta idea (CLAUDE.md, jr-motion, AGENTS/GEMINI/README, 2D/3D skill).
- jr-motion v1.19, 2D skill v1.8, 3D skill v1.6, zip notun.

## v2.32 — 2026-12-02
- Notun YouTube channel **@JR7WhatIf** (follow card, subscribe card, description). Follow card e user er chobi na, shudhu boro JR logo. jr-motion v1.18.

## v2.31 — 2026-12-02
- Anti-copy (user feedback): majher logo ~12%; kone watermark protita 10 s na, puro video te 3-4 bar hothat jayga bodlay; scene e JR sorasori deyal/sign/baser gaye ba chobir frame puro vore (kalo box chara, halka jaygay `jr_logo_dark.png`). jr-motion v1.17, 2D skill v1.7.

## v2.30 — 2026-12-02
- Anti-copy (user): majher JR logo chhoto (~19%) ar halka (7%); scene er jinish e JR (`"jr": true`, 2D engine er shob set e); long video te subscribe card (`@AR_RAMIREZ7`, ~30% ar ~65%). Notun tool `tools/jr_brand/` (make_overlays.py + finish.py). jr-motion v1.16, 2D skill v1.6, 3D skill v1.5.

## v2.29 — 2026-12-02
- Niyom (user): 2D Animation ar 3D Animation e **protita scene alada** (jayga, din/bikel/raat, abohawa, jinish, camera); style ek. 2D skill v1.5, 3D skill v1.4, jr-motion v1.15, category README duita.

## v2.28 — 2026-12-02
- 2D Animation skill v1.4 (user feedback, bKash video): dress ekta sojha shape (pet gol na, pregnant mone hoy na); notun Bangladesh set: `factory` (garments), `shopfront` (mudi dokan), `village`, `bank`, `busstand`; niyom: jayga ar din/bikel/raat bodlabe, shob shot raat na, `cam` diye frame bodlao.

## v2.27 — 2026-12-02
- jr-motion v1.14: anti-copy niyom (watermark 8-12 s por por sore jay, majhe follow pill, object e JR logo, end card shesh line er sathe; protita video te 2-3 ta). Chobir photographer credit screen e na, description e.
- `ideas/ANIMATED_STORY_IDEAS.md` (vidIQ 30 idea) + McDonald's demo script.
- Centre e sbochchho JR logo (~13% opacity) protita video te. bKash long video: voice script (user nije voice deben) + 3 demo frame.

## v2.26 — 2026-12-02
- Skill upload fix: description e `<topic>` chilo (claude.ai XML tag mone kore reject kore). Bad dewa hoyeche; skill v1.3, zip notun.

## v2.25 — 2026-12-02
- Claude o (jr-motion v1.13, CLAUDE.md): **voice user upload koren**, final MP4 user ke file hishebe, **Drive e user nije rakhen**; Claude Drive e upload kore na. Claude voice banay shudhu user bolle.

## v2.24 — 2026-12-02
- Onno AI (AGENTS/GEMINI/QUICKSTART) ar 2d/3d-animation skill e default: **voice user upload korbe, final MP4 user ke file hishebe dibe, user nije Drive e rakhbe.** ElevenLabs shudhu user chaile.
- Skill description e Banglish trigger ("2D animation banao", "3D animation banao", "3D short banao", "cartoon short banao"); skill v1.2.

## v2.23 — 2026-12-02
- Category naam: **2D Animation** (`categories/2d-animation/`, skill `account-skills/2d-animation/`, 16:9 long) ar **3D Animation** (`categories/3d-animation/`, skill `account-skills/3d-animation/`, 9:16 short). Purono trigger (long 2D, animated story, short 3D, cartoon short) o kaj kore. Skill v1.1, jr-motion v1.12.
- Backup onno AI er jonno: `GEMINI.md` (Gemini CLI), `docs/QUICKSTART.md` (protita video type er command), `tools/tts_elevenlabs.py` (connector chara ElevenLabs voice, API key diye, word timestamp shoho), AGENTS.md e connector chara path.

## v2.22 — 2026-12-02
- Notun category **Long 2D** (`categories/long-2d/`, 16:9 long): ReachMora 2D kit + purono Animated Story (aivxer) **merge** kore ekta engine; Bangla + English (`"lang"`), Bangla lekha (HarfBuzz), Bangla digit, `।` diye sentence, mota haat-pa, `bridge` set. Skill: `account-skills/long-2d-video/` (+ zip, upload er jonno).
- Notun category **Short 3D** (`categories/short-3d/`, 9:16 short): cartoon-short-kit; Bangla + English (`TEXT` table, `LANG_VIDEO=bn`), Bangla timing, `mix.py` (music voice er 50 %), linear-gain `finish.sh`, three.js + toon.ts vendored. Skill: `account-skills/short-3d-video/` (+ zip).
- **Stickman Story** category bad (user er pochondo hoyni). **Animated Story** → Long 2D e merge (purono code `categories/long-2d/original-aivxer/`).
- Explainer preset: **Chalk ar Khata bad**; thakbe 1 · Kagoj ar 2 · Rong (purono 4 · Rong). Style board update.
- Repo map: `README.md` (manush), notun `AGENTS.md` (onno AI), `tools/zip_skills.sh`, `demo/` (9-style tulona). jr-motion v1.11.

## v2.21 — 2026-11-30
- Notun category **Animated Story Video** (`categories/animated-story/`): user er aivxer "2D Animation Long Form" skill (skia gol-matha puppet, raater alo, polaroid ending) + business-story script guide PDF; Bangla lekha (skia textlayout), Bangla draft voice (Coqui VITS); demo build (`demo/`).
- Character: haat ar pa mota (jamar hata/pant + juta), user er OK.
- jr-motion v1.10: golpo/manush drishye animated-story kit prothom pochondo; golpo topic er script gothon (PDF theke).

## v2.20 — 2026-11-30
- Documentary: v2 style (3D reconstruction + 3D board + asol map) ekhon **standard**; chobi sourcing krom; porer bar er improve list.
- CLAUDE.md: uttor Bangla horofe; "Environment" section (shob video `my-project-video` e). jr-motion v1.9.

## v2.19 — 2026-11-30
- Documentary category v2: realistic animation (three.js 3D reconstruction, asol Natural Earth map, 3D card fly-in, procedural kagoj texture). User er WW1 reference frame sheet. Environment e Wikimedia host allow kora.

## v2.18 — 2026-11-30
- Notun category **Documentary Video** (`categories/documentary/`): user er "OP AI Documentary Style" guide (`source/`) + Titanic demo build.
- Stickman Motivation: haat-pa plain (joint e dag na), rig bodlano; demo v3. jr-motion skill v1.8.

## v2.17 — 2026-11-30
- REF-02 bad; tar jaygay **video category**: `categories/stickman-story/` (Stickman Story Video, user er office-golpo reference video theke) ar `categories/stickman-motivation/` (Stickman Motivation Video, user er zip guide theke). Duitatei stickman shada, chokh shoho.
- jr-motion skill v1.7: Stickman preset bad, category niyom add. CLAUDE.md e category trigger.

## v2.16 — 2026-11-30
- REF-02: stickman golpo video + user er "dark stick-figure" guide (`references/ref-02/`). Stickman **shada**, chokh shoho (user er niyom).
- jr-motion skill v1.6: notun preset **6 · Stickman**. Demo build script `references/ref-02/stickman_demo_build.py`.

## v2.15 — 2026-11-28
- jr-motion skill v1.5 (jr-style-video v2.4 theke, user er bachai): length topic onujayi (Shorts ≥1 min, long ≥8 min); protita line shune timing check; asset sheet + 20-40 s chhoto preview; chunk sound chara render + ekta mix audio + frame check; asol JR logo watermark box chara; character e shading, kapor accent e na; jinish realistic chobi.
- Notun: shob video te **khub norom background music**, voice er onek niche (-30 theke -32 LUFS, ducking).
- Raj character **na** (user er pochondo na).
- `account-skills/jr-style-video/` → v2.4 copy.

## v2.14 — 2026-11-27
- jr-motion skill v1.4: video kokhono repo te na; Drive e na gele file hishebe user ke (Drive connector ~3 MB limit).

## v2.13 — 2026-11-26
- jr-motion skill v1.3: Nawwab voice table e; voice naam diye khoja; ElevenLabs image limit ar Drive 10 MB limit er shikha. IDEAS #6 done, PERFORMANCE e row.

## v2.12 — 2026-11-26
- jr-motion skill v1.2: watermark upore-bame (safe zone er thik niche); voice e puro English bakko na.
- `account-skills/jr-style-video/` → v2.1 (user claude.ai te je version upload korechen, tar copy) + zip.

## v2.11 — 2026-11-26
- jr-motion skill v1.1: voice er age 3 ta demo (Tazim default, Shadhin, Rakib), user bachai korle Claude ElevenLabs e banay; emoji chobi na; sheshe title + description (hashtag shudhu user chaile).
- `account-skills/jr-style-video/SKILL.md` v2: account skill er notun version, jr-motion er moto (topic user dey, voice demo, Baloo Da 2, 4 preset, safe zone, JR logo, render 1440x2560 / 3840x2160, title + description). User claude.ai te upload kore v1 replace korben.

## v2.10 — 2026-11-26
- CLAUDE.md: video er jonno shudhu `jr-motion` skill; account er `jr-style-video` use hobe na.

## v2.9 — 2026-11-26
- jr-motion skill **v1.0** (setup shesh): Follow card er ID line chhoto o compact (user er feedback: boro ID bhalo lage na), app icon rongin.
- Facebook icon er "f" puro shada fill (pichone boro shada gol).

## v2.8 — 2026-11-26
- jr-motion skill v0.9: Follow card e Facebook, Instagram, YouTube er asol app logo + handle (tin tai shob video te). `references/demo/` e demo frame.

## v2.7 — 2026-11-26
- jr-motion skill v0.8: notun **JR logo** (`assets/brand/logo_jr.png`) watermark ar Follow card e; "RAMIREZ" logo bad (file muche deya, git history te ache). Shuru te naam/logo intro ekhono nai.

## v2.6 — 2026-11-26
- jr-motion skill v0.7: video te naam **JR**; Facebook (Abdur Rahman), YouTube @AR_RAMIREZ7, Instagram @ramirez.jr77; Follow card e user er chobi, watermark "JR".
- Reels Facebook + Instagram duita-tei; 9:16 safe zone (subtitle niche theke ~30% upore). TikTok pore.
- `assets/brand/`: profile_photo.jpg, logo_ramirez.png.

## v2.5 — 2026-11-26
- jr-motion skill v0.6 (style board e user er bachai): font **Baloo Da 2**; 4 style preset **1 Kagoj, 3 Chalk, 4 Rong, 5 Khata** (color code shoho), protita video te ekta propose; subtitle **L (~6% frame height)**. 2 Raat bad.
- `references/style-board.html`: style board er copy.

## v2.4 — 2026-11-26
- `ideas/IDEAS.md`: research PDF er 14 ta idea (#1 ar #5 done), notun category `problem` (problem solving).
- `ideas/PERFORMANCE.md`: view er hishab; beshi view er dhoron beshi + hit video er long/v2.
- `references/research/2026-11_bd-animation-trend-report.pdf` repo te.
- jr-motion skill v0.5: topic user nije den (Claude suggest/research kore na, shudhu tottho check), view dekhe style/hook/length thik kora, PDF tips (title "?" ar 40 okkhor, Reels 30-60 s, long 8-12 min, hook, mostly Bangla voice, protita video alada). Channel naam "Why Explainer" na.

## v2.3 — 2026-11-26
- jr-motion skill v0.4: user er niyom (section 0): topic electrical/bigyan + mojar tottho, research kore script + source list, hook er por shorashori topic (naam-intro nai), character majhe majhe, subtitle guide er cheye ektu boro, sound guide er moto, CTA Follow + Save + Comment (Share dorkar hole). Channel naam/link ekhono faka.

## v2.2 — 2026-11-26
- jr-motion skill v0.3: style ar fixed na. Protita video te scene plan er shathe style proposal; REF-01 shudhu majhe majhe, default na. Purono electrical reel style brand na.
- Voice Tazim confirmed.

## v2.1 — 2026-11-26
- `jr-motion` v0.2: "Shikha" te 5 ta niyom (mobile-data video er feedback theke): app er asol logo, real jinish real photo, bastob rong (pani lal na), thik ghori, network/asset technical note.

## v2.0 — 2026-11-26
- CLAUDE.md: "video banao <topic>" trigger, versioning niyom.
- `.claude/skills/jr-motion/SKILL.md` v0.1: generic brand + REF-01 style, full workflow (script → ElevenLabs voice → scene plan → HyperFrames → preview → render → Drive).
- `references/REFERENCES.md`: REF-01 add (Drive id 16FPs9eE...).
- Long video = YouTube 16:9, short = Facebook Reels 9:16. Build er age scene plan + user OK.

## v1.0 — 2026-11-26
- Prothom CLAUDE.md: Drive folder gothon, guide er workflow.
