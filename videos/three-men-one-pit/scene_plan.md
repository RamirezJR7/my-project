# three-men-one-pit · "3 Men. 1 Pit. Who Gets Out?" (Stickman Motivation)

Status: `three-men-one-pit_v2.mp4` (3D), 2026-12-26; v1 was the flat 2D look, which the user found unrealistic ("onno vabe dao, topic thik ase"). 46 s, 1440x2560, 30 fps, 9:16. YouTube channel @AR_RAMIREZ7.
User's brief: idea no. 2 of the vidIQ list; no voice-over, all text English, heavy drums (approved for this video). Fictional story.

- **v2 look (3D, `build3d/`):** the same cast, story, text and sound, built and rendered in Blender Cycles: real light and shadow, rock, cloth, dust, rain. `shots3.py` renders one still plate per shot plus only the moving part of each frame; `film3.py` lays them together with text, logo and card. `build/pit_film.py` is still needed for those.
- v1 look: the boxing cast's family, improved on the user's request (`build/pitmen.py`): light and shade on the limbs, fists, real shoes and socks, folds; Talent = gold no. 1 shirt, Motivation = red headband + blue vest, Discipline = green scarf, torn grey shirt, stone.
- World: one painted pit (`build/pit.py`, 5600 units deep) with exactly 100 ledges in a zigzag on the back wall; every shot is a camera in that world. Ledge n = day n.
- Sound: score in code; chisel, rock, gravel, landing, rain, laughs are real recordings (vidIQ library, not in the repo). The drums step back for every blow; the long fall has only wind.
- Changed from the approved plan: "MOTIVATION LEFT" became "MOTIVATION QUIT" (he is still in the pit), Talent's jump gets a "NOPE."

| Time | Text | Scene |
|---|---|---|
| 0.0 | 3 MEN. 1 PIT. | Straight down into the hole |
| 3.0 | WHO GETS OUT? | The three, names one by one |
| 5.5 | DAY 1. "EASY." NOPE. | Talent's giant jump, lands on his back |
| 8.5 | "LET'S GOOO!" NOPE. | Motivation runs up the wall, slides down |
| 11.0 | ONE STEP. | Discipline cuts one ledge |
| 13.0 | "ONE STEP? HAHA!" | The two laugh |
| 15.0 | "TOMORROW." / "NOT IN THE MOOD." / ONE MORE STEP. DAY 2 ... 46 | Three stripes |
| 20.5 | DAY 47. | Storm, the ledge breaks, the long fall |
| 23.5 | HE FELL. "TOLD YOU. HAHA!" | In the mud |
| 25.5 | DAY 48. HE CUT IT AGAIN. | The hand takes the stone again |
| 28.0 | DAY 56 ... DAY 100 | The climb, one shot per second, a new sky each time |
| 33.0 | | He steps out into the sun |
| 35.5 | TALENT WAITED. MOTIVATION QUIT. DISCIPLINE CLIMBED. | One man per beat |
| 38.5 | THE STEPS ARE STILL THERE. YOUR TURN. | The whole pit; Talent takes the first step |
| 42.0 | Which one are you? | Follow card |

```
export BRAND=<dir> PLATES=<dir>; Q="Which one|are you?" bash ../then-the-bell-rang/build/brand_en.sh
python3 build/pit_film.py stills <dir> 0.5 7.5 ...  |  render <seg.mp4> <a> <b>   (1380 frames, 4 parts at once)
python3 build/pit_sound.py <sfx dir> <out.wav>
```

## v2 (3D)

```
pip install bpy                      # Blender as a Python module
python build3d/shots3.py <shots> render s01,s02,... 2     # resumable; two at a time on 4 cores, about 5 hours in all
SHOTS=<shots> BRAND=<dir> PLATES=<dir> python3 build3d/film3.py render part.mp4 0 1380
```
Sound is `build/pit_sound.py`, unchanged.
