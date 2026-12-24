---
name: jr-motion
version: 1.38
description: User er motion explainer video (Bangla/Banglish) banano. "video banao <topic>" bolle use koro. Research, script, scene plan, Gemini voice (Claude nije banay), HyperFrames build, preview, render, final MP4 user ke file hishebe (user nije Drive e rakhen).
---

# jr-motion (v1.38: documentary ar stickman motivation o purono channel @AR_RAMIREZ7 e; v1.37: whoosh/dhakka khub norom, ElevenLabs credit chobi/music e na, shob video; v1.36: sound effect realistic (asol record kora), shob video; v1.34: voice script shuddho promito Bangla (হয়েছে/করেছে/দিয়েছে, আপনি), colloquial niyom bodol; v1.33: voice Claude nije Gemini diye (gemini-3.8-flash-tts, male, user er style), ElevenLabs check/upload na; v1.32: corner logo intro er ring frame er bhitore (kata na); v1.31: kone JR TV-style animation puro brand e (shob video); 3D short e shudhu 1-2 bar (intro + 60 s+ hole majhe 1 ident); v1.30: 2D/long explainer e kone JR ek jaygay, intro + 3 bar TV-style animation; subscribe ar end card animation (`tools/jr_brand/anim_cards.py`); v1.29: long explainer (16:9 YouTube) e thumbnail prompt (Bangla lekha prompt e, ChatGPT), short e na; v1.28: explainer = purono channel @AR_RAMIREZ7, 2D/3D = notun @JR7WhatIf, main focus YouTube; v1.27: poshak bhumika onujayi (player → doler rong er jersey + logo), render er age character sheet dekhiye OK; v1.26: character er chul nana style, meyeder chul/chehara meyeder moto; v1.25: character er poshak golper juger (itihash → shei amoler, ekhonkar ghotona → adhunik); v1.24: niyom update er age jiggesh koro kothay (3D/2D/shob); v1.23: subtitle aager moto; ek-shobdo subtitle shudhu 3D Animation e; v1.21: kone JR watermark 3D Animation e sthir, 2D/long video te 3-5 bar sore; v1.18: notun YouTube @JR7WhatIf, follow card e user er chobi na shudhu JR logo; v1.17: majher logo ~12%, kone watermark video te 3-4 bar jayga bodlay, scene e logo sorasori deyal/sign e ba frame vore; v1.16: majher JR logo chhoto ar halka (7%), scene er jinish e JR, long video te subscribe card, tools/jr_brand; v1.15: 2D/3D Animation e protita scene alada jayga/din-raat/frame; v1.14: anti-copy (centre e sbochchho JR logo, watermark sore jay, follow pill, object e logo, end card shesh line e), chobir credit screen e na; v1.13: voice user upload kore, final MP4 user ke file hishebe, Drive e user nije rakhen; v1.11: category 2D Animation (16:9) + 3D Animation (9:16), Bangla/English; preset shudhu 1 · Kagoj ar 2 · Rong; Stickman Story bad; v1.10: animated story kit (aivxer 2D puppet) + golpo script gothon; v1.9: chobi jekhan theke paro (Drive > Commons > Unsplash > 3D > AI); v1.8: documentary category, stickman haat-pa plain; v1.7: video category (stickman story / motivation); v1.5: topic onujayi length, timing check, norom music, realistic jinish, Nawwab voice, video repo te na)

> Notun niyom ba pochondo pele `version` barao ar `CHANGELOG.md` update koro.

## 0. Channel ar content (user er uttor, 2026-11-26)
- **Video te naam:** **JR** (watermark, Follow card). Research PDF er "Why Explainer" user er naam **na**.
- **Account:**
  | Platform | Video te dekhabe | Link (description e) |
  |---|---|---|
  | Facebook | Abdur Rahman | https://www.facebook.com/share/1A8xBVnmfe/ (handle pele bodlao) |
  | YouTube (explainer, documentary, stickman motivation; purono channel) | @AR_RAMIREZ7 | https://www.youtube.com/@AR_RAMIREZ7 |
  | YouTube (2D ar 3D Animation, notun channel, 2026-12-02) | @JR7WhatIf | https://www.youtube.com/@JR7WhatIf |
  | Instagram | @ramirez.jr77 | https://www.instagram.com/ramirez.jr77/ |
- **Kon video kon channel e (user, 2026-12-04):** **Explainer** (preset 1 Kagoj / 2 Rong, ba dhoron e explainer, jemon "ki hobe jodi ২৪ ghonta bidyut na thake") ar (user, 2026-12-24) **Documentary** ar **Stickman Motivation** upload hoy **purono channel @AR_RAMIREZ7** e; **2D Animation ar 3D Animation** upload hoy **notun channel @JR7WhatIf** e. **Main focus YouTube.** Follow card, subscribe card ar description er YouTube handle/link **video er channel onujayi** dao (explainer/documentary/stickman motivation = @AR_RAMIREZ7, 2D/3D = @JR7WhatIf): kone watermark er handle bar, follow pill, follow card, subscribe card, post. Facebook/Instagram duitai ek.
  - Tool: `JR_YT=@AR_RAMIREZ7 python3 tools/jr_brand/make_overlays.py ...` (`make_overlays_short.py` ar `anim_cards.py` teo ek-i) (default `@JR7WhatIf`).
