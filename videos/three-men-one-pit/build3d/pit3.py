"""3D world and cast for "3 Men. 1 Pit." (Blender as a Python module: pip install bpy). Metres; the floor is z = 0; step k has its top at RISE * k, so step 100 is level with the rim."""
import bpy, math, random, os
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
R, RISE, DA, A0 = 3.1, .28, math.radians(5.6), math.radians(131); RIM = RISE * 100
sc = None
# ---- numpy gradient noise
_r = np.random.default_rng(5); _P = _r.permutation(256); _P = np.concatenate([_P, _P, _P]); _G = _r.normal(size=(256, 3)); _G /= np.linalg.norm(_G, axis=1)[:, None]
def nz(p, s=1.0, o=0.0):
    p = np.asarray(p, float) * s + o; i = np.floor(p).astype(int); f = p - i; u = f * f * f * (f * (f * 6 - 15) + 10); i &= 255; out = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                g = _G[_P[_P[_P[i[..., 0] + dx] + i[..., 1] + dy] + i[..., 2] + dz]]; w = (u[..., 0] if dx else 1 - u[..., 0]) * (u[..., 1] if dy else 1 - u[..., 1]) * (u[..., 2] if dz else 1 - u[..., 2])
                out = out + w * (g[..., 0] * (f[..., 0] - dx) + g[..., 1] * (f[..., 1] - dy) + g[..., 2] * (f[..., 2] - dz))
    return out * 1.5
def fbm(p, s, n, o=0.0): return sum(nz(p, s * 2 ** k, o + 7.1 * k) * .55 ** k for k in range(n))
def ridge(p, s, o=0.0): return 1 - 2 * np.abs(nz(p, s, o))
def wall_r(a, z):
    a, z = np.broadcast_arrays(np.asarray(a, float), np.asarray(z, float)); p = np.stack([np.cos(a) * 2.6, np.sin(a) * 2.6, z], -1); q = p + .35 * np.stack([nz(p, .6), nz(p, .6, 9), nz(p, .6, 17)], -1)
    c = M.get('niche'); return (0 if not c else c[2] * np.exp(-((((a - c[0] + np.pi) % (2 * np.pi)) - np.pi) / .34) ** 2 - ((z - c[1]) / .50) ** 2)) + R + .42 * nz(p, .35) + .24 * ridge(q, .8) - .12 + .13 * ridge(q, 2.0, 3) + .075 * nz(p, 4.5) + .045 * nz(p, 10) + .02 * nz(p, 23)
def floor_z(x, y): p = np.stack(np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float), 0.0), -1); return .06 * nz(p, .8) + .03 * nz(p, 2.6) + .013 * nz(p, 8) + .006 * nz(p, 20)
# ---- mesh helpers
def link(o): sc.collection.objects.link(o); return o
def sky(zen, hor, e, up=.35):
    n, l = sc.world.node_tree.nodes, sc.world.node_tree.links; b = next(x for x in n if x.type == 'BACKGROUND'); t = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeSeparateXYZ'); r_ = n.new('ShaderNodeValToRGB'); l.new(t.outputs['Generated'], x.inputs[0]); l.new(x.outputs['Z'], r_.inputs['Fac']); r_.color_ramp.elements[0].color = (*hor, 1); r_.color_ramp.elements[1].color = (*zen, 1); r_.color_ramp.elements[1].position = up; l.new(r_.outputs['Color'], b.inputs[0]); b.inputs[1].default_value = e
def mesh(name, v, f, mt, col=None, smooth=True):
    v = np.asarray(v, np.float32); f = np.asarray(f, np.int32); m = bpy.data.meshes.new(name); m.vertices.add(len(v)); m.vertices.foreach_set('co', v.ravel()); k = f.shape[1]; m.loops.add(f.size); m.loops.foreach_set('vertex_index', f.ravel()); m.polygons.add(len(f)); m.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype=np.int32))
    if smooth: m.polygons.foreach_set('use_smooth', np.ones(len(f), bool))
    m.update(calc_edges=True)
    if col is not None: at = m.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.concatenate([col, np.ones((len(col), 1))], 1).astype(np.float32).ravel())
    m.materials.append(mt); return link(bpy.data.objects.new(name, m))
def grid(nu, nv, wrap=False, base=0):
    i = np.arange(nu if wrap else nu - 1); j = np.arange(nv - 1); I, J = np.meshgrid(i, j); a = J * nu + I; b = J * nu + (I + 1) % nu; return (np.stack([a, b, b + nu, a + nu], -1).reshape(-1, 4)) + base
