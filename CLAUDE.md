# Project context for Claude (setup v2.21)

Ei repo **shudhu motion video banano** er jonno. Onno coding project er jonno alada repo use hoy.

## Bhasha
User Banglish e (Bangla, English horofe) kotha bolen. **Uttor dao Bangla horofe (বাংলা লিপি)**, shohoj bhashay (user er niyom, 2026-11-30). Technical naam/command English e thakte pare.

## TRIGGER: "video banao <topic>"
User jodi bolen "video banao / video banabo / video chai <topic>" (ba emon kichu), **shathe shathe kaj shuru koro**:
1. `.claude/skills/jr-motion/SKILL.md` puro pore nao (eta-i main workflow). Tarpor `references/REFERENCES.md`.
   - Video er jonno **shudhu `jr-motion`** skill. Account e `jr-style-video` ba onno kono video skill thakleo use korbe na (user er siddhanto, 2026-11-26).
2. Topic user nije den (Claude suggest kore na). Topic na dile shudhu "kon topic?" jiggesh koro. Setup niye kono proshno korbe na. Shudhu jodi length bujha na jay, ekta proshno: long (YouTube 16:9) naki short (Reels 9:16)?
3. **Category:** user "stickman story video", "stickman motivation video", "documentary video" ba "animated story video" (ba `categories/README.md` er onno category) bolle sei folder er `README.md` pore look/niyom nao. Category na bolle normal explainer.
4. Skill er step 1 theke shuru koro. Script + scene plan dekhiye user er OK nao, tarpor build.

User video na chaile (shudhu proshno, setup edit) video banano shuru korbe na.

## Environment (cloud)
- **Shob video (shob category) `my-project-video` environment e banao.** Etai default; alada environment lagbe na.
- Eta allow kore: `elevenlabsusercontent.com` (voice/image), `commons.wikimedia.org` + `upload.wikimedia.org` (public-domain chobi), npm/pip package. Unsplash er chobi download korte `images.unsplash.com` o lagbe (user Settings e add korben).
- `Default` environment e egulo nai: video kaje Default nibe na. Onno (coding) repo-r jonno alada environment.
- Notun host lagle get_environment → update_environment e chao; deny hole user ke host er naam bolo.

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

## Versioning (shob edit e mandatory)
- **Setup/skill edit:** `CHANGELOG.md` e notun version + 1 line. Skill bodlale `SKILL.md` er `version:` baraw.
- **Reference video:** Drive er "Video making project" e notun .mp4 pele (REFERENCES.md e nai emon id), porer number diye entry add koro: `REF-02`, `REF-03`... frame dekhe style notes likho, CHANGELOG update koro.
- **Video output:** `<topic-slug>_v1.mp4`, user fix chaile `_v2`, `_v3`. Purono version mucha jabe na.

## Files
- `.claude/skills/jr-motion/SKILL.md`: brand + full video workflow (main niyom).
- `references/REFERENCES.md`: protita reference video er style notes.
- `categories/`: video category (Stickman Story, Stickman Motivation, Documentary, Animated Story...): protita folder e look, niyom, demo build script. Index: `categories/README.md`.
- `references/research/`: research report (trend + 14 idea PDF).
- `ideas/IDEAS.md`: user er video idea list (status done/todo). Claude ekhan theke suggest kore na.
- `ideas/PERFORMANCE.md`: kon video koto view; porer video er siddhanto.
- `account-skills/jr-style-video/`: user er claude.ai account skill er copy (repo theke upload er jonno). Repo te video er main niyom `jr-motion`.
- `CHANGELOG.md`: setup er version history.