- **Brand file (repo):** `assets/brand/profile_photo.jpg` (user er chobi; **Follow card e ar dekhabe na**, user 2026-12-02), `assets/brand/logo_jr.png` ("JR" glitch logo: shada JR, lal-cyan split, kalo background, 1254x1254). Kalo/gara background e sorasori; cream/halka background e logo er kalo ongsho transparent kore (black → alpha) ba chhoto kalo rounded badge er bhitore. Purono "RAMIREZ" logo **ar use hobe na**.
  - **Watermark:** **protita video ar preview e** asol **JR glitch logo** (`logo_jr.png`), kalo ongsho muche transparent, **pichone kono box na**; difference blend (halka scene e dhushor, gara scene e shada). Shuru te **upore-bame**, upore ~14% margin er thik niche (~8-10% frame width, ~50-60% opacity). Dan dike ba niche kokhono na (button e dheke jay).
  - **Anti-copy (user er niyom, 2026-12-01; short ar long duitatei):** user er video copy hocche.
    0. **Majhkhane sbochchho JR logo (protita video te, sara video):** frame er thik centre e **chhoto** JR logo (~12% width), opacity **~7%** (user, 2026-12-02: aage boro lagto; ekhon chokhe kom lage kintu copy te thake).
    Tar sathe niche theke **1-2 ta** (mot 2-3 ta, beshi na, dorshok jeno birokto na hoy):
    1. **Kone watermark:** (user, 2026-12-02 thik kora; 2026-12-05: TV-style animation **puro brand e, shob video te**) kone JR watermark shob video te ek jaygay sthir (upore-bame), jayga bodlay na. **3D Animation (short) e animation shudhu 1-2 bar (user, 2026-12-05):** shurute intro; short 60 s ba beshi hole majhe (~50%) aro 1 ta ident; baki shomoy sthir (tool: `tools/jr_brand/brand_short.py` + `JR_WM_ONLY=1 JR_WM_W=108 JR_WM_TOP=80 anim_cards.py`). **Baki shob video (2D Animation, long explainer 16:9, short explainer) e (user, 2026-12-04 bodlano; aage 3-5 bar jayga bodlato, beshi mone hoyechhe): ek jaygay (upore-bame) sthir; TV channel er moto: shurute intro (alor rekha → glitch tukro theke logo toiri → alor jhilik (shine) → pashe lal-cyan bar e @handle beriye abar dhuke jay → thik jaygay bose), tarpor video te aro 3 bar (~25/50/75%) chhoto ident (pop + glitch + shine + handle bar)**; baki shomoy sthir, jayga bodlay na. Safe zone er bhitore, subtitle er upore na.
    2. **Majhe follow pill:** video er ~50% e chhoto "JR logo + @handle + ফলো" pill ~3 s, niche er 30% safe zone er upore.
    3. **Drishyer jinish e JR logo (optional, user 2026-12-02: shob shomoy ba majhe majhe duitai thik):** jekhane swabhabik mane, 1-2 ta object er bhitore (calendar er pata, phone er screen, dokaner sign). Protita video te badhyotamulok na.
    4. **End card shesh line cholar shomoy-i ashe**, alada chup tail na.
    5. **Long video (2D Animation): ei shob ek sathe (user, 2026-12-02):** centre logo + kone watermark (ek jaygay; intro + 3 bar TV-style animation) + **scene er jinish e JR, optional: 0-4 ta, jekhane mane** (sorasori deyal/sign/baser gaye e, ba deyal er chobir frame **puro vore** logo; shob shomoy kalo box lagbe na; halka jaygay kalo-kali logo `jr_logo_dark.png`; dokaner sign, baser gaye, karkhanar gate, bank/office er deyal er frame, gramer ghorer deyal: story.json e shot e `"jr": true`, minute e 1 tar beshi na) + **subscribe card** (niche-dane, 4 s, **animation shoho** (user 2026-12-04): pop-in bounce, cursor button e click → "সাবস্ক্রাইবড", bell bajay, slide out; channel handle (video er channel onujayi) + lal "সাবস্ক্রাইব" button, ~30% ar ~65% e, 3 min er choto video te na) + follow card shesh line e, **animation shoho** (user 2026-12-04: proshno fade-in, JR logo glitch reveal, ID ek ek kore pop, follow button pop + cursor click → bottom e ✓ "ফলো করা হয়েছে", tarpor logo halka nishwash + majhe glitch; sthir card na). Tool: `tools/jr_brand/make_overlays.py <dir> "<comment proshno>"` tarpor `tools/jr_brand/finish.py <P> <dir> <out.mp4>` (engine `final` er bodole). "JR" lekha gol diye kokhono na; logo na pele user ke chao.
  - **Follow card (sheshe):** upore comment er proshno → **boro JR logo** (user er chobi na, 2026-12-02) (lal-cyan glitch reveal, ~0.5 s) → **chhoto ID line**: asol app logo + handle, pashapashi (1-2 line, centre): Facebook logo + "Abdur Rahman", Instagram logo + "@ramirez.jr77", YouTube logo + "@JR7WhatIf" (shob video te tin tai). ID er lekha **chhoto** (~1.9% frame height, Medium 500, halka dhushor `#D6D6D6`), icon lekhar soman size; boro kore na (user er feedback) → "+ ফলো করো" button e cursor click. App logo: npm `simple-icons` (`siFacebook`, `siInstagram`, `siYoutube`), asol brand color e (Facebook nil gol e **puro shada f**: simple-icons er path e f kata thake, tai pichone prai puro size er shada gol (r≈11.6/24) dao, noile f er nicher ongsho kalo dekhay; Instagram gradient; YouTube lal e shada play). "fb"/"ig" lekha na. Demo: `references/demo/follow_card.png`.
  - User er chobi edit/AI diye bodlabe na; shudhu crop/gol frame.
