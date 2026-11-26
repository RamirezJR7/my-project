---
name: jr-motion
version: 0.5
description: User er motion explainer video (Bangla/Banglish) banano. "video banao <topic>" bolle use koro. Research, script, ElevenLabs voice, scene plan, HyperFrames build, preview, render, Google Drive e upload.
---

# jr-motion (v0.5: user er niyom + idea list + PDF tips)

> Notun niyom ba pochondo pele `version` barao ar `CHANGELOG.md` update koro.

## 0. Channel ar content (user er uttor, 2026-11-26)
- **Channel naam / link:** _(user dibe; ekhono faka. Faka thakle watermark ar naam dekhabe na)_
  - Facebook: _(faka)_ · YouTube: _(faka)_
  - Note: research PDF e "Why Explainer" lekha, kintu **eta user er channel naam na**.
- **Topic (4 dhoron):** `why` (keno hoy, bigyan) · `electrical` tips · `fact` (mojar tottho) · `problem` (problem solving: dainondin shomossha → karon → shohoj shomadhan). Protita topic **research kore** bola hoy (Step 1 dekho).
- **Idea list:** `ideas/IDEAS.md`. User topic na dile porer `todo` idea suggest koro. Video shesh hole `Status` = done ar `ideas/PERFORMANCE.md` e row.
- **View dekhe thik kora (user er niyom):** `ideas/PERFORMANCE.md` dekho. Je dhoron e view beshi, oi dhoron beshi suggest koro; hit video er long/`_v2` version o banao.
- **Shuru:** hook, tarpor **shorashori topic**. Naam-intro **nai**.
- **Character:** **majhe majhe** chhoto cartoon character (jokhon gopo/udahoron e manush lage). Chokh thakbe, majhe majhe chokh pitpit korbe (pura kalo shilhouette na).
- **Subtitle:** guide er cheye **ektu boro**, phone e shohoje pora jay emon (9:16 e text height ~4-5% of frame height, 16:9 e ~5-6%). Niche, centre, je shobdo bola hocche sheta accent color e.
- **Sound:** guide er moto (section Step 4).
- **CTA (sheshe):** shob shomoy **Follow** + **Save** + **Comment e proshno** (topic niye ekta proshno). **Share** shudhu jokhon tips ta onnoder kaje lage ("je bondhu eta jane na, take pathao").

## 1. Style (protita video te bachai)
User er kono fixed visual brand **nai**. Kono ekta style shob video te chapiye dibe na.
- Protita video er **scene plan er shathe 1 line e style proposal** dao (topic er shathe mile emon): background, 1-2 ta color, font, motion er dhoron. User OK korle oi style e build.
- Bikolpo:
  - `references/REFERENCES.md` er kono active reference (jemon REF-01: cream/black + lal, kinetic text). Shudhu tokhon, jokhon topic er shathe mile ba user bolen. **REF-01 default na.**
  - Notun style, topic onujayi.
- User er purono electrical reel style (navy + cyan cartoon) brand **na**; nije theke use korbe na.
- Shob style e thakbe (fixed niyom):
  - **Font:** Bangla: Noto Sans Bengali (Bold) · English: Inter. (Duita-i environment e installed.)
  - **Key word:** line er joruri shobdo boro, bold, accent color e.
  - Porishkar, kom color (1 accent), khali frame na, shob centre e.
  - Watermark/channel naam: user dile tobe. Ekhono nai.
- Guide er Ashik brand (purple `#690AFF`, tar naam) **use korbe na**.

## 2. Format
| Type | Kokhon | Ratio | Final render |
|---|---|---|---|
| Long | ~8 min ba beshi / user "YouTube" bolle | 16:9 | 3840x2160, 30 fps |
| Short | ~15-90 s / user "Reels/Short/Facebook" bolle | 9:16 | 1440x2560, 30 fps |
Bujha na gele ekta proshno koro. Output Drive: long → YouTube folder, short → Facebook folder.

## 3. Workflow
### Step 1: Research → Script (shathe shathe)
- **Research age:** topic niye web search koro (boro/jotil topic e `anthropic-skills:deep-research`). Joruri protita tottho (number, karon, niyom) ontoto 2 ta bhalo source e mile kina dekho. Mile na emon ba shondeho thakle script e dibe na. Bipodjonok kaj (bidyut er line, tar chhoa) hole "nije korbe na, electrician dakho" sotorkota dao.
- Script er niche **source list** (link) dao, jate user tottho check korte paren.
- Bhasha: Bangla, dorkar moto English shobdo (Banglish bola er moto). Shohoj, class 7 er chhatro bujhbe emon. Bhodro.
- Gothon: **hook** (prothom 2-3 s e problem/proshno, kono naam-intro na) → shorashori topic: karon/byakkha step by step → chhoto list/example (gram er udahoron: rickshaw, nouka, rannaghor) → solution → CTA (section 0 er niyom).
- Duita file:
  - `voice_script.txt`: voice er jonno. Number shobde ("২০২৪" → "দুই হাজার চব্বিশ"), English shobdo uccharon moto.
  - `subtitle_script.txt`: screen e ja dekhabe, shothik banan.
  - Protita line e duita file e **shoman shonkhok shobdo**.
