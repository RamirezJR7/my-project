# then-the-bell-rang · "They laughed. Then the bell rang." (Stickman Motivation)

Status: `then-the-bell-rang_v2.mp4` built 2026-12-24 (v1: same picture, but the user found the punch sounds not real). 64 s, 1440x2560, 30 fps, 9:16. YouTube channel @AR_RAMIREZ7.
User's brief: like `baba-261`, but no voice-over, all text English, people compare and laugh at the hero, then he shows his real game; more aggressive.
Approved for **this video only**: heavy drum score and loud punch sounds (the brand rule stays soft). Character sheet approved before the build.

- Look: `baba-261` rig (faceless, straight spines, painterly), 120 bpm grid: cuts, blows and words land on the beat. Big slam text (Inter Black, key word red).
- Sound: score made in code (`build/film_sound.py`); effects are real recordings from the free vidIQ sound library, not in the repo.
- Punches (v2): `punch()` = real heavy bag + real leather glove, short and dry, each blow a little different; the drums drop just before and while a blow lands. Not again: concrete hit, floor fall or bass boost as a punch, or a drum on the same beat.
- Brand: corner JR (intro + 3 idents), faint centre logo, follow pill at 29 s, English follow card (`build/brand_en.sh`).

| Time | Text | Scene |
|---|---|---|
| 0.0 | THEY LAUGHED AT HIM. | Small hero in front of the huge champion, the arena laughs |
| 3.0 | "GO HOME, KID." | Fans point and film him |
| 5.5 | "ONE HAND IS ENOUGH." | The champion puts one hand behind his back |
| 8.5 | ROUND 1. | One punch, the hero flies and lands |
| 12.5 | 1... 2... 3... THEY NEVER SAW THIS. | Spotlight, on one knee, heartbeat only |
| 16.5 | HE SLEPT. / HE RAN. | Split screen: champion in bed, hero running in the rain |
| 20.5 | HE PARTIED. / HE TRAINED. | Split screen: club, heavy bag |
| 24.5 | HE POSED. / HE BLED. | Split screen: photo studio, locker room with wrapped hands |
| 28.5 | DAY 1 ... DAY 1,000 | Rooftop shadow boxing, days race past |
| 32.5 | 8... 9... MY TURN. | He gets up, the crowd goes silent |
| 37.0 | MISS. x3 | The champion hits air three times |
| 41.25 | 4:00 AM. 1,000 DAYS. EVERY. SINGLE. LAUGH. | Five blows, one word each |
| 48.0 | | Uppercut, slow fall |
| 52.5 | WHO'S LAUGHING NOW? | The crowd stands up and cheers |
| 56.5 | LET THEM LAUGH. THEN SHOW THEM. | He helps the champion up |
| 60.0 | Who laughed at you? | Follow card |

```
export JR_YT=@AR_RAMIREZ7 BRAND=<scratch>/brand; bash build/brand_en.sh
python3 build/film.py stills <dir> 0 10 42 ...            # look first
python3 build/film.py render <seg.mp4> <frame_a> <frame_b> # 4 parts at once, 0-1920; about 7 min
python3 build/film_sound.py <sfx dir> <out.wav>
```
