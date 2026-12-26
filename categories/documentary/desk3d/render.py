"""Render the desk world (world.py) with Cycles.
  WORK=<dir> python3 render.py still 800 450 10 6.4 10.4 type reveal   # stills: times in seconds, or a named hold
  WORK=<dir> python3 render.py path  <k> <n> <f0> <f1>                 # 320x180 look at the whole camera move (qk/)
  WORK=<dir> python3 render.py film  <k> <n> <f0> <f1>                 # 1280x720 frames with motion blur (fr/)
path/film: start n processes, k = 0..n-1 (one CPU thread each). Frames that exist are skipped, so a stopped render resumes."""
import os, sys
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/world.py').read())

def page(name):   # what is typed on the sheet in the typewriter
    for n in PAP.t.nodes:
        if n.type == 'TEX_IMAGE' and 'typed' in n.image.name: n.image = img(A + f'tex/{name}.png')

def still(w, h, s, names):
    os.makedirs(A + 'out', exist_ok=True)
    for a in names:
        res(w, h, s)
        if a == 'type':        # typed line, ringed in red
            state(12); page('typed_ring'); KEY.energy = 0; TKEY.energy = 950; TRIM.energy = 130
            place(Vector((-.5, -2.05, 2.9)), Vector((.05, 1.0, 1.98)), None, .42)
        elif a == 'reveal':    # second portrait beside the phone
            state(12); KEY.energy = 0; mc.hide_render = False; AMB.energy = 70
            light('SPOT', 1150, .42, (7.6, 1.5, 4.2), (6.75, .3, 0), warm, 70, 1.); light('AREA', 30, 1.5, (5.2, 3.4, 3.4), (6.75, .3, 0), warm)
            place(Vector((7.55, -2.0, 2.55)), Vector((7.32, .36, .05)), None, .55)
        else:
            t = float(a); state(t); drop(t); p, q = cam(t); place(p, q, None, fst(t))
        go(A + f'out/s_{a}.png')

def film(quick, k, n, f0, f1):
    out = A + ('qk/' if quick else 'fr/'); os.makedirs(out, exist_ok=True); page('typed_blank')
    sc.render.threads_mode = 'FIXED'; sc.render.threads = 1; sc.frame_start = f0 - 1; sc.frame_end = f1
    for f in range(f0 - 2, f1 + 3):   # keyframes, so that motion blur sees the camera and the falling print
        t = f / FPS; p, q = cam(t); C.location = p; C.rotation_quaternion = (q - p).to_track_quat('-Z', 'Y'); drop(t)
        C.keyframe_insert('location', frame=f); C.keyframe_insert('rotation_quaternion', frame=f)
        turing.keyframe_insert('location', frame=f); turing.keyframe_insert('rotation_euler', frame=f)
    sc.render.use_motion_blur = not quick; sc.render.motion_blur_shutter = .5; cy.use_animated_seed = True; cy.denoising_quality = 'BALANCED'
    for f in range(f0, f1):
        o = out + f'{f:04d}.png'
        if f % n != k or os.path.exists(o): continue
        t = f / FPS; res(*((320, 180, 2) if quick else (1280, 720, 8))); sc.frame_set(f); state(t); p, q = cam(t)
        co.dof.focus_distance = (q - p).length; co.dof.aperture_fstop = fst(t); go(o)

m, a = sys.argv[1], sys.argv[2:]
if m == 'still': still(int(a[0]), int(a[1]), int(a[2]), a[3:])
else: film(m == 'path', *map(int, a[:4]))
