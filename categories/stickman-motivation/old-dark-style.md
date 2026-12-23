# Purono style (v2.68 er age): gara 2.5D, chokh shoho stickman

> Ekhon default na. Shudhu user "purono stickman style" bolle. Default: `README.md`.

**Trigger:** user "stickman motivation video banao <topic>" / "motivation video" / "life lesson video" bolle ei category.
**Kon topic e:** jibon er shikkha, bhul vs thik obhyas (dhoirjo vs taratari, roj ektu vs ekdine shob, bhoy vs cheshta...).
**Workflow:** `jr-motion` skill er step 1-6. Style ar golper niyom ei file + `guide.md` (user er dewa "Dark Minimalist Stick-Figure" guide, 2026-11-30).

## Look
- **Character:** **shada stickman** (`#F2F2F2`), mota gol (capsule) haat-pa, mota gara outline (`#111114`), ekpashe dhushor rim chhaya (`#9A9EA6`); dur er haat-pa ektu dhushor (`#C9CCD3`). **Chokh ache** (kalo oval, pitpit). Frame er 30-55% uchu, kokhono chhoto na.
- **Poribesh:** gara 2.5D (`#0B0B0E`-`#262932`): raater shohor, perspective mejhe, ghor; aloy diye mood: lamp er amber cone, raat → bhor (amber `#FF9F1C`, gold `#FFD166`), thanda nil `#38BDF8`, bipod lal `#EF4444`. Ghori ghore, calendar (দিন ১ → দিন ১০০), progress line.
- **Golpo:** **10-12 s er chhoto golpo**, ek video te kayekta (30 s = 3, 60 s = 5), shob ek theme e. Protita golpo 3 beat: shuru (1x) → contrast/porishrom (druto fast-forward) → payoff (1x: jeter anondo dui haat tule / bhenge pora), tarpor 0.5 s kalo fade. Layout ghuriye: 2 jon ek frame e / 3 jon / 1 joner journey / split-screen.
- **Haat-pa plain (user er niyom, 2026-11-30):** protita haat/pa **ek tana, chikon tukro**: kunui/hantu te kono dag, kata, ba alada outline dekha jabe na. Build: protita limb er **age outline copy, tarpor shada copy** (same joint chain, CSS var root theke inherit), segment-by-segment outline na.
- **Nora-chora:** joint pose (kandh-kunui, uru-hantu), anticipation (bosa → laf), landing e squash, dhakka te camera kape, dhulo.
- **Lekha:** character er upore 1-3 shobder label, payoff e gold header (3-8 shobdo), counter. Bangla, Baloo Da 2 ExtraBold.

## Guide er je niyom bodlano (user er niyom jeté)
Guide bole: subtitle nai, watermark nai, mukh nai, English label, -14 LUFS bass music. Amra: **chokh thakbe, Bangla label, JR watermark, norom music** (`jr-motion`). Voiceover dile subtitle `jr-motion` er niyome; voice chara (shudhu chobi + music) user chaile.

## Build
- `demo_build.py`: rig (`man()`; joint angle CSS var root e (`--thN`, `--uaN`...), nested SVG group, protita limb outline-copy + shada-copy, rim filter), pose list (`stand, low, high, crouch, jump, victory, kneel, sit, write, slump`), 2 golpo (deyal banano, 100 din). `python3 demo_build.py` → `demo2/` HyperFrames project; assets ager video theke copy koro, `pad.wav`/`thud.wav`/`chime.wav` ffmpeg e banano.
- Demo output: `stickman_demo_v3.mp4` (24 s, plain haat-pa; v2 e joint e dag chhilo). Video repo te rakha hoy na.
