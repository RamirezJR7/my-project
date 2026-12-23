# baba-261 · "বাবা কেন ২৬১ দিন হেঁটেছিলেন?" (Stickman Motivation, style test)

Status: `baba-261_v1.mp4` built 2026-12-23 with the user's own voice (one voice for all lines, only the pauses between lines are longer). 64 s, 1440x2560, 30 fps. Build: `build/film.py` (scenes, needs `$BRAND` from `tools/jr_brand` + `build/pill.py`), `build/film_sound.py` (mix; real recorded effects from the vidIQ sound library, not in the repo).
User feedback: no hunched back. Every pose keeps a straight spine (`back` <= .15); the fallen pose is one knee down, hand on the other knee.

- 9:16, 30 fps, 64 s, one story. Look comes from the prompt of the user's friend, for this video only:
  no face, thin dark-outlined stickmen, painterly backgrounds, bloom, vignette, grain, small ALL-CAPS subtitle near the speaker's head.
  Different from the category README (eyes, 10-12 s mini stories, large subtitle). README/skill are not changed until the user asks.
- Palettes: race + rain = cold navy; flashback = warm brown-beige with golden bulb.
- Voice: uploaded by the user.
- Music: soft piano/pad at -30 LUFS. JR: corner logo with intro, centre logo 7 %, follow pill at half time, follow card on the last line.

| # | Line (subtitle) | Scene and motion | Palette | Sound |
|---|---|---|---|---|
| 1 | LAST LAP. AND I'M ON THE GROUND. | Frame 0: son on his knees in the rain, bike 261 on the road, front wheel still turning | navy | rain, wheel ticking |
| 2 | EVERYONE WENT PAST ME. | Low camera, rivals rush past, spray, red tail lights go away | navy | whoosh x3 |
| 3 | AS A CHILD, I USED TO STARE AT ONE BICYCLE. | Match cut wheel to wheel: child with both hands on the shop window | warm | soft bell |
| 4 | FATHER ONLY ASKED THE PRICE. | Father behind him, looks at the price tag, turns away, hand on the child's shoulder | warm | music starts |
| 5 | HE STOPPED TAKING THE BUS. | Morning bus stop: the bus leaves, father walks out of frame | warm | bus |
| 6 | IN SUN, IN RAIN, AT NIGHT, HE WALKED. | One walk cycle, background changes three times | warm to navy | steps |
| 7 | MOTHER DREW ONE LINE ON THE WALL. | Home, bulb, tally marks fill the wall, father comes in with his lunch box | warm | chalk |
| 8 | AFTER 261 DAYS, THE BICYCLE CAME HOME. | Father wheels the bike through the door, child jumps | warm | chime |
| 9 | I FELL ON THE VERY FIRST DAY. | Yard: father runs behind holding the saddle, lets go, child falls | warm | thud |
| 10 | FALLING IS NOT LOSING. NOT GETTING UP IS. (father) | Father crouches beside him, does not touch him, open hand | warm | music drops |
| 11 | THAT IS WHY MY NUMBER IS 261. | Close up of the plate, tally marks dissolve into the number | warm to navy | rain returns |
| 12 | I GOT UP. | Son stands, lifts the bike, sprints out of the saddle, passes the rival under the lamps | navy | music rises |
| 13 | THE FIRST PERSON I SAW WAS MY FATHER. | Finish line, arms up, behind the tape father and mother in the rain | navy + gold | crowd, thunder |
| 14 | COME. TODAY WE WALK HOME TOGETHER. (father) | The two walk home with the bike and the medal, camera slowly pulls back, follow card | navy + warm lamp | piano ends |

Comment question on the follow card: আপনার জন্য সবচেয়ে বেশি কষ্ট কে করেছেন?

Code: `build/rig.py` (characters, bike, lighting), `build/scenes.py` (key frames), `build/clip.py` (motion test), `build/sound.py` (rain, tyres, music, voice mix). Needs `skia-python`, `scipy` and `libegl1`.
