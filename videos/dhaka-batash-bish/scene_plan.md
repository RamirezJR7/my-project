# dhaka-batash-bish: scene plan (3D Animation, 9:16, Bangla, 123.7 s = voice 120.3 s + 3.3 s follow-card outro)

Topic: "শীতে ঢাকার বাতাস কেন বিষ হয়ে যায়?" Schedule mode 2026-12-15 (Tuesday run). Claude proposed 12 topics; the user picked #1 (and #4, 16 December 1971, for the next video).
Voice: Gemini TTS `gemini-3.8-flash-tts`, voice **Charon** (the scheduled prompt: "voice Charon (আমি একে Bodi বলি)"), full user style, `--chunk paragraph` (6 requests). Script in standard book Bangla.
Hook question in the first 3 s ("কুয়াশা, নাকি ধোঁয়া? কমেন্টে এক শব্দে লিখুন") per PERFORMANCE lessons, plus the pinned comment.
Every scene in its own place or a clearly changed setting; time of day follows the story.

| # | Frames | Line | Place / light | What we see |
|---|---|---|---|---|
| 1 | 0-226 | কুয়াশা, নাকি ধোঁয়া? | Bedroom, smoggy morning | Rafi at the barred window, street outside fades into smog; labels কুয়াশা? / ধোঁয়া?, comment bubble |
| 2 | 227-478 | ১১ ডিসেম্বর, ৩৮৬; বিশ্বে ১ নম্বর | Dhaka street, smog | Roadside AQI board counts to ৩৮৬ "ঝুঁকিপূর্ণ" (ঢাকা · ১১ ডিসেম্বর · সকাল ৯:২৮); wide street, masked woman, tea seller coughing |
| 3 | 479-640 | তিনশোর ওপরে মানে ঝুঁকিপূর্ণ | Explain stage (night blue) | AQI colour blocks ০-৫০ ... ৩০০+, pin "৩৮৬" lands on the maroon block, label ঝুঁকিপূর্ণ |
| 4 | 641-850 | পিএম ২.৫, চুলের চেয়ে ৩০ গুণ সরু | Micro view | A giant hair and tiny floating particles; labels পিএম ২.৫ → চুল → ৩০ গুণ সরু |
| 5 | 851-1050 | ফুসফুসের গভীরে, রক্তেও | Clinic, day | Doctor points at an x-ray: grey specks fill the lungs, then red vessels; labels ফুসফুস / রক্তে |
| 6 | 1051-1150 | শীতেই কেন? | Rooftop, smoggy night | Rafi thinking, "?" bubble |
| 7 | 1151-1610 | ঠান্ডা ভারী বাতাস; গরম স্তর; হাঁড়ির ঢাকনা; আটকে থাকে | Diorama of a small city (explain light) | Blue cold layer, orange warm layer, a giant aluminium pot lid comes down; chimney smoke rises and spreads flat under it |
| 8 | 1611-1722 | বর্ষায় বৃষ্টি ধুয়ে দেয়; শীতে বৃষ্টি নেই | Street with poles | Rain + puddles, girl smiling → flash → same street dry and dusty, girl coughing |
| 9 | 1723-1810 | ইটভাটা | Brick kiln, hazy day | Tall chimney with black smoke, brick stacks, worker |
| 10 | 1811-1868 | নির্মাণকাজের ধুলো | Construction site | Dust clouds around the concrete frame, worker coughing |
| 11 | 1869-1950 | গাড়ির কালো ধোঁয়া | Road under a flyover | Bus with black exhaust, CNG, car, rickshaws; Rafi coughing |
| 12 | 1951-2120 | উত্তর-পশ্চিমের বাতাস, সীমান্তের ওপার | Map landscape | Wind arrows and haze puffs cross the dashed border toward the Dhaka cluster; compass |
| 13 | 2121-2230 | কী হবে যদি...? | Dhaka skyline at dusk | Smog thickens until the city fades |
| 14 | 2231-2530 | শিকাগো বিশ্ববিদ্যালয়: প্রায় ৭ বছর | Classroom | Board: two life bars, "+৭ বছর", source AQLI ২০২৫ (no people: the push-in would cut a face) |
| 15 | 2531-2700 | নিঃশব্দে বছর কেড়ে নিচ্ছে | Living room, evening | Hourglass runs out; calendar years flip and pages fly away |
| 16 | 2701-2930 | মাস্ক পরুন | Building entrance | Rafi puts on an N95 mask; label N95 / KN95 |
| 17 | 2931-3068 | ভোরে বাইরে হাঁটা বাদ | Park, smoggy morning | Jogger stops, ✕ and label |
| 18 | 3069-3128 | জানালা বন্ধ | Bedroom | Rafi (masked) closes the shutters |
| 19 | 3129-3225 | অ্যাপে বাতাসের মান | Kitchen | Phone with an AQI gauge (no brand), needle to "অস্বাস্থ্যকর"; mother |
| 20 | 3226-3360 | ময়লা/পাতা পোড়াবেন না | Old Dhaka lane | Old man lights a leaf pile, smoke, ✕ পোড়াবেন না, fire goes out |
| 21 | 3361-3472 | রোদ উঠলে কুয়াশা মিলিয়ে যায় | River at sunrise | Thick fog lifts as the sun rises; boats, birds |
| 22 | 3473-3709 | ধোঁয়া মেলায় না, জমে থাকে ফুসফুসে | Rooftop in grey smog | Rafi coughs, lungs icon with specks, camera rises into the smog; follow card from 120.4 s |

JR brand: corner watermark top-left (intro + one ident at ~50 %, short > 60 s), centre logo ~12 % / 7 %, JR logo on scene objects (bedroom poster, street stall, clinic, kiln board, traffic wall, classroom, gate, kitchen, park sign, river sign). One-word captions (`tools/jr_brand/subtitles_short.py`).
Cast (original, modern Dhaka winter clothes): Rafi, mother (sari), doctor (lab coat), dadu (panjabi + shawl), tea seller (lungi), worker (cap), jogger (track kit), girl (kameez, braids), teacher (kameez). New in roman.js: `mask` option (N95-style mask over nose and mouth).
Build: `build/` (copy into a 3D kit project's `web/` on top of the dhaka-bhumikompo build files; `audio_batash.py` at the project root; brand with `tools/jr_brand/brand_short.py ... 3710 120.4`).

## Self-check before delivery (schedule mode)
- 1 frame/s review of the first full render found: one-word captions sitting on faces (window, rooftop, rain, traffic, gate, window2, final), on the AQI board text and on the phone screen; labels cut at the frame edge (comment bubble, ৩০ গুণ সরু, ঠান্ডা ভারী বাতাস, বর্ষা/শীত, নির্মাণের ধুলো, জানালা বন্ধ, পোড়াবেন না); classroom board text too small and a teacher cut at the edge.
- Fix: cameras look lower so faces sit above the caption strip (y 920-1340), characters moved off-centre where needed, labels moved/resized, board redesigned (2.2 x 2.1 m, bigger text, "+৭ বছর" beside the bar), whole video re-rendered (v1 was never sent).
- Lesson for every 3D short: frame faces in the top half (face at ~30-42 % of the height) and keep labels at 14-45 %; a label's position is its card bottom, the box centre is y + 1.125 x scale.