- Length: Reels/Shorts **30-60 s** (~70-150 shobdo). Long **8-12 min** (~130 shobdo/min).
- **Title** (script er shathe dao): proshno akare, sheshe "?". Shorts title Bangla horofe, **40 okkhorer moddhe**. Long: "Bangla title? | English keyword" (jemon "লোডশেডিং কেন হয়? | Bangla Science Explained"). Shorts er description e long video er link er jayga rakho.
- **Hook (prothom 3 s):** birodh ba bishmoy ("...kintu tobu keno?"). Prothom frame ei sobcheye boro keyword bold e.
- **Voiceover mostly Bangla:** English shobdo shudhu jekhane swabhabik (Facebook monetization e "onek bhasha mishano" reel er shomossha hote pare).
- **Protita video alada:** notun script, local udahoron (rickshaw, kolshi, bhater thala), alada scene/style. Ek template barbar na (YouTube Jul 2026 policy: template-type channel monetization theke bad).
- AI manush ke "bisheshoggo" (shastho/taka/ain) bananu na; cartoon character use koro. Photoreal AI scene thakle upload e "altered/synthetic" label er kotha user ke bolo. Onner porichito cartoon character na.

### Step 2: Scene plan → user OK (mandatory)
Prothome 1 line e **style proposal** (section 1). Tarpor table: line # · script line · scene (background, object, ki animate hobe) · key word · sound. Protita line e notun scene, druto pacing. User "ok" na bola porjonto build/voice na.

### Step 3: Voice (ElevenLabs)
- Voice: **Tazim - Natural Bangla & Banglish** `yBrGXLW1RaXDUjUf3kQi` (user confirm korechen, 2026-11-26). User onno chaile ekhane bodlao.
  - Bikolpo: Shadhin Bangla `OHhJ32z5ulznaiTfV1cI` (warm narrator), Rakib `VizHiwkPO7hXc967v4tE` (deep), Liza `pDooiQ9wKIe8k6NdwYPz` (female, energetic).
- `creative_generate_speech` e `voice_script.txt` puro dao. Model er age `creative_get_model_guide` dekho (multilingual, Bangla support). `generations_count` default, **retry kore abar call korbe na** (credit khoroch). `creative_get_flow_run_status` diye shesh hoa porjonto dekho.
- Word timing: same flow e `creative_transcribe_audio` (connect_from = speech node) diye protita shobder start/end time nao. Timing JSON scratchpad e rakho.

### Step 4: Build (HyperFrames)
- Age `anthropic-skills:hyperframes` skill load koro (render er jonno `anthropic-skills:hyperframes-cli`).
- Protita scene ekta HTML composition; protita word/object **tar shobder timestamp e** ashe. Voice kokhono age/pore jabe na.
- Motion (shob style e kaj kore): word pop-in + halka scale, key word blur→focus, object float/zoom, list item ekta ekta, number 0 theke count up. Transition: motion/zoom blur, soft crossfade; hard cut kom. Khali frame na, shob centre e. Reference style nile tar transition o nao (jemon REF-01: cream↔black flash).
- App/UI dekhate screenshot paste na, HTML e nije banao.
- Subtitle: section 0 er size (guide er cheye ektu boro), niche centre, je shobdo bola hocche sheta accent color e.
- Character (majhe majhe): flat cartoon, chokh shoho, majhe majhe chokh pitpit.
- Sound: scene change e whoosh, kichu ashle pop, click e tick, typing e keyboard. Voice -16 LUFS, music -30 LUFS (long video te shudhu shanto music).

### Step 5: Preview → fix
- Kom resolution e (16:9 1280x720 / 9:16 720x1280) voice shoho preview banao, artifact/file hishebe user ke dao.
- Nijeo check koro: protita text thik shobde ashe? kichu screen er baire? subtitle pora jay? sound voice ke dhake? kono scene khali/boring?
- User je time/scene bolen **shudhu sheta** thik koro, puro video abar na.

### Step 6: Render + Drive
- User "ok/render" bolle final resolution e **chunk e render** (protita ~20-30 s), sheshe ffmpeg diye join + loudness thik.
- Naam: `<topic-slug>_v1.mp4` (fix hole `_v2`...). Purono version rakho.
- Drive e `YouTube/<topic-slug>/` ba `Facebook/<topic-slug>/` folder banao; video, `voice_script.txt`, `subtitle_script.txt`, voice audio upload koro. Upload na hole (size), artifact/file hishebe dao ar user ke bolo.

## 4. Shikha (protita video er por)
User kichu pochondo/opochondo bolle ekhane ekta line add koro, `version` 0.1 barao (0.2...), `CHANGELOG.md` e likho.
- **App er naam bolle tar asol logo dao** (WhatsApp, Messenger, YouTube, Play Store, Facebook...). Generic gray icon na. Logo SVG: npm `simple-icons` package (brand color shoho). (mobile-data-keno-shesh, 2026-11-26)
- **Real jinish (kolshi, nouka, rickshaw...) real photo er moto dekhabe**, line-drawing na. ElevenLabs image (seedream) e photoreal generate → `birefnet-v2-bg-removal` diye cutout → scene e boshao.
- **Rong bastob er moto:** pani = pani er rong (halka nil/transparent), lal na (rokter moto lage). Lal accent shudhu text/pin/UI te, bastob jinisher rong bodlabe na.
- **Ghori dekhale thik ghori:** 12 ta dag, ghontar kata + miniter kata, duitai centre theke ghure (SVG `svgOrigin:'50 50'`). Ek kata wala "gauge" na.
- Technical: cloud session e `elevenlabsusercontent.com` (voice/image download) allow lage; "my-project-video" environment e allow kora ache. jsdelivr block, tai GSAP ar font npm theke local `assets/` e rakho.
