# Project context for Claude

Ei repo ta user er **motion video project** er setup. Notun session shuru hole age ei file pore nao.

## Bhasha
User Banglish e (Bangla, English horofe) kotha bolen. Uttor o Banglish e dao, shohoj bhashay.

## Project file kothay ache
Shob project file **Google Drive** e ache (Google Drive connector diye pora jay). Ei session cloud e chole, user er computer e Claude Desktop app / Remote Control nai, tai local folder pawa jabe na. Drive ei main jayga.

```
Claude video project/                     (folder id: 1nStOOHNV8A8v1WhNQozCfnKtfwQTO9M0)
├── Video making project/                 (folder id: 1kMuow_nMWvW31xYP_TUcTTFgs4R1M9wO)
│   ├── Motion_Skill_Guide_English.pdf    guide   (file id: 1zGSQtVSoLJUhOe7MjasvOTOEp_6xFIQf)
│   └── *.mp4                             video reference (style/motion er jonno)
├── YouTube/                              YouTube video er file (folder id: 1TRzHx8Uh85sDMRQTcbZR4bikgZWYPTtV)
└── Facebook/                             Facebook video er file (folder id: 138GFbe1ohqy0UOGkCjXWWBr6xpX1iSwV)
```

- Folder er bhitore file khujte: Drive `search_files` e `'<folder id>' in ancestors`.
- User file rename / sub-folder banate paren, tai id diye khojo, naam diye na. Kichu na pele user ke jiggesh koro.
- Reference video te Drive transcript nai. Style bujhte hole file download kore frame dekho.

## Kaj er niyom (guide theke)
Guide: "Motion Skill Guide" (Md Ashik Ali). Mul workflow:
1. Age script, tarpor voice, tarpor video. Duita script: `voice_script.txt` (uccharon moto banan, number shobdo e) ar `subtitle_script.txt` (shothik banan). Protita line e shoman shonkhok shobdo.
2. Protita video er jonno alada folder (YouTube/ ba Facebook/ er bhitore): voice file, duita script, chobi/logo.
3. Build er age **line-by-line scene plan** dekhao, user OK dile build.
4. Render er age browser preview (voice shoho). User shudhu je jayga bolen sheta thik koro, puro video abar na.
5. Render: YouTube 16:9 (4K 3840x2160), Facebook Reels/Shorts 9:16 (2K 1440x2560). Chunk e render, sheshe join.
- Animation protita shobder timing er shathe mile, screenshot paste na kore app nije rebuild, voice -16 LUFS, music -30 LUFS.
- Guide er brand (#690AFF purple, Ashik er naam) **user er na**. User er nijer brand rules alada hobe, user ke jiggesh koro, onner brand copy koro na.

## Skill
Installed skill gulo use koro: `anthropic-skills:hyperframes`, `anthropic-skills:hyperframes-cli`, `anthropic-skills:remotion-motion-graphics`, `anthropic-skills:skill-creator` (user er nijer brand skill banate), `youtube-transcriber` (YouTube link thakle).
User er nijer skill banano hole sheta ei repo te `skills/<naam>/SKILL.md` e rakho.

## Shimaboddhota
- Cloud e boro 4K render dhire hoy. Final file Drive ba artifact diye user ke dao.
- Ekhon porjonto (setup) user kichu banate bolen ni. User na bola porjonto video banano shuru koro na.
