# mosha-na-thakle: scene plan (3D Animation, 9:16, Bangla, 83.5 s = voice 80.5 s + 3 s follow-card outro)

Topic approved by the user (schedule mode, 2026-12-05): "কী হবে যদি পৃথিবীর সব মশা হারিয়ে যায়?". Voice: Gemini TTS (`gemini-2.5-flash-preview-tts`, voice Charon), because ElevenLabs had only 419 characters left.
Every scene in its own place; time of day follows the story.

| # | Frames | Line | Place / light | What we see |
|---|---|---|---|---|
| 1 | 0-175 | ডেঙ্গুতে ৫৩৩ জন | Dhaka hospital dengue ward, night | Beds under mosquito nets, nurse + doctor, wall board counts ০ → ৫৩৩ ("৩০ নভেম্বর পর্যন্ত"), one mosquito buzzing |
| 2 | 176-358 | একদিন সকালে... কী হবে? | Dhaka flat bedroom, morning sun | Rashed (vest + lungi) wakes and stretches, looks around, label "মশা: ০", "?" |
| 3 | 359-508 | ডেঙ্গু, ম্যালেরিয়া, চিকুনগুনিয়া... উধাও | Clinic street, day | Three disease posters get a red ✕ on each word, then fall; doctor and nurse cheer |
| 4 | 509-680 | ম্যালেরিয়ায় ৬,১০,০০০ (২০২৪) | Globe in space, night-blue explain light | Africa fills with red dots, counter to ৬,১০,০০০ |
| 5 | 681-778 | মশারি, কয়েল লাগবে না | Village tin room, lantern night | Mother folds the net away, coil gets ✕ |
| 6 | 779-972 | ৩,৭০০+ প্রজাতি, সবাই কামড়ায় না | Natural-history museum hall, day | Wall of 28 specimen frames, scientists |
| 7 | 973-1148 | মেয়ে মশা রক্ত → ডিম; ছেলে মশা ফুলের রস | Flower garden, dusk | Female mosquito fills with red, drop → eggs card; male (feathery antennae) on a flower |
| 8 | 1149-1280 | লার্ভা, মাছ, ফড়িংয়ের বাচ্চা | Village pond, day | Under-water inset: larvae, a fish and a dragonfly nymph; fish jumps, dragonfly flies |
| 9 | 1281-1592 | তুন্দ্রা, মশার মেঘ, এক বিজ্ঞানীর হিসাব | Arctic tundra, bright summer day | Swarm cloud, researcher, birds; half the birds fly off ("অর্ধেকের বেশি কম?") |
| 10 | 1593-1712 | অন্য বিজ্ঞানীরা: অন্য পোকা | Tundra lake camp, evening | Researcher with binoculars, birds eat midges |
| 11 | 1713-1815 | অর্কিডের পরাগ | Forest bog, dusk | Mosquito lands on a bog orchid, pollen on its head |
| 12 | 1816-2085 | নেচার পত্রিকা... অন্য পোকা | Library, evening lamp | Journal "নেচার · ২০১০", jar where the mosquito turns into midges |
| 13 | 2086-2236 | সব মশা না, কয়েকটা প্রজাতি | Research lab, day | Cages এডিস / অ্যানোফিলিস / কিউলেক্স / অন্যান্য; ✕ on "সব মশা মারা?", target rings on two cages |
| 14 | 2237-2505 | এক কাপ পানি | Dhaka balcony, afternoon | Girl waters plants, camera finds a forgotten cup with larvae: "জমা পানি = মশার বাসা"; follow card in the outro |

JR brand: corner watermark top-left whole video (v3: ring inside the frame, `JR_WM_TOP=80`; v2: TV-style intro at 0:00 + one ident at 0:41.8 via `tools/jr_brand/brand_short.py frames frames_final_v2 2506 80.3`; v1 used `build/brand.py`, still logo only), centre logo ~12 % 7 %, JR logo on 4 objects (ward notice, clinic wall, museum wall, lab wall, balcony wall). One-word captions. No real people, no brand logos.
Build: `build/` (copy into a 3D kit project's `web/`; `audio_mosha.py`, `brand.py` at the project root).