- **Topic:** **user nije research kore topic den.** Claude nije theke topic bachai korbe na. Topic na dile shudhu jiggesh koro "kon topic?". **User idea chaile** (user, 2026-12-02): vidIQ (MCP `vidiq_*`: outliers, trending, keyword research) dekhe **animation e bhalo hoy emon 5-8 ta idea** dao (title, hook, keno animation e mane, vidIQ er proman, tottho sotti/kingbodonti); `ideas/ANIMATED_STORY_IDEAS.md` e ager list ache. User bachai korle tarpor kaj. (User er topic er dhoron: keno hoy/bigyan, electrical tips, mojar tottho, problem solving.)
- `ideas/IDEAS.md` user er nijer list; video shesh hole oi topic thakle `Status` = done koro, ar `ideas/PERFORMANCE.md` e row add koro.
- **View dekhe thik kora (user er niyom):** `ideas/PERFORMANCE.md` dekho. Je **style / hook / length** e view beshi, porer video te oita age propose koro; user chaile hit video er long/`_v2` version banao.
- **Shuru:** hook, tarpor **shorashori topic**. Naam-intro **nai**.
- **Character:** **majhe majhe** cartoon character (jokhon gopo/udahoron e manush lage). Chokh thakbe, majhe majhe chokh pitpit. Flat na: gradient shading, halka chhaya, patla norom outline, chhoto detail (chokher moni, chuler chokchoke bhab, kaporer bhaj). Kapor preset er accent color e na (mishe jay). **jr-style-video er "Raj" character use korbe na** (user er pochondo na); protita video te topic onujayi character. **Golpo/manush/business drishye prothom pochondo: 2D Animation er gol-matha 2D puppet** (`account-skills/2d-animation/`: mota ink outline, raater alo, pose overshoot, mukh voice er sathe nore, polaroid ending). Protita video te notun chehara.
  - **Poshak = golper jug (user er niyom, 2026-12-03, shob video):** golpo/topic je shomoyer, character er jama-kapor sei shomoyer. Itihash/purono golpo hole sei amoler poshak (jemon Roman tunic, Mughal jama); bortoman/adhunik ghotona hole adhunik poshak (suit-shirt-tie, shirt-pant, lab coat). Ek video te ek jug er poshak; scene plan e 1 line e bolo kon juger poshak. Poshak er nicher ongsho plain rakho (kata/bhaj kora coat-er lej, ajob skirt na; user 2026-12-03).
  - **Chul = nana style (user er niyom, 2026-12-03, shob video):** shob character er chul ek rokom na. Chheleder koyek style (chhoto chhaat, khara kata, shamne uchu, kokra, buzz, shithi, headband/cap) ar meyeder koyek style (lomba chul, ponytail, khopa, bob, dui beni, kokra lomba), chuler rong o alada. Meye character er chul ar chehara meyeder moto (lomba/bandha chul, chokher papri, halka gal-lal); ek video te ek-i chul shudhu jodi golper karone dorkar. Scene plan/character sheet e dekhao ke kon chul.
  - **Poshak = bhumika o (user er niyom, 2026-12-03, shob video):** jug er sathe character er kaj/bhumika onujayi poshak. Player/team/company hole tader nijer rong er jersey + shohoj kore aka logo (jemon AI model ra "player": Claude komola + Claude er logo, Grok kalo, Gemini nil-beguni, ChatGPT shobuj, protita nijer logo); researcher → lab coat; doctor → apron, ityadi. Logo nije shohoj kore akbe (official file na), post e "animation ta natyarup" likho.
  - **Character sheet age (user er niyom, 2026-12-03, shob video):** character design hole build/render er **age** shob character er ekta sheet (protita character, chhele-meye, protita chuler style, poshak, logo kache theke) user ke pathao, user er OK pele tarpor build/render. Pore poshak/chul bodlale puro render abar korte hoy (AI-town e 2 bar hoyeche).
