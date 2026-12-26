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
| `tex/` | empty; `textures.py` fills it |

## Run
```bash
cd $WORK && python3 <repo>/categories/documentary/desk3d/textures.py          # textures
WORK=$WORK python3 <repo>/categories/documentary/desk3d/render.py still 800 450 10 1.8 6.4 10.4 type
```
`render.py` lists the other modes (`path` = quick look at the camera move, `film` = final frames).

## Change for a new story
- `textures.py`: photos, page text, phone text, ring position.
- `world.py`: `CAM` (time, camera, target), `state(t)` (lights, screen, ring), `drop(t)` (falling print), object positions `TX EX PX`.
- Grain, vignette, Bangla key lines, JR logo and sound are added afterwards in 2D.
