# JR Video Studio: all rules in one file

Built by tools/build_studio.sh; do not edit by hand. Paths in the text point to files of the GitHub repo or the installed skill.


==================== PART: SKILL.md ====================


# JR Video Studio

One skill for all JR videos. This file holds the shared rules and says which guide to open. **Open only the guide for the video being made**; the others only cost usage.

If the `my-project` repo is attached to the session, its files are newer: follow its `CLAUDE.md` and use this skill only where the repo is silent.

## 1. Start

1. Reply in **Bangla script**, simple words. Technical names can stay in English.
2. The user gives the topic. With no topic, ask only "কোন topic?". Give 5-8 ideas only when asked (`ideas/`, plus vidIQ if connected).
3. Pick the row:

| The user wants | Shape | Read, in this order |
|---|---|---|
| Plain "video banao", explainer, "keno hoy" | 16:9 long or 9:16 short | `jr-motion/GUIDE.md` |
| 2D animation, long 2D, animated story | 16:9 | `categories/2d-animation/README.md`, `account-skills/2d-animation/GUIDE.md` |
| 3D animation, short 3D, cartoon short | 9:16 | `categories/3d-animation/README.md`, `account-skills/3d-animation/GUIDE.md` |
| Stickman motivation | 9:16 | `categories/stickman-motivation/README.md` (code: `videos/baba-261/build/`) |
| Documentary | see its README | `categories/documentary/README.md` |

   For any row but the first, open `jr-motion/GUIDE.md` section 0 (brand, accounts, watermark, follow card) when you reach branding. If only the length is unclear, ask one question: long 16:9 or short 9:16?
4. Before running any tool, copy the skill to a writable folder and work there. All paths in the guides are relative to that folder:
   ```bash
   cp -r <this skill's folder> ~/jr-studio && cd ~/jr-studio
   ```
   Commands for each video type are in `docs/QUICKSTART.md`. Put video projects outside it, e.g. `~/shorts/<slug>`.

## 2. Order of work (every video)

1. Script + title + scene plan → **wait for the user's OK**.
2. Characters: show a character sheet → **wait for the OK**.
3. Voice → timing → build → look at stills → short preview when the guide asks for one.
4. Full render, checks, then deliver.

A fix request changes only the part the user named and becomes `_v2`, `_v3`. Never overwrite an older version.

## 3. Shared rules

- **Facts:** check every number and cause you add with a web search. If it can't be confirmed, leave the number out. Never invent quotes or motives. Dangerous work (mains electricity) gets a "do not do this yourself" line.
- **Script:** pure standard Bangla (শুদ্ধ প্রমিত: হয়েছে, করেছে, দিয়েছে), address the viewer as আপনি, no slang. Strong hook in the first 2-3 seconds, no intro or greeting, and a story that follows cause and effect to a complete ending. It must not stop suddenly.
- **Voice:** make it with `python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav` (model `gemini-3.8-flash-tts`, male voice Charon). Use the user's full style or none, never a shortened one. It needs `GEMINI_API_KEY` in the environment; never print, save or ask for the key in chat. If the tool exits with code 3, or there is no key, give the user `voice_script.txt` and ask for a voice upload. If the user uploads a voice, use that.
- **Sound effects are real recordings** (switch, door, footsteps, water), never synthesized ticks or scrapes. Find them with vidIQ `vidiq_sound_effect_search` (`includeAudioUrls: true`, download at once, host `mcp.vidiq.com`). If nothing fits, use another real sound or leave the moment silent. Don't repeat one sound rapidly. Ask before anything that costs credits. The voice always stays clearly on top of music and effects.
- **Soft hits (user 2026-12-23, all videos):** every whoosh and impact is very soft and low: about a quarter of the normal effect level, highs cut (low-pass around 700 Hz). No drum-like thuds, hard hits or bass drops; for a dramatic moment (blackout, black card) use a gentle power-down or fade, or silence.
- **ElevenLabs credits:** never spend them on images, music or effects; ElevenLabs is for voice only, and only if the user asks. Photos of real objects come from Unsplash or Wikimedia Commons, or the user makes them in ChatGPT/Gemini from a prompt you write. Cut backgrounds locally (`rembg`) and paint out brand logos. No paid or watermarked stock.
- **Subtitles, safe zone, watermark, follow card:** as the chosen guide says. 3D shorts show one word at a time, stickman videos small English capitals, the rest the large two-line subtitle.
- **Pictures:** original characters, no emoji, no photographer names on screen, never edit the user's photo.
- **Channel:** explainers, documentaries and stickman motivation videos go to YouTube `@AR_RAMIREZ7`; 2D and 3D Animation go to `@JR7WhatIf`. Facebook "Abdur Rahman" and Instagram `@ramirez.jr77` are the same for all.
- **Delivery:** `<topic-slug>_v1.mp4` as a file, with title, short description and a pinned-comment question. No hashtags unless asked. Long 16:9 videos also get 3 thumbnail prompts and 4-6 reference frames. The user puts files on Google Drive.
- **New rule from the user:** ask where it applies (3D only, 2D only, all videos, or this video) before writing it down.

If two files disagree: the user's latest message, then this file, then the category README, then the guide.

## 4. Check before showing a video

1. Does each word, object and subtitle appear when it is spoken?
2. Is anything cropped, off screen, under the platform buttons or over the subtitle?
3. Is the subtitle readable on a phone, and the spelling right?
4. Is the voice clean, with no burst or click between lines, and never buried by music?
5. Is there a scene that is empty, frozen or repeated?
6. Is the JR logo there and the channel handle right?

Say plainly what you could not check, such as listening to the audio.

## 5. If code cannot run here

Rendering needs Python, Node, ffmpeg and headless Chromium. Without them, still deliver the script, scene plan, title, description and, for 2D, the `story.json`, and tell the user the render needs a session that can run code.

## 6. What is inside

- `jr-motion/`: main rulebook and explainer workflow. `categories/`: look and rules per category.
- `account-skills/`: the 2D engine and the 3D kit. `tools/`: Gemini voice, JR logo and follow/subscribe cards. `assets/brand/`: logo and photo.
- `videos/shite-thot-fata/`: worked explainer example (layout, timing, branding, fonts). Its object photos and voice are not included, so copy it as a template and add the new topic's own; its `mix.py` makes synthesized effects, so replace those with real recordings. `videos/baba-261/`: worked stickman example. `videos/internet-7-din/REPORT.md`: what a posted short taught us.
- `references/`: notes on reference videos and research. `ideas/`: idea lists and past view counts; read the summary in `ideas/PERFORMANCE.md` before proposing topics.
- `docs/AUTONOMOUS.md`: only when the user says "schedule mode" or "night mode". `AGENTS.md`: the same rules for other AIs.

Finished videos and the code of other past videos are not here; the code is in the GitHub repo.


==================== PART: jr-motion/GUIDE.md ====================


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

- **Video category (2026-12-02):** user category er naam bolle ("2D animation video" / "animated story video", "3D animation video", "stickman motivation video", "documentary video") **preset na, `categories/<folder>/README.md` er look** use koro. List: `categories/README.md`. 2D Animation ar 3D Animation er nijer workflow ache (`account-skills/2d-animation/GUIDE.md`, `account-skills/3d-animation/GUIDE.md`): oi step gulo follow koro, tar upore ei file er brand/topic/voice/Drive niyom. Duita-i Bangla ba English (user je bhasha chay). **Protita scene alada (user er niyom, 2026-12-02):** 2D ar 3D Animation duitatei protita scene notun jayga ba bodlano setting (jayga, din/bikel/raat, abohawa, jinish, camera angle/dur); sara video ek background/ek frame na; style ek thakbe; raat shudhu golpe raat hole.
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
- **Thumbnail (user er niyom, 2026-12-04): shudhu long video (16:9 YouTube) te** (explainer long ar 2D Animation; short/Reels e na). MP4 er shathe 3 ta thumbnail prompt (ChatGPT/onno image AI er jonno) + video theke 4-6 ta reference frame (1920x1080 PNG). **Bangla lekha sorasori prompt e dao** (ChatGPT Bangla bhalo lekhe): 2-4 shobdo, exact lekha quote e, rong ar jayga, "spelled correctly, thick bold Bangla letters, black outline". User ke banan mila te bolo. Asol manush/logo/asol note er design na. Ekta recommend koro; upload er **age** thumbnail. Details: `account-skills/2d-animation/GUIDE.md` 3.7.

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


==================== PART: categories/2d-animation/README.md ====================

# Category: 2D Animation (লম্বা 2D ভিডিও)

**What:** long-form 2D animated YouTube video, **16:9**, 3-15 min, in **Bangla or English**. Flat ink-on-paper cartoon with round-head puppet characters, night lighting, pop-in labels, stamps, documents, charts, counters and a polaroid ending.
**Trigger (user):** "2D animation video banao <topic>", "animated story video banao <topic>", "2D animation video", "business story video", "cartoon golpo" (long).
**For shorts (Reels/Shorts, 9:16) use [`../3d-animation/`](../3d-animation/) instead.**

## Where the code is
The engine and the full workflow live in the uploadable skill **[`account-skills/2d-animation/`](../../account-skills/2d-animation/)**:
- `GUIDE.md`: the step-by-step workflow (topic → script → voiceover → storyboard → render → sound → MP4) and both languages.
- `engine/`: the Python renderer (`python3 -m engine <command> <project>`).
- `references/story-format.md`: every shot kind and field of `story.json`.
- `examples/`: `marshmallow` (English, 2:20), `bridge-guard-bn` and `bridge-guard-en` (same story in Bangla and English).

