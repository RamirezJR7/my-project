# Project context for Claude (setup v2.75)

> Onno AI (ChatGPT, Gemini, Codex...) ba manush: age `README.md` ar `AGENTS.md` pore nao (English e repo map).

Ei repo **shudhu motion video banano** er jonno. Onno coding project er jonno alada repo use hoy.

## Bhasha
User Banglish e (Bangla, English horofe) kotha bolen. **Uttor dao Bangla horofe (বাংলা লিপি)**, shohoj bhashay (user er niyom, 2026-11-30). Technical naam/command English e thakte pare.

## TRIGGER: "video banao <topic>"
User jodi bolen "video banao / video banabo / video chai <topic>" (ba emon kichu), **shathe shathe kaj shuru koro**:
1. `.claude/skills/jr-motion/SKILL.md` puro pore nao (eta-i main workflow). Tarpor `references/REFERENCES.md`.
   - Video er jonno **`jr-motion`** skill main niyom. Account e `jr-style-video` thakleo use korbe na (user er siddhanto, 2026-11-26).
   - **2D Animation** ar **3D Animation** category te tader nijer skill er workflow: repo te `account-skills/2d-animation/SKILL.md`, `account-skills/3d-animation/SKILL.md` (account e upload korle oi naam e-o thakbe). Brand/topic/voice/Drive niyom `jr-motion` theke.
2. Topic user nije den (Claude nije theke bachai kore na). Topic na dile shudhu "kon topic?" jiggesh koro. **User idea chaile** vidIQ dekhe animation er upojogi 5-8 ta idea dao (jr-motion section 0). Setup niye kono proshno korbe na. Shudhu jodi length bujha na jay, ekta proshno: long (YouTube 16:9) naki short (Reels 9:16)?
3. **Category:** user "2D animation video" / "long 2D" / "animated story video" (→ `2d-animation`: 16:9 long, purono animated story + ReachMora), "3D animation video" / "short 3D" / "cartoon short" (→ `3d-animation`: 9:16 short, cartoon short kit), "stickman motivation video", "documentary video" (ba `categories/README.md` er onno category) bolle sei folder er `README.md` pore look/niyom nao. Category na bolle normal explainer (preset 1 · Kagoj ba 2 · Rong).
   - **Bhasha:** 2D Animation ar 3D Animation Bangla ba English duitai pare. User na bolle Bangla.
4. Skill er step 1 theke shuru koro. Script + scene plan dekhiye user er OK nao, tarpor build.

User video na chaile (shudhu proshno, setup edit) video banano shuru korbe na.

**Schedule mode** (scheduled task / Duet / user "schedule mode" ba "night mode" bolle): `docs/AUTONOMOUS.md` pore nao. Topic prostab → user approve, Gemini voice (`tools/gemini_tts.py`; na parle script user ke dao), MP4 chat e file, result report. Shudhu push notification: result rat 11-sokal 7 (BD) er moddhe hole sokal 7 tay; problem hole shathe shathe, je kono somoy.

## Environment (cloud)
- **Shob video (shob category) `my-project-video` environment e banao.** Etai default; alada environment lagbe na.
- Eta allow kore: `elevenlabsusercontent.com` (voice), `commons.wikimedia.org` + `upload.wikimedia.org` (public-domain chobi), npm/pip package. Unsplash er chobi download korte `images.unsplash.com` o lagbe (user Settings e add korben).
- `Default` environment e egulo nai: video kaje Default nibe na. Onno (coding) repo-r jonno alada environment.
- Notun host lagle get_environment → update_environment e chao; deny hole user ke host er naam bolo.