def mat(name, col=None, rough=.85, bump=0.0, bs=60, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = next(x for x in n if x.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .25
    if col is None: a = n.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; l.new(a.outputs['Color'], b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = (*col, 1)
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if bump: t = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = bs; x.inputs['Detail'].default_value = 3; l.new(t.outputs['Object'], x.inputs['Vector']); p = n.new('ShaderNodeBump'); p.inputs['Strength'].default_value = bump; p.inputs['Distance'].default_value = .02; l.new(x.outputs['Fac'], p.inputs['Height']); l.new(p.outputs['Normal'], b.inputs['Normal'])
    return m
def mixc(a, b, k): k = np.clip(k, 0, 1)[..., None]; return np.asarray(a) * (1 - k) + np.asarray(b) * k
def rockcol(p, wet=0.0): k = .5 + .9 * fbm(p, 1.1, 4); c = mixc((.075, .055, .042), (.26, .185, .13), k); c = mixc(c, (.30, .245, .19), (nz(p, 3.1, 40) - .18) * 2.2); c = mixc(c, (.13, .10, .085), (nz(p * np.array([1, 1, 3.5]), .7, 80) - .1) * 2); return c * (1 - .45 * wet)
M, STAT = {}, []
def start(wet=0.0):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; STAT.clear(); M.clear(); M['wet'] = wet
    M['rock'] = mat('rock', None, .92 - .4 * wet, .35, 14); M['skin'] = mat('skin', None, .75); M['cloth'] = mat('cloth', None, .92, .10, 220); M['shoe'] = mat('shoe', None, .6)
    w = sc.world = bpy.data.worlds.new('w'); w.use_nodes = True
def world(col, e): b = next(n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND'); b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = e
def static(v, f, mt, col=None, smooth=True, shadow=True): o = mesh('st', v, f, mt, col, smooth); shadow and STAT.append((np.asarray(v), np.asarray(f))); return o
def shaft(z0, z1, dens=70, a0=0.0, a1=2 * math.pi, dim=1.0):
    nv = int((z1 - z0) * dens) + 1; nu = int((a1 - a0) * 2.9 * dens) + 1; a = np.linspace(a0, a1, nu); z = np.linspace(z0, z1, nv); Z, A = np.meshgrid(z, a, indexing='ij'); r = wall_r(A, Z); p = np.stack([r * np.cos(A), r * np.sin(A), Z], -1).reshape(-1, 3); static(p, grid(nu, nv), M['rock'], rockcol(p, M['wet']) * dim)
def ground(n=520, s=8.4):
    x = np.linspace(-s / 2, s / 2, n); X, Y = np.meshgrid(x, x); Z = floor_z(X, Y); p = np.stack([X, Y, Z], -1).reshape(-1, 3); k = .5 + fbm(p, 1.6, 4); static(p, grid(n, n), M['rock'], mixc((.085, .06, .043), (.20, .145, .10), k) * (1 - .45 * M['wet']))
_ico = None
def ico():
    global _ico
    if _ico is None: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=1); o = bpy.context.object; m = o.data; v = np.zeros(len(m.vertices) * 3); m.vertices.foreach_get('co', v); f = np.zeros(len(m.polygons) * 3, int); m.polygons.foreach_get('vertices', f); _ico = (v.reshape(-1, 3), f.reshape(-1, 3)); bpy.data.objects.remove(o)
    return _ico
def rubble(n=240, seed=3, rmax=2.95, clear=()):
    g = random.Random(seed); V, F, b = [], [], 0; v0, f0 = ico()
    for i in range(n):
        a = g.random() * 6.283; q = rmax * math.sqrt(g.random()) if i < n * .55 else g.uniform(2.35, rmax); r = g.choice((.012, .018, .025, .04)) if q < 2.2 else g.choice((.02, .04, .07, .11, .16, .22)); x, y = q * math.cos(a), q * math.sin(a)
        if any((x - cx) ** 2 + (y - cy) ** 2 < (cr + r) ** 2 for cx, cy, cr in clear): continue
        k = i * 3.7; d = 1 + .42 * nz(v0, 1.0, k) + .14 * nz(v0, 2.8, k); v = np.clip(v0 * d[:, None], -.8, .8) * r * np.array([1.1, .85, .62]); c, s = math.cos(k), math.sin(k); v = v @ np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]]); V.append(v + (x, y, float(floor_z(x, y)) + r * .22)); F.append(f0 + b); b += len(v0)
    V = np.concatenate(V); static(V, np.concatenate(F), M['rock'], rockcol(V + 5, M['wet']) * 1.05)
def ang(k): return A0 - DA * k
def step_c(k): return float(np.mean(wall_r(ang(k) + np.linspace(-.05, .05, 7), RISE * k - .1)))
def on_step(k, inn=.27): a = ang(k); r = step_c(k) - inn; return np.array([r * math.cos(a), r * math.sin(a), RISE * k]), math.atan2(-math.cos(a), math.sin(a))   # standing point, yaw of the way up
def step_v(k, out=1.0):
    v0, _ = ico(); s = k * 5.3; a = ang(k); v = np.clip(v0 * 1.9, -1, 1); v = v * (1 + .05 * nz(v0, 1.5, s) + .035 * nz(v0, 5, s))[:, None]; v[:, 0] += .10 * nz(v0, 1.2, s + 9); w = v * np.array([.30, .165, .105]); w[:, 2] *= np.where(w[:, 2] < 0, 1.25 - .35 * (w[:, 0] < 0), 1); w[:, 2] -= .105; w[:, 0] += step_c(k) - .20 + .46 * (1 - out); c, s_ = math.cos(a), math.sin(a); return np.stack([w[:, 0] * c - w[:, 1] * s_, w[:, 0] * s_ + w[:, 1] * c, w[:, 2] + RISE * k], -1)
def stepcol(v): return mixc((.21, .165, .13), (.46, .39, .32), .55 + .9 * fbm(v, 3.0, 3)) * (1 - .4 * M['wet'])
def steps(a, b, mt=None, col=None):
    if b < a: return
    V = [step_v(k) for k in range(a, b + 1)]; n = len(ico()[0]); f = ico()[1]; V = np.concatenate(V); return static(V, np.concatenate([f + n * i for i in range(b - a + 1)]), mt or M['rock'], stepcol(V) if col is None else np.tile(col, (len(V), 1)))
