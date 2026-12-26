# desk3d: photoreal documentary world (Blender, code only)

One night desk that a single camera travels over. The first film is modelled in code only. From v3 on the wood, books, cup, watch, glasses, camera and chess set are scanned real things (Poly Haven, CC0).

## Setup
```bash
python3.13 -m venv bv && bv/bin/pip install bpy numpy scipy pillow fonttools brotli
```
Make a working folder (`WORK`, outside the repo) with:

| Folder | What |
|---|---|
| `src/` | photos: `turing.jpg`, `mc_wide.jpg`, `dhall.jpg` (Wikimedia Commons; check the licence on each file page) |
| `fonts/` | TTF: `elite` (Special Elite), `garamond`, `garamondb` (EB Garamond), `bnsansb` + `bnsansb_l` (Noto Sans Bengali 700, Bengali + Latin subset), `plexb` (IBM Plex Sans). From npm `@fontsource/*`, woff2 → ttf with fontTools |
| `maps/` | CC0 maps from npm `@pmndrs/assets`: `hdri_apartment.exr`, `normals_0014.webp`, `normals_0015.webp` |
| `tex/`, `t2/` | empty; `textures.py` and `pages.py` fill them |
| `sfx/`, `sfx2/` | recorded sounds from vidIQ sound effect search (free; `curl -L`). Never commit them |

## Run (the "who invented AI" film, 73.6 s + follow card)
```bash
R=<repo>/categories/documentary/desk3d; export WORK=$PWD
python3 $R/textures.py turing essay phone typed mccarthy dhall && python3 $R/pages.py essay2 ering typed2 page2 dh2 phone2
python3 $R/render.py proj                                   # after every camera change; post.py and film need it
python3 $R/render.py still 640 360 6 7.5 13.5 27 34 && python3 $R/post.py sf 0 0 png 7.5 13.5 27 34   # out/p_*.png
for k in 0 1 2 3; do python3 $R/render.py path $k 4 4 & done; wait     # ~70 s: the whole camera move
python3 $R/holds.py 6.5-9.2 12.95-14.2 30.35-30.95 31.95-35 36.95-41 42.3-49.7 51.5-55.8 57.7-62 66.3-73.6   # still holds: render 1 frame in 4
for k in 0 1 2 3; do python3 $R/render.py film $k 4 & done; wait       # ~7 s a frame on 4 cores; resumes after a stop
for k in 0 1 2 3; do python3 $R/fill.py $k 4 & done; wait              # the frames between, moved with the real camera -> all/
python3 $R/audio.py 80.6 && python3 $R/post.py all 0 1766 body.mp4     # then add the JR cards (tools/jr_brand/anim_cards.py)
```
The first film took ~2.8 h on 4 cores (1250 of 1766 frames rendered). A background job stops after 2 h: start `film` again, it goes on from the frames on disk.

Check stills of every beat **with** `post.py` (text can leave the frame or hit the logo), then the path sheet, then start `film`.

## Standard from v3 on: 60 fps and scanned real things
```bash
ASSETS=$WORK/ph/a python3 $R/get_assets.py                             # models, wood, light maps (hosts: api.polyhaven.com, dl.polyhaven.org)
```
- `props.py` (exec inside the world): `place(asset, name pattern, (x,y,z), turn, pre-turn)` puts a scanned thing on the desk; `pbr()` makes scanned wood. 1 unit = 10 cm, so everything has its real size.
- 60 fps: a path-traced frame takes about a minute, so only ~15% of the frames are rendered and the rest are rebuilt from them in true 3D:
  `render60.py proj` → `keyframes.py` (which frames, from the event times of this film; many where things move, few where only the camera glides) → `render60.py geo` (distance per pixel) + `render60.py key` (the good frames, 1600x900, 9 samples) → `warp60.py` (moves every pixel with the real camera, mixes the two nearest frames, adds motion blur) → post.
- Checked against really rendered frames (640x360): mean difference about 2-4 of 255, part of it is the added motion blur. Glass needs closer key frames (every 5-12) and its own alignment step (`glassfix`).

## Change for a new story
- `world.py`: `EV` (beat times), `CAM` (time, camera, target), `state(t)` (lights, screens), `drop(t)` (falling prints), `PL` (where the Bangla lines lie), positions `TX EX PG DX CX MX PX`.
- `pages.py`: page text, ring, phone. Use the document's own words near the hero line.
- `post.py`: `TX` (lines and times), counter, end lines. `audio.py`: chords and effect times.
