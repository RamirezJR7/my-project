# dhaka-bhumikompo-long (2D Animation, Bangla, 16:9, ~8.7 min)

Long version of the Short `dhaka-bhumikompo` (same title). Output: `dhaka-bhumikompo-long_v1.mp4` (given to the user as a file, not in the repo).

- **Voice:** the user's own upload (Gemini AI Studio, 8:33.8, 24 kHz mono), used unchanged. `script.txt` / `voice_script.txt` = its transcription (113 sentences, 5 chapter cards).
- **Timing:** `python3 -m engine align P` (pauses), then checked with Gemini transcription of 1.7 s at each sentence start. All matched except 86-88; fixed by hand:
  `python3 fixtime.py P '{"86":[396.86,401.1],"87":[402.2,403.85],"88":[404.25,407.65]}'`
  Re-running `align` overwrites this fix: run fixtime again after it.
- **Storyboard:** `python3 make_story.py P` → `P/story.json` (99 shots). New engine pieces for this video (2d-animation v1.16): sets dhaka, lane, rubble, plates, platemap, soil, classroom, bedroom, stairs, field, flat; icons bag, bottle, food, torch, whistle, medicine, powerbank, lift, fire, gasleak, switch, spring, nail, seismo, building, pillow, shelf, mask, knock, pin, helmet, call, desk, crack; `quake` shot field; poses duck/kneel/phone; `lie` actor option.
- **Finish:** `python3 -m engine render P && python3 -m engine audio P`, then from the repo root `python3 tools/jr_brand/make_overlays.py P/brand "আপনার বাসায় কি জরুরি ব্যাগ আছে?"` and `python3 tools/jr_brand/finish.py P P/brand P/out/dhaka-bhumikompo-long_v1.mp4 --subscribe 156.8,329` (the default second subscribe card fell on the chapter-4 card).
- **Check (v1):** 1 frame/s sheets + 0.4 s still-frame scan. Fixed: two long black spoken-title cards (s7, s54) became moving shots; polaroid cued earlier ("জানেন") so it shows ~6 s before the follow card. Final: 8:42.8, 1920x1080 30 fps, -14.4 LUFS.
- **Facts not checked:** the BUET professor quote (s54), lane widths 10-12 ft (s56), Rana Plaza "নয়তলা" (most sources say 8 storeys + illegal floors; not shown on screen).
