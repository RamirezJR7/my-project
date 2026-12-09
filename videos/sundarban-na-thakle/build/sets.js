// JR "sundarban-na-thakle": all sets of the short (16 places). Every set is built at the origin; only the current shot's set is visible.
// Original designs, no real brands. Painted canvas textures in the kit's flat style.
import * as THREE from './lib/three.module.js';
import * as P from './paint.js';
import { BD, IN, MM } from './bdmap.js';
import { cyclone } from './animals.js';

const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const BN = (s, w = 800) => `${w} ${s}px BnSans`;
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

// ---------- painters ----------
function facade(seed, base, rows, cols, opts = {}) {
  const [c, g] = cv(512, Math.round(512 * Math.max(0.5, Math.min(3, opts.aspect || 1.6)))), r = P.rng(seed), H = c.height;
  g.fillStyle = base; g.fillRect(0, 0, 512, H);
  for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(0,0,0,${0.03 + r() * 0.05})`; g.fillRect(r() * 512, r() * H, 6 + r() * 30, 20 + r() * 80); }
  const mx = 34, my = 30, cw = (512 - 2 * mx) / cols, rh = (H - 2 * my) / rows;
  for (let y = 0; y < rows; y++) {
    g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(0, my + y * rh + rh - 8, 512, 8);
    for (let x = 0; x < cols; x++) {
      const wx = mx + x * cw + cw * 0.18, wy = my + y * rh + rh * 0.18, ww = cw * 0.64, wh = rh * 0.56;
      g.fillStyle = '#2a2f45'; g.fillRect(wx, wy, ww, wh);
      g.fillStyle = r() < 0.35 ? (opts.warm ? '#ffd58a' : '#7fa6c9') : '#3a4566'; g.fillRect(wx + 4, wy + 4, ww - 8, wh - 8);
      g.strokeStyle = '#1b1822'; g.lineWidth = 4; g.strokeRect(wx, wy, ww, wh); g.beginPath(); g.moveTo(wx + ww / 2, wy); g.lineTo(wx + ww / 2, wy + wh); g.stroke();
      if (opts.grill) { g.strokeStyle = 'rgba(30,28,34,.8)'; g.lineWidth = 2; for (let k = 1; k < 5; k++) { g.beginPath(); g.moveTo(wx + k * ww / 5, wy); g.lineTo(wx + k * ww / 5, wy + wh); g.stroke(); } }
    }
  }
  g.strokeStyle = 'rgba(20,16,22,.55)'; g.lineWidth = 6; g.strokeRect(0, 0, 512, H);
  return c;
}
function signTex(lines, bg, fg, w = 1024, h = 320, opts = {}) {
  const [c, g] = cv(w, h); g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.strokeStyle = opts.border || '#241726'; g.lineWidth = 18; g.strokeRect(9, 9, w - 18, h - 18);
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
  const n = lines.length; lines.forEach((t, i) => { let s = opts.size || h * 0.5 / n; g.font = BN(s); while (g.measureText(t).width > w * 0.86 && s > 10) { s -= 4; g.font = BN(s); } g.fillText(t, w / 2, h * (i + 0.55) / n); });
  return c;
}
function logoPlaque(img, bg = '#fbf5e6') { const [c, g] = cv(1024, 420); g.fillStyle = bg; g.fillRect(0, 0, 1024, 420); g.strokeStyle = '#241726'; g.lineWidth = 16; g.strokeRect(8, 8, 1008, 404);
  const s = Math.min(900 / img.width, 330 / img.height); g.drawImage(img, 512 - img.width * s / 2, 210 - img.height * s / 2, img.width * s, img.height * s); return c; }
function floorTiles(a = '#d9cdb8', b = '#c9bba3') { const [c, g] = cv(512, 512); for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.fillStyle = (x + y) % 2 ? a : b; g.fillRect(x * 128, y * 128, 128, 128); } g.strokeStyle = 'rgba(36,23,38,.35)'; g.lineWidth = 4; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 512); g.moveTo(0, i * 128); g.lineTo(512, i * 128); g.stroke(); } return c; }
function wallpaper(col = '#e9d8b8', seed = 4) { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = col; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(0,0,0,.04)'; g.fillRect(r() * 512, r() * 512, 40 + r() * 80, 4); } return c; }
function mud(seed = 3, base = [118, 98, 78]) { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = `rgb(${base})`; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 260; i++) { const k = 0.88 + r() * 0.22, rr = 6 + r() * 26; g.fillStyle = `rgba(${base.map((v) => Math.min(255, v * k | 0))},.55)`; g.beginPath(); g.ellipse(r() * 512, r() * 512, rr, rr * (0.6 + r() * 0.4), r() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(255,255,255,.07)'; g.beginPath(); g.ellipse(r() * 512, r() * 512, 10 + r() * 20, 6 + r() * 10, r() * 3, 0, 7); g.fill(); }
  g.fillStyle = 'rgba(40,28,20,.35)'; for (let i = 0; i < 90; i++) { g.beginPath(); g.arc(r() * 512, r() * 512, 1.5 + r() * 3, 0, 7); g.fill(); } return c; }
function paddy(seed = 5) { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = '#7cb04a'; g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y += 16) for (let x = (y / 16 % 2) * 8; x < 512; x += 16) { g.strokeStyle = r() < 0.5 ? '#5c9a3a' : '#9cc65a'; g.lineWidth = 3; g.beginPath(); g.moveTo(x, y + 12); g.lineTo(x - 4 + r() * 8, y - 4); g.stroke(); }
  g.fillStyle = '#8a6a4a'; g.fillRect(0, 0, 512, 10); g.fillRect(0, 0, 10, 512); return c; }
function tin(seed = 2, base = '#8a9aa8') { const [c, g] = cv(512, 512); g.fillStyle = base; g.fillRect(0, 0, 512, 512); for (let x = 0; x < 512; x += 32) { g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(x, 0, 10, 512); g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(x + 14, 0, 6, 512); } for (let i = 0; i < 18; i++) { g.fillStyle = 'rgba(140,70,40,.3)'; g.fillRect((i * 131 + seed * 37) % 512, (i * 71) % 512, 30, 60); } return c; }
function bamboo(seed = 3) { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = '#c9a66a'; g.fillRect(0, 0, 512, 512); for (let x = 0; x < 512; x += 24) { g.fillStyle = r() < 0.5 ? '#b8935a' : '#d8b87a'; g.fillRect(x, 0, 20, 512); } g.strokeStyle = 'rgba(80,50,20,.5)'; g.lineWidth = 3; for (let y = 0; y < 512; y += 48) { g.beginPath(); g.moveTo(0, y); g.lineTo(512, y + 10); g.stroke(); } return c; }

/** Bangladesh map (Natural Earth outline): returns the canvas; `opts.hi` highlights the Sundarbans. */
export function bdMap(TEXT, opts = {}) {
  const W = 1536, H = 2048, lon0 = 87.6, lon1 = 93.0, lat0 = 20.3, lat1 = 26.9;
  const [c, g] = cv(W, H); const X = (lo) => (lo - lon0) / (lon1 - lon0) * W, Y = (la) => (lat1 - la) / (lat1 - lat0) * H;
  const path = (rings) => { g.beginPath(); for (const r of rings) r.forEach(([lo, la], i) => (i ? g.lineTo(X(lo), Y(la)) : g.moveTo(X(lo), Y(la)))); };
  g.fillStyle = '#7fb8d8'; g.fillRect(0, 0, W, H);
  g.strokeStyle = 'rgba(255,255,255,.25)'; g.lineWidth = 4; for (let i = 0; i < 16; i++) { g.beginPath(); g.moveTo(0, i * 140); g.bezierCurveTo(W * 0.3, i * 140 + 30, W * 0.7, i * 140 - 30, W, i * 140); g.stroke(); }
  for (const R of [IN, MM]) { path(R); g.fillStyle = '#e9dcc0'; g.fill('evenodd'); g.lineWidth = 5; g.strokeStyle = 'rgba(36,23,38,.45)'; g.stroke(); }
  path(BD); g.fillStyle = '#c9e08a'; g.fill(); g.lineWidth = 12; g.strokeStyle = '#241726'; g.stroke();
  // rivers (rough, decorative)
  const riv = (pts, w) => { g.strokeStyle = '#5fa8d8'; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; g.beginPath(); pts.forEach(([lo, la], i) => (i ? g.lineTo(X(lo), Y(la)) : g.moveTo(X(lo), Y(la)))); g.stroke(); };
  riv([[88.6, 24.6], [89.3, 24.1], [89.8, 23.8], [90.3, 23.5], [90.6, 23.2], [90.7, 22.6], [90.9, 22.2]], 16);
  riv([[89.7, 25.9], [89.7, 25.0], [89.8, 24.2], [89.8, 23.8]], 12); riv([[91.9, 24.9], [91.2, 24.5], [90.9, 24.0], [90.6, 23.3]], 10);
  // Sundarbans (Bangladesh part, approximate), clipped to the outline
  const SB = [[89.0, 22.3], [88.95, 22.0], [89.05, 21.68], [89.35, 21.66], [89.65, 21.72], [89.88, 21.8], [89.97, 22.02], [89.88, 22.28], [89.62, 22.46], [89.3, 22.5], [89.1, 22.42]];
  g.save(); path(BD); g.clip();
  g.beginPath(); SB.forEach(([lo, la], i) => (i ? g.lineTo(X(lo), Y(la)) : g.moveTo(X(lo), Y(la)))); g.closePath();
  g.fillStyle = opts.hi ? '#2f7a3a' : '#5c9a4a'; g.fill();
  g.save(); g.clip(); g.strokeStyle = 'rgba(20,60,20,.6)'; g.lineWidth = 6; for (let i = -60; i < 60; i++) { g.beginPath(); g.moveTo(X(88.8) + i * 26, Y(22.6)); g.lineTo(X(88.8) + i * 26 + 300, Y(21.5)); g.stroke(); } g.restore();
  g.lineWidth = opts.hi ? 12 : 6; g.strokeStyle = opts.hi ? '#f2c14e' : '#241726'; g.stroke();
  g.restore();
  g.fillStyle = '#241726'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.beginPath(); g.arc(X(90.41), Y(23.81), 18, 0, 7); g.fillStyle = '#c0392b'; g.fill(); g.lineWidth = 6; g.strokeStyle = '#241726'; g.stroke();
  g.fillStyle = '#241726'; g.font = BN(64); g.fillText(TEXT.dhaka, X(90.41), Y(23.81) - 60);
  g.font = BN(70); g.fillStyle = '#ffffff'; g.strokeStyle = '#241726'; g.lineWidth = 14; g.strokeText(TEXT.sundarban, X(89.45), Y(21.42)); g.fillText(TEXT.sundarban, X(89.45), Y(21.42));
  g.font = BN(74); g.fillStyle = '#2a5a7a'; g.fillText(TEXT.bay, X(90.6), Y(20.95));
  g.strokeStyle = 'rgba(36,23,38,.55)'; g.lineWidth = 14; g.strokeRect(7, 7, W - 14, H - 14);
  return c;
}

// ---------- build ----------
export function buildSets(K) {
  const { add, tbox, box, toon, M, scene, TEXT, logoImg, waterMat, waterNd } = K;
  const T = (c, rx = 1, ry = 1) => P.tex(c, rx, ry);
  const mat = (c, rx, ry, extra = {}) => toon({ map: T(c, rx, ry), ...extra });
  const col = (c) => toon({ color: c });
  const S = {}; const set = (id) => { const g = new THREE.Group(); g.visible = false; scene.add(g); S[id] = g; return g; };
  const ST = {};
  const plane = (w, h, m, x, y, z, parent, rotX = 0, rotY = 0, opts = {}) => { const p = add(new THREE.PlaneGeometry(w, h), m, x, y, z, parent, { cast: false, ...opts }); p.rotation.set(rotX, rotY, 0); return p; };
  const flatM = (c) => new THREE.MeshBasicMaterial({ map: T(c), toneMapped: false, transparent: true, alphaTest: 0.5 });
  const signM = (c) => toon({ map: T(c) });
  const skip = (m) => { m.userData.ndSkip = true; m.castShadow = false; return m; };
  const ghost = (c, o = 0.3) => toon({ color: c, transparent: true, opacity: o, depthWrite: false });
  const glow = (c) => new THREE.MeshBasicMaterial({ color: c, toneMapped: false });
  const MAT = {
    mud: mat(mud(3), 8, 8), mudWet: mat(mud(9, [96, 84, 70]), 8, 8), mudNear: mat(mud(12), 2, 2), grass: M.grass, dirt: M.dirt,
    trunk: col('#5a4030'), trunkL: col('#5e4838'), root: col('#6a4a34'), leafA: col('#3f6b36'), leafB: col('#4f7d3a'), leafC: col('#5f8f3f'), leafD: col('#2f5a30'),
    wood: col('#8a5a34'), woodL: col('#b98a58'), woodD: col('#5a3a24'), white: col('#f4f1ea'), red: col('#c0392b'), steel: col('#9aa3ad'), black: col('#2a2630'),
    concrete: col('#c9c2b4'), concreteD: col('#8e8a82'), tin: mat(tin(), 2, 2), tinR: mat(tin(5, '#a86a4a'), 2, 2), bamboo: mat(bamboo(), 1, 1), thatch: col('#c9a050'),
    paddy: mat(paddy(), 3, 3), glass: ghost('#bfe6f2', 0.35), wallA: mat(wallpaper('#efdcb6'), 2, 2), wallB: mat(wallpaper('#d6e4e0', 7), 2, 2), wallC: mat(wallpaper('#f0e6d6', 9), 2, 2),
    tile: mat(floorTiles(), 3, 3), tileB: mat(floorTiles('#bcd0d8', '#a9bec8'), 3, 3), board: col('#2f4a3a'), pole: col('#7d7a74'), sand: col('#d9c08a'),
  };
  const waterPlane = (parent, w, d, x = 0, y = 0, z = 0) => { const wm = add(new THREE.PlaneGeometry(w, d), waterMat, x, y, z, parent, { cast: false }); wm.rotation.x = -Math.PI / 2; wm.userData.nd = waterNd; return wm; };

  // --- mangrove trees (shared geometry) ---
  const G = {
    trunk: new THREE.CylinderGeometry(0.1, 0.17, 1, 7), crown: new THREE.SphereGeometry(1, 10, 8), cone: new THREE.ConeGeometry(0.018, 0.24, 5), flare: new THREE.ConeGeometry(0.34, 0.5, 8, 1, true),
    root: (() => { const c = new THREE.QuadraticBezierCurve3(new THREE.Vector3(0, 1.0, 0), new THREE.Vector3(0.55, 0.95, 0), new THREE.Vector3(0.95, -0.05, 0)); return new THREE.TubeGeometry(c, 8, 0.045, 5); })(),
    stump: new THREE.CylinderGeometry(0.14, 0.18, 1, 7),
  };
  const LEAF = [MAT.leafA, MAT.leafB, MAT.leafC, MAT.leafD];
  /** kind 0 sundari (tall, narrow), 1 keora (droopy, wide), 2 goran (short bush). Returns { g, crown } (crown group can be scaled for regrowth). */
  const mangrove = (parent, x, z, s = 1, kind = 0, o = {}) => {
    const g = new THREE.Group(); g.position.set(x, o.y || 0, z); g.rotation.y = (x * 7.3 + z * 3.1) % 6.28; parent.add(g);
    const h = [4.2, 3.4, 1.8][kind] * s, rootH = o.roots === false ? 0 : 0.85 * s, stilt = o.roots !== false && !o.simple && (kind === 1 || o.stilt);
    const t = add(G.trunk, MAT.trunk, 0, (rootH + h) / 2, 0, g, { cast: !o.simple }); t.scale.set(s * (kind === 2 ? 0.7 : 1), rootH + h, s * (kind === 2 ? 0.7 : 1));
    if (!o.simple) { const fl = add(G.flare, MAT.trunk, 0, 0.2 * s, 0, g, { cast: false }); fl.scale.setScalar(s * (kind === 2 ? 0.6 : 1)); fl.material = MAT.trunk; }
    if (stilt) for (let k = 0; k < 5; k++) { const r = add(G.root, MAT.root, 0, 0, 0, g, { cast: false }); r.rotation.y = k * 6.28 / 5 + 0.3; r.scale.setScalar(s * (o.stilt ? 0.95 : 0.7)); }
    const crown = new THREE.Group(); crown.position.y = rootH + h; g.add(crown);
    const lm = LEAF[(o.leaf ?? (kind + Math.abs(Math.round(x * 3 + z))) ) % 4];
    const blobs = kind === 0 ? [[0, 0, 0, 1.1, 1.5], [0.5, -0.6, 0.2, 0.8, 0.9], [-0.5, -0.4, -0.3, 0.8, 0.9]] : kind === 1 ? [[0, 0, 0, 1.7, 0.9], [0.9, -0.4, 0.3, 1.0, 0.7], [-0.9, -0.3, -0.3, 1.0, 0.7]] : [[0, 0, 0, 1.0, 0.8], [0.5, -0.2, 0.3, 0.7, 0.6]];
    for (const [bx, by, bz, r, sy] of blobs) { const b = add(G.crown, lm, bx * s, by * s, bz * s, crown, { cast: !o.simple }); b.scale.set(r * s, r * s * sy, r * s); }
    if (o.pneu) { const rr = P.rng(Math.abs(x * 100 + z * 37) | 0); for (let k = 0; k < o.pneu; k++) { const a = rr() * 6.28, d = 1.1 + rr() * 1.6; const p = add(G.cone, MAT.trunkL, Math.cos(a) * d, 0.1, Math.sin(a) * d, g, { cast: false }); p.scale.setScalar(0.8 + rr() * 0.6); } }
    return { g, crown, h, rootH };
  };
  /** scatter trees in a rectangle with spacing (rejection sampling), clear of `avoid` circles [[x,z,r]] */
  const forest = (parent, x0, x1, z0, z1, n, seed, o = {}, avoid = []) => {
    const r = P.rng(seed), pts = [], out = [];
    for (let tries = 0; tries < n * 30 && pts.length < n; tries++) {
      const x = x0 + r() * (x1 - x0), z = z0 + r() * (z1 - z0), s = (o.s || 1) * (0.75 + r() * 0.5), rad = 1.5 * s;
      if (pts.some(([px, pz, pr]) => Math.hypot(px - x, pz - z) < pr + rad)) continue;
      if (avoid.some(([ax, az, ar]) => Math.hypot(ax - x, az - z) < ar + rad)) continue;
      pts.push([x, z, rad]); out.push(mangrove(parent, x, z, s, o.kind ?? ((r() * 3) | 0), { simple: o.simple ?? (z < (o.simpleZ ?? -14)), roots: o.roots, pneu: o.pneu }));
    }
    return out;
  };
  /** far tree line: overlapping dark-green blobs along x at depth z */
  const treeline = (parent, z, x0, x1, y0 = 0, seed = 7, hgt = 5) => { const r = P.rng(seed); for (let x = x0; x < x1; x += 2.2 + r() * 2) { const s = 2.2 + r() * 2.2; const b = add(G.crown, LEAF[(r() * 4) | 0], x, y0 + hgt * (0.7 + r() * 0.5), z + (r() - 0.5) * 4, parent, { cast: false }); b.scale.set(s, s * (0.9 + r() * 0.6), s); add(G.trunk, MAT.trunk, x, y0 + hgt * 0.35, z, parent, { cast: false }).scale.set(1.4, hgt * 0.7, 1.4); } };
  const hut = (parent, x, z, rotY = 0, wall = MAT.bamboo, roof = MAT.tin, w = 3.2, d = 2.6, h = 2.1) => {
    const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; parent.add(g);
    add(box(w + 0.3, 0.3, d + 0.3), MAT.dirt, 0, 0.15, 0, g); add(box(w, h, d), wall, 0, 0.3 + h / 2, 0, g);
    const rf = new THREE.CylinderGeometry(0.01, 1, 1, 4, 1); rf.rotateY(Math.PI / 4); const rm = add(rf, roof, 0, 0.3 + h + 0.55, 0, g); rm.scale.set((w + 0.8) * 0.72, 1.1, (d + 0.8) * 0.72);
    add(box(0.75, 1.5, 0.06), MAT.woodD, 0, 1.05, d / 2 + 0.02, g); add(box(0.6, 0.5, 0.06), col('#2a2f45'), w * 0.3, 1.5, d / 2 + 0.02, g);
    return g;
  };
  const palm = (parent, x, z, h = 6, seed = 1) => { const g = new THREE.Group(); g.position.set(x, 0, z); parent.add(g); const r = P.rng(seed);
    const pts = []; for (let i = 0; i <= 6; i++) pts.push(new THREE.Vector3(Math.sin(i / 6 * 1.2) * 0.5, i / 6 * h, 0)); add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 10, 0.16, 6), MAT.trunkL, 0, 0, 0, g);
    const top = new THREE.Group(); top.position.copy(pts[6]); g.add(top);
    for (let k = 0; k < 7; k++) { const f = add(new THREE.ConeGeometry(0.28, 2.6, 4), MAT.leafB, 0, 0, 0, top); f.geometry.translate(0, 1.3, 0); f.rotation.set(0, k * 0.9 + r(), 1.9 - r() * 0.3); f.scale.set(1, 1, 0.25); }
    return { g, top };
  };
  const boat = (parent, x, z, rotY = 0, s = 1, hull = '#6a4a30', hood = true) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; g.scale.setScalar(s); parent.add(g);
    const hb = add(new THREE.SphereGeometry(1, 18, 8, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), col(hull), 0, 0.32, 0, g); hb.scale.set(2.3, 0.5, 0.6);
    add(box(4.0, 0.06, 0.9), MAT.woodL, 0, 0.3, 0, g);
    if (hood) { const hd = add(new THREE.CylinderGeometry(0.55, 0.55, 1.4, 12, 1, true, 0, Math.PI), MAT.bamboo, -0.2, 0.32, 0, g); hd.rotation.set(Math.PI / 2, 0, Math.PI / 2); hd.material = hd.material.clone(); hd.material.side = THREE.DoubleSide; }
    return g; };
  const signPost = (parent, x, z, lines, bg, fg, w = 1.6, h = 0.6, rotY = 0, y = 1.9) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; parent.add(g);
    for (const sx of [-w * 0.38, w * 0.38]) add(box(0.08, y, 0.08), MAT.woodD, sx, y / 2, -0.03, g);
    add(box(w + 0.1, h + 0.1, 0.05), MAT.woodD, 0, y, -0.05, g); plane(w, h, signM(signTex(lines, bg, fg, 1024, Math.round(1024 * h / w))), 0, y, -0.02, g); return g; };
  const room = (g, w, d, h, wallM, floorM, z0 = -3.2, ceil = true) => {
    plane(w, d, floorM, 0, 0, z0 + d / 2, g, -Math.PI / 2);
    add(box(w, h, 0.2), wallM, 0, h / 2, z0 - 0.1, g); add(box(0.2, h, d), wallM, -w / 2, h / 2, z0 + d / 2, g); add(box(0.2, h, d), wallM, w / 2, h / 2, z0 + d / 2, g);
    if (ceil) add(box(w, 0.2, d), MAT.white, 0, h + 0.1, z0 + d / 2, g, { cast: false }); };
  const table = (parent, x, z, w = 1.6, d = 0.9, h = 0.76, m = MAT.wood) => { const g = new THREE.Group(); g.position.set(x, 0, z); parent.add(g); add(box(w, 0.07, d), m, 0, h, 0, g); for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(box(0.07, h, 0.07), m, sx * (w / 2 - 0.08), h / 2, sz * (d / 2 - 0.08), g); return g; };
  const winTex = (top, bot, extra) => { const [c, g] = cv(512, 512); const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, top); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, 512, 512); if (extra) extra(g); g.strokeStyle = '#3a2a22'; g.lineWidth = 26; g.strokeRect(0, 0, 512, 512); g.lineWidth = 14; g.beginPath(); g.moveTo(256, 0); g.lineTo(256, 512); g.moveTo(0, 256); g.lineTo(512, 256); g.stroke(); return c; };
  const treesOnWin = (g) => { g.fillStyle = '#3f6b36'; for (let i = 0; i < 9; i++) { g.beginPath(); g.arc(i * 64, 420, 70, 0, 7); g.fill(); } };
  const fan = (parent, x, y, z) => { const f = new THREE.Group(); f.position.set(x, y, z); parent.add(f); add(new THREE.CylinderGeometry(0.13, 0.13, 0.1, 12), MAT.white, 0, 0, 0, f); for (let k = 0; k < 3; k++) { const b = add(box(1.0, 0.02, 0.15), MAT.white, 0, 0, 0, f); b.rotation.y = k * 2.094; b.geometry.translate(0.55, 0, 0); } return f; };
  const potPlant = (parent, x, z, s = 1) => { add(new THREE.CylinderGeometry(0.2 * s, 0.14 * s, 0.32 * s, 10), col('#b5653a'), x, 0.16 * s, z, parent); for (let k = 0; k < 5; k++) { const a = k * 1.26; const l = add(new THREE.SphereGeometry(0.16 * s, 8, 6), MAT.leafC, x + Math.cos(a) * 0.12 * s, (0.42 + (k % 2) * 0.12) * s, z + Math.sin(a) * 0.12 * s, parent); l.scale.set(1, 1.5, 0.6); } };
  const books = (parent, x0, y, z, w, seed) => { const r = P.rng(seed), cs = ['#c0392b', '#2f6fb5', '#f2c14e', '#4aa36b', '#8e5aa8', '#e08a2e']; let x = x0; while (x < x0 + w - 0.06) { const bw = 0.04 + r() * 0.05, bh = 0.2 + r() * 0.12; add(box(bw, bh, 0.22), col(cs[(r() * 6) | 0]), x + bw / 2, y + bh / 2, z, parent, { cast: false }); x += bw + 0.004; } };
  const dynBoard = (w, h, px = 1024) => { const [c, g2] = cv(px, Math.round(px * h / w)); const t = T(c); return { c, g: g2, t, m: toon({ map: t }), last: '' }; };
  const bird = (parent, x, y, z, s = 1) => { const g = new THREE.Group(); g.position.set(x, y, z); g.scale.setScalar(s); parent.add(g); const bm = col('#2a2630'); add(new THREE.SphereGeometry(0.05, 6, 4), bm, 0, 0, 0, g, { cast: false }); for (const sd of [-1, 1]) { const w = add(box(0.42, 0.025, 0.07), bm, 0, 0, 0, g, { cast: false }); w.geometry.translate(sd * 0.21, 0, 0); w.rotation.z = sd * 0.45; } return g; };
  const mudBank = (parent, x, z, w, d, rotY = 0, m = MAT.mud) => { const s = new THREE.Shape(); s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(w / 2 + 1.5, -0.6); s.lineTo(-w / 2 - 1.5, -0.6); const geo = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: false }); geo.translate(0, 0, -d); const mm = add(geo, m, x, 0.0, z, parent, { cast: false }); mm.rotation.y = rotY; return mm; };

  // ================= 1 dawn: river mouth, forest that vanishes =================
  { const g = set('dawn');
    waterPlane(g, 400, 400, 0, 0, -40);
    add(box(60, 0.6, 50), MAT.mud, 0, -0.25, -31, g, { cast: false });
    ST.dawnTrees = forest(g, -22, 22, -48, -7.5, 70, 11, { simpleZ: -22 }, [[0.9, -7.2, 1.6]]);
    { const r = P.rng(17); for (let i = 0; i < 14; i++) { const h = add(G.crown, MAT.leafC, -3 + r() * 6, 0.02, -0.5 - r() * 4.5, g, { cast: false }); h.scale.set(0.35 + r() * 0.3, 0.08, 0.3 + r() * 0.2); } }
    treeline(g, -56, -60, 60, 0, 3, 6);
    ST.dawnStumps = []; { const r = P.rng(5); for (let i = 0; i < 16; i++) { const s = add(G.stump, MAT.trunk, -14 + r() * 28, 0.1, -9 - r() * 22, g); s.scale.set(1, 0.3 + r() * 0.3, 1); s.visible = false; ST.dawnStumps.push(s); } }
    boat(g, -4.2, -2.2, 0.4, 0.8, '#5a3a24'); boat(g, 9, -14, -0.2, 0.7, '#7a4a30', false);
    ST.dawnBirds = [bird(g, -2, 6.5, -14, 1.6), bird(g, 1.5, 7.2, -16, 1.5), bird(g, 3, 6, -12, 1.3)];
  }
  // ================= 2 village: coastal village in the storm, night =================
  { const g = set('village');
    add(box(60, 0.4, 60), MAT.mudWet, 0, -0.2, -20, g, { cast: false });
    const h1 = hut(g, -1.6, -4.6, 0.15, MAT.bamboo, MAT.tin); const h2 = hut(g, 3.4, -6.5, -0.4, MAT.bamboo, col('#b88a4a')); hut(g, -6.5, -8.5, 0.5, MAT.bamboo, MAT.tinR);
    // calendar plaque on the front hut
    { const [c, gg] = cv(512, 640); gg.fillStyle = '#fbf7ea'; gg.fillRect(0, 0, 512, 640); gg.fillStyle = '#c0392b'; gg.fillRect(0, 0, 512, 170); gg.fillStyle = '#fff'; gg.font = BN(70); gg.textAlign = 'center'; gg.textBaseline = 'middle'; gg.fillText(TEXT.calMonth, 256, 70); gg.font = BN(54); gg.fillText(TEXT.calYear, 256, 135);
      gg.fillStyle = '#241726'; gg.font = BN(300); gg.fillText(TEXT.calDay, 256, 420); gg.strokeStyle = '#241726'; gg.lineWidth = 14; gg.strokeRect(7, 7, 498, 626);
      const p = plane(0.62, 0.78, signM(c), -0.95, 1.6, 1.33, h1); }
    ST.palms = [palm(g, -4.2, -3.2, 6.2, 1), palm(g, 6.2, -4.0, 7, 2), palm(g, 1.2, -11, 6.5, 3), palm(g, -9, -12, 7, 4)];
    // signal pole with two red flags
    const fp = new THREE.Group(); fp.position.set(4.6, 0, -2.6); g.add(fp); add(new THREE.CylinderGeometry(0.06, 0.08, 6, 8), MAT.pole, 0, 3, 0, fp);
    ST.flags = [0, 1].map((k) => { const f = add(new THREE.PlaneGeometry(0.7, 0.45), col('#d33a2c'), 0.36, 5.6 - k * 0.6, 0, fp, { cast: false }); f.material.side = THREE.DoubleSide; return f; });
    add(box(0.9, 0.1, 0.1), MAT.pole, 0, 5.85, 0, fp);
    const lan = new THREE.Group(); lan.position.set(-0.9, 0, -2.6); g.add(lan); add(new THREE.CylinderGeometry(0.11, 0.13, 0.28, 10), MAT.black, 0, 0.14, 0, lan); skip(add(new THREE.SphereGeometry(0.09, 10, 8), glow('#ffd27a'), 0, 0.33, 0, lan, { cast: false }));
    add(box(1.4, 0.5, 0.6), MAT.woodL, -3.2, 0.25, -2.2, g); potPlant(g, 2.2, -3.0, 1.4);
    forest(g, -26, 26, -36, -18, 24, 21, { simple: true });
    for (const [x, z] of [[-2.8, 0.3], [2.6, 0.8], [0.4, -1.4]]) { const pd = waterPlane(g, 1.4, 0.8, x, 0.02, z); pd.scale.set(1, 1, 1); }
  }
  // ================= 3 office: weather office at night, map table with the cyclone =================
  { const g = set('office');
    room(g, 8, 8, 3.2, MAT.wallB, MAT.tileB, -4.2);
    const mapC = bdMap(TEXT, {}); const mt = table(g, 0, -1.9, 2.6, 2.2, 0.85, MAT.woodD);
    const mp = plane(2.4, 2.0, flatM(mapC), 0, 0.89, -1.9, g, -Math.PI / 2); mp.material = toon({ map: T(mapC) });
    ST.ring = skip(add(new THREE.TorusGeometry(0.22, 0.025, 6, 40), glow('#f2c14e'), -0.38, 0.92, -1.4, g, { cast: false })); ST.ring.rotation.x = -Math.PI / 2; ST.ring.visible = false;
    ST.office = { lon0: 87.6, lon1: 93.0, lat0: 20.3, lat1: 26.9, cx: 0, cz: -1.9, w: 2.4, d: 2.0 };
    const [cc, cg] = cv(512, 512); cg.translate(256, 256); cg.scale(0.95, 0.95); cyclone(cg, {});
    const cyM = new THREE.MeshBasicMaterial({ map: T(cc), transparent: true, alphaTest: 0.1, toneMapped: false }); ST.cyc = skip(plane(0.9, 0.9, cyM, 0, 0.93, -1.9, g, -Math.PI / 2));
    // screens on the back wall
    for (const [x, y, w, h, c1] of [[-2.2, 2.2, 1.6, 0.9, '#1a2a4a'], [0, 2.35, 1.8, 1.0, '#14233f'], [2.2, 2.2, 1.6, 0.9, '#1a2a4a']]) {
      add(box(w + 0.1, h + 0.1, 0.08), MAT.black, x, y, -4.12, g);
      const [sc, sg] = cv(512, 300); sg.fillStyle = c1; sg.fillRect(0, 0, 512, 300); sg.strokeStyle = '#5fd0ff'; sg.lineWidth = 6; sg.beginPath(); for (let i = 0; i <= 20; i++) sg.lineTo(20 + i * 23, 200 - Math.sin(i * 0.7 + x) * 60 - i * 3); sg.stroke(); sg.fillStyle = '#f2c14e'; sg.font = BN(40); sg.fillText(x === 0 ? TEXT.signal : TEXT.wind, 24, 54);
      plane(w, h, flatM(sc), x, y, -4.07, g); }
    plane(1.2, 0.5, signM(logoPlaque(logoImg, '#ffffff')), -3.0, 1.15, -4.07, g);
    plane(1.5, 0.45, signM(signTex([TEXT.officeSign], '#2f6fb5', '#ffffff', 1024, 300)), 2.4, 3.0, -4.07, g);
    for (const x of [-3.2, 3.2]) { table(g, x, -3.2, 1.2, 0.7, 0.75, MAT.woodL); add(box(0.6, 0.4, 0.05), MAT.black, x, 1.0, -3.35, g); add(box(0.5, 0.02, 0.3), col('#3a3a40'), x, 0.79, -3.05, g); }
    potPlant(g, 3.4, -1.0, 1.3); books(g, -3.8, 0.0, -1.0, 0.6, 3);
    skip(add(box(2.4, 0.05, 0.14), glow('#eaf6ff'), 0, 3.15, -2.0, g, { cast: false }));
  }
  // ================= 4 shelter: cyclone shelter, grey morning after =================
  { const g = set('shelter');
    add(box(60, 0.4, 60), MAT.mudWet, 0, -0.2, -18, g, { cast: false });
    const sh = new THREE.Group(); sh.position.set(0.5, 0, -7.5); g.add(sh);
    for (let i = 0; i < 5; i++) for (const z of [-1.4, 1.4]) add(new THREE.CylinderGeometry(0.22, 0.22, 2.6, 10), MAT.concrete, -4 + i * 2, 1.3, z, sh);
    add(box(9.2, 0.35, 3.6), MAT.concreteD, 0, 2.75, 0, sh);
    const fc = facade(31, '#e8e0cc', 2, 6, { aspect: 0.62, grill: true }), fm = toon({ map: T(fc) });
    add(box(9, 4.2, 3.4), [fm, fm, MAT.concreteD, MAT.concreteD, fm, fm], 0, 5.0, 0, sh); add(box(9.4, 0.3, 3.8), MAT.concreteD, 0, 7.2, 0, sh);
    for (let k = 0; k < 9; k++) add(box(1.2, 0.18, 0.4), MAT.concrete, 5.2 - k * 0.0, 0.15 + k * 0.29, 1.9 - k * 0.4, sh).position.x = 5.0;
    plane(3.2, 0.7, signM(signTex([TEXT.shelter], '#2f8f6a', '#ffffff', 1024, 230)), 0, 6.6, 1.72, sh);
    const cb = dynBoard(1.8, 1.2); const bd = new THREE.Group(); bd.position.set(-2.4, 0, -2.6); g.add(bd);
    for (const sx of [-0.8, 0.8]) add(box(0.08, 2.3, 0.08), MAT.woodD, sx, 1.15, 0, bd);
    plane(1.8, 1.2, cb.m, 0, 1.75, 0.05, bd); add(box(1.95, 1.35, 0.05), MAT.woodD, 0, 1.75, 0.0, bd); ST.shBoard = cb;
    add(box(3.2, 0.5, 0.4), MAT.concrete, 1.6, 0.25, -2.0, g); // low wall with candles (FX)
    for (const [x, z, a] of [[-4.5, -1.0, 0.4], [4.6, -3.5, -0.9], [-5.6, -4.6, 1.4]]) { const br = add(new THREE.CylinderGeometry(0.08, 0.12, 2.6, 7), MAT.trunk, x, 0.12, z, g); br.rotation.set(Math.PI / 2, 0, a); }
    for (const [x, z, a] of [[3.3, -0.4, 0.3], [-3.6, -3.3, -0.5]]) { const ts = add(box(1.3, 0.03, 0.8), MAT.tin, x, 0.05, z, g); ts.rotation.set(0.12, a, 0.05); }
    for (const [x, z, s] of [[0.6, -0.8, 1.3], [-1.2, 0.6, 0.9], [3.2, -4.6, 1.6]]) waterPlane(g, s, s * 0.6, x, 0.03, z);
    palm(g, -7.5, -10, 6.5, 6); palm(g, 7.8, -11, 6, 7); forest(g, -30, 30, -34, -18, 18, 41, { simple: true, kind: 1 });
    add(new THREE.CylinderGeometry(0.2, 0.15, 0.32, 12), col('#2f6fb5'), -1.2, 0.16, 1.6, g); add(new THREE.SphereGeometry(0.3, 10, 8), col('#c9874a'), 1.3, 0.2, 2.2, g).scale.set(1.3, 0.7, 1);
    { const fr = add(new THREE.ConeGeometry(0.3, 2.6, 4), MAT.leafB, -0.2, 0.08, 2.6, g); fr.rotation.set(Math.PI / 2, 0, 1.2); fr.scale.set(1, 1, 0.2); }
    { const ts = add(box(1.1, 0.03, 0.7), MAT.tinR, 2.1, 0.05, 1.0, g); ts.rotation.set(0.1, 0.6, 0.05); } add(new THREE.CylinderGeometry(0.28, 0.22, 0.22, 14), MAT.steel, -2.4, 0.11, 0.6, g);
  }
  // ================= 5 station: forest office on stilts by the river, day =================
  { const g = set('station');
    waterPlane(g, 300, 300, 0, 0, -30);
    add(box(16, 0.5, 9), MAT.mud, -1, -0.05, -3.4, g, { cast: false });
    const st = new THREE.Group(); st.position.set(-2.6, 0, -6.2); g.add(st);
    for (const x of [-2, 0, 2]) for (const z of [-1.2, 1.2]) add(new THREE.CylinderGeometry(0.1, 0.12, 1.4, 8), MAT.woodD, x, 0.7, z, st);
    add(box(5, 0.16, 3), MAT.woodL, 0, 1.45, 0, st); add(box(4.6, 2.2, 2.6), mat(P.planks(3), 2, 2), 0, 2.6, 0, st);
    const rf = new THREE.CylinderGeometry(0.01, 1, 1, 4, 1); rf.rotateY(Math.PI / 4); add(rf, MAT.tinR, 0, 4.25, 0, st).scale.set(4.0, 1.1, 2.6);
    add(box(0.8, 1.5, 0.05), MAT.woodD, -1.2, 2.3, 1.32, st); add(box(0.9, 0.6, 0.05), col('#2a2f45'), 0.8, 2.8, 1.32, st);
    plane(2.4, 0.6, signM(signTex([TEXT.forestOffice], '#2f6a3a', '#ffffff', 1024, 256)), 0, 3.55, 1.33, st);
    plane(1.0, 0.42, signM(logoPlaque(logoImg, '#fbf5e6')), 1.6, 2.0, 1.33, st);
    for (let k = 0; k < 5; k++) add(box(0.9, 0.12, 0.34), MAT.woodL, 2.9, 0.18 + k * 0.28, 1.4 - k * 0.0, st).position.set(2.95 + k * 0.0, 0.2 + k * 0.27, 1.9 - k * 0.32);
    // jetty
    const jt = new THREE.Group(); jt.position.set(3.2, 0, -2.2); g.add(jt); add(box(1.4, 0.1, 6), mat(P.planks(5), 1, 4), 0, 0.5, -2, jt); for (const z of [-4.6, -2.6, -0.6]) for (const x of [-0.6, 0.6]) add(new THREE.CylinderGeometry(0.07, 0.07, 1.4, 6), MAT.woodD, x, 0.1, z, jt);
    boat(g, 5.4, -4.8, 1.5, 0.9, '#2f6f8f');
    forest(g, -30, 30, -40, -16, 46, 51, { simpleZ: -24 }); treeline(g, -48, -60, 60, 0, 9, 6);
    potPlant(g, -5.6, -3.2, 1.4); signPost(g, 2.3, -2.4, [TEXT.noCut], '#fbf5e6', '#c0392b', 1.3, 0.5, -0.2, 1.4);
  }
  // ================= 6 edge: storm wave against the forest edge, side view =================
  { const g = set('edge');
    ST.edgeWater = waterPlane(g, 300, 120, -150 + 1, 0, -20);
    add(box(80, 0.6, 60), MAT.mud, 40.5, -0.25, -20, g, { cast: false });
    ST.edgeTrees = forest(g, 1.8, 40, -20, 2, 60, 61, { simpleZ: -12, pneu: 4 });
    treeline(g, -34, 0, 60, 0, 5, 6);
  }
  // ================= 7 roots: low-tide mud, roots close-up =================
  { const g = set('roots');
    add(box(40, 0.4, 40), MAT.mudNear, 0, -0.2, -12, g, { cast: false });
    const big = mangrove(g, 0.6, -2.8, 1.25, 1, { pneu: 26, stilt: true });
    ST.rootTrees = forest(g, -18, 18, -30, -5, 50, 71, { simpleZ: -16, pneu: 8 }, [[0.6, -2.8, 2]]);
    const r = P.rng(77); for (let k = 0; k < 90; k++) { const x = -3 + r() * 6, z = -3.5 + r() * 3.6; if (Math.hypot(x - 0.6, z + 2.8) < 0.5 || (Math.abs(x) < 0.5 && z > -1.0)) continue; const p = add(G.cone, MAT.trunkL, x, 0.1, z, g, { cast: false }); p.scale.setScalar(0.8 + r() * 0.6); }
    for (const [x, z, s] of [[-1.8, -1.6, 0.8], [2.4, -1.0, 0.6], [-0.8, 0.4, 0.5]]) waterPlane(g, s, s * 0.5, x, 0.01, z);
    treeline(g, -36, -40, 40, 0, 2, 6);
  }
  // ================= 8 lab: wave tank =================
  { const g = set('lab');
    room(g, 9, 8, 3.2, MAT.wallC, MAT.tile, -4.2);
    table(g, 0, -2.4, 4.2, 0.9, 0.8, MAT.steel);
    const tk = new THREE.Group(); tk.position.set(0, 0.84, -2.4); g.add(tk);
    skip(add(box(4.0, 0.7, 0.6), ghost('#cfefff', 0.28), 0, 0.35, 0, tk, { cast: false }));
    for (const sx of [-2, 2]) add(box(0.04, 0.72, 0.62), MAT.steel, sx, 0.36, 0, tk); for (const sz of [-0.3, 0.3]) add(box(4.04, 0.04, 0.04), MAT.steel, 0, 0.72, sz, tk);
    const wt = waterPlane(tk, 3.96, 0.56, 0, 0.34, 0);
    add(box(3.96, 0.33, 0.56), ghost('#4f9fc0', 0.55), 0, 0.165, 0, tk, { cast: false }).userData.ndSkip = true;
    for (let i = 0; i < 9; i++) mangrove(tk, -0.2 + (i % 3) * 0.22, -0.18 + Math.floor(i / 3) * 0.18, 0.09, i % 3, { y: 0.3 });
    plane(0.8, 0.3, signM(signTex([TEXT.m100], '#fbf5e6', '#241726', 1024, 384)), 0.0, 0.62, -1.93, g);
    // two bars: wave height before (red) and after (green) the strip
    const bars = new THREE.Group(); bars.position.set(0, 0.84, -3.4); g.add(bars);
    add(box(4.2, 0.06, 0.3), MAT.woodD, 0, 0, 0, bars);
    ST.barA = add(box(0.4, 1, 0.3), MAT.red, -0.9, 0.5, 0, bars); ST.barB = add(box(0.4, 1, 0.3), col('#3fa060'), 0.9, 0.5, 0, bars); ST.barA.scale.y = 1.4; ST.barA.position.y = 0.7; ST.barB.scale.y = 1.4; ST.barB.position.y = 0.7;
    plane(1.3, 1.0, flatM(winTex('#8fc0ec', '#d8eef8', treesOnWin)), -3.3, 2.0, -4.08, g);
    plane(1.1, 0.46, signM(logoPlaque(logoImg, '#ffffff')), 3.3, 2.4, -4.08, g);
    plane(1.4, 0.45, signM(signTex([TEXT.labSign], '#2f6fb5', '#ffffff', 1024, 330)), 3.3, 1.75, -4.08, g);
    add(box(1.8, 0.05, 0.3), MAT.woodL, -3.3, 1.2, -4.0, g); books(g, -4.1, 1.23, -4.0, 1.6, 9);
    add(box(0.5, 1.6, 0.5), MAT.white, 4.1, 0.8, -1.2, g); potPlant(g, -4.0, -0.6, 1.3);
    skip(add(box(2.4, 0.05, 0.14), glow('#ffffff'), 0, 3.15, -2.0, g, { cast: false }));
  }
  // ================= 9 gauge: tide gauge on the river bank, dusk =================
  { const g = set('gauge');
    ST.gaugeWater = waterPlane(g, 300, 300, 0, 0.6, -40);
    mudBank(g, -5.2, 5, 6, 14, 0).position.y = 0.75;
    const [c, gg] = cv(256, 2048); gg.fillStyle = '#fbf7ea'; gg.fillRect(0, 0, 256, 2048);
    for (let i = 0; i <= 20; i++) { const y = 2048 - i * 100; gg.fillStyle = i % 2 ? '#241726' : '#c0392b'; gg.fillRect(0, y - 8, i % 5 === 0 ? 200 : 120, 16); if (i % 5 === 0) { gg.font = BN(70); gg.fillStyle = '#241726'; gg.fillText(bnDigits(i * 10), 140, y - 30); } }
    gg.strokeStyle = '#241726'; gg.lineWidth = 16; gg.strokeRect(0, 0, 256, 2048);
    const post = add(box(0.2, 3, 0.1), signM(c), -0.4, 0.9, -0.8, g); add(box(0.26, 0.16, 0.16), MAT.woodD, -0.4, 2.45, -0.8, g);
    forest(g, -30, 30, -34, -14, 40, 91, { simpleZ: -20, kind: 0 }); treeline(g, -42, -60, 60, 0, 4, 6);
    boat(g, 3.6, -7, 0.3, 0.9, '#5a3a24'); for (let i = 0; i < 4; i++) bird(g, -3 + i * 1.8, 6 + (i % 2), -16, 1.5);
    add(new THREE.CylinderGeometry(0.06, 0.06, 1.6, 6), MAT.woodD, -3.2, 1.5, -0.6, g); boat(g, 0.9, 1.4, 0.2, 0.55, '#7a4a30'); for (let i = 0; i < 6; i++) { const h = add(G.crown, MAT.leafC, -0.5 + (i % 3) * 0.9, 0.64, 2.2 + Math.floor(i / 3) * 0.8, g, { cast: false }); h.scale.set(0.3, 0.07, 0.25); }
    for (let i = 0; i < 3; i++) { const n = add(box(0.9, 0.02, 0.6), col('#c9b48a'), -3.5 + i * 0.4, 0.77, 1.6 - i * 0.5, g, { cast: false }); n.rotation.y = i; }
  }
  // ================= 10 class: classroom with the Bangladesh map =================
  { const g = set('class');
    room(g, 9, 8, 3.2, MAT.wallA, mat(P.planks(8), 2, 2), -4.2);
    ST.mapMats = [toon({ map: T(bdMap(TEXT, {})) }), toon({ map: T(bdMap(TEXT, { hi: true })) })];
    add(box(1.75, 2.25, 0.04), MAT.woodD, 0.6, 1.75, -4.1, g); ST.classMap = plane(1.6, 2.1, ST.mapMats[0], 0.6, 1.75, -4.06, g);
    plane(2.6, 1.3, MAT.board, -2.6, 1.85, -4.07, g); add(box(2.75, 1.45, 0.04), MAT.woodD, -2.6, 1.85, -4.1, g);
    { const [c, gg] = cv(1024, 512); gg.fillStyle = '#2f4a3a'; gg.fillRect(0, 0, 1024, 512); gg.fillStyle = '#f4f2ec'; gg.font = BN(110); gg.textAlign = 'center'; gg.fillText(TEXT.chalk1, 512, 200); gg.font = BN(70); gg.fillText(TEXT.chalk2, 512, 360); plane(2.5, 1.2, flatM(c), -2.6, 1.85, -4.05, g); }
    plane(1.1, 0.46, signM(logoPlaque(logoImg, '#fff3d6')), 3.2, 2.5, -4.07, g);
    plane(1.3, 1.1, flatM(winTex('#8fc0ec', '#e8f4ff', treesOnWin)), 3.2, 1.55, -4.07, g);
    for (const [x, z] of [[-2.6, -0.4], [2.6, -0.4], [-2.6, 1.2], [2.6, 1.2]]) { add(box(1.6, 0.06, 0.5), MAT.woodL, x, 0.7, z, g); for (const sx of [-0.7, 0.7]) add(box(0.06, 0.7, 0.45), MAT.woodD, x + sx, 0.35, z, g); add(box(1.6, 0.05, 0.3), MAT.woodD, x, 0.42, z + 0.45, g); }
    add(box(3.6, 0.35, 1.6), mat(P.planks(9), 2, 1), -0.4, 0.175, -3.4, g);
    table(g, -2.1, -2.0, 1.3, 0.6, 0.78, MAT.wood); books(g, -2.6, 0.81, -2.0, 0.6, 12);
    add(new THREE.SphereGeometry(0.18, 14, 10), col('#3f86c6'), -1.7, 1.05, -2.0, g);
    const f1 = fan(g, 0, 3.05, -1.5); ST.classFan = f1;
  }
  // ================= 11 nocoast: the same coast without the forest; the surge reaches the villages =================
  { const g = set('nocoast');
    waterPlane(g, 400, 200, 0, 0, -110);
    add(box(80, 0.6, 30), MAT.mud, 0, -0.25, -4, g, { cast: false });
    const r = P.rng(13); for (let i = 0; i < 22; i++) { const s = add(G.stump, MAT.trunk, -16 + r() * 32, 0.1, -6 - r() * 12, g); s.scale.set(1, 0.25 + r() * 0.3, 1); }
    ST.ncTrees = forest(g, -20, 20, -20, -6.5, 36, 14, { simpleZ: -14 });
    // villages, paddy, pond (near side, behind the camera's look line)
    for (const [x, z, w, d] of [[-2.4, 3.8, 3.4, 2.6], [-5.5, 6.5, 4, 3], [4.6, 6.2, 4, 3]]) plane(w, d, MAT.paddy, x, 0.06, z, g, -Math.PI / 2);
    hut(g, -0.6, 9.0, Math.PI + 0.2); hut(g, 2.8, 10.0, Math.PI - 0.3, MAT.bamboo, MAT.tinR); hut(g, -4.0, 10.4, Math.PI + 0.4, MAT.bamboo, col('#b88a4a'));
    plane(26, 14, M.grass, 0, 0.055, 8, g, -Math.PI / 2);
    { const pr = add(new THREE.TorusGeometry(1.0, 0.16, 6, 24), MAT.mud, 1.7, 0.06, 3.4, g, { cast: false }); pr.rotation.x = -Math.PI / 2; pr.scale.set(1.25, 0.8, 1); const pw = add(new THREE.CircleGeometry(1.0, 24), col('#4f86a8'), 1.7, 0.075, 3.4, g, { cast: false }); pw.rotation.x = -Math.PI / 2; pw.scale.set(1.25, 0.8, 1); for (const [lx, lz] of [[1.3, 3.2], [2.1, 3.6], [1.8, 3.0]]) { const lp = add(new THREE.CircleGeometry(0.16, 10), MAT.leafB, lx, 0.085, lz, g, { cast: false }); lp.rotation.x = -Math.PI / 2; } }
    { const r2 = P.rng(31); for (const [px, pz, w, d] of [[-2.4, 3.8, 3.4, 2.6], [-5.5, 6.5, 4, 3], [4.6, 6.2, 4, 3]]) for (let i = 0; i < 35; i++) { const tf = add(G.crown, col('#8cc05a'), px - w / 2 + 0.3 + (i % 7) * (w - 0.6) / 6, 0.16, pz - d / 2 + 0.3 + Math.floor(i / 7) * (d - 0.6) / 4, g, { cast: false }); tf.scale.set(0.16, 0.2, 0.16); } }
    { const hs = add(new THREE.ConeGeometry(0.9, 1.8, 12), col('#d8b860'), -3.6, 0.95, 5.6, g); add(new THREE.CylinderGeometry(0.05, 0.05, 2.2, 6), MAT.woodD, -3.6, 1.1, 5.6, g); }
    { const tw = new THREE.Group(); tw.position.set(0.2, 0, 5.6); g.add(tw); add(new THREE.CylinderGeometry(0.06, 0.06, 0.9, 8), col('#4a6a8a'), 0, 0.45, 0, tw); add(box(0.5, 0.08, 0.12), col('#4a6a8a'), 0.15, 0.85, 0, tw); add(box(0.6, 0.05, 0.6), MAT.concrete, 0, 0.03, 0, tw); }
    for (const sx of [2.2, 4.6]) add(new THREE.CylinderGeometry(0.04, 0.04, 1.8, 6), MAT.woodD, sx, 0.9, 7.2, g);
    { const cl = add(box(2.4, 0.015, 0.015), MAT.black, 3.4, 1.7, 7.2, g); [['#c0392b', 2.6], ['#f2c14e', 3.2], ['#3d7bd9', 3.9]].forEach(([c, x]) => add(box(0.45, 0.6, 0.02), col(c), x, 1.38, 7.2, g)); }
    palm(g, -5.5, 12, 6.2, 8); palm(g, 5.5, 12, 6.6, 9); palm(g, 7.5, -2.6, 6.4, 10);
    ST.distSigns = [signPost(g, -1.25, -1.6, [TEXT.khulna], '#fbf5e6', '#241726', 1.2, 0.45, 0.2, 1.6), signPost(g, 0.3, -2.1, [TEXT.bagerhat], '#fbf5e6', '#241726', 1.3, 0.45, 0, 1.6), signPost(g, 1.85, -1.6, [TEXT.satkhira], '#fbf5e6', '#241726', 1.4, 0.45, -0.2, 1.6)];
    for (let i = 0; i < 5; i++) bird(g, -4 + i * 2.2, 6.5 + (i % 2) * 0.8, -14, 1.6);
    ST.flood = waterPlane(g, 80, 34, 0, -0.4, -2); ST.flood.userData.nd = waterNd;
    for (let i = 0; i < 5; i++) add(box(1.6, 0.6, 1.0), MAT.dirt, -12 + i * 6 + (i % 2) * 1.5, 0.2, -12, g); // broken embankment pieces
  }
  // ================= 12 creek: tiger, deer, crocodile =================
  { const g = set('creek');
    waterPlane(g, 12, 200, 0.6, 0, -60);
    mudBank(g, -4.2, 6, 5, 80, 0); mudBank(g, 6.0, 6, 5, 80, 0);
    add(box(60, 0.6, 80), MAT.mud, -32, -0.25, -40, g, { cast: false }); add(box(60, 0.6, 80), MAT.mud, 34, -0.25, -40, g, { cast: false });
    ST.creekTrees = [...forest(g, -18, -3.2, -40, -3.5, 36, 81, { simpleZ: -18 }), ...forest(g, 5.0, 20, -40, -4, 36, 82, { simpleZ: -18 })];
    treeline(g, -60, -40, 40, 0, 6, 7);
    { const r = P.rng(55); for (let i = 0; i < 12; i++) { const h = add(G.crown, MAT.leafC, -1.5 + r() * 4.5, 0.02, 1.5 - r() * 4, g, { cast: false }); h.scale.set(0.18 + r() * 0.15, 0.05, 0.15 + r() * 0.12); } } boat(g, 2.6, 0.8, 0.5, 0.6, '#5a3a24');
    for (let k = 0; k < 40; k++) { const r = P.rng(k + 3); const x = (k % 2 ? -1 : 1) * (2.2 + r() * 2.5) + 0.6, z = -1 - r() * 10; add(G.cone, MAT.trunkL, x, 0.1, z, g, { cast: false }).scale.setScalar(0.8 + r() * 0.6); }
  }
  // ================= 13 launch: tourists on a launch, sunny river =================
  { const g = set('launch');
    waterPlane(g, 400, 400, 0, 0, -60);
    const L = new THREE.Group(); L.position.set(0, 0, -2.6); g.add(L); ST.launch = L;
    add(box(9, 1.0, 2.6), MAT.white, 0, 0.35, 0, L); const bow = add(new THREE.CylinderGeometry(0.01, 1.3, 2.2, 3, 1), MAT.white, 5.3, 0.35, 0, L); bow.rotation.set(0, 0, -Math.PI / 2); bow.scale.set(1, 1, 1.0);
    add(box(9.1, 0.2, 2.65), col('#2f6fb5'), 0, 0.0, 0, L); add(box(9, 0.08, 2.6), mat(P.planks(6), 4, 1), 0, 0.88, 0, L);
    add(box(4.2, 1.5, 2.2), MAT.white, -2.2, 1.65, 0, L); add(box(4.6, 0.12, 2.6), col('#2f6fb5'), -2.2, 2.45, 0, L);
    for (let i = 0; i < 4; i++) add(box(0.6, 0.45, 0.04), col('#2a2f45'), -3.6 + i * 0.95, 1.85, 1.11, L);
    for (let i = 0; i <= 14; i++) add(box(0.04, 0.6, 0.04), MAT.steel, -4.3 + i * 0.6, 1.18, 1.28, L); add(box(8.6, 0.04, 0.04), MAT.steel, 0, 1.48, 1.28, L);
    add(new THREE.CylinderGeometry(0.05, 0.05, 2.6, 8), MAT.steel, -3.8, 3.7, 0, L);
    const fl = plane(1.1, 0.46, signM(logoPlaque(logoImg, '#fbf5e6')), -3.22, 4.6, 0, L); fl.material.side = THREE.DoubleSide; ST.launchFlag = fl;
    add(box(0.5, 0.5, 0.4), col('#e8a33a'), 2.6, 1.15, -0.6, L);
    plane(2.6, 0.5, signM(signTex([TEXT.launchName], '#ffffff', '#2f6fb5', 1024, 200, { border: '#ffffff' })), 1.2, 0.45, 1.31, L);
    for (const x of [-3.6, -1.2, 3.6]) { const lr = add(new THREE.TorusGeometry(0.22, 0.07, 8, 20), col('#e8682e'), x, 0.5, 1.34, L); }
    for (let i = 0; i < 7; i++) add(new THREE.CircleGeometry(0.09, 12), col('#2a2f45'), -3.9 + i * 0.6, 0.62, 1.31, L, { cast: false }).position.x += 0;
    forest(g, -40, 40, -40, -16, 60, 101, { simpleZ: -22 }); treeline(g, -48, -70, 70, 0, 8, 6);
    boat(g, 8, -9, 0.3, 0.9, '#5a3a24'); boat(g, -9, -12, -0.3, 0.8, '#7a4a30', false);
    ST.launchBirds = [bird(g, -2, 5.5, -10, 1.4), bird(g, 1, 6.2, -12, 1.3), bird(g, 4, 5.2, -9, 1.2)];
  }
  // ================= 14 storms: forest wall seen from the sea, three storms =================
  { const g = set('storms');
    waterPlane(g, 400, 200, 0, 0, 40);
    add(box(120, 0.6, 60), MAT.mud, 0, -0.25, -34, g, { cast: false });
    ST.stormTrees = forest(g, -24, 24, -36, -4.5, 70, 111, { simpleZ: -18, pneu: 3 });
    treeline(g, -44, -60, 60, 0, 12, 7);
  }
  // ================= 15 regrow: broken forest patch that turns green =================
  { const g = set('regrow');
    add(box(60, 0.6, 60), MAT.mud, 0, -0.25, -20, g, { cast: false });
    waterPlane(g, 200, 40, 0, -0.02, 22);
    ST.regrow = forest(g, -12, 12, -22, -3.5, 34, 121, { simpleZ: -30 });
    ST.regrow.forEach((t, i) => { t.g.userData.tilt = ((i * 37) % 7 - 3) * 0.12; });
    ST.logs = []; { const r = P.rng(9); for (let i = 0; i < 10; i++) { const lg = add(new THREE.CylinderGeometry(0.12, 0.15, 2.4 + r() * 1.5, 7), MAT.trunk, -8 + r() * 16, 0.12, -4 - r() * 12, g); lg.rotation.set(Math.PI / 2, 0, r() * 3); ST.logs.push(lg); } }
    treeline(g, -40, -50, 50, 0, 14, 6);
  }
  // ================= 16 sunset: embankment, a girl plants a sapling =================
  { const g = set('sunset');
    waterPlane(g, 400, 200, 0, 0, -102);
    const em = new THREE.Shape(); em.moveTo(-1.8, 0); em.lineTo(1.8, 0); em.lineTo(0.9, 1.0); em.lineTo(-0.9, 1.0); const eg = new THREE.ExtrudeGeometry(em, { depth: 120, bevelEnabled: false }); eg.translate(0, -1.0, -60); eg.rotateY(Math.PI / 2);
    add(eg, MAT.grass, 0, 0, -1.2, g, { cast: false });
    add(box(120, 0.6, 3.5), MAT.mud, 0, -0.55, -4.0, g, { cast: false });
    add(box(120, 0.6, 30), MAT.paddy, 0, -0.6, 16, g, { cast: false });
    forest(g, -40, 40, -40, -18, 50, 131, { simpleZ: -24 }); treeline(g, -48, -70, 70, 0, 15, 6);
    for (let i = 0; i < 12; i++) { const x = -10 + i * 1.7, z = -4.4 + (i % 2) * 0.6; mangrove(g, x, z, 0.16 + (i % 3) * 0.03, 2, { roots: false, y: -0.25 }); }
    hut(g, -7.5, 4.5, 0.3); palm(g, 6.5, 3.6, 6.8, 12); boat(g, 4.5, -8, 0.2, 0.9, '#5a3a24'); boat(g, -3.5, -11, -0.3, 0.9, '#7a4a30', false); boat(g, 1.5, -14, 0.1, 0.8, '#5a3a24');
    for (let i = 0; i < 5; i++) bird(g, -6 + i * 2.4, 7 + (i % 2), -18, 1.5);
    add(new THREE.CylinderGeometry(0.03, 0.03, 0.5, 6), MAT.woodL, 0.85, -0.05, -1.95, g); // stake for the sapling
    potPlant(g, -1.6, -1.3, 0.8);
  }
  return { S, ST };
}
