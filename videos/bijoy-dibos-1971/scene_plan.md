# bijoy-dibos-1971: scene plan (3D Animation, 9:16, Bangla, 87.9 s = voice 84.6 s + 3.3 s follow-card outro)

Topic: "১৬ ডিসেম্বর ১৯৭১: রেসকোর্সের সেই বিকেল" (topic #4 of the 2026-12-15 proposal list). The user asked for it to be ready by 16 December.
Voice: Gemini `gemini-3.8-flash-tts`, Charon, full user style, `--chunk paragraph` (4 requests). Book-style Bangla.
Facts: no exact clock time (the document says 1631 IST; local time differs), no death toll (disputed), no political names; the POW figure is given as "প্রায়" (sources 90-95 thousand). Characters are generic and fictional; the signing is shown as a close-up of the paper and pen only.

| # | Frames | Line | Place / light | What we see |
|---|---|---|---|---|
| 1 | 0-136 | ৫৫ বছর আগে, ১৬ ডিসেম্বর ১৯৭১ | Room, warm 1971 light | Wall calendar "ডিসেম্বর ১৬ ১৯৭১" |
| 2 | 137-450 | রেসকোর্সে কী হয়েছিল? হ্যাঁ, নাকি না? | Race course, golden afternoon | Aerial over the field and crowd → table; boy wondering; comment bubble |
| 3 | 451-575 | নয় মাস ধরে যুদ্ধ; গ্রামে গ্রামে | Village at dusk | Three freedom fighters (one woman) walk the field path; label নয় মাস |
| 4 | 576-622 | নদীতে | River at dusk | Fighter poles a country boat |
| 5 | 623-712 | জঙ্গলে | Forest, moonlit night | Two fighters among trees |
| 6 | 713-950 | যৌথ বাহিনী | Camp at dawn (tents, crates, 1971 flag) | Mukti Bahini fighter and allied soldier shake hands; label |
| 7 | 951-1160 | ১৩ ডিসেম্বর, তিন দিক থেকে ঢাকা | Map landscape | Arrows from three sides converge on the Dhaka cluster |
| 8 | 1161-1262 | একটা সাধারণ টেবিল | Race course | Table rises into place, two generic uniformed figures |
| 9 | 1263-1326 | হাজার হাজার মানুষ | Race course, crane up | Crowd around the table |
| 10 | 1327-1460 | দলিলে সই | Table close-up | "INSTRUMENT OF SURRENDER" paper, pen signs |
| 11 | 1461-1595 | প্রায় ৯৩ হাজার যুদ্ধবন্দি | Race course, late golden | Board counts to ৯৩,০০০ (প্রায়) |
| 12 | 1596-1785 | বিজয় এল | Old Dhaka lane, dusk | Crowd cheering with 1971 flags; label বিজয়! |
| 13 | 1786-1880 | আজ সোহরাওয়ার্দী উদ্যান | Today's park, day | Glass tower, flags, a family |
| 14 | 1881-2075 | ৩১ বার তোপধ্বনি | Parade ground at sunrise | Four cannons fire, board counts ১ → ৩১ |
| 15 | 2076-2180 | জাতীয় স্মৃতিসৌধে ফুল | Savar memorial, morning | Seven triangular planes, wreaths, family walking with flowers |
| 16 | 2181-2636 | একটা টেবিলে, একটা কলমে... নয় মাস, অসংখ্য মানুষের ত্যাগ | Table close-up → crane up | Signed paper and pen, pull up over the cheering crowd; label নয় মাস; follow card from 84.7 s |

JR brand: corner watermark (intro + ident at 50 %), centre logo, JR logo on race-course, camp and park signs. One-word captions. Faces kept above the caption strip.

## v2 (2026-12-16) — user: "kharap kore dile" + noise at cuts
- v1 timing was wrong: pause-based `timing.py` ignored paragraph breaks, so paragraphs 1-3 ran one phrase late (pictures/captions 2-6 s behind the voice). v2: aligned per paragraph (now `timing.py --lines`), `phrases.json` updated, `build/remap.js` maps new frames → old story frames (anchors in `build/remap_shots.json`), SFX/music cues in `audio_bijoy.py` mapped the same way.
- Gemini end-of-clip buzz removed (`tools/gemini_clean_voice.py`), 10 ms fades.
