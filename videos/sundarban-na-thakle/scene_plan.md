# sundarban-na-thakle: scene plan (3D Animation, 9:16, Bangla, 118.8 s = voice 115.6 s + 3.2 s follow-card outro)

Topic approved by the user (schedule mode, 2026-12-08): "কী হবে যদি সুন্দরবন না থাকে?". Voice: uploaded by the user (2026-12-09, 115.6 s wav; ElevenLabs had only 419 characters left). Timing: `timing.py` pause-based (no whisper).
Every scene in its own place or a clearly changed setting; time of day follows the story. Frames (30 fps): 1 dawn 0-151 · 2 village 152-412 · 3 office 413-526 · 4 shelter 527-683 · 5 station 684-915 · 6 edge 916-1086 · 7 roots 1087-1326 · 8 lab 1327-1558 · 9 gauge 1559-1724 · 10 class 1725-1993 · 11 nocoast 1994-2375 · 12 creek 2376-2643 · 13 launch 2644-2773 · 14 storms 2774-3005 · 15 regrow 3006-3233 · 16 sunset 3234-3563.

| # | Line | Place / light | What we see |
|---|---|---|---|
| 1 | কী হবে যদি... হারিয়ে যায়? | Sundarbans river mouth, dawn | Crane over mangroves, a deer at the bank; white flash, the forest is gone: bare mud, "?" |
| 2 | ২০০৭, ১৫ নভেম্বর, সিডর | Coastal village, stormy night | Palms bend, rain, signal flag pole, calendar "১৫ নভেম্বর ২০০৭", label "সিডর · ঘণ্টায় ২০০+ কিমি" |
| 3 | সুন্দরবনের ওপর দিয়ে | Weather office, night-blue explain | Map table: cyclone spiral moves from the Bay onto the green forest |
| 4 | সাড়ে তিন হাজারের বেশি | Cyclone shelter yard at grey morning after | Families sit outside a shelter, candles on a wall; counter "৩,৪০০+" (no graphic images) |
| 5 | পরিবেশবিদরা বলেন... কেন? | Forest office / field station, day | Environmentalist (original character) points at the forest; "?" bubble |
| 6 | ঢেউ ধাক্কা খায় লাখ লাখ গাছে | Forest edge in a storm, grey day | Side view: a big wave runs into the mangrove wall and breaks up |
| 7 | শ্বাসমূল, শিকড়, ডাল = জালের দেয়াল | Low-tide mud, close-up, day | Pneumatophores, stilt roots, crabs, mudskipper; labels "শ্বাসমূল", "শিকড়" |
| 8 | ১০০ মিটার → ঢেউ ⅔ পর্যন্ত কম | Wave-tank lab, day | Scientist; wave height bar shrinks behind a model mangrove strip; "১০০ মিটার", "২/৩ পর্যন্ত কম" |
| 9 | প্রতি কিমি ৫-৫০ সেমি | River bank with a tide gauge post, dusk | Water level marks fall on the post; "প্রতি কিমি: ৫-৫০ সেমি" |
| 10 | ৬,০০০ বর্গকিমি, সবচেয়ে বড় ম্যানগ্রোভ | Classroom with a big Bangladesh map, day | Teacher, pupils; the Sundarbans on the map lights green; "~৬,০০০ বর্গকিমি" |
| 11 | এবার ভাবো, দেয়ালটা নেই | Same coast without forest, golden drama light | Wave rolls straight to village signs খুলনা / বাগেরহাট / সাতক্ষীরা; houses, paddy, pond under salt water |
| 12 | ১২৫ বাঘ, হরিণ, কুমির | Deep forest creek, afternoon | Tiger, deer, crocodile; label "বাঘ: ১২৫ (২০২৪)"; then they look around lost |
| 13 | তুমি কি সুন্দরবনে গেছ? | Tourist launch on a wide river, sunny | Family waves from the deck; label "কমেন্টে লেখো" |
| 14 | আইলা, আম্পান, রিমাল | Forest edge, three storms (night, dusk, rain) | Three storm cards hit the forest one by one; trees bend and stay |
| 15 | ভেঙে পড়ে, আবার সবুজ | Same patch, broken → green, morning | Time-lapse: snapped trunks, then saplings and leaves come back |
| 16 | আমরা কি সুন্দরবন ছাড়া বাঁচব? | Embankment at sunset | A girl plants a mangrove sapling; camera rises over the forest; follow card |

JR brand: corner watermark top-left (TV intro at start, one ident at ~50 %), centre logo ~12 % 7 %, JR logo on 2-4 objects (office notice, launch flag, classroom wall). One-word captions. No real people, no brand logos.
Facts and sources: see the result report.

Build: `build/` (copy into a 3D kit project's `web/`; `audio_sundarban.py` → `audio.py` at the project root). `web/bdmap.js` (Bangladesh/India/Myanmar outlines) is generated from `world-atlas@2.0.2` countries-10m with `topojson-client` (not committed, 100 KB).