- **Jinish/object: realistic chobi** (kolshi, cricket ball, phone, rickshaw...): asol chobi (Unsplash/Commons, ba user er ChatGPT/Gemini te banano) → background local e kata (`rembg`), brand logo/lekha muche → halka chhaya diye scene e. **ElevenLabs credit chobi te na** (Step 4). SVG shudhu diagram, tir chinho, icon e.
- **Subtitle:** **boro (L)**: text height **~6% of frame height** (9:16 2560 px e ~150 px, 16:9 2160 px e ~130 px). 2 line er beshi na. Centre, je shobdo bola hocche sheta preset er accent color e. (Style board e user bachai, 2026-11-26.) **3D Animation e alada niyom:** ek shomoy ekta shobdo (3D skill dekho).
- **Platform:** short 9:16 video **Facebook + Instagram Reels** duita-tei jay (YouTube Shorts o hote pare). TikTok ekhon na. Long 16:9 shudhu YouTube.
- **9:16 safe zone (Facebook/Instagram/Shorts er button, caption er niche jeno na pore):** upore ~14% ar niche ~30% e kono lekha/joruri jinish na; dan dike ~12% e (like/comment button) lekha na. Tai subtitle er **niche er kinara frame er niche theke ~30% upore** (720x1280 preview e y ≈ 900 px er upore). Badge upore ~15% er niche. Preview e check koro.
- **Sound:** guide er moto (section Step 4).
- **CTA (sheshe, Follow card er shathe):** shob shomoy **Follow** + **Save** + **Comment e proshno** (topic niye ekta proshno). **Share** shudhu jokhon tips ta onnoder kaje lage ("je bondhu eta jane na, take pathao").

## 1. Style (protita video te bachai)
User er kono ekta fixed look **nai**. Protita video te niche er **2 preset theke ekta** propose koro (topic er shathe mile emon), scene plan er shathe 1 line e: "Style: 2 · Rong, karon ...". User OK korle build. User onno kichu chaile sheta.

**Font (shob preset e, user er bachai):** **Baloo Da 2** (Google Fonts; Bangla + English duita-i). Headline/key word ExtraBold 800, subtitle Bold 700, chhoto lekha Medium 500. Cloud e CDN block hole npm `@fontsource/baloo-da-2` theke local `assets/` e rakho. Fallback: Noto Sans Bengali.

| Preset | Kokhon | Background | Text | Accent (key word, pin, progress bar) | Look |
|---|---|---|---|---|---|
| **1 · Kagoj** (REF-01) | shadharon tips, tech, mojar tottho, porashona | cream paper `#FBF6EF` + khub halka grid; majhe majhe pure black `#000` scene | `#14121A` (black scene e shada) | lal `#F00E14` (black e lal glow) | real jinisher cutout chobi, druto kinetic text, cream↔black flash (`references/REFERENCES.md` REF-01) |
| **2 · Rong** | problem solving, list, step-by-step, bigyan byakkha | flat teal `#0F8F86` | card e gara `#16302D`, background e shada | komla `#FF6A2B` (subtitle highlight holud `#FFD166`) | shada rounded card + niche shokto chhaya, flat rong er icon/jinish, card pop-in |