def rimland(n=60000, seed=2, hills=True, RIM=RIM):
    """Grass round the hole and hills far away; the ground is at RIM."""
    na, nr = 720, 90; a = np.linspace(0, 2 * math.pi, na); k = np.linspace(0, 1, nr) ** 2.6; A, K_ = np.meshgrid(a, k); r0 = wall_r(A, np.full_like(A, RIM)); r = r0 + K_ * 60; p = np.stack([r * np.cos(A), r * np.sin(A), RIM + .05 * nz(np.stack([r * np.cos(A), r * np.sin(A), 0 * A], -1), .9) - .10 * np.exp(-(r - r0) * 9)], -1).reshape(-1, 3); static(p, grid(na, nr), M['rock'], mixc((.07, .11, .025), (.15, .20, .05), .5 + fbm(p, .8, 3)))
    g = np.random.default_rng(seed); th = g.uniform(0, 6.283, n); d = g.exponential(1.6, n); r = wall_r(th, np.full(n, RIM)) + d - .03; x, y = r * np.cos(th), r * np.sin(th); h = g.uniform(.07, .24, n); w = g.uniform(.006, .013, n); ya = g.uniform(0, 6.283, n); be = g.uniform(.02, .10, n); z = RIM + .05 * nz(np.stack([x, y, 0 * x], -1), .9) - .10 * np.exp(-d * 9) - .01; ux, uy = np.cos(ya), np.sin(ya)
    v = np.stack([np.stack([x - ux * w, y - uy * w, z], -1), np.stack([x + ux * w, y + uy * w, z], -1), np.stack([x + ux * w * .6 - uy * be * .5, y + uy * w * .6 + ux * be * .5, z + h * .62], -1), np.stack([x - ux * w * .6 - uy * be * .5, y - uy * w * .6 + ux * be * .5, z + h * .62], -1), np.stack([x - uy * be * 1.5, y + ux * be * 1.5, z + h], -1)], 1).reshape(-1, 3); b = np.arange(n)[:, None] * 5; c = np.repeat(mixc((.09, .17, .03), (.30, .38, .09), g.random(n)), 5, 0); c[::5] *= .5; c[1::5] *= .5
    mesh('grass', v, b + np.array([[0, 1, 2, 3]]), M['cloth'], c); mesh('grass2', v, b + np.array([[3, 2, 4]]), M['cloth'], c)
    if hills:
        for q, (d_, hh, cc) in enumerate(((60, 7, (.10, .17, .07)), (110, 17, (.13, .20, .17)), (190, 36, (.20, .29, .34)))): a = np.linspace(0, 2 * math.pi, 400); e = hh * (.55 + .7 * nz(np.stack([np.cos(a) * 2, np.sin(a) * 2, 0 * a], -1), 1.3, q * 11) + .12 * nz(np.stack([np.cos(a) * 2, np.sin(a) * 2, 0 * a], -1), 6, q)); v = np.concatenate([np.stack([d_ * np.cos(a), d_ * np.sin(a), 0 * a + RIM - 2], -1), np.stack([d_ * 1.25 * np.cos(a), d_ * 1.25 * np.sin(a), RIM + np.maximum(e, 1)], -1)]); mesh('hill', v, grid(400, 2), M['rock'], np.tile(cc, (800, 1)))
# ---- lights and camera
def sun(d, e, col=(1, .86, .66), soft=1.2): l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = math.radians(soft); l.color = col; o = link(bpy.data.objects.new('s', l)); d = Vector(d).normalized(); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); M['sun'] = np.array(d); return o
def area(p, t, e, size, col): d = bpy.data.lights.new('a', 'AREA'); d.energy = e; d.size = size; d.color = col; o = link(bpy.data.objects.new('a', d)); o.location = p; o.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
CAM = {}
def look(p, t, lens, foc=None, f=4.0, roll=0.0):
    if 'o' not in CAM or CAM.get('sc') != id(sc): c = bpy.data.cameras.new('c'); CAM.update(o=link(bpy.data.objects.new('c', c)), sc=id(sc)); sc.camera = CAM['o']
    o = CAM['o']; c = o.data; q = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(roll, 3, 'Z'); o.location = p; o.rotation_euler = q.to_euler(); c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.lens = lens; c.clip_end = 600; c.dof.use_dof = foc is not None; c.dof.focus_distance = foc or 5; c.dof.aperture_fstop = f; CAM.update(m=np.array(q), p=np.array(p, float), lens=lens)
def project(P): q = (np.asarray(P, float) - CAM['p']) @ CAM['m']; z = np.maximum(-q[:, 2], .05); k = CAM['lens'] / 36; return np.stack([.5 + q[:, 0] / z * k * 16 / 9, .5 - q[:, 1] / z * k], -1)   # 0..1 from the top left
_bvh = {}
def bvh():
    if _bvh.get('sc') != len(STAT) or _bvh.get('id') != id(STAT[0][0]): 
        V, F, b = [], [], 0
        for v, f in STAT: V.append(v); F += [tuple(q) for q in (f + b).tolist()]; b += len(v)
        _bvh.update(t=BVHTree.FromPolygons(np.concatenate(V).tolist(), F), sc=len(STAT), id=id(STAT[0][0]))
    return _bvh['t']
# ---- cast
def frame_of(d, ref): d = d / (np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9); x = ref - (ref * d).sum(-1, keepdims=True) * d; x = x / (np.linalg.norm(x, axis=-1, keepdims=True) + 1e-9); return x, np.cross(d, x)
def loft(path, ra, rb, ref, nu=28, cap=(True, True), disp=None):
    """Tube along path (n, 3): ra wide axis (ref), rb the other; cap = round the ends, otherwise turned in like a hem."""
    path = np.asarray(path, float); n = len(path); ra, rb = np.asarray(ra, float) * np.ones(n), np.asarray(rb, float) * np.ones(n); d = np.gradient(path, axis=0); d = d / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9); x, y = frame_of(d, np.broadcast_to(np.asarray(ref, float), path.shape)); u = np.linspace(0, 2 * math.pi, nu, endpoint=False); k = 1 if disp is None else 1 + disp; ring = path[:, None] + (ra[:, None] * np.cos(u) * k)[..., None] * x[:, None] + (rb[:, None] * np.sin(u) * k)[..., None] * y[:, None]; pre, post = [], []
    def end(i, s, c):
        o, r = path[i], ring[i] - path[i]; e = min(ra[i], rb[i]); return [o + r * math.cos(q) + s * d[i] * e * math.sin(q) for q in (np.array([.4, .8, 1.15, 1.45, 1.565]))] if c else [o + r * .93, o + r * .9 - s * d[i] * e * .5, o + r * .5 - s * d[i] * e * .6, o + r * .02 - s * d[i] * e * .6]
    return np.concatenate([np.array(end(0, -1, cap[0])[::-1]), ring, np.array(end(n - 1, 1, cap[1]))]).reshape(-1, 3)
