---
name: jr-motion
version: 0.2
description: User er motion explainer video (Bangla/Banglish) banano. "video banao <topic>" bolle use koro. Script, ElevenLabs voice, scene plan, HyperFrames build, preview, render, Google Drive e upload.
---

# jr-motion (v0.1: generic brand + REF-01 style)

> v0.1 = shuru er generic version. User ei setup session e style bolben, tarpor v1.0 hobe. Brand bodlale `version` barao ar `CHANGELOG.md` update koro.

## 1. Brand (generic, REF-01 theke)
- **Background:** cream paper `#FBF6EF` + khub halka grid, ar black `#000000` scene, paltapalti.
- **Text:** `#14121A` (cream e), `#FFFFFF` (black e). **Accent red `#F00E14`** shudhu key word / pin / chhoto detail e.
- **Font:** English: Inter (ExtraBold/Bold) · Bangla: Noto Sans Bengali (Bold). Google Fonts.
- **Key word:** line er shobcheye joruri shobdo ~2x boro, bold, lal; black scene e lal glow.
- **Watermark:** kone chhoto channel naam/logo (user naam na dile kichu dibe na).
- Guide er Ashik brand (purple `#690AFF`, tar naam) **use korbe na**.

## 2. Format
| Type | Kokhon | Ratio | Final render |
|---|---|---|---|
| Long | ~8 min ba beshi / user "YouTube" bolle | 16:9 | 3840x2160, 30 fps |
| Short | ~15-90 s / user "Reels/Short/Facebook" bolle | 9:16 | 1440x2560, 30 fps |
Bujha na gele ekta proshno koro. Output Drive: long → YouTube folder, short → Facebook folder.

## 3. Workflow
### Step 1: Script (shathe shathe)
- Bhasha: Bangla, dorkar moto English shobdo (Banglish bola er moto). Shohoj, class 7 er chhatro bujhbe emon. Bhodro.
- Gothon: **hook** (prothom 2-3 s e problem/proshno) → karon/byakkha step by step → chhoto list/example (gram er udahoron: rickshaw, nouka, rannaghor) → solution → CTA (follow).
- Duita file:
  - `voice_script.txt`: voice er jonno. Number shobde ("২০২৪" → "দুই হাজার চব্বিশ"), English shobdo uccharon moto.
  - `subtitle_script.txt`: screen e ja dekhabe, shothik banan.
  - Protita line e duita file e **shoman shonkhok shobdo**.
- Short: 40-150 shobdo. Long: ~130 shobdo/min.

### Step 2: Scene plan → user OK (mandatory)
Table dekhao: line # · script line · scene (background cream/black, object, ki animate hobe) · key word (lal) · sound. Protita line e notun scene (REF-01 er moto druto). User "ok" na bola porjonto build/voice na.

### Step 3: Voice (ElevenLabs)
- Default voice: **Tazim - Natural Bangla & Banglish** `yBrGXLW1RaXDUjUf3kQi` (user onno bachle ekhane bodlao).
  - Bikolpo: Shadhin Bangla `OHhJ32z5ulznaiTfV1cI` (warm narrator), Rakib `VizHiwkPO7hXc967v4tE` (deep), Liza `pDooiQ9wKIe8k6NdwYPz` (female, energetic).
- `creative_generate_speech` e `voice_script.txt` puro dao. Model er age `creative_get_model_guide` dekho (multilingual, Bangla support). `generations_count` default, **retry kore abar call korbe na** (credit khoroch). `creative_get_flow_run_status` diye shesh hoa porjonto dekho.
- Word timing: same flow e `creative_transcribe_audio` (connect_from = speech node) diye protita shobder start/end time nao. Timing JSON scratchpad e rakho.

### Step 4: Build (HyperFrames)
- Age `anthropic-skills:hyperframes` skill load koro (render er jonno `anthropic-skills:hyperframes-cli`).
- Protita scene ekta HTML composition; protita word/object **tar shobder timestamp e** ashe. Voice kokhono age/pore jabe na.
- Motion (REF-01): word pop-in + halka scale, key word blur→focus, object float/zoom, list item ekta ekta, number 0 theke count up. Transition: motion/zoom blur, cream↔black flash. Khali frame na, shob centre e.
- App/UI dekhate screenshot paste na, HTML e nije banao.
- Subtitle: niche chhoto, je shobdo bola hocche sheta lal.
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
- Technical: cloud session e `elevenlabsusercontent.com` (voice/image download) allow lage; "my-project (video)" environment e allow kora ache. jsdelivr block, tai GSAP ar font npm theke local `assets/` e rakho.
