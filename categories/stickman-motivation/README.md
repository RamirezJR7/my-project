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