def bend(a, b, c, n=16, r=.35):
    """Path a-b-c with a soft corner."""
    a, b, c = map(np.asarray, (a, b, c)); p, q = b + (a - b) * r, b + (c - b) * r; t = np.linspace(0, 1, n)[:, None]; m = np.linspace(0, 1, n)[1:-1, None]; return np.concatenate([a + (p - a) * t, (1 - m) ** 2 * p + 2 * m * (1 - m) * b + m * m * q, q + (c - q) * t])
def ik(a, c, l1, l2, pole):
    a, c, pole = map(lambda q: np.asarray(q, float), (a, c, pole)); d = c - a; L = np.linalg.norm(d) + 1e-9; m = min(L, (l1 + l2) * .998); u = d / L; c = a + u * m; x = (l1 * l1 - l2 * l2 + m * m) / (2 * m); h = math.sqrt(max(0, l1 * l1 - x * x)); p = pole - (pole @ u) * u; return a + u * x + h * p / (np.linalg.norm(p) + 1e-9), c
def rot(axis, deg): return np.array(Matrix.Rotation(math.radians(deg), 3, axis))
SKIN = (.80, .785, .75); LOOK = {'talent': dict(h=1.86, top=(.83, .42, .03), pant=(.025, .03, .06), shoe=(.80, .79, .76), sole=(.70, .34, .03), short=True, num='1', trim=(.85, .84, .80)), 'motiv': dict(h=1.70, top=(.04, .23, .58), pant=(.03, .032, .045), shoe=(.62, .03, .03), sole=(.8, .8, .78), short=True, num='z', trim=(.95, .72, .08)), 'disc': dict(h=1.62, top=(.21, .215, .225), pant=(.13, .082, .05), shoe=(.085, .052, .034), sole=(.03, .028, .026), short=False)}
Z = dict(root=(0, 0, 0), yaw=0.0, pitch=0.0, roll=0.0, hip=(0, 0, .50), lean=0.0, side=0.0, twist=0.0, nod=0.0, turn=0.0, hands=((.04, .03, -.285), (.04, .03, -.285)), feet=((0, .055, 0), (0, .055, 0)), toe=(0.0, 0.0), out=(8.0, 8.0), elb=((-1, .5, -.2), (-1, .5, -.2)), kn=((1, .15, 0), (1, .15, 0)), curl=(.55, .55), wrist=None, fw=None)
"""Pose: lengths in body heights, body frame x = forward, y = left, z = up. hands: from the own shoulder (forward, outward, up); feet: (forward, outward, ankle lift); toe = degrees the heel is lifted; index 0 = left, 1 = right."""
def P(**k): return dict(Z, **k)
def mixp(a, b, k): return {n: ((a[n] if k < .5 else b[n]) if a[n] is None or b[n] is None else (np.asarray(a[n], float) * (1 - k) + np.asarray(b[n], float) * k)) for n in a}
EASE = dict(io=lambda k: k * k * (3 - 2 * k), out=lambda k: 1 - (1 - k) ** 3, lin=lambda k: k, hit=lambda k: k ** 2.6); EASE['in'] = lambda k: k * k
def keys(tr, t):
    if t <= tr[0][0]: return dict(tr[0][1])
    for q0, q1 in zip(tr, tr[1:]):
        if t < q1[0]: return mixp(q0[1], q1[1], EASE[q1[2] if len(q1) > 2 else 'io']((t - q0[0]) / (q1[0] - q0[0])))
    return dict(tr[-1][1])
def joints(p, h):
    Y = rot('Z', math.degrees(p['yaw'])); B = Y @ rot('X', p['roll']) @ rot('Y', p['pitch']); hip = np.asarray(p['hip'], float); org = np.asarray(p['root'], float) + Y @ np.array([hip[0], hip[1], 0]) * h + np.array([0, 0, hip[2] * h]); W = lambda q: org + B @ ((np.asarray(q, float) - hip) * h)
    TW = rot('Z', p['twist']); T = TW @ rot('X', -p['side']) @ rot('Y', p['lean']); neck = hip + T @ np.array([0, 0, .305]); H = T @ rot('Y', -p['lean'] * .45) @ rot('Z', p['turn']) @ rot('Y', p['nod']); head = neck + H @ np.array([.012, 0, .128]); J = dict(hip=W(hip), neck=W(neck), head=W(head), B=B, T=B @ T, H=B @ H, h=h, sh=[], el=[], ha=[], hj=[], kn=[], an=[], fd=[]); ps = p['pelvis'] if 'pelvis' in p else 0
    for i, s in enumerate((1, -1)):
        S = np.array([1, s, 1]); q = neck + T @ np.array([0, s * .088, -.028]); hd = q + TW @ (np.asarray(p['hands'][i]) * S); e, hd = ik(q, hd, .158, .150, TW @ (np.asarray(p['elb'][i], float) * S)); J['sh'].append(W(q)); J['el'].append(W(e)); J['ha'].append(W(hd))
        q = hip + np.array([0, s * .042, 0]); f = np.asarray(p['feet'][i], float) * S if p['fw'] is None else hip + B.T @ (np.asarray(p['fw'][i], float) - org) / h; to = p['toe'][i]; an = f + np.array([-.062 * (1 - math.cos(math.radians(to))), 0, .045 + .075 * math.sin(math.radians(to))]); k, an = ik(q, an, .236, .232, np.asarray(p['kn'][i], float) * S); J['hj'].append(W(q)); J['kn'].append(W(k)); J['an'].append(W(an)); J['fd'].append(B @ rot('Z', s * p['out'][i]) @ rot('Y', to))
    return J