It is a **merge** of two kits that had almost the same look (user decision, 2026-12-02):
| From | What we kept |
|---|---|
| ReachMora 2D Long-Form (uploaded kit) | the base: `story.json` storyboard (no drawing code per video), shot library, sets, props, timing, music + SFX, render |
| aivxer "Claude 2D Animation Long Form" (the old `animated-story` category) | puppet look, **thick sleeves + trousers + shoes** (user's choice, see `legs_before_after.jpg`), **Bangla text** with HarfBuzz shaping (Atma / Galada fonts) |
| New | `"lang": "bn"` / `"en"`, Bangla digits on counters, Bangla sentence split (`।`) and timing, a `bridge` set |

Characters are free to add: every video gets its own cast (hair, outfit colour, glasses, beard, hat).

## Our rules on top of the skill (JR channel)
- **JR anti-copy:** small light centre logo (~12 % width, 7 %), corner watermark fixed top-left with a TV-channel-style intro (spins in, settles) and 3 short idents (~25/50/75 %), still in between (user 2026-12-04; it used to jump 3-5 times), JR logo on scene objects when it fits (optional, 0-4 per video), subscribe card in long videos (~30 % and ~65 %) and follow card on the last line, **both animated** (user 2026-12-04; `tools/jr_brand/anim_cards.py`, run automatically by `finish.py`). Same rules for long explainers (16:9). Tools: `tools/jr_brand/`.
- **No empty areas in the frame (user rule, 2026-12-04):** fill big blank parts of the frame (a bare wall, empty floor or sky) with things that fit the place and the era (furniture, posters, shelves, plants, windows, background people, vehicles, shop signs). Check this on every contact sheet. Details: skill Hard rules + 3.4.
- **Every scene looks different (user rule, 2026-12-02):** each scene of the story happens in its own place or a clearly changed setting (different location, time of day day/dusk/night, weather, props, camera angle or distance). Never keep one backdrop or one frame for the whole video (e.g. the bKash video looked like one template); the art style stays the same throughout. **Time of day follows the story:** night if the scene happens at night, day if it happens in the day; no forced mix and no default.
- Workflow and brand rules: [`jr-motion/GUIDE.md`](../../jr-motion/GUIDE.md) (topic comes from the user, JR watermark, Follow card). The finished MP4 goes to the user as a file; the user puts it in the Drive "YouTube" folder.
- Voice: **Claude makes it with Gemini** (`tools/gemini_tts.py`, male voice, user's style; jr-motion Step 3). If Gemini cannot, the user gets the script and uploads. The free Coqui Bangla voice is only for timing tests (user: "audio bhalo na").
- Script for business/story topics: `script_guide_business_story.pdf` (hook → setup → mechanism → conflict → turning point → payoff; never invent quotes, numbers or motives).
- No brand logos or mascots (a generic "COLA" bottle, not a real brand).

## Files here
- `script_guide_business_story.pdf`: script guide for animated business-story videos.
- `legs_before_after.jpg`: thin vs thick limbs (user picked thick).
- `original-aivxer/`: the original aivxer skill (`source/`) and our first Bangla demo build (`demo/`, the Coke 5¢ teaser). Kept for credit and reference only; new videos use `account-skills/2d-animation/`.

## Channel
- 2D/3D Animation video upload hoy **notun YouTube channel @JR7WhatIf** e (explainer purono @AR_RAMIREZ7 e). Details: jr-motion section 0.


==================== PART: account-skills/2d-animation/GUIDE.md ====================


# 2D Animation (Bangla + English)

Topic → script → voiceover → finished **16:9** MP4. You never write drawing code for a normal video: you write a **`story.json`** storyboard (shot kinds + fields) and the engine in `engine/` times it to the voiceover and renders it.

One skill, two languages. Everything is the same except the text:

| | Bangla (`"lang": "bn"`) | English (`"lang": "en"`) |
|---|---|---|
| On-screen text | Bangla labels, stamps, tags, cards, captions (HarfBuzz shaping, so conjuncts like ক্ষ, ন্ত are correct) | English, hand-lettered |
| Fonts | Atma Bold (labels), Galada (typed cards, polaroid), Baloo Da 2 (fallback) | Kalam, Permanent Marker, Caveat Brush |
| Numbers on screen | Bangla digits (৩০, ১২,০০০) automatically | 30, 12,000 |
| Script | `script.txt` in Bangla; sentences end with `।` `?` `!` | English; `.` `?` `!` |
| Timing | pause alignment: sentences matched to the voice's pauses by dynamic programming (the offline ASR model is English-only) | ASR word timing (sherpa-onnx Parakeet), pause fallback |
| Voice | Gemini male voice (`tools/gemini_tts.py`, see below) | Gemini male voice |

Ask once which language if the user didn't say. Default: the language the user writes in.

## Hard rules
- **Every scene looks different (user rule, 2026-12-02):** each scene of the story happens in its own place or a clearly changed setting (different location, time of day day/dusk/night, weather, props, camera angle or distance). Never keep one backdrop or one frame for the whole video (e.g. the bKash video looked like one template); the art style stays the same throughout. **Time of day follows the story:** night if the scene happens at night, day if it happens in the day; no forced mix and no default. Pick the place the story needs: Bangladesh sets (`factory`, `shopfront`, `village`, `bank`, `busstand`), office/home/street/bridge, and **add a new set when the story needs a place that doesn't exist yet** (school, hospital, bazar, rice field, river ghat, tea stall, rickshaw road...). Use `cam` for framing.
- **No empty areas in the frame (user rule, 2026-12-04):** big blank parts of the frame (a bare wall, empty floor, empty sky, a plain background around a small character) look unfinished. Fill them with things that fit the place and the era: furniture, posters, shelves, plants, windows, background people, vehicles, shop signs, street details. Keep the subject clear and the labels and subtitles readable.
- **Original characters only.** Copy the *style*, never another channel's characters, logos or videos. Real people are generic puppets with a name card, never a likeness. No brand mascots or logos.
- **Facts:** check every fact, date and number you add with a web search. Never invent statistics for charts or counters. Say which facts you could not check. Claims about companies: "the company says"; allegations are not proof.
- **Never edit the voice.** The picture follows the voiceover. Silent chapter cards shift it later; they never cut it.
- **Look before the long render:** contact sheets of every shot, fix problems, then one full render.
- You can't hear audio or watch video: verify with alignment numbers, frame checks and loudness readings, and ask the user to watch once for timing.
- Keep the user informed with a task list; long renders take a while.

## Step 1: Topic and length
- The user gives the topic. If they ask for ideas, research on vidIQ when available (outliers, trending, keyword demand), read `references/ideas-and-scripts.md` and give 5-8 numbered ideas that suit 2D animation (title, hook line, payoff, why it performs, best length, fact status).
- Length: ask with one question: **3 min / 5 min / 10 min / 15 min** (best length first, "(Recommended)").

## Step 2: Script
Follow `references/ideas-and-scripts.md`: about 150 words/min in English (3 min ≈ 450 words) and about 120-130 words/min in Bangla. Structure: hook (a true, specific surprising fact, no setup) → setup → mechanism (who pays, who gains, an everyday example) → conflict and escalation → turning point → payoff (answers the central question). Re-hook every 60-90 s.
- Plain spoken language, short sentences, no stage directions in the spoken text.
- **Numbers as words** in the spoken script (Bangla: "৩০" → "ত্রিশ"; English: "30" → "thirty"). On-screen labels keep digits.
- **Bangla:** everyday Bangla, English only for single words people really say (phone, data, company). No full English sentences.
- Avoid: "Welcome back", "Today we're diving into", "You won't believe", "changed everything", "only time will tell"; fake cliffhangers; invented quotes, dialogue, motives or numbers.
1. Make a project folder (`~/long2d/<slug>/` or the user's working folder). Save `script.txt`, one paragraph per line; chapter-card titles on their own line starting with `# `.
2. `python3 -m engine sentences <P>` prints the numbered sentences, word count and estimated length. Adjust to within ±5 % of the target.
3. Reply with: the spoken script in one copyable block (without `#` lines), word count and length, chapter titles, a 3-5 line visual plan (characters, key scenes, ending), facts checked / not checked, and the voice note below. Then make the voice yourself (Gemini) and go on to the build.

**Voice (user rule, 2026-12-11, every video, every category): you make it yourself with Gemini** (`python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav`). Model always `gemini-3.8-flash-tts`, a male voice (default Charon, which the user calls "Bodi"), the user's storyteller style (use this full style or no style at all, never a shortened or changed one; the tool drops the style by itself if the full style fails, never ask the user). Do not ask the user to upload a voice and do not check ElevenLabs for the voice. Only if Gemini cannot make it (tool exit code 3: daily quota or error) give the user `voice_script.txt` and ask for an upload. **Script wording (user rule, 2026-12-12, replaces the earlier colloquial rule): write `voice_script.txt` in pure, standard, book-style Bangla (শুদ্ধ প্রমিত বাংলা) so it sounds professional.** Standard verb forms: হয়েছে, করেছে, দিয়েছে, গিয়েছে, বলেছে, ছেড়ে দিয়েছে (not the colloquial হইছে, করছে, দিছে, গেছে); formal pronouns (আপনি, not তুমি); clear complete sentences, no slang and no regional or invented dialect. The tool writes `voice.wav` and `voice.lines.json`. If the user uploads a voice anyway, use theirs.

## Step 3: Build (after the voiceover arrives) — work through without stopping
### 3.0 Setup (once per session)
- Find this skill folder: `find / -name GUIDE.md -path "*2d-animation*" 2>/dev/null`. Call it `<skill>`; treat it as read-only.
- `bash <skill>/scripts/setup.sh` installs skia-python, numpy, scipy, soundfile, sherpa-onnx and the English speech model (~460 MB from GitHub). On Linux skia also needs `libEGL.so.1` (`apt-get install -y libegl1`). If the model download fails, timing falls back to pause detection (say so).
- Run every command from the skill folder: `cd <skill> && python3 -m engine <command> <P>`.

### 3.1 Voiceover → timing
- Copy the voice (`voice.wav` from Gemini, or the user's upload) to `<P>/voice.<ext>`. Several parts: `python3 -m engine join <P> part1.mp3 part2.mp3 ...` → `voice.wav`.
- `python3 -m engine align <P>` → `timing.json`. English reports `method=asr matched=NN%` (85 %+ is normal; below 70 % the recording differs from `script.txt`: ask for the final text). Bangla reports `method=pauses` (v1.9: sentence ends are chosen among the voice's pauses by syllables, commas and pause length; the old `fallback` drifted by whole sentences). Check the plan; if you can, spot-check a few lines with a Bangla speech-to-text. A counter's count takes `dur` (1.3 s) from its cue: cue a word *before* the number (or set `dur` ~0.8) so the number is complete when it is spoken.

### 3.2 Storyboard (`<P>/story.json`)
Read `references/story-format.md` fully and look at `examples/marshmallow/story.json` (English) and `examples/bridge-guard-bn/story.json` (Bangla). Run `python3 -m engine sentences <P>`, then write `story.json`:
- `"lang": "bn"` or `"en"`, `title`, `mood`.
- `cast`: 2-4 original characters with distinct silhouettes and colours. **Characters can be added freely** — give each a new look (hair, outfit colour, glasses, beard, hat).
- `shots`: cover every sentence once, in order, one shot per 3-8 s (3 min ≈ 35 shots, 15 min ≈ 170). Rotate world shots and graphics; every number on screen; a close-up reaction after big claims; tags and name cards; chapter cards; a polaroid ending.
- Cue mid-shot events with **words from that shot's sentences** (`"at": "ত্রিশ"` / `"at": "fortune"`).
- Bangla labels: 1-4 words, short. Long Bangla words are wide: keep labels ≤ 12 letters per line.
- 10-15 min videos: write the shots one chapter at a time and run `plan` after each chunk.

### 3.3 Plan check
`python3 -m engine plan <P>` prints the shot table and warnings (uncovered sentences, cue words not found, shots under 6 frames). Fix every warning. Split shots longer than ~10 s; merge fragments under 1.5 s.

### 3.4 Look check
`python3 -m engine stills <P>` → `<P>/work/sheet_N.jpg` (24 shots per sheet; closer look: `--shots 3,8 --fracs .2,.6,.95`). Look at every sheet (`--fracs .2,.9` to see both the start and the end of each shot): an empty paper/table at the start of a counter, icon, chart or table shot (cue its first item on the first word of the line; the opening shot too), big empty areas in the frame (bare wall, floor or sky: add fitting props or background details), labels over faces (move `x`/`y`), text too long, characters off frame (`x` 250-1670), the same kind twice in a row, empty graphics. Send the sheet(s) with a one-line summary, then render without waiting.

### 3.5 Render
`python3 -m engine render <P>` **in the background**; check progress every few minutes (`[done/total] ... ETA`). It uses all cores but one, renders shots in parallel and resumes after an interruption. 1080p ≈ 3-4 min of rendering per minute of video on 8 cores; 3-4x that on 2 cores. If 1080p would take over ~60-90 min, offer `--res 720` (pass the same `--res` to `render`, `audio`, `final`). Fix a few shots later: `render <P> --shots 12,13`.

### 3.6 Sound + final
- **Realistic sound effects (user 2026-12-23, all videos):** use real recorded effects (vidIQ `vidiq_sound_effect_search`, free; download straight away) instead of the engine's synthesized ones. Put them in `<P>/sfx/` named after the event (`whoosh.wav`, `step.wav`, `tick.wav`, `pop.wav`, `boom.wav`...; any other name also works in a shot's `sfx` list). With that folder the engine uses only those files, and a name without a file stays silent. Do not commit the files.
- **Soft hits (user 2026-12-23, all videos):** every whoosh and impact is very soft and low: about a quarter of the normal effect level, highs cut (low-pass around 700 Hz). No drum-like thuds, hard hits or bass drops; for a dramatic moment (blackout, black card) use a gentle power-down or fade, or silence. The engine does this by itself for `whoosh`, `boom`, `thud`, `sting` and `rumble`.
- `python3 -m engine audio <P>`: original music from `mood`, SFX from the shot events, voice untouched, mastered to about -14 to -15 LUFS. Music should read about -18 to -21 dB under the voice (`--music-db -20` for quieter, `--mood calm` to change style).
- `python3 -m engine final <P>` → `<P>/out/<title>.mp4`. Or `python3 -m engine all <P>` once the storyboard is written.

- **JR channel (this repo):** the follow card is a full black card from the last question line to the end: cue the `polaroid` on an earlier line so it is seen. Instead of `final`, run `python3 tools/jr_brand/make_overlays.py <P>/brand "<comment question>"` and `python3 tools/jr_brand/finish.py <P> <P>/brand <P>/out/<slug>_v1.mp4` from the repo root: light centre logo, corner watermark fixed top-left with an intro animation and 3 short TV-style idents (user 2026-12-04), animated subscribe card (long videos) and animated follow card on the last line (the button turns into ✓ "ফলো করা হয়েছে" after the click) (`finish.py` builds them with `tools/jr_brand/anim_cards.py` from the question saved by `make_overlays.py`; `--png-cards` = old still cards).

### 3.7 Verify and deliver
- `ffprobe`: 1920x1080, 30 fps, duration = voice + chapter cards + ~1 s. Still check: no 0.4 s window where (almost) nothing moves, apart from the end card (freezedetect is too coarse on flat paper; compare frames 0.4 s apart).
- Pull 6-8 frames at cue moments and look: label up, stamp landed, mouth moving, Bangla text joined correctly.
- **Thumbnail (user rule, 2026-12-04):** with the MP4, give 3 thumbnail prompts for ChatGPT (or another image AI) plus 4-6 reference frames pulled from the video (full 1920x1080 PNG: the strongest character close-up, the key object, a crowd or place, a split/versus idea). Each prompt: 16:9 1280x720, "flat 2D cartoon in the exact style of the reference images" (thick ink outline, round-head puppets), which refs to upload, one clear idea, big faces. **Put the Bangla text straight into the prompt** (ChatGPT writes Bangla well): 2-4 words per line, exact text in quotes, colour and position, "spelled correctly, thick bold Bangla letters with a black outline". Tell the user to check the spelling (ি/ী/ু-kar, conjuncts). No real people, logos or real banknote designs. Recommend one, and remind: make the thumbnail before upload.
- Deliver the MP4 **to the user as a file** (they keep it / upload it to Drive themselves) with the length, a few lines on the shots, unchecked facts, and an offer of fixes by shot number. Ask the user to watch once for timing.

## Engine map
- `engine/kit.py`: colours, easing, ink shapes, **text (`label`, `text_w`, `draw_text`: Latin with skia fonts, Bangla with HarfBuzz)**, `num()` (Bangla digits), lighting (`night()`), grade + bloom, the puppet `draw_char()` (outfits, hair, hats, expressions, arm poses, walk cycle, **thick sleeves + trousers + shoes**; `RM_THIN_LIMBS=1` for thin ink limbs).
- `engine/sets.py`: `bridge`, office, home, street, skyline, board, table, void, black, map, and the Bangladesh sets factory, shopfront, village, bank, busstand, and farm, press (money printing), mango, and (v1.13) palm (khejur grove with sap pots; `skirt`), palmtop (one palm crown close up), hospital, pigfarm, kitchen (clay chula), and (v1.16, earthquake) dhaka (packed street; `crack`, `damaged`, `flyover`, `rickshaws`, `signs`), lane (narrow old-Dhaka alley; `blocked`, `truck`), rubble (collapsed building; `shop`, `ambulance`), plates / platemap (earth cross-section, three plates from above; `locked`, `arrows`, `names`), soil (`stage` pond/built/liquefy), classroom (`board`, `desks`), bedroom, stairs (lift + stairwell), field (open ground), flat (city kitchen with gas stove) (night/dusk/day). Add a set as `set_<name>(c, o)` returning `floor`, `ambient`, `lights`, `bulbs`, `spots`, and register it in `SETS`.
- `engine/props.py`: documents and icons (`ic_name(c, t, o)`, register in `ICONS`). `engine/fx.py`: labels, stamps, tags, lower thirds, typed cards, bubbles, badges.
- `engine/shots.py`: shot kinds (`KINDS`); a new kind subclasses `Shot` (`world()`, `over()`, `screen()`).
- `engine/timing.py`: sentence split (`.?!।`), ASR alignment, pause fallback, Bangla syllable estimate. `engine/timeline.py`, `engine/render.py`, `engine/audio.py`.
- **Performance:** keep full-frame gradients, blurs and blend modes in the per-shot caches (`Shot.prepare()`); per-frame drawing = vector shapes and axis-aligned blits. Bangla paragraphs are cached.

**Style bible:** one near-black ink line (#18161B, 6 px at 1080p) on everything; flat fills with one hard shadow; poses snap with overshoot; every shot slowly pushes in; navy night with warm lamp pools, or a cream-paper day; lime and cream hand-lettering with a thick ink stroke; red marker rings and stamps; black chapter cards with white handwriting; polaroid ending.

---
*2D Animation merges "ReachMora 2D Long-Form" (made by ReachMora) and the "Claude 2D Animation Long Form" character kit (by aivxer), with Bangla support added. Keep these credits when sharing. Details: `CREDITS.md`.*


==================== PART: account-skills/2d-animation/references/story-format.md ====================

# story.json reference

`story.json` is the whole video. The engine turns it into frames, timed to the voiceover. You never write drawing code for a normal video: you pick shot kinds and fill in their fields.

```json
{
  "title": "The Man Who Sold the Eiffel Tower",
  "mood": "mystery",
  "cast": { "victor": {"skin": "tan", "outfit": "suit", "color": "#3B4660", "hair": "slick", "moustache": true, "hat": "fedora"} },
  "shots": [ {"kind": "skyline", "s": [0, 1], "time": "night", "tag": "PARIS · 1925"}, ... ]
}
```

- `lang`: `"bn"` (Bangla) or `"en"` (English, default). With `bn` every label, stamp, tag, card and caption may be Bangla (shaped with HarfBuzz) and counters show Bangla digits. Cue words (`at`) are then Bangla words from the script.
- `title` names the output file. `mood` picks the music: `mystery` (sneaky, swing, money and crime stories), `upbeat` (pop, self-improvement and business wins), `dramatic` (slow and heavy, rise and fall, disasters), `calm` (soft, life lessons and psychology), `tense` (pulsing, scams, survival, countdowns).
- `s` is the sentence range a shot covers, using the numbers printed by `python3 -m engine sentences <P>`: `[4]` is one sentence, `[4, 6]` covers 4, 5 and 6. Shots must cover every sentence once, in order. The shot starts just before its first sentence and ends just before the next shot's.
- A shot **without** `s` is silent. It inserts a pause of `hold` seconds (default 1.6) into the timeline. Use this only for chapter cards (`title`), at most one every 2-3 minutes. The voice is shifted, never cut.

## Cues: `at`

Anything that happens mid-shot has an `at`:
- a **word or short phrase** from the shot's own sentences: `"at": "fortune"` fires when that word is spoken (exact match first, then a prefix match).
- a **fraction** of the shot: `"at": 0.5`.
- **seconds** after the shot start: `"at": "+1.2"`.

Use words wherever you can: that is what makes the picture land on the voice. `plan` warns when a word is not found.

## Cast

Every character is an original round-head puppet. Real people are generic puppets plus a name tag (`lower_third`), never a likeness.

| key | values |
|---|---|
| `skin` | `light`, `fair`, `tan`, `olive`, `brown`, `dark` or a hex colour |
| `outfit` | `suit`, `hoodie`, `tshirt`, `sweater`, `dress` |
| `color` | main clothing colour (hex) |
| `shirt`, `tie` | suit shirt and tie colours; `"tie": "none"` for an open collar; `bowtie: true` |
| `hair` | `short`, `slick`, `bun`, `long`, `curly`, `bald`, `none` |
| `hair_col` | hex |
| `glasses`, `moustache`, `beard` | true/false |
| `hat` | `fedora`, `cap` (with `hat_col`) |

Give every main character a distinct silhouette and colour (hair shape plus outfit colour), so they read at a glance in wide shots. 2-4 recurring characters is the sweet spot. Kids use `"s": 0.75-0.85` in `chars`.

## Characters inside a shot (`chars`, `who`)

```json
{"id": "victor", "x": 1000, "s": 1.0, "face": -0.7, "emotion": "smug", "pose": "present",
 "talk": true, "enter": "left", "beats": [{"at": "sold", "pose": "celebrate", "emotion": "excited"}]}
```
- `x` is the feet position (0-1920), `s` the scale (1 = wide shot), `face` runs from -1 (looking left) to 1 (looking right).
- **emotion**: `neutral calm happy smile smug shocked nervous sad angry thinking excited tired confident worried embarrassed greedy`. Sweat drops and sparkles come with the emotion.
- **pose**: `idle present present_left explain think pockets celebrate shrug point hips hold tiphat wave arms_crossed facepalm stressed push`.
- **beats** change pose, emotion or face on a cue, with a snap-and-overshoot plus squash. Two or three beats per shot keep characters alive. Beats can also sit at shot level with `"who"`.
- **talk**: `true` makes the mouth follow the voiceover during the shot's sentences; a list of sentence numbers limits it to those. Use it for dialogue lines and for a character "telling" the story to camera. Narration over a character usually looks better without it.
- `enter` / `exit`: `left` or `right` walks the character in or out. `walk: [x0, x1]` walks across the whole shot.
- Characters always idle-bob, blink and squash on cuts. You don't need to animate that.

## Shared fields (any shot)

| field | what it does |
|---|---|
| `labels` | `[{"text": "A FORTUNE", "at": "fortune", "color": "lime", "x": 1420, "y": 330, "size": 120, "font": "marker"}]`: hand-lettered pop-in words. Colours: `lime cream red gold sky pink white green orange` or hex. Positions default to the empty side of frame. Up to 3 per shot, 1-4 words each. |
| `stamp` | `{"text": "SOLD", "at": "sold", "x": .., "y": .., "color": "red", "size": 130}`: rubber stamp slam with camera shake and a soft thud. At most one per shot. |
| `tag` | `"PARIS · 1925"`: location/time tag, lower left, on the first shot in a new place or era. |
| `lower_third` | `{"name": "VICTOR LUSTIG", "sub": "CON MAN", "at": "lustig"}`: name card, the first time a person appears. |
| `props` | `[{"icon": "moneybag", "x": 1500, "y": 760, "s": 0.6, "at": "cash"}]`: world props that pop in (icons below). |
| `bubble` | `{"who": "sam", "text": "What if...?", "icon": "bulb", "at": "idea", "thought": true}`: a thought or speech bubble. |
| `time` | `night` (default, moody), `dusk`, `day`. |
| `jr` | `true` puts the channel logo in the set, painted straight on a surface or filling a wall picture frame (no black box): shop sign board, bus side, factory boundary wall, framed picture in bank/office/home, village house wall, street wall. Light surfaces get the ink-coloured logo. **Optional (user, 2026-12-02):** use it in some videos/shots where it fits naturally (0-4 per video, at most one per minute); not required. |
| `cam` | `{"zoom": [1.0, 1.12], "focus": [[960, 545], [1100, 500]]}`: override the default slow push-in. Avoid `rot` on world shots: a rotated full-frame draw is about 3x slower to render (table shots drift-rotate only the papers, which is cheap). |
| `whip` | `true`/`false`: force or stop a whip-pan out of this shot. By default whips happen only on a change of place between world shots. |
| `sfx` | `[{"name": "ding", "at": "idea"}]`: extra sounds: `pop thud whoosh tick shutter scribble boom ding paper step sting`. |
| `polaroid` | `{"at": "twice", "who": "victor", "caption": "SOLD IT... TWICE"}`: the ending. Camera flash, frame freezes into a tilted polaroid, red ring around the character, handwritten payoff; from v1.17 the held polaroid drifts slowly (zoom + turn) so it never looks frozen. Put it on the last shot, cued 1-2 s before the end. |

## Shot kinds

### `wide`: a set with full-body characters
`set`: `bridge` (wooden footbridge over a river), `office` (`era`: `modern`/`old`, `wall`, `calendar: "MAY 1925"`), `home` (living room, `wall`), `street` (`shop: "CAFE"`, `awning`), `board`, `void`.
Bangladesh sets (v1.4): `factory` (garment factory with sign board and iron gate, `shop` = sign text), `shopfront` (mudi dokan: shelves, hanging packets, counter; `shop` = sign, `poster` = small poster), `village` (tin-roof house, banana tree, pond, yard), `bank` (teller counter with glass windows; `shop` = sign), `busstand` (parked bus + ticket counter; `shop` = sign, `bus` = colour). More sets (v1.9): `farm` (crop rows, red barn, farmhouse, fence; `dry: true` = withered, cracked field), `press` (money printing hall: two-roller press, sheets of notes, stacked bundles; `shop` = sign), `mango` (the `village` set with mangoes in the trees; `mangoes` = how many, default 10). v1.13: `palm` (date palm grove at the village edge with sap pots, hut, haystack; `skirt: true` wraps every sap cut in a bamboo skirt, `pots: false` hides the pots; `dusk` reads as a misty dawn), `palmtop` (one palm crown close up: scraped cut, bamboo pipe, clay pot; `skirt`; no characters), `hospital` (ward with beds; `shop` = sign), `pigfarm` (open shed and pens of pigs), `kitchen` (mud wall, clay chula with a boiling pot). v1.16 (earthquake): `dhaka` (packed street, wires, rickshaws, shop signs; `crack`, `damaged`, `flyover`, `rickshaws` n, `signs` list, `seed`), `lane` (narrow alley; `blocked`, `truck`), `rubble` (`shop` sign, `ambulance`), `plates` (`locked`, `spring`, `arrows`, `names`), `platemap`, `soil` (`stage`: pond, built, liquefy; `quiet` hides the sand label), `classroom` (`board` text, `desks`), `bedroom`, `stairs`, `field`, `flat` (`off` = stove off). Earthquake on any shot: `"quake": {"at": "word", "dur": 2.5, "amp": 22}` (or `true` / a list) shakes the camera, drops debris and adds a rumble. Poses `duck` (crouch, hands on head), `kneel`, `phone`; actor option `lie: "left"|"right"` lays a character down (x, y = feet). All sets work in `day`, `dusk` and `night`, and as the blurred background of a `closeup`. Street shots: always give `shop` a Bangla sign (the default is "CAFE").
`wall` colours: `green blue plum teal sand grey cream brick`. 1-3 characters (default positions spread out). `dialogue` is an alias.

### `closeup`: one character, big, over the blurred set
`who`, `side` (`left`/`right`), `set`, `time`, `emotion`, `pose`, `beats`, `talk`, `bubble`, `labels` (they go on the open side). Use it for reactions, a line of dialogue, the "you" moments, and after big claims.

### `walk`: a character walks across a set (default `street`)
`chars` with no `x`; they walk from left to right unless you give `walk: [x0, x1]`. Footsteps come automatically. Use it for transitions in time ("one month later"), journeys and endings.

### `skyline`: establishing city shot
`time`, `tag`. Use it for the first shot in a city or a time jump.

### `crowd`: many small people
`count` (9-30), `emotion`, `highlight` (cast id, ringed at `at`), `set` (`void` default, or `street`). Use it for "millions of people", "most people", "everyone".

### `table`: top-down desk with documents sliding in
`items` (1-3): `{"type": "newspaper", "title": "THE DAILY", "text": "HEADLINE", "ring_at": "word", "at": "word", "stamp": {"text": "FAKE", "at": "word"}}`.
Types: `newspaper`, `letter` (`title`, `text`), `contract`, `receipt` (`rows: [["Rent", "$1,200"], ...]`, `text` = total), `photo` (`text` caption), `cash` (`text`), `phone` (`messages: ["...", "..."]`). `hand`: cast id whose sleeve pushes the first item. This is the best shot for evidence, documents, bank balances and messages.

### `map`: dotted route between places
`places: [{"name": "PARIS", "x": 520, "y": 640}, {"name": "VIENNA"}]` (positions auto-spread if omitted), `vehicle`: `train plane ship car`, `at` starts the route.

### `chart`: chalkboard or whiteboard chart
`board`: `chalk`/`white`. `chart`: `{"type": "bar" | "line", "values": [..], "labels": [..], "title": "..", "unit": "$", "suffix": "%", "highlight": 1, "trend": "down", "show_values": true, "at": "word"}`. `who` adds a presenter pointing at it. Use real numbers or no numbers (`show_values: false`). Never invent data.

### `counter`: a big number counting up
`value: {"from": 0, "to": 244000, "prefix": "$", "suffix": "", "at": "word", "short": false, "dur": 1.3}`, `caption`, `icon` (left), `compare: {"text": "THAT'S 6 YEARS OF RENT", "icon": "house", "at": "word"}`. Every big number in the script gets a counter or a label, ideally with an everyday comparison.

### `icon`: 1-3 big icons popping in on paper
`icons: [{"name": "bulb", "label": "THE IDEA", "at": "idea"}]`, optional small `chars` (one character at the side). Icons: `bulb brain clock moneybag coins house trophy heart lock hourglass warning laptop gift book phone chart_up chart_down calendar (top, text) target car money marshmallow shopping (text) mango (n) bread note (text, top, color) bundle (n)`. Icons that take text (`calendar`, `laptop`, `book`, `shopping`, `note`) take `text` and `top`. v1.13 icons: `bat` (flapping; `flap: false` folds the wings) `virus` `pot` (clay sap pot; `drip`, `rope`) `glass` (glass of sap) `pig` `boil` (pot boiling on a chula) `camera` (night camera, blinking light) `fruit` (half-eaten guava) `soap` `thermo` `syringe` (`cross: true` = red X) `pitha` (payesh + pitha) `palm` (small date palm; `skirt`). v1.16 icons (earthquake/safety): `bag` (emergency bag) `bottle` `food` `torch` `whistle` `medicine` `powerbank` `lift` / `switch` (red X unless `cross: false`) `fire` `gasleak` `spring` (pumping) `nail` `seismo` (seismograph) `building` (`crack`, `tilt`) `pillow` `shelf` `mask` `knock` `pin` `helmet` `call` (`text`, e.g. "৯৯৯") `desk` (table front view; as a world `prop` it is drawn in front of the actors, so a `duck` character sits under it) `crack`. `list` `number` can be a Bangla digit string ("১"). `note` is a generic banknote (no real currency design); its digits turn Bangla in `bn`. Inside a `counter` or a `bubble` an icon gets no `text`, so use one without text there (not `shopping`/`note`).

### `list`: numbered point for listicles
`number`, `text` (2-6 words), `who`, `emotion`, `badge` colour. One per list item, then show the item with other kinds.

### `versus`: split screen, A vs B
`left` / `right`: `{"who": "rex", "title": "SPENDS IT ALL", "emotion": "happy", "pose": "..", "at": "spends"}`, `colors: ["#BFD9F2", "#F6C7B6"]`. This shot is the workhorse for psychology and self-improvement comparisons.

### `title`: black card with typed handwriting
Spoken (`s` given): the words type in with the voice, which suits punchlines like "Here's the strange part." Silent (no `s`): a chapter card, with `text` plus `sub` (for example "CHAPTER TWO"). The music cuts out under it with a very soft low sound.

## Pacing rules that make long videos watchable

- **Places and time of day change (user rule):** the story moves between real places (factory, shop, bank, village, office, bus stand...), each in the same flat style. `time` follows the story: `night` when the scene happens at night, `day` in the day, `dusk` in the evening (no forced mix, no default look). The set list is a start: add a new Bangladesh set when the story needs a new place. Vary the framing with `cam` (push in, pull out, slow pan) so consecutive world shots never look like the same frame.
- **Dresses are plain:** the `dress` outfit is one straight shape from shoulder to knee. Avoid the `hold` pose (hands on the belly) for dress characters; use `present`, `explain`, `point`.

- **Shot length:** 3-8 s. 3 min is about 30-40 shots, 5 min 50-65, 10 min 100-130, 15 min 150-190. If a sentence runs longer than about 9 s, give it two beats or labels.
- **Never more than two of the same kind in a row.** Rotate world shots (wide, closeup, walk) with graphics (icon, counter, chart, table, versus, list).
- **Every number on screen.** Use a counter, chart or label for each figure.
- **A reaction closeup after every big claim or twist.**
- **Re-hook moments** (spoken titles, stamps, versus) every 60-90 s.
- **Chapters:** a silent `title` card every 2-3 minutes in 10-15 min videos (3-6 in total), 1-2 in 5 min videos, 0-1 in 3 min videos.
- **Places:** `tag` the first shot in each new place or era. Give a `lower_third` the first time each person appears.
- **End** on a `polaroid` shot whose caption is the payoff line.


==================== PART: categories/3d-animation/README.md ====================

# Category: 3D Animation (ছোট 3D ভিডিও)

**What:** vertical cartoon short, **9:16**, 20 s to just under 3 min (length follows the topic; user 2026-12-03), in **Bangla or English**. Flat 2D bean-head cartoon characters in a colourful inked 3D world (three.js) with gliding cameras, depth of field, painted textures, music and SFX at half the voice level.
**Trigger (user):** "3D animation video banao <topic>", "3D short", "cartoon short", "Reels cartoon".
**Shorts only.** It costs the most per second (each new 3D world is new code; CPU WebGL renders at ~3-5 s per frame, so 20 s ≈ 30-60 min). Long videos use [`../2d-animation/`](../2d-animation/).

## Where the code is
The kit and the full workflow live in the uploadable skill **[`account-skills/3d-animation/`](../../account-skills/3d-animation/)**:
- `GUIDE.md`: intake → script → voiceover → timing → shot plan → world → cast → motion → look check → sound → render → finish, in Bangla and English.
- `kit/engine/`: three.js renderer (`main.js`), painted textures (`paint.js`), cast (`roman.js` on the `toon.ts` Pen library: Roman outfits plus modern suits, team jerseys with logos, 14 hair styles, women's look, `castLook`), motion helpers, Bangla fonts.
- `kit/tools/`: `setup.sh`, `timing.py`, `render.mjs`, `shot.mjs` (character sheets), `sheet.py`, `mix.py`, `finish.sh`.
- `kit/example/soldier/`: "The Soldier Who Never Left" (19.7 s, 8 shots). `?lang=bn` (or `LANG_VIDEO=bn`) renders the Bangla text version.
- `kit/vendor/`: three.js r160 and `toon.ts`, so setup needs no network.

## Language
All on-screen words live in the `TEXT` table of the project's `story.js` (`TEXT.en`, `TEXT.bn`). Bangla is drawn as whole words so conjuncts stay joined. The voice is recorded per language (ElevenLabs).

## Our rules on top of the skill (JR channel)
- **Hook against swipe-away (user rule, 2026-12-18; test on 3D first, all videos if it works):** Studio showed 34-44 % "Swiped away" and the steepest drop in the first 10-15 s; the slowest opening (khejur, "শীতের সকালে…") lost the most. So:
  - **Frame 0 = the most surprising moment already happening** (the result, not the setup), readable with sound off: one big Bangla text of 3-5 words in the safe zone from frame 0.
  - **Line 1 (≤ 12 words) = the shock or the open question** that makes people want to hear the answer. Never open with a date, history, background or a slow scene; background comes later in one line.
  - The answer/payoff is promised in line 1 and given only later (curiosity gap); the strongest verified number in the first 3 s.
  - One-word-answer question (হ্যাঁ/না) in the pinned comment, not at the end.
  - Format to keep testing: "কী হবে যদি" + everyday Bangladesh life. No more earthquake videos (user 2026-12-18).
  - After posting, compare Studio "Swiped away" with the 37.8 % channel average (goal < 30 %).
- **JR anti-copy:** small light centre logo (~12 % width, 7 %), corner watermark that stays fixed top-left for the whole video (3D shorts only; user 2026-12-02) and animates TV-style only 1-2 times: intro at 2.5 s, after the hook (user 2026-12-18 test; before that the still watermark shows), plus one ident at the middle when the short is 60 s or longer (user 2026-12-05; tool `tools/jr_brand/brand_short.py`), JR logo on scene objects when it fits (optional, 0-4 per video), follow card on the last line. Tools: `tools/jr_brand/` (9:16 follow card: `make_overlays_short.py <dir> "line 1|line 2"`).
- **Every scene looks different (user rule, 2026-12-02):** each scene of the story happens in its own place or a clearly changed setting (different location, time of day day/dusk/night, weather, props, camera angle or distance). Never keep one backdrop or one frame for the whole video (e.g. the bKash video looked like one template); the art style stays the same throughout. **Time of day follows the story:** night if the scene happens at night, day if it happens in the day; no forced mix and no default.
- **No empty areas in the frame (user rule, 2026-12-04):** fill big blank parts of the frame (a bare wall, flat grass, empty sky or floor) with things that fit the place (posters, shelves, plants, background people, vehicles, birds, wires, shop signs). Check this on every still. Details: skill Rules + 4.6.
- Workflow and brand rules: [`jr-motion/GUIDE.md`](../../jr-motion/GUIDE.md) (topic from the user, JR watermark, Follow card, 9:16 safe zone). The voice is made with Gemini (jr-motion Step 3); the finished MP4 goes to the user as a file and the user puts it in the Drive "Facebook" folder.
- Story and characters always original; no real living people; no brand logos unless the story is about those brands/teams and the user asks (simplified hand-drawn marks, e.g. AI models as players in their colour + logo; user 2026-12-03).
- **Characters (user 2026-12-03):** clothes match the era and the role, plain hems; hair varies (never one style for all); women look like women. Show the character sheet and get the OK before rendering.
- **Voice over 3 min:** ask first (re-record / Claude tightens pauses to 0.4 s + up to 1.12x / cut lines); details in the skill's Rules.

## Demos
- `demo/soldier-short/`: the first full render of the example (English voice, time-warped to a new ElevenLabs voiceover).
- `demo/style-demos/`: the 9-style comparison (3D Animation is clip 9).

## Channel
- 2D/3D Animation video upload hoy **notun YouTube channel @JR7WhatIf** e (explainer purono @AR_RAMIREZ7 e). Details: jr-motion section 0.


==================== PART: account-skills/3d-animation/GUIDE.md ====================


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
The code kit ships **inside this skill folder** at `kit/` (engine, tools, worked example, Bangla fonts, plus vendored three.js r160 and the `toon.ts` Pen library from github.com/mromidev/claude-animated-shorts, both MIT). Locate the folder with `find / -name GUIDE.md -path "*3d-animation*" 2>/dev/null` and treat its `kit/` as read-only.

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


==================== PART: categories/stickman-motivation/README.md ====================

# Category: Stickman Motivation Video (স্টিকম্যান মোটিভেশন ভিডিও)

**Trigger:** user "stickman motivation video banao <topic>" / "motivation video" / "life lesson video" bolle ei category.
**Default style:** `baba-261` er look (user pochhondo korechhen, 2026-12-23: "sob-i thik ache, etai rakho"). Purono gara 2.5D style: `old-dark-style.md` + `guide.md`, shudhu user chaile.
**Workflow:** `jr-motion` skill er step 1-6 (topic user dibe, script + scene plan → OK, voice, build, `_v1`). Ei file er look/subtitle niyom `jr-motion` er look er age.

## Look (short film, 9:16, 30 fps)
- **Character:** shada gol matha, **kono mukh/chokh na**; chikon haat-pa, gara haate-aka outline, shohoj poshak. Abeg shudhu **shorirer bhongi** te (matha nichu, haat barano, jorie dhora).
- **Cast ek:** protita scene e ek-i character ek-i poshak, rong, matra (`CAST` in `rig.py`). Notun golper cast alada, tobe render er age cast sheet dekho.
- **Pith shobshomoy soja** (`back` ≤ .15). Kuja pith user er kachhe "protibondhi" legechhe. Klanto/dukkho = matha ar kaadh nichu, pith baka na. Pore gele: ek hatu gere, haat hatur upor.
- **Background:** painterly, adha-bastob; norom bloom, vignette, halka grain.
- **Duita rong er jogot:** bortoman/lorai = thanda nil raat + brishti; flashback = ushno badami-beige + sonali bulb er alo. Rong bodlaile dorshok shomoy bodol bojhe.
- **Nora-chora:** mosrin, ektu bhasha; hata te pa pichhlabe na, cycle e pa pedal e thakbe. Camera dhire push/pull. Match cut (jemon chaka → chaka).

## Golpo
- **Ek video = ek puro golpo**, ~60-75 s, prothom purush ("ami") e. Gothon: frame 0 te shobcheye kothin muhurto → flashback (keu ekjon kosto korechhe) → shikkha ek line e → uthe darano → abeger shesh.
- Ekta **nirdishto shonkha ba jinish** puro golpo badhe (jemon 261: din, dag, jersey number). Chhoto line, ek line = ek scene (~14 line).
- Voice bhasha: shuddho promito Bangla (`jr-motion`). Majhe kotha chara 2-4 s er cinematic muhurto rakho (jemon overtake).
- Golpo/character kalponik hole `post.txt` te lekho. Comment proshno abeger (jemon "আপনার জন্য সবচেয়ে বেশি কষ্ট কে করেছেন?").

## Subtitle
- **English ALL CAPS**, chhoto shada chikon sans-serif (Inter, 40 px @1080), **box chara**, halka chhaya, matha-r kachhe, fade in/out. Banner, lamp, deyal er dag er upor na (`PLACE` in `film.py`). User Bangla chaile Bangla.
- Text upore 14 %, niche 30 %, dane 12 % er moddhe na.

## Sound
- **Asol record kora effect** (vidIQ `vidiq_sound_effect_search`, free, `includeAudioUrls: true`; download e `curl -L` lagbe). Repo te commit na. Music: norom piano + pad, code e banano chole.
- Voice majhe, shob miliye ~-16 LUFS, effect voice er 50 % er beshi na. Whoosh/dhakka khub norom, bass-drop na (`jr-motion` Step 4).

## Brand
**YouTube channel (user, 2026-12-24): purono channel @AR_RAMIREZ7.** Kone handle bar, follow pill, follow card, post: shob khane ei handle (`export JR_YT=@AR_RAMIREZ7`; `pill.py` teo).
Kone JR logo (intro + 3 ident), majhe halka logo, ~50 % e follow pill (3 s, matha/subtitle er upore khali jayga), shesh line er shathe follow card.

## Build (`videos/baba-261/build/`, copy kore notun video te bodlao)
| File | Kaj |
|---|---|
| `rig.py` | character, cycle, rider, IK, painterly, brishti, reflection, subtitle, grade |
| `scenes.py` | background (raat er rasta, dokan, ghor) |
| `film.py` | timeline (`VOICE`, `SUBS`, `CUTS`), protita scene, walk cycle, logo, card, render |
| `film_sound.py`, `sound.py` | mix, music, effect er cue list |
| `pill.py` | follow pill |

```
pip install skia-python scipy          # libEGL ba Inter font na thakle: apt-get install libegl1 libgl1 fonts-inter
export JR_YT=@AR_RAMIREZ7 BRAND=<scratch>/brand; mkdir -p $BRAND/wmanim/wm_intro $BRAND/wmanim/wm_ident
python3 tools/jr_brand/make_overlays_short.py $BRAND "<proshno line 1>|<line 2>"
JR_WM_ONLY=1 JR_WM_W=108 JR_WM_TOP=80 python3 tools/jr_brand/anim_cards.py $BRAND/wmanim
for n in wm_intro wm_ident; do ffmpeg -i $BRAND/wmanim/$n.mov $BRAND/wmanim/$n/%03d.png; done
cd videos/<slug>/build && python3 pill.py
python3 film.py stills <dir> 0 3 7.6 ...                # age still dekho
python3 film.py render <seg.mp4> <frame_a> <frame_b>    # 4 bhag ek shathe; 64 s = ~8 min
python3 film_sound.py <voice.wav> <sfx dir> <out.wav>
```
Segment gulo `ffmpeg -f concat -c copy` e jora, tarpor audio (volume + limiter) mux. 1440x2560, maxrate 10M (64 s = ~78 MB).
**Pathanor age:** 0.5 s por por frame dekho; druto muhurto (pora, finish) 10 frame/s e dekho.


==================== PART: categories/documentary/README.md ====================

# Category: Documentary Video (ডকুমেন্টারি / তদন্ত ভিডিও)

**Trigger:** user "documentary video banao <topic>" / "investigation video" / "documentary style" bolle ei category.
**Kon topic e:** itihash, rohossho, scam/tech/business er asol golpo, boro ghotona: jekhane tarikh, jayga, praman ache.
**Workflow:** `jr-motion` skill er step 1-6. Style + editorial niyom: ei file + `source/GUIDE.md` (user er dewa "OP AI Documentary Style" guide), `source/references/style-guide.md`.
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


==================== PART: ideas/PERFORMANCE.md ====================

# Video performance (view er hishab)

Kon video beshi chole, sheta dekhe porer video thik kora hoy.

**Kivabe update hoy**
- User views/likes bolle (ba screenshot dile) row update koro. YouTube er jonno vidIQ connector thakle `vidiq_video_stats` / `vidiq_user_videos` diye nijeo dekhte paro; Facebook er number user dibe.
- Video post er ~7 din por ar ~30 din por number nao.

**Siddhanto (user er niyom: "duitai")**
1. **Beshi view er dhoron beshi banao:** je category / hook er dhoron / style / length bhalo chole, porer idea suggest e oita age rakho (`IDEAS.md` er order).
2. **Hit video abar kaje lagao:** beshi view pawa video er long version (8-12 min, YouTube) ba improve kora `_v2` banao. Notun idea hishebe `IDEAS.md` e add koro ("#N long version of #M").
- Kom view hole karon likho (hook durbol? length beshi? topic?), `GUIDE.md` er Shikha te niyom add koro.

**File chhoto rakho (user er niyom, 2026-12-04; token bachate) — for every AI:**
- Upore **"Shikha"** (5-10 line): kon hook / length / category / style bhalo chole. Notun number ashle eta update koro, purono line jog na kore **bodle** dao. Topic bachar shomoy eta-i age poro.
- Table e shudhu **shesh 30 ta video**. 31 tom row ashle shobcheye purono row `ideas/PERFORMANCE_ARCHIVE.md` e sorao (kichu muchbe na). Archive sadharonoto porbe na, shudhu dorkar hole khujbe.
- Protita row er Note ek line (~25 shobdo er moddhe).
- *English:* keep a short "Shikha" (lessons) summary on top and only the last 30 videos in the table; move older rows to `ideas/PERFORMANCE_ARCHIVE.md` (never delete). Read the summary first when proposing topics; open the archive only when needed.

## Shikha (summary, 2026-12-13: matro 8 ta video er number, tai shudhu ধারণা, pakka siddhanto na)
- **Number:** bKash (2D long, deshi company) 24 ghontay 1.6k; bidyut ("ki hobe jodi", explainer) 2-3 dine 1.9k; tubewell-pani (explainer short, deshi rojkar proshno) 15 ghontay 1.1k; bhumikompo (3D short, "ki hobe jodi" + BD durjog) 1 dine 1.6k; sundarban (3D short, "ki hobe jodi" + BD durjog, ~2 min) 1.6k; **zimbabwe-taka (2D long, "ki hobe jodi" + bideshi orthoniti) 14 ghontay matro 12**. **khejur-rosh-nipah (2D long, deshi + mausumi swasthya) 37 view, 1 like (~2.7%)** (2026-12-11), kintu **eki topic er 3D short ~2 dine 1.2k** (2026-12-13): eki topic e short onek beshi cholechhe.
- **Ja dekha jachchhe:** char ta video te dorshoker **nijer desh/jibon** chhilo (bKash, load-shedding, tubewell, Dhaka bhumikompo) ar char tai cholechhe; zimbabwe golpo bideshi, dorshok nijeke khuje payni hoyto. "Ki hobe jodi" hook ekai jothesto na, **topic ta Bangladesh er dorshoker kachhe chena** hote hobe.
- **Like/comment:** bidyut 1.6% like + 2 comment; tubewell 1.5% + 0; bhumikompo 1.0% + 0; bKash 0.4% + 0; **sundarban 0.2% (3 like)**; **khejur 3D 0.8% (10 like) + 0 comment**, majhe (1:00) proshno dewa chhilo tobu comment ase ni. **Shesher ba majher comment proshno comment ane na** (bKash, tubewell, bhumikompo, khejur 3D): porer bar proshno **hook e (prothom 3 sec)**, sohoj ek-shobder uttor ("hya/na", "1 na 2?"), ar pinned comment e. Zimbabwe te majhe proshno chhilo — fol ekhono jana nai. Bidyut video te dorshok nije bolechhe "emon current video banabe".
- **Studio (2026-12-18, user screenshot):** Swiped away: bhumikompo 35.2 %, mosha 34.0 %, **khejur 3D 43.6 %**; shob Shorts 28 din 37.8 %. Avg viewed 52.5 / 52.3 / **35.4 %**. Protita graph e prothom 10-15 s e boro pothon, tarpor shoman; views 1-2 dine theme jay. 99.8 % notun dorshok. Mane **shuru (prothom 2 s) e shomossa**, majh na → 3D hook niyom (v2.64). Notun: bayu-dushon ~1.5k, 16 December ~1.4k (48 ghonta).
- **Hook test er fol (2026-12-23, internet-7-din):** notun hook niyom e swiped away **39.5 %** (gor 37.8 %, lokkho < 30 %): unnoti hoyni; 1.6k view, gore dekha 50.7 %. Prothom 4 s bhalo, **4-8 s e shobcheye boro pothon, thik tarikh/itihash er line e**; 62-91 s (ma, bus) shoman. Dharona: tarikh 15 s er pore, frame 0 te kom jinish. Bistarito: `videos/internet-7-din/REPORT.md`.
- **Porer topic prostab e (hypothesis):** (1) deshi/chena bishoy age (BD company, BD dhurjog, rojkar jibon); bideshi golpo dile BD-r shathe shorasori jog (jemon "Bangladesh e jodi..."). (2) Kom view hole **YouTube Studio er impressions ar CTR** dekho: impressions kom = algorithm dekhay ni (topic/notun channel); impressions beshi kintu CTR kom = thumbnail/title durbol.
- **Porer step:** zimbabwe er 24 ghonta, 7 din number + impressions/CTR nao; bKash/bidyut/tubewell er 7 din ar 30 din number (~২০২৬-১২-১০); vidIQ `vidiq_video_stats` diye CTR/retention (long video te kothay dorshok chhere jay).

## Video list (shesh 30 ta)

| # (IDEAS) | Video | Platform | Post date | Length | 7 din views | 30 din views | Note |
|---|---|---|---|---|---|---|---|
| 1 | বৃষ্টির পর মাটির গন্ধ | | | | | | user banieche, number baki |
| 5 | মোবাইল ডাটা কেন শেষ হয় | | | | | | user banieche, number baki |
| 6 | ক্রিকেট বল বাতাসে বাঁক নেয় কেন? | FB + IG Reels | | 57.6 s | | | Chalk style, Nawwab voice, number baki |
| - | জানালার জন্য ট্যাক্স দিতে হতো? (window-tax_v1, 3D Animation) | FB + IG Reels | - | 59.6 s | - | - | hook: অদ্ভুত আইন + টুইস্ট; vidIQ outlier "Window Tax" 8.5x |
| - | AI-দের শহরে বন্দি করলে কী হয়? (ai-town-experiment_v1, 3D Animation) | FB + IG Reels | - | 174.6 s | - | - | hook: পুড়ছে শহর + "ভালো AI-ও চুরি করল"; বাস্তব গবেষণা (Emergence World); আধুনিক স্যুট; প্রথম ~৩ মিনিটের 3D short |
| — (IDEAS e nai) | কি হবে যদি ২৪ ঘণ্টা বিদ্যুৎ না থাকে? | YouTube | ~২০২৬-১২-০১ | ? | ~২-৩ দিনে ১.৯k | | ১.৯k view, ৩১ like (~১.৬%), ২ comment (২০২৬-১২-০৪ screenshot) |
| — | বিকাশের গল্প (bkash-golpo_v1, 2D long) | YouTube | ~২০২৬-১২-০৩ | ৬:২৯ | ২৪ ঘণ্টায় ১.৬k | | ১.৬k view, ৭ like (~০.৪%), ০ comment (২০২৬-১২-০৪ screenshot) |
| — | টিউবওয়েলের পানি শীতে গরম কেন? (tubewell-pani_v1, explainer Kagoj) | FB + IG Reels / YT Shorts (@AR_RAMIREZ7) | | 80.7 s | ১৫ ঘণ্টায় ১.১k | | ১.১k view, ১৭ like (~১.৫%), ০ comment (২০২৬-১২-০৫); schedule run 2026-12-04; vidIQ: একই প্রশ্নের short 3 দিনে 23x outlier; user-এর নিজের voice |
| — | কী হবে যদি ঢাকায় বড় ভূমিকম্প হয়? (dhaka-bhumikompo_v1, 3D Animation) | YouTube @JR7WhatIf + FB/IG Reels | ~২০২৬-১২-০৪ | 127.5 s | ১ দিনে ১.৬k | | ১৬ like (~১.০%), ০ comment; hook ২১ নভেম্বরের ভূমিকম্প; প্রশ্ন শুধু শেষের card-এ |
| 13 (long) | টাকা ছাপিয়ে সবাইকে কোটিপতি বানালে কী হয়? (zimbabwe-taka_v1, 2D long) | YouTube @JR7WhatIf | ~২০২৬-১২-০৪ সন্ধ্যা | 6:40 | ১৪ ঘণ্টায় ১২ | | খুব কম; বিদেশি অর্থনীতির গল্প, ChatGPT thumbnail (split, "১ কোটি টাকা / ১টা রুটি"); impressions/CTR বাকি |
| — | কী হবে যদি পৃথিবীর সব মশা হারিয়ে যায়? (mosha-na-thakle_v1, 3D Animation) | YouTube @JR7WhatIf + FB/IG Reels | ~২০২৬-১২-০৫ | 83.5 s | ২২ ঘণ্টায় ১.৫k (৯ like ~০.৬%, ০ comment; ২০২৬-১২-০৬, user) | - | schedule mode (2026-12-05); hook: এ বছর ডেঙ্গুতে ৫৩৩ মৃত্যু + "কী হবে যদি"; শেষে টুইস্ট: "এক কাপ জমা পানি"; প্রথম Gemini voice (ElevenLabs credit শেষ) |
| — | শীতে ঢাকার বাতাস বিষাক্ত কেন? (dhaka-batash_v1, explainer Rong) | FB + IG Reels / YT Shorts (@AR_RAMIREZ7) | - | 128.9 s | - | - | schedule run 2026-12-09; প্রশ্ন মাঝে (L14) + pinned comment; hook: শীতের ধূসর আকাশ; user voice |
| — | কী হবে যদি সুন্দরবন না থাকে? (sundarban-na-thakle_v2, 3D Animation) | YouTube @JR7WhatIf + FB/IG Reels | ~২০২৬-১২-০৯/১০ | 118.8 s | | | ১.৬k view, ৩ like (~০.২%) (২০২৬-১২-১১ user); hook সিডর ২০০৭ + "কী হবে যদি"; প্রশ্ন মাঝখানে; user-এর voice; v2 = user-এর ৪টা fix |
| — | কাঁচা খেজুরের রসে নিপাহ (khejur-rosh-nipah_v1, 2D long) | YouTube @JR7WhatIf | - | 6:22 | ৩৭ (২০২৬-১২-১১) | | ৩৭ view, ১ like (~২.৭%); deshi + রসের মৌসুম তবু কম; প্রশ্ন hook/মাঝে/শেষে; Gemini voice; impressions/CTR বাকি |
| — | শীতের কাঁচা খেজুরের রস: এক চুমুকে নিপাহ? (khejur-rosh-nipah-3d_v2, 3D Animation) | YouTube @JR7WhatIf + FB/IG Reels | ~২০২৬-১২-১১ | 88.6 s | ~২ দিনে ১.২k | | ১০ like (~০.৮%), ০ comment (২০২৬-১২-১৩); মাঝখানে প্রশ্ন (১:০০) দিয়েও comment আসেনি; schedule mode, Claude-এর বাছাই; Gemini Charon |
| — | কী হবে যদি ঢাকায় বড় ভূমিকম্প হয়? (dhaka-bhumikompo-long_v1, 2D long) | YouTube @JR7WhatIf | - | ~8:45 | - | - | সবচেয়ে ভালো short-এর (১.৬k→২.৬k) long version; hook মাধবদী ২১ নভেম্বর; প্রশ্ন hook-এ (হ্যাঁ/না) + শেষে; user-এর নিজের voice |
| — | শীতে ঠোঁট আর গোড়ালি ফাটে কেন? (shite-thot-fata_v2, explainer Kagoj) | FB + IG Reels / YT Shorts (@AR_RAMIREZ7) | - | 138 s | - | - | মৌসুমি রোজকার সমস্যা + টিপস; প্রশ্ন hook-এ (হ্যাঁ/না) + pinned comment; Gemini voice; schedule run (topic ৪) |
| — | শীতে ঢাকার বাতাস কেন বিষ হয়ে যায়? (dhaka-batash-bish_v1, 3D Animation) | YouTube @JR7WhatIf + FB/IG Reels | - | 123.7 s | ১.৫k (২০২৬-১২-২৩, ৫ দিন ২০ ঘণ্টা) | | schedule mode 2026-12-15, user বেছেছেন (১২টা থেকে #১); hook-এ প্রশ্ন "কুয়াশা, নাকি ধোঁয়া?" (এক শব্দে উত্তর) + পিন করা কমেন্ট; Gemini Charon; **ফল:** ১০ like (~০.৭%), ১ comment (শুধু emoji); প্রশ্ন-hook তবু comment প্রায় আসেনি (YouTube Studio, user screenshot) |
| 15 | ১৬ ডিসেম্বর ১৯৭১: রেসকোর্সের সেই বিকেল (bijoy-dibos-1971_v2, 3D Animation; v1-এ ছবি ভয়েসের পিছনে ছিল) | YouTube @JR7WhatIf + FB/IG Reels | ১৬ ডিসেম্বর (বিজয় দিবস) | 87.9 s | ১.৪k (২০২৬-১২-২৩, ৬ দিন ২১ ঘণ্টা) | | user চেয়েছেন বিজয় দিবসের মধ্যে; hook-এ প্রশ্ন "হ্যাঁ, নাকি না" + পিন করা কমেন্ট; Gemini Charon; **ফল:** ২৫ like (~১.৮%, তিনটার মধ্যে সবচেয়ে বেশি), ২ comment; v1-এ ছবি/ক্যাপশন ভয়েসের পিছনে ছিল, v2 পরে দেওয়া হয়েছে (YouTube Studio, user screenshot) |
| — | কী হবে যদি বাংলাদেশে ৭ দিন ইন্টারনেট বন্ধ থাকে? (internet-7-din_v1, 3D Animation) | YouTube @JR7WhatIf | ২০২৬-১২-১৮ | 97.8 s | ১.৬k (২০২৬-১২-২৩, ৪ দিন ২১ ঘণ্টা) | | Swiped-away test: **৩৯.৫%** (লক্ষ্য <৩০% হয়নি), গড়ে দেখা ৫০.৭%, +৩ sub; বড় পতন ৪-৮ s (তারিখের লাইন); রিপোর্ট: `videos/internet-7-din/REPORT.md`; **ফল (২০২৬-১২-২৩):** ২৪ like (~১.৫%), ১ comment (YouTube Studio, user screenshot) |
| — | বাবা কেন ২৬১ দিন হেঁটেছিলেন? (baba-261_v1, Stickman Motivation) | - | - | 64 s | - | - | বন্ধুর prompt-এর style: মুখ ছাড়া stickman, painterly background, ছোট English subtitle; hook: রেসে পড়ে যাওয়া; user-এর নিজের voice |
| — | পুরো দেশে বিদ্যুৎ চলে গেলে কী হবে? (bidyut-lift_v1, 3D Animation) | YouTube @JR7WhatIf + FB/IG Reels | - | 75.4 s | - | - | Swiped-away test ২ (লক্ষ্য <৩০%); hook: লিফটে একা + ফোনে ৪% + ৮ তলায় একা মা; তারিখ/তথ্য ৩০ s-এর পরে; আবেগের শেষ (মা হারিকেন হাতে); এক শব্দের pinned প্রশ্ন; Gemini Charon এক টানে |
| — | পৃথিবী এক সেকেন্ড থামলে কী হবে? (prithibi-ek-second_v1, 3D Animation) | - | - | 73.8 s | - | - | user-er script ও voice; hook: ঢাকার উপর দিয়ে উড়ন্ত রাফি + "১ সেকেন্ড থামলে?" |
| — | They Laughed. Then the Bell Rang. (then-the-bell-rang_v2, Stickman Motivation) | YouTube @AR_RAMIREZ7 | - | 64 s | - | - | voice ছাড়া, সব লেখা English; hook: সবাই হাসছে; তুলনা (সে ঘুমায় / সে দৌড়ায়) + ১,০০০ দিন + পাল্টা মার; ভারী ড্রাম |
| — | পৃথিবীর সব লবণ উধাও হলে কী হবে? (lobon-udhao_v1, 3D Animation) | YouTube @JR7WhatIf | - | 76 s | - | - | "কী হবে যদি" hook, ঘরোয়া রান্নাঘর; মোড়: খাবার স্যালাইন ও বাংলাদেশ; শেষে হ্যাঁ/না প্রশ্ন |
| — | এআই কে আবিষ্কার করেছিলেন? (ai-ke-abishkar-korechhilen_v1, Documentary, এক-টানা ক্যামেরা) | YouTube @AR_RAMIREZ7 | - | 80 s (16:9) | - | - | নতুন documentary style-এর প্রথম ভিডিও; voice ছাড়া; hook: ফোনে প্রশ্ন টাইপ; শেষে তিন লাইনের উত্তর |

**তুলনা (২০২৬-১২-২৩, ৪-৭ দিন পর, তিনটাই ~১.৪-১.৬k view):** view প্রায় সমান, topic/hook বদলালেও বড় ফারাক নেই। like-rate: বিজয় দিবস ~১.৮% > ইন্টারনেট ~১.৫% > ঢাকার বাতাস ~০.৭%। ইতিহাস/আবেগের গল্পে like বেশি; "কুয়াশা, নাকি ধোঁয়া?" প্রশ্নেও comment আসেনি। পরের ভিডিওতে view বাড়ানোর জন্য hook/thumbnail-এ আলাদা কিছু পরীক্ষা করা দরকার।
