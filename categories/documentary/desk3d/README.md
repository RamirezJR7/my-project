# desk3d: photoreal documentary world (Blender, code only)

One night desk that a single camera travels over. Everything is modelled in code; no downloaded 3D models.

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
for k in 0 1 2 3; do python3 $R/render.py film $k 4 & done; wait       # ~7 s a frame on 4 cores; resumes after a stop
python3 $R/audio.py 80.6 && python3 $R/post.py fr2 0 1766 body.mp4     # then add the JR cards (tools/jr_brand/anim_cards.py)
```
Check stills of every beat **with** `post.py` (text can leave the frame or hit the logo), then the path sheet, then start `film`.

## Change for a new story
- `world.py`: `EV` (beat times), `CAM` (time, camera, target), `state(t)` (lights, screens), `drop(t)` (falling prints), `PL` (where the Bangla lines lie), positions `TX EX PG DX CX MX PX`.
- `pages.py`: page text, ring, phone. Use the document's own words near the hero line.
- `post.py`: `TX` (lines and times), counter, end lines. `audio.py`: chords and effect times.