- **Video category (2026-12-02):** user category er naam bolle ("2D animation video" / "animated story video", "3D animation video", "stickman motivation video", "documentary video") **preset na, `categories/<folder>/README.md` er look** use koro. List: `categories/README.md`. 2D Animation ar 3D Animation er nijer workflow ache (`account-skills/2d-animation/SKILL.md`, `account-skills/3d-animation/SKILL.md`): oi step gulo follow koro, tar upore ei file er brand/topic/voice/Drive niyom. Duita-i Bangla ba English (user je bhasha chay). **Protita scene alada (user er niyom, 2026-12-02):** 2D ar 3D Animation duitatei protita scene notun jayga ba bodlano setting (jayga, din/bikel/raat, abohawa, jinish, camera angle/dur); sara video ek background/ek frame na; style ek thakbe; raat shudhu golpe raat hole.
- **Chalk ar Khata preset bad (user, 2026-12-02).** Purono 4 · Rong ekhon 2 · Rong. Stickman Story category bad.
- Purono "Raat" preset (nil + holud) user bachai **korenni**: nije theke use korbe na.
- Key word: line er joruri shobdo boro (~1.5x), ExtraBold, preset er accent e.
- Porishkar, 1 accent, khali frame na, shob centre e. Progress bar: niche patla, accent color.
- Watermark ar Follow card: section 0 (JR logo).
- **Emoji chobi na** (jr-style-video theke): 💾 🤡 erokom emoji scene e boshabe na. Icon ba jinish dorkar hole nije SVG e anko (ba real jinisher cutout). App logo `simple-icons` theke (section 0).
- Guide er Ashik brand (purple `#690AFF`, tar naam) ar user er purono electrical style (navy + cyan) **use korbe na**.
- Preset gulo chokhe dekhte: `references/style-board.html` (style board artifact: https://claude.ai/artifact/K3pg9ssUzCm7x1yrGu7YQM).

## 2. Format
| Type | Kokhon | Ratio | Final render |
|---|---|---|---|
| Long | ~8 min ba beshi / user "YouTube" bolle | 16:9 | 3840x2160, 30 fps |
| Short | kom pokkhe 1 min (Shorts 3 min porjonto) / user "Reels/Short/Facebook" bolle | 9:16 | 1440x2560, 30 fps |
Bujha na gele ekta proshno koro. Final MP4 user ke file hishebe dao; user nije Drive e rakhen (long → YouTube folder, short → Facebook folder).

## 3. Workflow
### Step 1: Research → Script (shathe shathe)
- **Tottho check:** user er dewa topic/tottho diye script likho. Script e je number ba karon tumi nije jog koro, seta web search e ekbar mile dekho; shondeho thakle dio na. Bipodjonok kaj (bidyut er line, tar chhoa) hole "nije korbe na, electrician dakho" sotorkota dao.
- Bhasha: Bangla, dorkar moto English shobdo (Banglish bola er moto). Shohoj, class 7 er chhatro bujhbe emon. Bhodro.
- Gothon: **hook** (prothom 2-3 s e problem/proshno, kono naam-intro na) → shorashori topic: karon/byakkha step by step → chhoto list/example (gram er udahoron: rickshaw, nouka, rannaghor) → solution → CTA (section 0 er niyom).
  - **Golpo/business topic e** (company, founder, scam, "keno emon hoy"; `categories/2d-animation/script_guide_business_story.pdf`): hook (sotti nirdishto ghotona/birodh) → setup → business mechanism (ke taka dey, ke pay, udahoron) → conflict/escalation → turning point + fol → payoff (central proshner uttor). ~30 s por por chhoto dui-character skit. Quote/dialogue/shonkha/motive bananu na; "changed everything", "you won't believe", "only time will tell" er moto bakko na.
- Duita file:
  - `voice_script.txt`: voice er jonno. Number shobde ("২০২৪" → "দুই হাজার চব্বিশ"), English shobdo uccharon moto.
  - `subtitle_script.txt`: screen e ja dekhabe, shothik banan.
  - Protita line e duita file e **shoman shonkhok shobdo**.
- **Length topic er gobhirota onujayi**, fixed na: itihash/pechoner golpo, asol chinta, twist, darshok ki korbe, jotota topic e ache. Lokkho: darshok bhabbe "aro lomba holo na keno". Kaje lage emon gobhirota kata na, faltu kotha jog na.
  - Reels/Shorts **kom pokkhe 1 min** (dorkar hole 3 min porjonto), shadharonoto ~20-30 line.
  - Long **kom pokkhe 8 min**, gobhirota thakle 15-20 min o thik; protita 60-90 s e notun twist/proshno. (~130 shobdo/min)
- **Title** (script er shathe dao): proshno akare, sheshe "?". Shorts title Bangla horofe, **40 okkhorer moddhe**. Long: "Bangla title? | English keyword" (jemon "লোডশেডিং কেন হয়? | Bangla Science Explained"). Shorts er description e long video er link er jayga rakho.
- **Hook (prothom 3 s):** birodh ba bishmoy ("...kintu tobu keno?"). Prothom frame ei sobcheye boro keyword bold e.
- **Voiceover mostly Bangla:** English shudhu ek-shobdo jekhane swabhabik (phone, data, charge). **Puro English bakko voice e na** (Facebook monetization e "onek bhasha mishano" reel er shomossha hote pare).
- **Protita video alada:** notun script, local udahoron (rickshaw, kolshi, bhater thala), alada scene/style. Ek template barbar na (YouTube Jul 2026 policy: template-type channel monetization theke bad).
- AI manush ke "bisheshoggo" (shastho/taka/ain) bananu na; cartoon character use koro. Photoreal AI scene thakle upload e "altered/synthetic" label er kotha user ke bolo. Onner porichito cartoon character na.

### Step 2: Scene plan → user OK (mandatory)
Prothome 1 line e **style proposal** (section 1). Tarpor table: line # · script line · scene (background, object, ki animate hobe) · key word · sound. Protita line e notun scene, druto pacing. User "ok" na bola porjonto build/voice na.

### Step 3: Voice (Claude nije, Gemini diye)
- **Default (user er niyom, 2026-12-11, prottek video): Claude nije voice banay Gemini diye.** Script + scene plan OK hole `voice_script.txt` likho (protita bola line alada line, paragraph er majhe faka line) ar chalao: `python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav`.
  - Model **shobshomoy `gemini-3.8-flash-tts`**, voice **male** (default `Charon`, user eke "Bodi" bolen; onno male voice dite `--voice`), style user er (tool e bosano): "Speak like a real Bangladeshi storyteller talking to a friend, not reading. Conversational Dhaka Bangla, slightly slow pace, natural rise and fall in pitch, curious tone on questions, excited on surprising facts. Pause 1 second after every line and 2 seconds between paragraphs."
  - **Script er bhasha (user er niyom, 2026-12-12, age er colloquial niyom bodol): `voice_script.txt` ekdom shuddho, boier bhashay lekha promito Bangla, jate professional lage.** Kriya: হয়েছে, করেছে, দিয়েছে, গিয়েছে, বলেছে, ছেড়ে দিয়েছে (হইছে, করছে, দিছে, গেছে na). Shurur sambodhon আপনি (তুমি na). Purno, poriskar bakko; slang, ancholik ba nijer banano bhasha na.
  - Style "Director's Notes + Transcript" format e jay (style text er age shorashori dile model seta pore felbe; `systemInstruction` ei model e cholbe na). 1 s / 2 s pause tool nije silence hishebe boshay. `voice.lines.json` e protita line er start/end: scene timing er jonno.
  - **Style user er pura-i, noy style chara (user er niyom, 2026-12-11): choto/bodlano style kokhono na.** Pura style kaj na korle tool nije style chara **Gemini male voice** e namey. **User ke bolte hobe na.**
  - **ElevenLabs voice check korbe na, user ke voice upload korte bolbe na.** Niche er ElevenLabs table/niyom shudhu user nije ElevenLabs voice chaile.
  - **Shudhu Gemini diye na parle** (tool exit code 3: roj-er limit ba error): `voice_script.txt` user ke dao, "voiceover upload korun" bolo, upload na asha porjonto build korbe na. Free tier e `gemini-3.8-flash-tts` e din e 10 request; boro script e `--chunk paragraph`.
  - User nije voice upload dile seta-i use koro.
- **ElevenLabs connector na thakle** (onno AI, ba Claude subscription chara): `python3 tools/tts_elevenlabs.py voice_script.txt voice.mp3 --voice <voice_id> --timestamps words.json` (`ELEVENLABS_API_KEY` lagbe), ba user nije voice upload korbe. Drive connector na thakle final MP4 user ke file hishebe dao. Shob command: `docs/QUICKSTART.md`.
- **(User chaile) age demo shunao, tarpor Claude nije banao:** voice banar age user ke **3 ta voice er demo** dao, ekta line e naam + 2-3 shobde dhoron + shunar link:
  | Voice | voice_id | Dhoron | Demo link |
  |---|---|---|---|
  | **Tazim** (default) | `yBrGXLW1RaXDUjUf3kQi` | Bangladeshi, Bangla-English mishiye, casual | https://storage.googleapis.com/eleven-public-prod/database/workspace/c6adb4ce539545e3b397d0626324b865/voices/yBrGXLW1RaXDUjUf3kQi/a902c7de-b791-4ba2-b109-e859a91fbcf3.mp3 |
  | Shadhin Bangla | `OHhJ32z5ulznaiTfV1cI` | gorom, narrator, documentary | `creative_list_voices` (languages `["bn"]`) er `preview_url` |
  | Nawwab | `LpSiqa4DrVKsRgDvmfnZ` | Bangladeshi, gorom narrator, science explainer (user cricket-ball-swing e bachai korechen) | `creative_list_voices` search "Nawwab" er `preview_url` |
  | Rakib | `VizHiwkPO7hXc967v4tE` | bhari, confident | https://storage.googleapis.com/eleven-public-prod/database/workspace/a31dee9abdd04f819514ce0fccba0279/voices/VizHiwkPO7hXc967v4tE/g4SJnnxbTxCR6tYPgSDI.mp3 |
  - Link kaj na korle `creative_list_voices` (`languages: ["bn"]`) diye notun `preview_url` nao. Topic onujayi onno voice (jemon Liza `pDooiQ9wKIe8k6NdwYPz`, meye, energetic) bhalo hole 3 ta-r ekta hishebe dekhate paro.
  - User bachai na korle ba "same" bolle **Tazim**. Bachai na pawa porjonto voice generate korbe na (credit khoroch).
- `creative_generate_speech` e `voice_script.txt` puro dao. Model er age `creative_get_model_guide` dekho (multilingual, Bangla support). `generations_count` default, **retry kore abar call korbe na** (credit khoroch). `creative_get_flow_run_status` diye shesh hoa porjonto dekho.
- Word timing: upload kora voice ElevenLabs flow e attach kore `creative_transcribe_audio` diye protita shobder start/end time nao (Claude nije banale connect_from = speech node). Na hole local alignment (`voice_script.txt` + silence). Timing JSON scratchpad e rakho.
- (Gemini voice e `voice.lines.json` theke line timing nao; transcribe lagbe na.)
- **Line check (shune):** protita line er prothom ~1.5 s transcribe kore script er prothom shobder shathe milao; na mille oi line er timing thik koro. Khub druto/dhir line flag koro. **Sob line pass na hole long render na**: ekta bhul line porer sob scene sorie dey (ager video te scene voice er 2-3 s age chole gechilo).

### Step 4: Build (HyperFrames)
- Age `anthropic-skills:hyperframes` skill load koro (render er jonno `anthropic-skills:hyperframes-cli`).
- Protita scene ekta HTML composition; protita word/object **tar shobder timestamp e** ashe. Voice kokhono age/pore jabe na.
- Motion (shob style e kaj kore): word pop-in + halka scale, key word blur→focus, object float/zoom, list item ekta ekta, number 0 theke count up. Transition: motion/zoom blur, soft crossfade; hard cut kom. Khali frame na, shob centre e. Reference style nile tar transition o nao (jemon REF-01: cream↔black flash).
- App/UI dekhate screenshot paste na, HTML e nije banao.
- Subtitle: section 0 er size (~6% frame height, Baloo Da 2 Bold), centre, safe zone er bhitore (section 0), je shobdo bola hocche sheta preset er accent e.
- Character (majhe majhe): flat cartoon, chokh shoho, majhe majhe chokh pitpit.
- **Character/golpo shot (2D Animation engine):** `account-skills/2d-animation/` e chhoto `story.json` (`"lang": "bn"`) diye skia mp4 (same size, 30 fps) render kore HyperFrames er chunk er sathe concat; Bangla lekha engine nije thik kore (HarfBuzz, font Atma/Galada). Voice final e Gemini (`tools/gemini_tts.py`).
- Sound: scene change e (khub norom) whoosh, kichu ashle pop, click e tick, typing e keyboard.
- **Sound effect realistic (user er niyom, 2026-12-23, shob video, shob category):** sound effect **asol record kora** hobe (switch, dorja, pa, pani, gari...), code diye banano (synth) "tik tik/ghosha" shobdo na.
  - Khojo: vidIQ `vidiq_sound_effect_search` (free, `includeAudioUrls: true`; link koyek ghontay shesh hoy, tai shathe shathe download; host `mcp.vidiq.com` lagbe). Credit lage emon sound generate korar age user ke age bolo.
  - Pawa na gele onno manansoi asol shobdo nao, ba oi jaygay shobdo bad dao. Realistic na emon synth shobdo boshabe na.
  - Ek shobdo druto bar bar na (jemon 16 bar tik tik); ekta-duita bhari shobdo bhalo. Level ager motoi (3D: voice er 50% er beshi na).
  - File repo te commit kore na.
- **Whoosh ar dhakka khub norom (user er niyom, 2026-12-23, shob video, shob category):** protita whoosh/impact shadharon effect er ~4 bhager 1 bhag level, tikha ongsho kata (low-pass ~700 Hz). Dhol er moto thud, jore hit, bass-drop **kokhono na**. Natokiyo muhurte (jemon blackout) norom power-down/fade ba chup.
- **ElevenLabs credit chobi, music ba effect e khoroch korbe na (user er niyom, 2026-12-23, shob video, shob category).** ElevenLabs shudhu voice, tao user chaile. Asol jinisher chobi: Unsplash/Wikimedia Commons, na pele user ke ChatGPT/Gemini te banate prompt dao. Taka lage ba watermark wala chobi (iStock/Getty) na.
- **Background music (shob video te, user er niyom):** **khub norom, shanto sur** (soft piano/pad/lo-fi; drum, beat ar tikha shobdo kom) jeno kane na lage. Voice -16 LUFS, music **~-30 theke -32 LUFS**; kotha cholar shomoy music aro ~3-6 dB nambe (ducking), faka jaygay halka uthbe. **Kotha kokhono chapa porbe na.** Music royalty-free ba nije code e banano (ElevenLabs music na).

### Step 5: Preview → fix
- Age **asset sheet**: sob jinish, chobi, character ek page e, naam shoho. User OK dile preview.
- Tarpor **chhoto preview** (shudhu ~20-40 s, usage bachate), kom resolution e (16:9 1280x720 / 9:16 720x1280), voice + music shoho, artifact/file hishebe user ke dao.
- Nijeo check koro: protita text thik shobde ashe? kichu screen er baire? subtitle pora jay? **music ba sound voice ke dhake?** kono scene khali/boring? watermark upore-bame ache?
- User je time/scene bolen **shudhu sheta** thik koro, puro video abar na.

### Step 6: Render + user ke file
- User "ok/render" bolle ar Step 3 er line check pass hole final resolution e **chunk (tukra) e render**: ~20-30 s er tukra, kata scene er shurute, whole frame e. Tukra gulo **sound chara** render → join → **ekta alada mix kora audio** (voice + music + effect) jog, jeno sound kokhono chobi theke shore na jay. Sheshe kayekta key word e frame dhore check: chobi = subtitle = voice.
- Naam: `<topic-slug>_v1.mp4` (fix hole `_v2`...). Purono version rakho.
- **Final MP4 user ke file hishebe dao** (SendUserFile), shathe `subtitle_script.txt` ar `post.txt`. **Drive e upload korbe na: user nije rakhen** (`YouTube/<topic-slug>/` ba `Facebook/<topic-slug>/`). Video **kokhono repo te na**.
- **Post er jonno lekha (video er shathe dao):**
  - **Title:** Step 1 er title (proshno, "?", Shorts e 40 okkhorer moddhe).
  - **Description:** 2-3 line Bangla: video te ki jana jabe + comment er proshno + follow. Long video te Shorts/onno video er link er jayga.
  - **Hashtag:** **default dibe na**; user chaile 3-5 ta.
  - `post.txt` file hishebe o dao (user Drive e rakhben).
- **Thumbnail (user er niyom, 2026-12-04): shudhu long video (16:9 YouTube) te** (explainer long ar 2D Animation; short/Reels e na). MP4 er shathe 3 ta thumbnail prompt (ChatGPT/onno image AI er jonno) + video theke 4-6 ta reference frame (1920x1080 PNG). **Bangla lekha sorasori prompt e dao** (ChatGPT Bangla bhalo lekhe): 2-4 shobdo, exact lekha quote e, rong ar jayga, "spelled correctly, thick bold Bangla letters, black outline". User ke banan mila te bolo. Asol manush/logo/asol note er design na. Ekta recommend koro; upload er **age** thumbnail. Details: `account-skills/2d-animation/SKILL.md` 3.7.

## 4. Shikha (protita video er por)
User kichu pochondo/opochondo bolle ekhane ekta line add koro, `version` 0.1 barao (0.2...), `CHANGELOG.md` e likho.
- **App er naam bolle tar asol logo dao** (WhatsApp, Messenger, YouTube, Play Store, Facebook...). Generic gray icon na. Logo SVG: npm `simple-icons` package (brand color shoho). (mobile-data-keno-shesh, 2026-11-26)
- **Real jinish (kolshi, nouka, rickshaw...) real photo er moto dekhabe**, line-drawing na. Chobi kothay theke: section 0 "Jinish/object" (ElevenLabs image ar na, 2026-12-23).
- **Rong bastob er moto:** pani = pani er rong (halka nil/transparent), lal na (rokter moto lage). Lal accent shudhu text/pin/UI te, bastob jinisher rong bodlabe na.
- **Ghori dekhale thik ghori:** 12 ta dag, ghontar kata + miniter kata, duitai centre theke ghure (SVG `svgOrigin:'50 50'`). Ek kata wala "gauge" na.
- Technical: cloud session e `elevenlabsusercontent.com` (voice/image download) allow lage; "my-project-video" environment e allow kora ache. jsdelivr block, tai GSAP ar font npm theke local `assets/` e rakho.
- **User voice er naam bolle** `creative_list_voices` e naam diye khojo (banan ektu alada hote pare: "Nawwar" → Nawwab). (cricket-ball-swing, 2026-11-26)
- **Video kokhono repo te dibe na** (user er niyom, 2026-11-27). Final video ar onno file user ke file hishebe dao, user nije Drive e rakhben (2026-12-02 theke Claude Drive e upload kore na).
- **Stickman er haat-pa plain, ek tana** (user, 2026-11-30): kunui/hantu te kata/dag/alada outline na. Limb er puro outline age, tarpor shada (motivation demo v2 te joint e dag chhilo, v3 e thik).
- **Chobi dorkar hole jekhan theke paro** (user, 2026-11-30): user/Drive → Wikimedia Commons (public domain) → Unsplash → 3D/procedural → AI (label). **Photographer er naam screen e na** (user, 2026-12-01; Unsplash/public domain e lage na): credit shudhu video er description e. CC-BY chobi hole description e credit mandatory. Environment `my-project-video` (CLAUDE.md).
- **Niyom update er age proshno (user, 2026-12-02):** user kono kichu update korte bolle age jiggesh koro kothay hobe: shudhu 3D Animation, shudhu 2D Animation, shob video (puro brand/jr-motion), naki shudhu ei video. Nije theke puro brand e boshabe na (subtitle niyom bhul kore jr-motion e boshano hoyechilo).
