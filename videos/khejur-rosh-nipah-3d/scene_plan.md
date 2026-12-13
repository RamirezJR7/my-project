# khejur-rosh-nipah-3d: scene plan (3D Animation, 9:16, Bangla, 88.6 s = voice 85.6 s + 3 s follow-card outro)

Topic: "শীতের সকালে কাঁচা খেজুরের রস: এক চুমুকে নিপাহ?" Schedule mode 2026-12-11. Claude proposed 12 topics; the user said (via another session) "pick a good topic yourself (your own top pick is fine)", so Claude built its top pick #1.
Voice: Gemini TTS (`gemini-2.5-flash-preview-tts`), voice **Charon**. The user asked for a Gemini voice called "Bodi"; the `gemini-2.5-flash-preview-tts` model used here has no voice with that name (Bodi is in `gemini-3.8-flash-tts`, now the default per v2.58), so Claude used Charon. ElevenLabs had only 419 characters left.
Every scene is in its own place or a clearly changed setting, and the time of day follows the story.

| # | Frames | Line | Place / light | What we see |
|---|---|---|---|---|
| 1 | 0-262 | শীতের সকালে এক গ্লাস... প্রাণঘাতী | Village courtyard, foggy winter morning | Glass of sap close-up → Karim (white panjabi + shawl) holding it, seller with pots; labels মিষ্টি / ঠান্ডা / প্রাণঘাতী? |
| 2 | 263-392 | নিপাহ ভাইরাস | Lab bench, night-blue "explain" light | Big glass of sap; virus particles pop in; label |
| 3 | 393-519 | বিকেলে গাছি... হাঁড়ি | Date-palm grove, golden afternoon | Gachhi (lungi, vest, gamchha) climbs with a rope loop and ties the clay pot under the shaved cut |
| 4 | 520-722 | সারা রাত... বাদুড় | Same palm, night (moon, stars) | Close-up: drops fall into the pot; a fruit bat flies in and lands on the pot |
| 5 | 723-789 | রাতের ক্যামেরায় | Neighbour palm, night | Camera trap strapped on a trunk, red REC light |
| 6 | 790-924 | চাটছে / প্রস্রাবও | Trap point of view, infrared green | Bat on the pot licking the sap stream, then urine drops; labels |
| 7 | 925-1053 | প্রাকৃতিক বাহক | Big banyan tree, moonlit night | Fruit bats hanging upside down, virus dots, one bat flies past |
| 8 | 1054-1180 | সকালে সেই রস কাঁচা খেলে | Bazaar sap stall, morning | Seller, Rafi drinks a glass, Karim with a glass; label কাঁচা রস; a virus pops at the glass |
| 9 | 1181-1296 | জ্বর, মাথাব্যথা, মস্তিষ্কে প্রদাহ | Tin room, lantern night | Rafi with a thermometer, holding his head; 3 labels |
| 10 | 1297-1434 | রোগীর সেবা... পরিবারের মানুষও | Hospital isolation room, day | Patient under blanket, mother caring, nurse; virus dots drift from bed to mother; label মানুষ থেকে মানুষে |
| 11 | 1435-1683 | ২০০১ থেকে ৩৪৮ জন; ১০ জনে ৭ | Health office at dusk | Board counts ০ → ৩৪৮ ("সূত্র: IEDCR"); 10-person card, 7 turn grey |
| 12 | 1684-1805 | টিকা নেই, ওষুধও নেই | Pharmacy, day | Two labelled empty slots get red ✕; pharmacist shrugs |
| 13 | 1806-1927 | আপনি কি এ বছর কাঁচা রস খেয়েছেন? কমেন্টে বলুন | Roadside tea stall, evening | Customer with "?", comment icon + label (question in the middle, per PERFORMANCE lessons) |
| 14 | 1928-2018 | উপায়? রস ফুটিয়ে খান | Village kitchen, clay stove, morning | Mother stirs boiling sap, steam; label ফুটিয়ে খান ✓ |
| 15 | 2019-2160 | বাঁশের বানা... বাদুড় কম | Date-palm grove, dusk | Pot covered by a bamboo skirt; a bat comes, bounces off and leaves |
| 16 | 2161-2315 | বাদুড়ে খাওয়া ফল না; ধুয়ে, খোসা ছাড়িয়ে | Mango tree + tubewell, day | Bitten mango and guava on the ground with ✕; girl washes fruit at the tubewell |
| 17 | 2316-2440 | ডিসেম্বর থেকে এপ্রিল | Bazaar stall, afternoon | Wall calendar "রসের মৌসুম" with Dec-Apr marked |
| 18 | 2441-2656 | ফোটালে মিষ্টি কমে না, কমে শুধু ভয় | Courtyard at sunrise | Family with steaming bowls of boiled sap; label "ভয়" shrinks away; follow card |

JR brand: corner watermark top-left (intro at 0:00 + one ident at ~0:44, because the short is over 60 s), centre logo ~12 % / 7 %, JR logo on 4 objects (courtyard hut, sap stall, pharmacy wall, tea stall). One-word captions. No real people, no brand logos.
Build: `build/` (copy into a 3D kit project's `web/`; `audio_khejur.py` at the project root; brand with `tools/jr_brand/brand_short.py`).

## v2 (2026-12-11, user asked for a fully fixed video)
- Night camera (0:26-0:31): pulled the camera back so the bat sits on the pot's rim in full view; labels above it, timed to their words (চাটছে 0:27.7, প্রস্রাবও 0:29.6).
- Statistics (0:48-0:56): the board moved to the left wall, holding on ৩৪৮; then a quick pan to the 10-person card on the right, so the card no longer covers the numbers. A pinboard, clock, poster and water filter fill the wall.
- Calendar (1:17): the header itself now reads "রসের মৌসুম = নিপাহর মৌসুম" in large text (the small floating label is gone), with a wider camera.
- Also fixed: glass in Karim's hand at the hook, the cut-off "প্রাণঘাতী?" label, a grey "paper" on the palm trunks (shaved face removed), labels on captions/signs/faces (banyan, sick room, ward, tea stall, kitchen, bamboo skirt), Tania's face cut at the edge, every label and SFX moved to its spoken word, audio limiter at -3 dBFS (v1's AAC encode reached a true peak of +1.7 dBTP; v2 is -3.8 dBTP, -15.2 LUFS).