## Voice ar output (user er niyom, 2026-12-02)
- **Voice Claude nije banay Gemini diye (user er niyom, 2026-12-11, prottek video, shob category):** `python3 tools/gemini_tts.py --file voice_script.txt -o voice.wav`.
  - Model **shobshomoy `gemini-3.8-flash-tts`**. Voice **male** (default `Charon`, user eke "Bodi" bolen). Style user er: "Speak like a real Bangladeshi storyteller talking to a friend, not reading. Conversational Dhaka Bangla, slightly slow pace, natural rise and fall in pitch, curious tone on questions, excited on surprising facts. Pause 1 second after every line and 2 seconds between paragraphs." (Director's Notes + Transcript format; style shorashori text er age dile model seta jore pore fele, systemInstruction ei model e cholbe na.)
  - **Script er bhasha (user er niyom, 2026-12-12, age er colloquial niyom bodol): `voice_script.txt` ekdom shuddho, boier bhashay lekha promito Bangla, jate professional lage.** Kriya: হয়েছে, করেছে, দিয়েছে, গিয়েছে, বলেছে, ছেড়ে দিয়েছে (হইছে, করছে, দিছে, গেছে na). Shurur sambodhon আপনি (তুমি na). Purno, poriskar bakko; slang, ancholik ba nijer banano bhasha na.
  - **Style user er pura-i, noy style chara (user er niyom, 2026-12-11): choto/bodlano style kokhono na.** Pura style kaj na korle tool nije style chara Gemini male voice e namey. **User ke bolte hobe na.**
  - **Prottek video te ElevenLabs voice check korbe na, user ke voice upload korte bolbe na.**
  - Shudhu Gemini diye na parle (tool exit 3: roj-er limit ba error): `voice_script.txt` user ke dao, voice upload chao (purono niyom).
  - Free tier e `gemini-3.8-flash-tts` e **din e matro 10 request**; tool default e protita line alada request. Boro script e `--chunk paragraph`. Limit shesh hole upore er moto script user ke dao.
  - User nije voice upload dile seta-i use koro.
- **Final MP4 user ke file hishebe dao; Drive e user nije rakhen.** Claude Drive e upload kore na. (Drive theke reference video/chobi pora jay.)

## Project file kothay
Shob file **Google Drive** e (Google Drive connector). Session cloud e chole, user er computer er folder pawa jabe na.

```
Claude video project/                     folder id: 1nStOOHNV8A8v1WhNQozCfnKtfwQTO9M0
├── Video making project/                 folder id: 1kMuow_nMWvW31xYP_TUcTTFgs4R1M9wO
│   ├── Motion_Skill_Guide_English.pdf    guide, file id: 1zGSQtVSoLJUhOe7MjasvOTOEp_6xFIQf
│   └── *.mp4                             reference video (list: references/REFERENCES.md)
├── YouTube/                              long video output, folder id: 1TRzHx8Uh85sDMRQTcbZR4bikgZWYPTtV
└── Facebook/                             short/Reels output, folder id: 138GFbe1ohqy0UOGkCjXWWBr6xpX1iSwV
```
- File khujte: Drive `search_files` e `'<folder id>' in ancestors`. Naam na, id diye khojo (user rename korte paren).
- Drive er video `download_file_content` dile tool-results e .mp4 save hoy; scratchpad e copy kore ffmpeg diye frame dekho.

## Niyom bodlanor age proshno (user er niyom, 2026-12-02)
User kono niyom/setting/style update korte bolle, edit er **age ekta chhoto proshno koro: kothay hobe?** (jemon: shudhu 3D Animation, shudhu 2D Animation, shob video / puro brand (jr-motion), naki shudhu ei video). User er uttor na pawa porjonto kon file e likhbe thik korbe na. User nijei jayga bole dile proshno lagbe na.

## Versioning (shob edit e mandatory)
- **Setup/skill edit:** `CHANGELOG.md` e notun version + 1 line. Skill bodlale `SKILL.md` er `version:` baraw.
- **Reference video:** Drive er "Video making project" e notun .mp4 pele (REFERENCES.md e nai emon id), porer number diye entry add koro: `REF-02`, `REF-03`... frame dekhe style notes likho, CHANGELOG update koro.
- **Video output:** `<topic-slug>_v1.mp4`, user fix chaile `_v2`, `_v3`. Purono version mucha jabe na.

## Files
- `.claude/skills/jr-motion/SKILL.md`: brand + full video workflow (main niyom).
- `references/REFERENCES.md`: protita reference video er style notes.
- `categories/`: video category (2D Animation, 3D Animation, Stickman Motivation, Documentary): protita folder e look, niyom, kothay code. Index: `categories/README.md`.
- `references/research/`: research report (trend + 14 idea PDF).
- `ideas/IDEAS.md`: user er video idea list (status done/todo). Claude nije theke ekhan theke bachai kore na.
- `ideas/ANIMATED_STORY_IDEAS.md`: vidIQ theke animation idea (user idea chaile ekhane dekho + notun vidIQ scan).
- `ideas/PERFORMANCE.md`: kon video koto view; porer video er siddhanto.
- `account-skills/jr-style-video/`: user er claude.ai account skill er copy (repo theke upload er jonno). Repo te video er main niyom `jr-motion`.
- `account-skills/jr-video-studio/` + `.zip`: **JR Video Studio**, claude.ai te upload korar ek-i skill (shob category + tool). Shudhu `SKILL.md` ekhane; baki file `tools/build_studio.sh` repo theke ney. Je kono niyom/tool bodlale `bash tools/zip_skills.sh` chalao. Ei repo te kaj korle main niyom ager motoi `jr-motion`. Onno AI: `jr-video-studio-codex-antigravity.zip`, ChatGPT Project: `jr-video-studio/other-ai/`.
- `account-skills/2d-animation/` + `.zip`: 2D Animation skill (engine shoho). `account-skills/3d-animation/` + `.zip`: 3D Animation skill (kit shoho). Duita-i claude.ai te upload korar jonno; code edit korle zip abar banao (`bash tools/zip_skills.sh`).
- `demo/`: test/tulona (9 style demo, soldier short). Video workflow er ongsho na.
- `README.md` (manush) ar `AGENTS.md` (onno AI): English e repo map.
- `tools/gemini_tts.py`: Gemini voice (male, user er style, 1 s/2 s pause, `voice.lines.json` e line timing). Prottek video er voice.
- `tools/jr_brand/`: JR watermark, subscribe card, follow card (long 16:9 video er final mux).
- `docs/CLAUDE_PROJECT.md`: claude.ai Project e bosanor instructions (Claude Code chara video banano).
- `CHANGELOG.md`: setup er version history.
