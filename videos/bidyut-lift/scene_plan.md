# bidyut-lift: scene plan (script v2, voice v3)

9:16, 30 fps, 2262 frames (75.4 s). Voice: one continuous Gemini take, 74.02 s. Frame ranges = `build/web/story.js` SHOTS.

| Frames | Set | What happens |
|---|---|---|
| 0-158 | lift | Rafi shocked in the dark lift, phone 4%. Headline "লিফটে আটকা, দেশ অন্ধকার!" |
| 159-360 | cut | Building cut open: stuck car, camera cranes up to the mother on the 8th floor, knee pain |
| 361-397 | panel | Finger presses the alarm |
| 398-431 | lobby | Empty lobby, alarm flashing |
| 432-655 | lift / cut | Last call: "বাবা, তুই কোথায়?", line cut |
| 656-822 | city | City blocks, then street lamps go out |
| 823-863 | tap | Tap runs dry |
| 864-911 | towers | Mobile tower lights go out |
| 912-1111 | map | 4 Oct 2022: 13 crore people, about 7 hours (north-west stays lit) |
| 1112-1168 | lift | Phone dies |
| 1169-1311 | door | Pulls the doors, then stops |
| 1312-1415 | cut | Lift car jerks: "দরজা টানবেন না" |
| 1416-1500 | lift | Waits in the dark, clock turning |
| 1501-1726 | door | Golden light in the gap, mother's voice |
| 1727-1864 | stairs | Mother walks down from 8 to 3 with the hurricane lamp |
| 1865-1911 | city | Power returns |
| 1912-1986 | landing | Hug |
| 1987-2124 | city | One lamp lights a dark city |
| 2125-2261 | landing | "মাকে ফোন করুন", follow card |

## Notes for v2 (user, 2026-12-23; not now)

Sound effects the user disliked; make them realistic or use a different sound (`build/audio.py`):

- 26 s (frames 771-816, street lamps going out): 16 fast synthetic `tick()` sounds
- 40 s (frames 1184-1254, pulling the lift doors): synthetic `scrape()` + `creak()`