class Man:
    def __init__(s, who, mud=0.0, band=True, tool=None, scale=1.0):
        s.who, s.L, s.o, s.band, s.tool, s.mud = who, LOOK[who], {}, band, tool, mud; s.h = s.L['h'] * scale; s.last = None
    def put(s, k, v, nu, mt, col, faces=None):
        v = np.asarray(v, np.float32)
        if k not in s.o:
            f = grid(nu, len(v) // nu, True) if faces is None else faces; c = np.tile(np.asarray(col, float), (len(v), 1)) if np.ndim(col) == 1 else col
            if s.mud: c = mixc(c, (.13, .09, .06), s.mud * np.clip(.25 + 1.8 * nz(v, 7.0, 3), 0, .85))
            s.o[k] = mesh(s.who + k, v, f, M[mt], c)
        else: m = s.o[k].data; m.vertices.foreach_set('co', v.ravel()); m.update()
        s.pts.append(v[::max(1, len(v) // 12)])
    def torso(s, J, grow=1.0):
        h = s.h; a, b = J['hip'], J['neck']; up = J['T'] @ np.array([0, 0, 1.0]); v = np.linspace(0, 1, 34); q0 = a - J['B'] @ np.array([0, 0, .035 * h]); m = a + (J['B'] @ np.array([0, 0, 1.0])) * .10 * h; c = (1 - v)[:, None] ** 2 * q0 + (2 * v * (1 - v))[:, None] * m + (v ** 2)[:, None] * (b + up * .008 * h)
        prof = np.interp(v, [0, .12, .35, .62, .80, .90, .96, 1], [.097, .090, .076, .086, .098, .092, .062, .034]); deep = np.interp(v, [0, .12, .35, .62, .80, .92, 1], [.076, .070, .058, .063, .062, .048, .032]); return c, prof * h * grow, deep * h * grow, J['T'] @ np.array([0, 1.0, 0])
    def pose(s, p, t=0.0, lag=None):
        """lag = joints a moment ago (for cloth ends that trail behind)."""
        J = joints(p, s.h); h, L = s.h, s.L; s.pts = []; s.J = J; lg = lag or J; side = J['T'] @ np.array([0, 1.0, 0]); g = np.array([0, 0, -1.0]); vv = np.linspace(0, 1, 34); nu = 56; u = np.linspace(0, 2 * math.pi, nu, endpoint=False); V_, U_ = np.meshgrid(vv, u, indexing='ij')
        c, ra, rb, ref = s.torso(J); w = np.stack([np.cos(U_) * 1.1, np.sin(U_) * 1.1, V_ * 4.2 + .5 * np.sin(U_)], -1); k = np.radians(p['lean']); wr = .045 * nz(w, 1.6, 11) + (.028 + .05 * min(1, abs(k))) * nz(w * np.array([.6, .6, 2.6]), 1.5, 31) * np.exp(-((V_ - .28) / .30) ** 2); wr = wr * np.clip((1.02 - V_) * 6, 0, 1)
        s.put('shirt', loft(c, ra, rb, ref, nu, (False, True), wr), nu, 'cloth', L['top'])
        x, y = frame_of(np.array([J['T'] @ np.array([0, 0, 1.0])]), np.array([side]))
        def surf(uu, vq, off): i = np.clip(vq * 33, 0, 32.999); a = i.astype(int); f = (i - a)[:, None]; cc = c[a] * (1 - f) + c[a + 1] * f; r1 = (ra[a] * (1 - f[:, 0]) + ra[a + 1] * f[:, 0]) + off; r2 = (rb[a] * (1 - f[:, 0]) + rb[a + 1] * f[:, 0]) + off; return cc + (r1 * np.cos(uu))[:, None] * x + (r2 * np.sin(uu))[:, None] * y
        if L.get('num'):
            for nm, mid in (('fr', -math.pi / 2), ('bk', math.pi / 2)):
                pl = [(-.05, .78), (.05, .78), (.05, .34), (-.05, .34)] if L['num'] == '1' else [(.06, .80), (-.13, .55), (-.02, .55), (-.06, .33), (.13, .60), (.02, .60)]; tri = [((-.05, .78), (.05, .78), (.05, .34)), ((-.05, .78), (.05, .34), (-.05, .34)), ((-.05, .78), (-.05, .70), (-.15, .66)), ((-.05, .78), (-.15, .66), (-.15, .72)), ((-.12, .38), (.12, .38), (.12, .33)), ((-.12, .38), (.12, .33), (-.12, .33))] if L['num'] == '1' else [((.06, .80), (-.13, .55), (.02, .60)), ((-.13, .55), (-.02, .55), (.02, .60)), ((-.02, .55), (-.06, .33), (.02, .60)), ((-.06, .33), (.13, .60), (.02, .60))]
                pp = []; 
                for A_, B_, C_ in tri:
                    n = 9; A_, B_, C_ = map(np.array, (A_, B_, C_)); gr = [[A_ + (B_ - A_) * (i / n) + (C_ - A_) * (j / n) for j in range(n + 1 - i)] for i in range(n + 1)]
                    for i in range(n):
                        for j in range(n - i):
                            pp += [gr[i][j], gr[i + 1][j], gr[i][j + 1]]
                            if j < n - i - 1: pp += [gr[i + 1][j], gr[i + 1][j + 1], gr[i][j + 1]]
                pp = np.array(pp); s.put('num' + nm, surf(mid + (pp[:, 0] * 3.4) * (1 if nm == 'bk' else 1), pp[:, 1], .0062 * h), 3, 'cloth', L['trim'], np.arange(len(pp)).reshape(-1, 3))
        up = J['H'] @ np.array([0, 0, 1.0]); s.put('neck', loft(np.linspace(J['neck'] - up * .02 * h, J['head'], 6), .026 * h, .026 * h, side, 20), 20, 'skin', SKIN); th = np.linspace(-1.5705, 1.5705, 30)[:, None]; ph = np.linspace(0, 2 * math.pi, 40, endpoint=False)[None]; hb = J['H']; s.put('head', (J['head'] + (np.cos(th) * np.cos(ph))[..., None] * hb[:, 0] * .096 * h + (np.cos(th) * np.sin(ph))[..., None] * hb[:, 1] * .096 * h + (np.sin(th) + 0 * ph)[..., None] * up * .104 * h).reshape(-1, 3), 40, 'skin', SKIN)
        for i, sg in enumerate((1, -1)):
            S, E, H_ = J['sh'][i], J['el'][i], J['ha'][i]; pa = bend(S, E, H_, 9, .28); n = len(pa); rr = np.linspace(.0245, .0165, n) * h; f = J['T'] @ np.array([1.0, 0, 0]); s.put(f'arm{i}', loft(pa, rr, rr, f, 18), 18, 'skin', SKIN)
            sl = bend(S - (E - S) * .10 + side * sg * -.02 * h, S + (E - S) * .3, S + (E - S) * (.62 if L['short'] else .98), 9, .4); m = len(sl); q = np.linspace(0, 1, m); w = .035 * np.stack([nz(np.stack([np.cos(u * .5) * 1.5, np.full_like(u, z * 5), np.full_like(u, i * 3.0)], -1), 1.7) for z in q]) if False else .10 * nz(np.stack([np.cos(U_[:m, ::2]) * .9, np.sin(U_[:m, ::2]) * .9, q[:, None] * 3 + 0 * U_[:m, ::2]], -1), 1.7, 50 + i); s.put(f'slv{i}', loft(sl, (.040 - .002 * q) * h, (.040 - .002 * q) * h, f, 28, (True, False), w), 28, 'cloth', L['top'])
            d = H_ - E; d = d / (np.linalg.norm(d) + 1e-9); nrm = J['B'] @ np.array([0, -sg * 1.0, 0]) if p['wrist'] is None else J['B'] @ np.asarray(p['wrist'], float); nx, ny = frame_of(d[None], nrm[None]); nx, ny = nx[0], ny[0]; cu = float(p['curl'][i]); q = np.linspace(0, 1, 7)[:, None]; pal = H_ + d * h * (.040 * q - .006); s.put(f'palm{i}', loft(pal, np.array([.015, .019, .0225, .024, .0245, .024, .022]) * h, np.array([.0135, .013, .0135, .0135, .013, .012, .011]) * h, ny, 18), 18, 'skin', SKIN)
            for k_ in range(4):
                b = H_ + d * h * .036 + ny * h * (.0165 - .011 * k_); a1 = cu * 1.45; l = (.021, .023, .022, .017)[k_] * h; d1 = d * math.cos(a1) + nx * math.sin(a1); a2 = cu * 3.0; d2 = d * math.cos(a2) + nx * math.sin(a2); s.put(f'f{i}{k_}', loft(bend(b, b + d1 * l, b + d1 * l + d2 * l * .85, 4, .4), .0062 * h, .0062 * h, ny, 10), 10, 'skin', SKIN)
            b = H_ + d * h * .008 + ny * h * .017; d1 = d * .55 + ny * (.75 - .55 * cu) + nx * .5 * (.4 + cu); d1 /= np.linalg.norm(d1); d2 = d * .8 + nx * .5 * cu - ny * .5 * cu; d2 /= np.linalg.norm(d2); s.put(f'th{i}', loft(bend(b, b + d1 * .022 * h, b + d1 * .022 * h + d2 * .018 * h, 4, .4), .0072 * h, .0072 * h, nx, 10), 10, 'skin', SKIN)
            A_, K_, N_ = J['hj'][i], J['kn'][i], J['an'][i]; pa = bend(A_, K_, N_, 10, .22) if L['short'] else bend(K_ + (N_ - K_) * .5, K_ + (N_ - K_) * .75, N_, 10, .2); n = len(pa); fw = J['B'] @ np.array([1.0, 0, 0]); q = np.linspace(0, 1, n); s.put(f'leg{i}', loft(pa, np.interp(q, [0, .45, .5, .62, 1], ([.024, .028, .028, .029, .019] if L['short'] else [.02, .02, .02, .02, .019])) * h, np.interp(q, [0, .45, .5, .62, 1], ([.024, .028, .028, .029, .019] if L['short'] else [.02, .02, .02, .02, .019])) * h, side, 20), 20, 'skin', SKIN)
            top = A_ + (J['hip'] - A_) * .30 + (A_ - K_) * .02
            if L['short']: tr = bend(top, A_ + (K_ - A_) * .35, A_ + (K_ - A_) * .80, 11, .4); rr = np.interp(np.linspace(0, 1, len(tr)), [0, .3, 1], [.036, .050, .060]) * h; fr = 2.0
            else: tr = bend(top, K_, K_ + (N_ - K_) * .96, 13, .22); rr = np.interp(np.linspace(0, 1, len(tr)), [0, .18, .5, .8, 1], [.036, .045, .037, .033, .037]) * h; fr = 5.0
            m = len(tr); q = np.linspace(0, 1, m)[:, None]; uu = np.linspace(0, 2 * math.pi, 32, endpoint=False)[None]; w = .10 * nz(np.stack(np.broadcast_arrays(np.cos(uu) * .9, np.sin(uu) * .9, q * fr), -1), 1.7, 70 + 9 * i) + .05 * nz(np.stack(np.broadcast_arrays(np.cos(uu) * .7, np.sin(uu) * .7, q * fr * 3), -1), 1.7, 90 + 9 * i); s.put(f'pant{i}', loft(tr, rr, rr, side, 32, (True, False), w), 32, 'cloth', L['pant'])
            F_ = J['fd'][i]; fx, fy, fz = F_[:, 0], F_[:, 1], F_[:, 2]; o = N_ - fz * .045 * h; q = np.linspace(0, 1, 15); ln = (-.040 + .150 * q) * h; up_ = np.interp(q, [0, .12, .3, .45, .7, .9, 1], [.022, .034, .036, .030, .021, .016, .009]) * h; wd = np.interp(q, [0, .15, .45, .72, .9, 1], [.018, .026, .027, .031, .026, .013]) * h; hh = np.interp(q, [0, 1], [.030, .020]) * h
            sh = loft(o + ln[:, None] * fx + (up_ * .55 + .008 * h)[:, None] * fz, wd, up_ * 1.0, fy, 28); zf = (sh - o) @ fz; sh = sh + np.maximum(0, .010 * h - zf)[:, None] * fz; s.put(f'shoe{i}', sh, 28, 'shoe', L['shoe']); so = loft(o + ln[:, None] * fx * 1.0 + .006 * h * fz, wd * 1.10, .009 * h, fy, 28); s.put(f'sole{i}', so, 28, 'shoe', L['sole'])
            if L['short']: s.put(f'sock{i}', loft(np.linspace(N_ + (K_ - N_) * .30, N_, 7), .0265 * h, .0265 * h, side, 20, (False, True)), 20, 'cloth', L['trim'])
        B0 = J['hip'] + J['B'] @ np.array([0, 0, 1.0]) * np.linspace(-.055, .035, 9)[:, None] * h; s.put('hips', loft(B0, .072 * h, .050 * h, side, 40), 40, 'cloth', L['pant'])
        hr = J['H']; fw, lf = hr[:, 0], hr[:, 1]; gv = g * .5
        def ribbon(k, a, dir0, dir1, l, wd, col, wob=0.0, th=.004):
            q = np.linspace(0, 1, 12)[:, None]; pa = a + (dir0 * (q - .5 * q * q) + dir1 * (.5 * q * q)) * l + lf * wob * np.sin(q * 5 + t * 9) * .02 * h * q; s.put(k, loft(pa, wd * h, th * h, up, 14), 14, 'cloth', col)
        if s.who == 'motiv' and s.band:
            a = np.linspace(0, 2 * math.pi, 40, endpoint=False); ce = J['head'] + up * .030 * h; v = [];
            for r_, z_ in ((.0935, -.013), (.0985, -.012), (.0985, .012), (.0925, .013)): v.append(ce + (np.cos(a)[:, None] * fw + np.sin(a)[:, None] * lf) * r_ * h + up * z_ * h)
            s.put('band', np.concatenate(v), 40, 'cloth', (.62, .025, .025)); a = ce - fw * .097 * h; dv = (lg['head'] - J['head']) * 1.0; dv = dv * min(1, .13 * h / (np.linalg.norm(dv) + 1e-9)); s.put('knot', loft(np.linspace(a - up * .012 * h, a + up * .012 * h, 5), .013 * h, .012 * h, lf, 14), 14, 'cloth', (.62, .025, .025))
            for i, sg in enumerate((1, -1)): ribbon(f'tail{i}', a, -fw * .75 + lf * sg * .30, g * .95 - fw * .25 + dv / (.12 * h), .15 * h * (1 - .15 * i), .012, (.60, .025, .025), sg)
        if s.who == 'disc':
            a = np.linspace(0, 2 * math.pi, 44, endpoint=False); ce = J['neck'] + J['T'] @ np.array([.004, 0, .010]) * h; tz = J['T'][:, 2]; tx = J['T'][:, 0]; v = []
            for j in range(12): q = 2 * math.pi * j / 12; rr = .043 + .019 * np.cos(q) * (1 + .25 * nz(np.stack([a * 1.5, 0 * a + j * .5, 0 * a], -1), 1.3)); zz = .023 * np.sin(q) + .007 * np.sin(a * 2 + 1); v.append(ce + (np.cos(a)[:, None] * tx * 1.05 + np.sin(a)[:, None] * side * 1.15) * rr[:, None] * h + tz * zz[:, None] * h)
            f = grid(44, 12, True); f = np.concatenate([f, np.stack([11 * 44 + np.arange(44), 11 * 44 + (np.arange(44) + 1) % 44, (np.arange(44) + 1) % 44, np.arange(44)], -1)]); s.put('scarf', np.concatenate(v), 44, 'cloth', (.05, .25, .09), f); a = ce - tx * .055 * h; dv = (lg['neck'] - J['neck']) * 1.2; dv = dv * min(1, .09 * h / (np.linalg.norm(dv) + 1e-9)); lf2 = side
            for i, sg in enumerate((1, -.5)): q = np.linspace(0, 1, 12)[:, None]; pa = a + ((-tx * .6 + lf2 * .25 * sg) * (q - .5 * q * q) * 2 + (g * 1.0 - tx * .15 + dv / (.10 * h)) * q * q) * (.11 - .02 * i) * h; s.put(f'sct{i}', loft(pa, np.linspace(.012, .021, 12) * h, .006 * h, lf2, 16, (True, False)), 16, 'cloth', (.045, .22, .08))
            c2, r1, r2, rf = s.torso(J); s.put('belt', loft(c2[5:8], r1[5:8] * 1.10, r2[5:8] * 1.12, rf, 40, (False, False)), 40, 'cloth', (.36, .26, .13))
        if s.tool:
            v0, f0 = ico(); i = s.tool - 1; d = J['ha'][i] - J['el'][i]; d = d / np.linalg.norm(d); a = J['B'] @ np.array([1.0, 0, -.3]); a = a - (a @ d) * d; a /= np.linalg.norm(a); b = np.cross(d, a); e = v0 * (1 + .30 * nz(v0, 1.1, 4) + .08 * nz(v0, 4, 4))[:, None]; e = np.clip(e, -.8, .8); e[:, 0] = np.where(e[:, 0] > 0, e[:, 0] * 1.5, e[:, 0]); tp = np.clip(e[:, 0], 0, 1.3) / 1.3; e[:, 1:] *= (1 - .75 * tp)[:, None]; v = J['ha'][i] + d * .034 * h + (e[:, :1] * a * .062 + e[:, 1:2] * b * .036 + e[:, 2:3] * d * .040) * h + a * .012 * h; s.put('tool', v, 3, 'rock', (.42, .38, .34), f0); s.tip = J['ha'][i] + d * .034 * h + a * .085 * h
        return J
class Chips:
    """Stone crumbs thrown from a blow: (time, point, direction out of the wall)."""
    def __init__(s, n=34, seed=1): s.n = n; g = np.random.default_rng(seed); s.g = g.normal(size=(n, 3)); s.r = g.uniform(.004, .020, n) ** 1.0; s.o = None; v = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); s.v = v; s.f = np.array([(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])
    def at(s, u, p, out, k=1.0):
        d = np.asarray(out) * 1.5 + s.g * np.array([.9, .9, .8]) + np.array([0, 0, .7]); u_ = max(0, u); q = np.asarray(p) + d * u_ * k + np.array([0, 0, -4.9]) * u_ * u_; a = s.g[:, :1] * 14 * u_; c, si = np.cos(a), np.sin(a); v = s.v[None] * s.r[:, None, None] * np.array([1.3, .9, .6]) * (1 if 0 <= u < .9 else 0); v = np.stack([v[..., 0] * c - v[..., 2] * si, v[..., 1], v[..., 0] * si + v[..., 2] * c], -1) + q[:, None]; v = v.reshape(-1, 3)
        if s.o is None: s.o = mesh('chips', v, (s.f[None] + 6 * np.arange(s.n)[:, None, None]).reshape(-1, 3), M['rock'], np.tile((.40, .34, .27), (len(v), 1)), False)
        else: s.o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); s.o.data.update()
        return q if 0 <= u < .9 else None
# ---- rendering
def setup(pc=100, spp=16, threads=0, expo=0.0):
    sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = spp; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 1; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 8; c.use_light_tree = False; c.caustics_reflective = c.caustics_refractive = False; r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, pc; r.use_persistent_data = True; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 25; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = expo
    if threads: r.threads_mode = 'FIXED'; r.threads = threads
class Block:
    """A ledge that is being cut: grows out of the wall with every blow."""
    def __init__(s, k): s.k = k; v = step_v(k); s.o = mesh('blk', v, ico()[1], M['rock'], stepcol(v))
    def set(s, out): v = step_v(s.k, out); s.o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); s.o.data.update(); return v[::400]
class Debris:
    """A ledge that breaks: pieces fall and tumble from time 0."""
    def __init__(s, k, n=11, seed=1):
        g = np.random.default_rng(seed); v0, f0 = ico(); a = ang(k); r_ = step_c(k) - .22; s.c = np.array([r_ * math.cos(a), r_ * math.sin(a), RISE * k - .1]) + g.uniform(-1, 1, (n, 3)) * (.17, .17, .07); s.v = [np.clip(v0 * (1 + .4 * nz(v0, 1.1, i * 3))[:, None], -.8, .8) * g.uniform(.05, .13) for i in range(n)]; s.w = g.normal(size=(n, 3)) * 5; s.u = g.normal(size=(n, 3)) * (.35, .35, .2) - np.array([math.cos(a), math.sin(a), 0]) * .5; s.n = n; s.f = np.concatenate([f0 + i * len(v0) for i in range(n)]); s.o = None
    def at(s, t, floor=None):
        V = []; C_ = []
        for i in range(s.n):
            c = s.c[i] + s.u[i] * t - np.array([0, 0, 4.9 * t * t]); q = np.array(Matrix.Rotation(s.w[i, 0] * t, 3, 'X') @ Matrix.Rotation(s.w[i, 1] * t, 3, 'Y'))
            C_.append(c); V.append(s.v[i] @ q.T + c)
        V = np.concatenate(V)
        if s.o is None: s.o = mesh('deb', V, s.f, M['rock'], stepcol(V))
        else: s.o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); s.o.data.update()
        return np.array(C_)
def region(pts, pad=.035):
    P_ = np.concatenate(pts); S_ = []
    if 'sun' in M:
        t = bvh(); d = Vector(M['sun'])
        for q in P_[::3]: h = t.ray_cast(Vector(q) + d * .02, d); h[0] is not None and S_.append(tuple(h[0]))
    if S_: P_ = np.concatenate([P_, np.array(S_)])
    q = project(P_); a = np.clip(q.min(0) - (pad, pad * .6), 0, 1); b = np.clip(q.max(0) + (pad, pad * .6), 0, 1); return (a[0], a[1], b[0], b[1]) if min(b - a) > .02 else (0, 0, .05, .05)   # nobody in the picture yet: a small corner of empty scene
def shoot(path, box=None):
    r = sc.render; r.use_border = r.use_crop_to_border = box is not None
    if box is not None: r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = box[0], box[2], 1 - box[3], 1 - box[1]
    r.filepath = path; bpy.ops.render.render(write_still=True)
