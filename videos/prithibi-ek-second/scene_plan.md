# prithibi-ek-second: scene plan

3D Animation short, 9:16, 30 fps, 2213 frames (73.8 s). Voice: the user's own file (72.4 s), script given by the user, used word for word. Frame ranges = `build/web/story.js` SHOTS.

| Frames | Set | What happens |
|---|---|---|
| 0-289 | fly | Rafi flies over Dhaka with rickshaw, stool, kettle, tea. Headline "১ সেকেন্ড থামলে?"; "কেউ ধাক্কা দেয়নি", "ধরা গেল না!" |
| 290-386 | planet | Rafi rides on the spinning Earth |
| 387-543 | globe | Dhaka pin turns with the globe, gauge climbs to ১৫০০ কিমি/ঘণ্টা |
| 544-654 | roof | Calm roof: nobody feels it |
| 655-885 | lane | Tea stall at noon; tea leaves the glass; the ground stops, Rafi does not |
| 886-971 | bus | Bus brakes, passengers lean forward |
| 972-1034 | cmp | Bus ৬০ কিমি vs ground ১৫০০ কিমি: about 25 times |
| 1035-1157 | lane | Tea, table, rickshaw, people all fly east |
| 1158-1322 | roof / village | The air does not stop: storm takes the roofs |
| 1323-1446 | sea | The sea rises and hits the coast |
| 1447-1679 | globe | Nobody is thrown into space: gravity stays; one second later Earth turns again |
| 1680-1738 | lane | Wrecked tea stall |
| 1739-2011 | obs | Scientist: no reason to stop; day grows about 2 ms per 100 years |
| 2012-2212 | bus | Evening bus: Rafi holds the strap and thinks of Earth. Follow card from 70.7 s |

Facts: Dhaka 23.8° N → 40,075 km x cos(23.8°) / 23.93 h ≈ 1,530 km/h. Day length grows about 1.7-2 ms per century. Land shapes: Natural Earth 110m (npm `world-atlas`, public domain).

Sound: real recordings from the vidIQ sound library (not in the repo; `build/audio.py` lists each clip and time), music bed made in code.
Subtitle: `build/subs_bold.py` redraws the words in Bold after `tools/jr_brand/subtitles_short.py`.
