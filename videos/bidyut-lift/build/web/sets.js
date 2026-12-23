// JR "bidyut-lift": all sets of the short. Every set is built at the origin; only the current shot's set is visible.
// Original designs; no real brand logos (shop names are plain painted text). Painted canvas textures in the kit's flat style.
import * as THREE from './lib/three.module.js';
import * as P from './paint.js';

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
      if (opts.shopRow && y === rows - 1) continue;
      g.fillStyle = '#2a2f45'; g.fillRect(wx, wy, ww, wh);
      g.fillStyle = r() < (opts.lit ?? 0.35) ? (opts.warm ? '#ffd58a' : '#7fa6c9') : '#3a4566'; g.fillRect(wx + 4, wy + 4, ww - 8, wh - 8);
      g.strokeStyle = '#1b1822'; g.lineWidth = 4; g.strokeRect(wx, wy, ww, wh); g.beginPath(); g.moveTo(wx + ww / 2, wy); g.lineTo(wx + ww / 2, wy + wh); g.stroke();
      if (opts.grill) { g.strokeStyle = 'rgba(30,28,34,.8)'; g.lineWidth = 2; for (let k = 1; k < 5; k++) { g.beginPath(); g.moveTo(wx + k * ww / 5, wy); g.lineTo(wx + k * ww / 5, wy + wh); g.stroke(); } }
      if (r() < 0.25) { g.fillStyle = '#d8d6cf'; g.fillRect(wx + ww * 0.15, wy + wh + 4, ww * 0.5, rh * 0.14); g.strokeStyle = '#1b1822'; g.lineWidth = 3; g.strokeRect(wx + ww * 0.15, wy + wh + 4, ww * 0.5, rh * 0.14); }
      if (opts.balcony && r() < 0.5) { g.fillStyle = 'rgba(30,28,34,.85)'; g.fillRect(wx - 6, wy + wh * 0.7, ww + 12, 5); for (let k = 0; k <= 6; k++) g.fillRect(wx - 6 + k * (ww + 12) / 6, wy + wh * 0.7, 3, wh * 0.3 + 6); }
      if (opts.clothes && r() < 0.3) { const cs = ['#d94b4b', '#3d7bd9', '#f2c14e', '#4aa36b']; for (let k = 0; k < 3; k++) { g.fillStyle = cs[(r() * 4) | 0]; g.fillRect(wx + k * ww / 3, wy + wh * 0.72, ww / 3 - 4, rh * 0.22); } }
    }
  }
  if (opts.shopRow) { const y = my + (rows - 1) * rh; g.fillStyle = '#5a4a3a'; g.fillRect(mx, y + 10, 512 - 2 * mx, rh - 18); g.fillStyle = '#7a7470'; for (let k = 0; k < 14; k++) g.fillRect(mx + 4, y + 16 + k * (rh - 30) / 14, 512 - 2 * mx - 8, 3); }
  g.strokeStyle = 'rgba(20,16,22,.55)'; g.lineWidth = 6; g.strokeRect(0, 0, 512, H);
  return c;
}
function signTex(lines, bg, fg, w = 1024, h = 320, opts = {}) {
  const [c, g] = cv(w, h); g.fillStyle = bg; g.fillRect(0, 0, w, h);
  if (opts.border !== false) { g.strokeStyle = opts.border || '#241726'; g.lineWidth = 18; g.strokeRect(9, 9, w - 18, h - 18); }
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
  const n = lines.length; lines.forEach((t, i) => { let s = (opts.sizes && opts.sizes[i]) || opts.size || h * 0.5 / n; g.font = BN(s); while (g.measureText(t).width > w * 0.86 && s > 10) { s -= 4; g.font = BN(s); } g.fillText(t, w / 2, h * (i + 0.55) / n); });
  return c;
}
function paperSign(lines) { // hand-written paper notice with tape
  const [c, g] = cv(1024, 640); g.fillStyle = '#fbf7ea'; g.fillRect(0, 0, 1024, 640);
  g.strokeStyle = 'rgba(0,0,0,.12)'; g.lineWidth = 3; for (let y = 90; y < 640; y += 70) { g.beginPath(); g.moveTo(30, y); g.lineTo(994, y); g.stroke(); }
  g.fillStyle = '#c0392b'; g.textAlign = 'center'; g.textBaseline = 'middle';
  lines.forEach((t, i) => { let s = 190; g.font = BN(s); while (g.measureText(t).width > 900) { s -= 6; g.font = BN(s); } g.fillText(t, 512, 640 * (i + 0.5) / lines.length + 10); });
  g.strokeStyle = '#241726'; g.lineWidth = 14; g.strokeRect(7, 7, 1010, 626); return c;
}
function floorTiles(a = '#d9cdb8', b = '#c9bba3') { const [c, g] = cv(512, 512); for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.fillStyle = (x + y) % 2 ? a : b; g.fillRect(x * 128, y * 128, 128, 128); } g.strokeStyle = 'rgba(36,23,38,.35)'; g.lineWidth = 4; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 512); g.moveTo(0, i * 128); g.lineTo(512, i * 128); g.stroke(); } return c; }
function wallpaper(col = '#e9d8b8', seed = 4) { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = col; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(0,0,0,.04)'; g.fillRect(r() * 512, r() * 512, 40 + r() * 80, 4); } return c; }
function asphalt(seed = 3, lane = true) { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = '#5b5a60'; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? '#4f4e55' : '#68676d'; g.fillRect(r() * 512, r() * 512, 3, 3); } if (lane) { g.fillStyle = '#efe6c8'; for (let y = 0; y < 512; y += 128) g.fillRect(246, y + 20, 20, 70); } return c; }
function logoPlaque(img, bg = '#fbf5e6') { const [c, g] = cv(1024, 420); g.fillStyle = bg; g.fillRect(0, 0, 1024, 420); g.strokeStyle = '#241726'; g.lineWidth = 16; g.strokeRect(8, 8, 1008, 404);
  const s = Math.min(900 / img.width, 330 / img.height); g.drawImage(img, 512 - img.width * s / 2, 210 - img.height * s / 2, img.width * s, img.height * s); return c; }
function shelfGoods(seed = 6, bg = '#e8dcc4') { const [c, g] = cv(1024, 512), r = P.rng(seed), cs = ['#e9f2fb', '#fff3d6', '#f8e6ee', '#e2f4e6', '#fbe0c8', '#f2c14e', '#d94b4b', '#3d7bd9']; g.fillStyle = bg; g.fillRect(0, 0, 1024, 512);
  for (let row = 0; row < 3; row++) { let x = 10; while (x < 1000) { const w = 40 + r() * 70, h = 70 + r() * 70, y = (row + 1) * 168 - h - 10; g.fillStyle = cs[(r() * 8) | 0]; g.fillRect(x, y, w, h); g.strokeStyle = '#241726'; g.lineWidth = 4; g.strokeRect(x, y, w, h); g.fillStyle = ['#c0392b', '#2f6fb5', '#4aa36b', '#ffffff'][(r() * 4) | 0]; g.fillRect(x + 6, y + 14, w - 12, 12); x += w + 6; } g.fillStyle = '#8a5a34'; g.fillRect(0, (row + 1) * 168 - 10, 1024, 14); }
  return c; }
function posterTex(seed, lines, bg, fg) { const [c, g] = cv(512, 700); g.fillStyle = bg; g.fillRect(0, 0, 512, 700); const r = P.rng(seed);
  g.fillStyle = 'rgba(255,255,255,.25)'; for (let i = 0; i < 5; i++) { g.beginPath(); g.arc(r() * 512, 200 + r() * 300, 40 + r() * 90, 0, 7); g.fill(); }
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; lines.forEach((t, i) => { let s = 86; g.font = BN(s); while (g.measureText(t).width > 460) { s -= 4; g.font = BN(s); } g.fillText(t, 256, 110 + i * 110); });
  g.strokeStyle = '#241726'; g.lineWidth = 14; g.strokeRect(7, 7, 498, 686); return c; }
function busSide(TEXT, logoImg, body = '#2f8f6a', stripe = '#f2c14e', night = false) { // 1024x320 side: windows + stripe + JR logo + destination
  const [c, g] = cv(1536, 400); g.fillStyle = body; g.fillRect(0, 0, 1536, 400);
  g.fillStyle = stripe; g.fillRect(0, 250, 1536, 46); g.fillStyle = '#fbf5e6'; g.fillRect(0, 300, 1536, 12);
  for (let i = 0; i < 9; i++) { const x = 40 + i * 162; g.fillStyle = '#1e2436'; g.fillRect(x, 50, 140, 150); g.fillStyle = night ? (i % 3 ? '#ffd58a' : '#c8a060') : (i % 2 ? '#8fb6d8' : '#a8c8e2'); g.fillRect(x + 8, 58, 124, 134); g.strokeStyle = '#141018'; g.lineWidth = 8; g.strokeRect(x, 50, 140, 150); }
  const s = 170 / logoImg.height; g.fillStyle = '#141018'; g.fillRect(1120, 208, 300, 92); g.drawImage(logoImg, 1270 - logoImg.width * s * 0.42, 212, logoImg.width * s * 0.84, 170 * 0.84 * 0.5 + 2);
  g.fillStyle = '#ffffff'; g.font = BN(64); g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(TEXT.busName, 60, 273);
  g.strokeStyle = '#141018'; g.lineWidth = 12; g.strokeRect(6, 6, 1524, 388); return c; }
function busFront(TEXT) { const [c, g] = cv(512, 512); g.fillStyle = '#2f8f6a'; g.fillRect(0, 0, 512, 512); g.fillStyle = '#1e2436'; g.fillRect(30, 60, 452, 230); g.fillStyle = '#9cc0dc'; g.fillRect(40, 70, 432, 210);
  g.fillStyle = '#141018'; g.fillRect(30, 10, 452, 46); g.fillStyle = '#ffcf5a'; g.font = BN(34); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(TEXT.busDest, 256, 34);
  for (const x of [80, 432]) { g.fillStyle = '#fff4c8'; g.beginPath(); g.arc(x, 390, 34, 0, 7); g.fill(); g.strokeStyle = '#141018'; g.lineWidth = 8; g.stroke(); }
  g.fillStyle = '#c8ccd2'; g.fillRect(150, 370, 212, 50); g.strokeStyle = '#141018'; g.lineWidth = 10; g.strokeRect(5, 5, 502, 502); return c; }

// ---------- build ----------
export function buildSets(K) {
  const { add, tbox, box, toon, M, scene, TEXT, logoImg } = K;
  const T = (c, rx = 1, ry = 1) => P.tex(c, rx, ry);
  const mat = (c, rx, ry, extra = {}) => toon({ map: T(c, rx, ry), ...extra });
  const col = (c) => toon({ color: c });
  const S = {}; const set = (id) => { const g = new THREE.Group(); g.visible = false; scene.add(g); S[id] = g; return g; };
  const ST = {};
  const plane = (w, h, m, x, y, z, parent, rotX = 0, rotY = 0, opts = {}) => { const p = add(new THREE.PlaneGeometry(w, h), m, x, y, z, parent, { cast: false, ...opts }); p.rotation.set(rotX, rotY, 0); return p; };
  const signM = (c) => toon({ map: T(c) });
  const skip = (m) => { m.userData.ndSkip = true; m.castShadow = false; return m; };
  const glow = (c) => new THREE.MeshBasicMaterial({ color: c, toneMapped: false });
  const flatTex = (c) => new THREE.MeshBasicMaterial({ map: T(c), toneMapped: false });
  const MAT = {
    asphalt: mat(asphalt(), 2, 10), asphaltN: mat(asphalt(5, false), 4, 4), path: mat(P.stone(21, 30, 8, 70, 96, 96), 4, 20), dirt: M.dirt, grass: M.grass,
    concrete: col('#b9b4aa'), concreteD: col('#8e8a82'), steel: col('#9aa3ad'), glass: toon({ color: '#9cc6e6', transparent: true, opacity: 0.45 }),
    wood: col('#8a5a34'), woodL: col('#b98a58'), woodD: col('#5a3a24'), red: col('#c0392b'), white: col('#f4f1ea'), black: col('#2a2630'), tank: col('#2f3136'),
    tile: mat(floorTiles(), 3, 3), tileB: mat(floorTiles('#bcd0d8', '#a9bec8'), 3, 3), wallA: mat(wallpaper('#efdcb6'), 2, 2), wallB: mat(wallpaper('#d6e4e0', 7), 2, 2), wallC: mat(wallpaper('#f0e6d6', 9), 2, 2), wallD: mat(wallpaper('#cfe0c8', 11), 2, 2),
    pole: col('#7d7a74'), wire: col('#1e1c22'), green: col('#5c8a3c'), leaf: col('#4f8a3a'), trunk: col('#6a4a32'), sack: col('#e8dcb8'), bamboo: col('#d8b56a'), clay: col('#b5653a'),
    mud: mat(P.plaster(40, 26), 1, 1), tin: col('#8a9aa8'), hay: col('#d9b85a'),
  };
  const logoM = signM(logoPlaque(logoImg));
  const FCACHE = new Map();
  const fac = (seed, base, rows, cols, o = {}) => { const key = [base, rows, cols, !!o.balcony, !!o.warm, !!o.grill, !!o.clothes, !!o.shopRow, o.lit, seed % 4].join('|');
    if (FCACHE.has(key)) return FCACHE.get(key); const c = facade(seed, base, rows, cols, o), v = { side: toon({ map: T(c) }), top: MAT.concreteD }; FCACHE.set(key, v); return v; };
  const building = (parent, x, z, w, d, h, seed, base, o = {}) => {
    const rows = Math.max(2, Math.round(h / 3.1)), cols = Math.max(2, Math.round(w / 2.4)), F = fac(seed, base, rows, cols, { aspect: h / w, ...o });
    const grp = new THREE.Group(); grp.position.set(x, 0, z); parent.add(grp);
    add(box(w, h, d), [F.side, F.side, F.top, F.top, F.side, F.side], 0, h / 2, 0, grp);
    if (o.parapet !== false) add(box(w + 0.1, 0.5, d + 0.1), MAT.concreteD, 0, h + 0.25, 0, grp);
    if (o.tank) add(new THREE.CylinderGeometry(0.7, 0.7, 1.2, 12), MAT.tank, w * 0.25, h + 0.6, 0, grp);
    return grp; };
  const BASES = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8', '#f2c9b8', '#d4cfc4', '#c9d6c0'];
  const tree = (parent, x, z, h = 5, s = 1) => { add(new THREE.CylinderGeometry(0.14 * s, 0.2 * s, h * 0.5, 7), MAT.trunk, x, h * 0.25, z, parent); const c = add(new THREE.SphereGeometry(1.4 * s, 12, 9), MAT.leaf, x, h * 0.62, z, parent); c.scale.y = 0.85; return c; };
  const pole = (parent, x, z, h = 7.5, lamp = false) => { add(new THREE.CylinderGeometry(0.09, 0.13, h, 8), MAT.pole, x, h / 2, z, parent); add(box(1.4, 0.1, 0.1), MAT.pole, x, h - 0.5, z, parent); add(new THREE.CylinderGeometry(0.22, 0.22, 0.5, 10), MAT.black, x + 0.25, h - 1.2, z, parent);
    if (lamp) skip(add(new THREE.SphereGeometry(0.16, 10, 8), glow('#ffe2a0'), x - 0.55, h - 0.62, z, parent, { cast: false })); return [x, h - 0.5, z]; };
  const wire = (parent, a, b, sag = 0.5, rad = 0.018, m = MAT.wire) => { const pts = []; for (let i = 0; i <= 16; i++) { const t = i / 16; pts.push(new THREE.Vector3(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - Math.sin(t * Math.PI) * sag, a[2] + (b[2] - a[2]) * t)); }
    return add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 20, rad, 5), m, 0, 0, 0, parent, { cast: false }); };
  const rickshaw = (parent, x, z, rotY = 0, hood = '#c0392b') => {
    const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; parent.add(g);
    for (const [wx, wz] of [[-0.55, 0.55], [-0.55, -0.55], [1.05, 0]]) add(new THREE.TorusGeometry(0.33, 0.04, 6, 20), MAT.black, wx, 0.36, wz, g);
    add(box(0.9, 0.08, 1.0), col('#3d7bd9'), -0.55, 0.75, 0, g); add(box(0.5, 0.35, 0.95), col('#e8a33a'), -0.6, 0.95, 0, g); add(box(0.12, 0.55, 0.95), col('#e8a33a'), -0.95, 1.2, 0, g);
    const h = add(new THREE.SphereGeometry(0.62, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), col(hood), -0.75, 1.35, 0, g); h.scale.set(0.9, 0.9, 0.85); h.rotation.z = 0.5;
    add(box(1.4, 0.06, 0.06), MAT.steel, 0.35, 0.72, 0, g); add(box(0.32, 0.06, 0.24), MAT.black, 0.75, 1.0, 0, g); add(box(0.06, 0.7, 0.06), MAT.steel, 1.05, 0.75, 0, g); add(box(0.06, 0.06, 0.6), MAT.steel, 1.05, 1.1, 0, g);
    return g; };
  const bus = (parent, x, z, rotY = 0, night = false) => { // 2.5 w x 3 h x 10 l, front faces +x (local)
    const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; parent.add(g); const sm = night ? busSideN : busSideM, body = col('#2f8f6a');
    add(box(10, 2.6, 2.5), [busFrontM, body, col('#e8e6e0'), body, sm, sm], 0, 1.75, 0, g);
    for (const wx of [-3.2, 3.2]) for (const wz of [-1.2, 1.2]) { const w = add(new THREE.CylinderGeometry(0.5, 0.5, 0.3, 16), MAT.black, wx, 0.5, wz, g); w.rotation.x = Math.PI / 2; }
    add(box(3, 0.4, 1.8), col('#6a6a72'), -1, 3.25, 0, g); // roof rack
    if (night) for (const wz of [-0.8, 0.8]) skip(add(new THREE.SphereGeometry(0.16, 10, 8), glow('#fff4c8'), 5.02, 0.9, wz, g, { cast: false }));
    return g; };
  const table = (parent, x, z, w = 1.6, d = 0.9, h = 0.76, m = MAT.wood) => { const g = new THREE.Group(); g.position.set(x, 0, z); parent.add(g); add(box(w, 0.07, d), m, 0, h, 0, g); for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(box(0.07, h, 0.07), m, sx * (w / 2 - 0.08), h / 2, sz * (d / 2 - 0.08), g); return g; };
  const chair = (parent, x, z, rotY = 0, c = MAT.black) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; parent.add(g); add(box(0.45, 0.06, 0.45), c, 0, 0.46, 0, g); add(box(0.45, 0.5, 0.06), c, 0, 0.75, -0.2, g); for (const sx of [-0.18, 0.18]) for (const sz of [-0.18, 0.18]) add(box(0.04, 0.46, 0.04), MAT.steel, sx, 0.23, sz, g); return g; };
  const room = (g, w, d, h, wallM, floorM, z0 = -3.2) => { add(tbox(w, h, 0.2, 2), wallM, 0, h / 2, z0, g); for (const s of [-1, 1]) add(tbox(0.2, h, d, 2), wallM, s * w / 2, h / 2, z0 + d / 2, g); const fl = add(new THREE.PlaneGeometry(w, d + 2), floorM, 0, 0, z0 + d / 2, g, { cast: false }); fl.rotation.x = -Math.PI / 2; };
  const ground = (g, m = MAT.dirt, w = 160, d = 160) => { const gr = add(new THREE.PlaneGeometry(w, d), m, 0, 0, -d / 2 + 10, g, { cast: false }); gr.rotation.x = -Math.PI / 2; return gr; };
  const dynBoard = (w, h, px = 1024) => { const [c, g2] = cv(px, Math.round(px * h / w)); const t = T(c); return { c, g: g2, t, m: new THREE.MeshBasicMaterial({ map: t, toneMapped: false }), last: '' }; };
  const bulb = (parent, x, y, z, c = '#fff4d6', r = 0.07) => skip(add(new THREE.SphereGeometry(r, 10, 8), glow(c), x, y, z, parent, { cast: false }));
  const fan = (parent, x, y, z) => { const f = new THREE.Group(); f.position.set(x, y, z); parent.add(f); add(new THREE.CylinderGeometry(0.15, 0.15, 0.12, 12), MAT.white, 0, 0, 0, f); for (let k = 0; k < 3; k++) { const b = add(box(1.1, 0.02, 0.16), MAT.white, 0, 0, 0, f); b.rotation.y = k * 2.094; b.geometry.translate(0.6, 0, 0); } add(new THREE.CylinderGeometry(0.02, 0.02, 0.3, 6), MAT.steel, 0, 0.18, 0, f); return f; };
  const plant = (parent, x, z, s = 1) => { add(new THREE.CylinderGeometry(0.25 * s, 0.18 * s, 0.4 * s, 10), MAT.clay, x, 0.2 * s, z, parent); add(new THREE.SphereGeometry(0.34 * s, 10, 8), MAT.leaf, x, 0.62 * s, z, parent); };
  const cityRing = (g, seed, n, r0, r1, yOff = 0, o = {}) => { const r = P.rng(seed); for (let i = 0; i < n; i++) { const a = -Math.PI * (0.05 + r() * 0.9), d = r0 + r() * (r1 - r0), x = Math.cos(a) * d, z = Math.sin(a) * d; const h = 8 + r() * 26; building(g, x, z, 5 + r() * 6, 5 + r() * 5, h, seed * 10 + i, BASES[i % 8], { tank: r() < 0.4, ...o }).position.y += yOff; } };
  // ---------- bidyut-lift helpers ----------
  ST.update = {};
  const steelTex = (seed = 3, base = '#93a0b0') => { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = base; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 160; i++) { g.fillStyle = r() < 0.5 ? 'rgba(255,255,255,.05)' : 'rgba(0,0,0,.05)'; g.fillRect(r() * 512, 0, 1 + r() * 3, 512); } g.strokeStyle = '#4a5464'; g.lineWidth = 6; for (const x of [0, 256, 512]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 512); g.stroke(); } g.strokeStyle = 'rgba(255,255,255,.35)'; g.lineWidth = 3; for (const x of [5, 261]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 512); g.stroke(); } return c; };
  const steelM = (rx = 1, ry = 1, base) => mat(steelTex(3, base), rx, ry);
  const cyl = (r0, r1, h, m, x, y, z, p, seg = 12) => add(new THREE.CylinderGeometry(r0, r1, h, seg), m, x, y, z, p);
  const G = (x, y, z, parent) => { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); return g; };
  const sign = (lines, bg, fg, w, h, x, y, z, parent, o = {}) => plane(w, h, signM(signTex(lines, bg, fg, 768, Math.round(768 * h / w), o)), x, y, z, parent, 0, o.rotY || 0);
  const bd = bnDigits;
  // night window view: skyline that is dark or lit
  const skyline = (lit, seed = 5, w = 512, h = 512) => { const [c, g] = cv(w, h), r = P.rng(seed); const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#0b1538'); gr.addColorStop(1, lit ? '#3a4a8a' : '#26356e'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#f4ecc8'; g.beginPath(); g.arc(w * 0.72, h * 0.2, 26, 0, 7); g.fill(); for (let i = 0; i < 30; i++) { g.fillRect(r() * w, r() * h * 0.5, 3, 3); }
    for (let k = 0, x = 0; x < w; k++) { const bw = 40 + r() * 50, bh = h * (0.25 + r() * 0.35); g.fillStyle = k % 2 ? '#10182f' : '#172244'; g.fillRect(x, h - bh, bw, bh); for (let yy = h - bh + 12; yy < h - 10; yy += 26) for (let xx = x + 8; xx < x + bw - 12; xx += 20) { g.fillStyle = lit && r() < 0.7 ? '#ffd58a' : '#22305a'; g.fillRect(xx, yy, 10, 14); } x += bw; } return c; };
  const window_ = (w, h, x, y, z, parent, lit = false, rotY = 0) => { const g = G(x, y, z, parent); g.rotation.y = rotY; const m = plane(w, h, flatTex(skyline(lit, 5)), 0, 0, 0.01, g); add(box(w + 0.12, 0.08, 0.1), MAT.woodD, 0, h / 2, 0, g); add(box(w + 0.12, 0.08, 0.1), MAT.woodD, 0, -h / 2, 0, g); for (const sx of [-w / 2, 0, w / 2]) add(box(0.05, h, 0.06), MAT.woodD, sx, 0, 0.03, g); return m; };
  // lift button panel texture (static, small panels)
  const panelTex = (g, w, h, press) => { g.fillStyle = '#aeb9c6'; g.fillRect(0, 0, w, h); g.strokeStyle = '#241726'; g.lineWidth = w * 0.03; g.strokeRect(0, 0, w, h);
    g.fillStyle = '#10131c'; g.fillRect(w * 0.18, h * 0.05, w * 0.64, h * 0.13); g.strokeRect(w * 0.18, h * 0.05, w * 0.64, h * 0.13); g.fillStyle = '#4a1a1c'; g.font = BN(h * 0.09); g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('- -', w / 2, h * 0.115);
    for (let i = 0; i < 9; i++) { const x = w * (0.24 + (i % 3) * 0.26), y = h * (0.56 - Math.floor(i / 3) * 0.14); g.beginPath(); g.arc(x, y, w * 0.095, 0, 7); g.fillStyle = '#e9edf2'; g.fill(); g.lineWidth = w * 0.016; g.stroke(); g.fillStyle = '#241726'; g.font = BN(w * 0.12); g.fillText(bd(i + 1), x, y + w * 0.012); }
    const x = w * 0.5, y = h * 0.84; g.beginPath(); g.arc(x, y, w * 0.17, 0, 7); g.fillStyle = press ? '#ff3b2f' : '#c0392b'; g.fill(); g.lineWidth = w * 0.025; g.stroke(); if (press) { g.beginPath(); g.arc(x, y, w * 0.21, 0, 7); g.lineWidth = w * 0.03; g.strokeStyle = '#ffd23a'; g.stroke(); g.strokeStyle = '#241726'; }
    g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(x - w * 0.085, y + w * 0.05); g.quadraticCurveTo(x - w * 0.06, y + w * 0.03, x - w * 0.055, y - w * 0.02); g.arc(x, y - w * 0.02, w * 0.055, Math.PI, 0); g.quadraticCurveTo(x + w * 0.06, y + w * 0.03, x + w * 0.085, y + w * 0.05); g.closePath(); g.fill(); g.beginPath(); g.arc(x, y + w * 0.07, w * 0.022, 0, 7); g.fill();
    g.fillStyle = '#241726'; g.font = BN(w * 0.1); g.fillText(TEXT.alarm, x, h * 0.672); };
  const smallPanel = () => { const [c, g] = cv(384, 640); panelTex(g, 384, 640, false); return signM(c); };

  // ================= lift: inside the car, looking at the back wall =================
  const liftShell = (g, door) => { const SM = steelM(2, 1.5), SD = steelM(2, 1.5, '#7f8c9e'); for (const s of [-1, 1]) add(box(0.06, 2.5, 3.2), SD, s * 0.98, 1.25, -0.1, g); if (!door) add(box(2.0, 2.5, 0.06), SM, 0, 1.25, -1.65, g);
    const fl = plane(2, 3.4, mat(floorTiles('#6a6f7a', '#5c616c'), 2, 3), 0, 0, 0, g, -Math.PI / 2); add(box(2, 0.05, 3.2), col('#5a6474'), 0, 2.52, -0.1, g, { cast: false }); add(box(0.9, 0.04, 0.35), col('#38404e'), 0, 2.48, -0.7, g); return fl; };
  { const g = set('lift'); liftShell(g);
    add(box(1.8, 0.05, 0.05), MAT.steel, 0, 0.95, -1.5, g); for (const s of [-0.7, 0.7]) add(box(0.05, 0.05, 0.14), MAT.steel, s, 0.95, -1.56, g);
    plane(0.62, 0.26, logoM, 0.55, 2.02, -1.6, g);
    sign(TEXT.liftRule, '#f4f1ea', '#c0392b', 0.5, 0.62, 0.62, 1.42, -1.6, g, { sizes: [130, 100, 100] });
    sign([TEXT.capacity], '#2f6fb5', '#ffffff', 0.56, 0.2, -0.58, 2.05, -1.6, g, { size: 90 });
    const ds = sign([TEXT.notice, TEXT.notice2], '#fff3d6', '#241726', 0.46, 0.58, -0.66, 1.5, -1.6, g, { sizes: [110, 84] });
    plane(0.36, 0.6, smallPanel(), -0.94, 1.35, -0.75, g, 0, Math.PI / 2);
  }
  // ================= door: inside the car, looking at the doors =================
  { const g = set('door'); liftShell(g, true); const DM = steelM(1, 1, '#a9b5c4');
    for (const s of [-1, 1]) add(box(0.34, 2.5, 0.1), col('#6f7b8c'), s * 0.83, 1.25, -1.6, g); add(box(2, 0.4, 0.1), col('#6f7b8c'), 0, 2.32, -1.6, g);
    ST.leafL = add(box(0.68, 2.12, 0.06), DM, -0.34, 1.06, -1.66, g); ST.leafR = add(box(0.68, 2.12, 0.06), DM, 0.34, 1.06, -1.66, g);
    for (const [l, s] of [[ST.leafL, 1], [ST.leafR, -1]]) add(box(0.03, 2.1, 0.08), MAT.black, s * 0.325, 0, 0.005, l);
    ST.gapBack = plane(1.6, 2.2, new THREE.MeshBasicMaterial({ color: '#0a0d16', toneMapped: false }), 0, 1.1, -2.0, g);
    add(box(0.7, 0.24, 0.05), MAT.black, 0, 2.3, -1.54, g); sign(['- -'], '#10131c', '#7a2a2c', 0.64, 0.19, 0, 2.3, -1.51, g, { size: 130, border: false });
    plane(0.26, 0.44, smallPanel(), 0.83, 1.3, -1.54, g); sign([TEXT.noPull], '#c0392b', '#ffffff', 0.3, 0.36, -0.83, 1.62, -1.54, g, { size: 90 });
    const [bc, bg] = cv(256, 512); const gr = bg.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, 'rgba(255,200,90,.75)'); gr.addColorStop(1, 'rgba(255,190,80,0)'); bg.fillStyle = gr; bg.beginPath(); bg.moveTo(116, 0); bg.lineTo(140, 0); bg.lineTo(256, 512); bg.lineTo(0, 512); bg.fill();
    ST.beam = skip(plane(1.7, 2.9, new THREE.MeshBasicMaterial({ map: T(bc), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }), 0, 0.03, -0.15, g, -Math.PI / 2));
    ST.update.door = (W) => { const d = W.gap / 2; ST.leafL.position.x = -0.34 - d; ST.leafR.position.x = 0.34 + d; ST.gapBack.material.color.set(W.gold > 0.02 ? '#ffc860' : '#0a0d16').multiplyScalar(W.gold > 0.02 ? 0.25 + 0.75 * W.gold : 1); ST.beam.visible = W.gold > 0.02; ST.beam.material.opacity = W.gold; };
  }
  // ================= panel: alarm button close-up =================
  { const g = set('panel'); add(box(3, 4, 0.1), steelM(2, 2, '#7f8c9e'), 0, 1.5, -0.1, g); const b = dynBoard(0.95, 1.58, 768); plane(0.95, 1.58, b.m, 0, 1.45, 0.03, g); add(box(1.05, 1.68, 0.06), MAT.black, 0, 1.45, -0.02, g);
    for (const x of [-0.95, 0.95]) add(box(0.05, 4, 0.08), MAT.steel, x, 1.5, 0, g); plane(0.6, 0.25, logoM, 0, 2.55, 0, g);
    ST.update.panel = (W, f, pb) => pb(b, 'p' + W.press, (c, w, h) => panelTex(c, w, h, W.press)); b.m.color.set('#a8b4d8'); }

  // ================= lobby: ground floor, nobody there =================
  { const g = set('lobby'); room(g, 5, 7, 3.2, mat(wallpaper('#c9d2dc', 5), 2, 2), MAT.tileB, -3.4); add(box(5, 0.1, 7), MAT.white, 0, 3.22, 0, g, { cast: false });
    const d = G(0, 0, -3.28, g); add(box(1.7, 2.5, 0.08), col('#6f7b8c'), 0, 1.25, 0, d); for (const s of [-0.36, 0.36]) add(box(0.7, 2.2, 0.06), steelM(1, 1, '#a9b5c4'), s, 1.1, 0.04, d); sign([TEXT.lift], '#2f6fb5', '#ffffff', 1.1, 0.34, 0, 2.72, 0.02, d, { size: 170 });
    add(box(0.16, 0.4, 0.04), MAT.black, 1.05, 1.3, 0.03, d); bulb(d, 1.05, 1.38, 0.06, '#5a1a1a', 0.03);
    ST.bell = G(-1.15, 2.35, -3.22, g); cyl(0.17, 0.17, 0.09, col('#c0392b'), 0, 0, 0, ST.bell, 18).rotation.x = Math.PI / 2; bulb(ST.bell, 0, 0, 0.07, '#ffd0c0', 0.05);
    chair(g, 1.45, -2.3, -0.5, MAT.woodD); table(g, 1.75, -1.35, 0.9, 0.6, 0.76, MAT.woodL); add(box(0.4, 0.05, 0.28), col('#2f6f4a'), 1.7, 0.83, -1.35, g); cyl(0.05, 0.05, 0.16, MAT.steel, 2.0, 0.88, -1.3, g);
    sign([TEXT.guard], '#f2c14e', '#241726', 0.7, 0.24, 1.75, 0.5, -1.03, g, { size: 100 });
    for (let i = 0; i < 9; i++) { const x = -2.1 + (i % 3) * 0.28, y = 1.75 - Math.floor(i / 3) * 0.24; add(box(0.25, 0.2, 0.1), col('#8a5a34'), x, y, -3.22, g); add(box(0.12, 0.02, 0.02), MAT.black, x, y + 0.03, -3.16, g); }
    plane(0.75, 0.31, logoM, 1.75, 2.35, -3.28, g); sign([TEXT.board1, TEXT.board2], '#f4ead2', '#241726', 0.8, 0.6, 1.75, 1.75, -3.28, g, { sizes: [120, 90] });
    plant(g, -1.9, -2.5, 1.3); plant(g, -1.25, -2.9, 0.9); add(box(1.2, 0.02, 0.7), col('#7a2f36'), 0, 0.01, -2.7, g); add(box(0.9, 0.04, 0.2), col('#5a6474'), 0, 3.15, -1.4, g); const um = add(new THREE.ConeGeometry(0.1, 0.8, 8), col('#2f4a8a'), -2.3, 0.4, -1.6, g); um.rotation.x = Math.PI;
    ST.update.lobby = (W, f) => { ST.bell.position.x = -1.15 + 0.02 * Math.sin(f * 2.4); }; }

  // ================= cut: the whole building cut open (lift shaft + flats) =================
  { const g = set('cut'), FH = 3, N = 9; const slab = col('#a89c8a'), brick = col('#a5563f'), WALLS = ['#d8b48a', '#9fc0b4', '#c9a0b0', '#b4b8d8', '#d8c890', '#a8c8a0', '#d0a890', '#e6c9a0', '#a0b8d0'];
    for (let k = 0; k < N; k++) { const y = k * FH, wm = mat(wallpaper(WALLS[k], k + 3), 2, 1);
      add(box(8.4, 0.28, 4), slab, 0.7, y - 0.14, -2, g); add(box(6, FH, 0.15), wm, 1.95, y + FH / 2, -3.9, g); add(box(0.25, FH, 4), brick, 4.95, y + FH / 2, -2, g); add(box(0.2, FH, 4), col('#8a8f9a'), -1.05, y + FH / 2, -2, g);
      sign([bd(k + 1) + TEXT.floor], k === 7 ? '#f2c14e' : '#f4f1ea', '#241726', 1.1, 0.42, 4.15, y + 2.45, -3.8, g, { size: 150 });
      window_(1.1, 1.0, 1.3, y + 1.75, -3.8, g);
      if (k !== 7) { const r = P.rng(k + 20); add(box(1.7, 0.45, 0.8), col(['#7a4a8a', '#3f7f8f', '#a8643a', '#4a6a9a'][k % 4]), 3.3, 0.35 + y, -3.2, g); add(box(1.7, 0.6, 0.2), col(['#6a3a7a', '#2f6f7f', '#98542a', '#3a5a8a'][k % 4]), 3.3, 0.75 + y, -3.6, g); const tb = table(g, 0.5, -2.8, 1.1, 0.7, 0.72, MAT.woodL); tb.position.y = y; const pl = G(0, y, 0, g); plant(pl, 4.5, -2.4, 0.9); add(box(0.7, 1.7, 0.4), MAT.woodD, -0.4, y + 0.85, -3.6, g); } }
    // 8th floor: the mother's room
    { const y = 7 * FH, q8 = G(0, y, 0, g); add(box(2.0, 0.45, 1.1), MAT.woodD, 3.4, 0.25, -3.0, q8); add(box(1.95, 0.16, 1.05), col('#e8ecf2'), 3.4, 0.55, -3.0, q8); add(box(0.5, 0.14, 0.7), MAT.white, 4.1, 0.7, -3.0, q8); add(box(1.0, 0.1, 1.06), col('#c0563a'), 2.95, 0.66, -3.0, q8); add(box(0.08, 1.0, 1.1), MAT.woodD, 4.42, 0.7, -3.0, q8);
      table(q8, 2.05, -3.3, 0.6, 0.5, 0.72, MAT.woodL); cyl(0.06, 0.06, 0.18, col('#c86a2a'), 1.95, 0.85, -3.3, q8); cyl(0.045, 0.045, 0.14, MAT.white, 2.12, 0.83, -3.2, q8); add(box(0.8, 1.9, 0.45), MAT.woodD, -0.4, 0.95, -3.6, q8); ST.maFan = fan(q8, 1.6, 2.7, -2.2); plane(0.6, 0.45, signM(signTex([TEXT.photo], '#f4ead2', '#8a4a5a', 512, 384, { size: 90 })), 2.75, 2.0, -3.8, q8); }
    // shaft + car
    add(box(2.6, N * FH, 0.15), col('#3a4256'), -2.4, N * FH / 2, -3.2, g); add(box(0.25, N * FH, 4), brick, -3.55, N * FH / 2, -2, g); for (const x of [-3.2, -1.4]) add(box(0.08, N * FH, 0.1), MAT.steel, x, N * FH / 2, -3.0, g);
    add(box(8.8, 0.5, 4.4), slab, 0.7, N * FH + 0.1, -2, g); add(box(2.2, 1.4, 3), brick, -2.3, N * FH + 1, -2, g); cyl(0.8, 0.8, 1.4, MAT.tank, 2.8, N * FH + 1, -2, g);
    const car = ST.car = G(-2.3, 7.05, -1.7, g); const SM = steelM(1, 1, '#b4c0ce'); add(box(1.9, 2.4, 0.08), SM, 0, 1.2, -0.8, car); add(box(1.9, 0.12, 1.7), MAT.steel, 0, 0, 0, car); add(box(1.9, 0.14, 1.7), MAT.steel, 0, 2.42, 0, car); for (const s of [-0.92, 0.92]) add(box(0.08, 2.4, 1.7), col('#8290a2'), s, 1.2, 0, car); plane(0.7, 0.29, logoM, 0, 2.08, -0.74, car);
    ST.cable = []; for (const x of [-0.25, 0.25]) ST.cable.push(add(box(0.06, 18, 0.06), MAT.black, x, 11.5, 0, car));
    for (let i = 0; i < 26; i++) { const r = P.rng(i + 60), x = (i % 2 ? 1 : -1) * (9 + r() * 24); const b = add(box(6 + r() * 4, 10 + r() * 24, 5), col(['#1c2748', '#232f56', '#19223f'][i % 3]), x, 8, -14 - r() * 20, g); } plane(200, 60, col('#1a2340'), 0, -0.3, -20, g, -Math.PI / 2);
    ST.update.cut = (W) => { car.position.y = W.carY; ST.maFan.rotation.y = 0.4; }; }

  // ================= city: Dhaka from above, lit and dark facades =================
  const nightFac = (v, lit) => { const [c, g] = cv(256, 384), r = P.rng(v * 7 + 2); g.fillStyle = lit ? ['#5a5478', '#4d5a80', '#6a5870', '#4a6078'][v % 4] : ['#1f2747', '#1b2441', '#262a4c', '#1a2a46'][v % 4]; g.fillRect(0, 0, 256, 384); for (let y = 0; y < 8; y++) for (let x = 0; x < 5; x++) { const on = r() < 0.72; g.fillStyle = lit && on ? ['#ffd98a', '#ffe9b8', '#ffc46a'][(x + y) % 3] : '#121a35'; g.fillRect(16 + x * 47, 14 + y * 46, 32, 28); } g.strokeStyle = '#0b1024'; g.lineWidth = 5; g.strokeRect(0, 0, 256, 384); return new THREE.MeshBasicMaterial({ map: T(c), toneMapped: false }); };
  const NF = [0, 1, 2, 3, 4, 5, 6, 7].map((v) => [nightFac(v, false), nightFac(v, true)]); const topD = new THREE.MeshBasicMaterial({ color: '#2a3358', toneMapped: false }), topL = new THREE.MeshBasicMaterial({ color: '#4a4f78', toneMapped: false });
  { const g = set('city'); const r = P.rng(17), B = ST.cityB = []; plane(500, 500, new THREE.MeshBasicMaterial({ color: '#141c38' }), 0, 0, -100, g, -Math.PI / 2); plane(13, 260, new THREE.MeshBasicMaterial({ color: '#2b3152' }), 0, 0.05, -90, g, -Math.PI / 2); for (let z = 20; z > -200; z -= 8) plane(0.35, 3.2, new THREE.MeshBasicMaterial({ color: '#c8c4a0' }), 0, 0.09, z, g, -Math.PI / 2);
    for (let x = -88; x <= 88; x += 11) for (let z = 14; z > -190; z -= 11) { if (Math.abs(x) < 9) continue; const w = 7 + r() * 2.6, d = 7 + r() * 2.4, h = (Math.abs(x) < 24 ? 7 : 9) + r() * r() * 26; const v = (r() * 8) | 0; const m = add(box(w, h, d), [NF[v][0], NF[v][0], topD, topD, NF[v][0], NF[v][0]], x + (r() - 0.5) * 2, h / 2, z, g, { cast: false }); if (r() < 0.4) cyl(1, 1, 1.6, MAT.tank, x + 1.4, h + 0.8, z, g, 8);
      const cx = Math.floor((x + 88) / 36), cz = Math.floor((14 - z) / 42); B.push({ m, v, k: (((4 - cz) * 1.0 + ((cx * 2 + cz) % 5) * 0.55) + r() * 0.25) / 6.6, on: null }); }
    ST.lampP = []; for (let z = 16; z > -130; z -= 9) for (const s of [-1, 1]) { add(box(0.16, 5.6, 0.16), MAT.pole, s * 7.4, 2.8, z, g); add(box(1.6, 0.12, 0.16), MAT.pole, s * 6.7, 5.6, z, g); ST.lampP.push([s * 6.1, 5.45, z]); }
    ST.cars = []; for (let i = 0; i < 9; i++) { const c = G((i % 2 ? 1 : -1) * (2 + (i % 3) * 1.1), 0, -i * 13, g); add(box(1.7, 0.9, 3.6), col(['#c0392b', '#3d7bd9', '#2f9a5a', '#e08a2e'][i % 4]), 0, 0.75, 0, c); add(box(1.5, 0.7, 1.9), col('#26304a'), 0, 1.5, 0, c); c.userData.z0 = c.position.z; c.userData.dir = i % 2 ? -1 : 1; for (const s of [-0.55, 0.55]) skip(add(new THREE.SphereGeometry(0.2, 8, 6), glow(i % 2 ? '#ff4a3a' : '#fff4c8'), s, 0.75, 1.85, c, { cast: false })); ST.cars.push(c); }
    ST.update.city = (W, f) => { for (const b of B) { const on = W.cityOn(b.k); if (on !== b.on) { b.on = on; const m = NF[b.v][on ? 1 : 0], t = on ? topL : topD; b.m.material = [m, m, t, t, m, m]; } } ST.cars.forEach((c) => { c.position.z = c.userData.z0 + c.userData.dir * (f % 600) * 0.05; }); }; }

  // ================= tap: the kitchen tap runs dry =================
  { const g = set('tap'); add(box(4, 3.4, 0.1), mat(floorTiles('#cfe0e4', '#bcd2d8'), 3, 3), 0, 1.6, -0.6, g); add(box(3.4, 0.1, 1.1), col('#8a8f98'), 0, 0.8, -0.05, g); add(box(3.4, 0.8, 1.0), MAT.woodD, 0, 0.36, -0.08, g);
    add(box(1.1, 0.04, 0.72), MAT.steel, 0, 0.87, 0, g); add(box(0.92, 0.05, 0.56), col('#5a6474'), 0, 0.885, 0, g);
    cyl(0.05, 0.05, 0.5, MAT.steel, 0, 1.55, -0.42, g).rotation.x = Math.PI / 2 * 0.9; cyl(0.05, 0.05, 0.24, MAT.steel, 0, 1.46, -0.17, g); cyl(0.07, 0.07, 0.05, MAT.steel, 0, 1.33, -0.17, g); cyl(0.03, 0.03, 0.14, MAT.steel, 0, 1.66, -0.36, g); add(box(0.24, 0.05, 0.06), col('#c0392b'), 0, 1.74, -0.36, g);
    const bk = G(0, 0.88, 0.0, g); cyl(0.24, 0.18, 0.3, col('#3d7bd9'), 0, 0.15, 0, bk, 24); cyl(0.255, 0.255, 0.04, col('#2f5fb0'), 0, 0.3, 0, bk, 24); cyl(0.215, 0.215, 0.01, col('#16305e'), 0, 0.325, 0, bk, 24); const kalshi = G(-0.72, 0.85, 0.05, g); const b1 = add(new THREE.SphereGeometry(0.26, 16, 12), MAT.clay, 0, 0.22, 0, kalshi); b1.scale.y = 0.9; cyl(0.1, 0.15, 0.16, MAT.clay, 0, 0.48, 0, kalshi); cyl(0.15, 0.1, 0.05, MAT.clay, 0, 0.57, 0, kalshi);
    for (let i = 0; i < 4; i++) { const p = cyl(0.17, 0.17, 0.02, col(['#f4f1ea', '#d8e6ec'][i % 2]), 0.62 + i * 0.09, 1.06, -0.1, g, 20); p.rotation.z = Math.PI / 2; } add(box(0.5, 0.05, 0.35), MAT.wood, 0.75, 0.88, -0.1, g); window_(0.7, 0.7, 0.62, 1.95, -0.52, g); plane(0.55, 0.23, logoM, -0.65, 2.3, -0.54, g); sign([TEXT.save], '#3d7bd9', '#ffffff', 0.6, 0.34, -0.65, 1.95, -0.54, g, { size: 100 }); add(box(0.9, 0.04, 0.2), MAT.woodL, -0.65, 1.62, -0.48, g); for (let i = 0; i < 3; i++) cyl(0.07, 0.07, 0.2, col(['#c0392b', '#f2c14e', '#4aa36b'][i]), -0.92 + i * 0.26, 1.74, -0.46, g); }

  // ================= map: Bangladesh going dark =================
  { const g = set('map'); const LL = [[88.4, 26.6], [88.9, 26.3], [89.35, 26.0], [89.8, 26.0], [89.85, 25.3], [90.4, 25.15], [91.3, 25.2], [92.0, 25.18], [92.45, 24.95], [92.1, 24.4], [91.9, 24.15], [91.35, 24.05], [91.2, 23.7], [91.25, 23.3], [91.42, 23.05], [91.62, 22.98], [91.78, 23.25], [91.95, 23.6], [92.3, 23.65], [92.38, 22.95], [92.58, 22.1], [92.65, 21.45], [92.3, 21.3], [92.3, 20.75], [92.02, 21.2], [91.82, 22.1], [91.5, 22.65], [90.95, 22.6], [90.7, 22.05], [90.2, 21.85], [89.6, 21.75], [89.1, 21.7], [88.95, 22.2], [88.9, 22.9], [88.7, 23.25], [88.72, 23.8], [88.1, 24.45], [88.3, 24.9], [88.9, 25.2], [88.45, 25.2], [88.1, 25.7], [88.3, 26.2]];
    const X = (lo) => (lo - 90.35) * 0.93, Y = (la) => la - 23.7; const sh = new THREE.Shape(LL.map(([a, b]) => new THREE.Vector2(X(a), Y(b)))); const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.35, bevelEnabled: false });
    const mt = ST.mapM = toon({ color: '#3f9a5a' }); add(geo, [mt, col('#1f4a34')], 0, 0, 0, g); plane(40, 40, toon({ color: '#16224a' }), 0, 0, -0.4, g); for (let i = -8; i <= 8; i++) { add(box(0.02, 14, 0.01), col('#24336a'), i, 0, -0.38, g, { cast: false }); add(box(14, 0.02, 0.01), col('#24336a'), 0, i, -0.38, g, { cast: false }); }
    const inside = (x, y) => { let c = false; for (let i = 0, j = LL.length - 1; i < LL.length; j = i++) { const xi = X(LL[i][0]), yi = Y(LL[i][1]), xj = X(LL[j][0]), yj = Y(LL[j][1]); if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
    const r = P.rng(8), on = ST.mapDots = []; const dotL = glow('#ffd23a'), dotD = glow('#2a3452'); let tries = 0; while (on.length < 230 && tries++ < 9000) { const lo = 88 + r() * 4.7, la = 20.7 + r() * 5.9, x = X(lo), y = Y(la); if (!inside(x, y) || on.some((d) => Math.hypot(d.x - x, d.y - y) < 0.16)) continue; const nw = lo < 89.55 && la > 24.2; const m = skip(add(new THREE.SphereGeometry(0.035 + r() * 0.025, 8, 6), dotL, x, y, 0.39, g, { cast: false })); on.push({ x, y, m, nw, k: Math.min(1, Math.hypot(x - 0.05, y) / 3.2) * 0.8 + r() * 0.2 }); }
    ST.mapBig = [[90.4, 23.75, 0.12], [91.8, 22.35, 0.09], [91.87, 24.9, 0.08], [90.4, 24.75, 0.07]].map(([lo, la, s]) => skip(add(new THREE.SphereGeometry(s, 12, 8), dotL, X(lo), Y(la), 0.42, g, { cast: false })));
    const c1 = new THREE.Color('#4aa35e'), c2 = new THREE.Color('#2c3f6e'); ST.update.map = (W) => { mt.color.copy(c1).lerp(c2, W.mapK); on.forEach((d) => { d.m.material = d.nw || W.mapK < d.k * 0.95 ? dotL : dotD; }); ST.mapBig.forEach((m, i) => { m.material = W.mapK < 0.05 + i * 0.15 ? dotL : dotD; }); }; }

  // ================= hosp: hospital ward by phone light =================
  { const g = set('hosp'); room(g, 6, 6, 3.2, mat(wallpaper('#bfe0dc', 6), 2, 2), MAT.tileB, -3.2);
    const bed = (x, z) => { const b = G(x, 0, z, g); add(box(2.4, 0.12, 1.0), MAT.white, 0, 0.62, 0, b); add(box(2.4, 0.1, 1.0), col('#8fb6d8'), 0, 0.72, 0, b); for (const s of [-1.2, 1.2]) add(box(0.06, 1.1, 1.0), MAT.steel, s, 0.6, 0, b); add(box(0.5, 0.14, 0.7), MAT.white, -0.85, 0.82, 0, b); return b; };
    const b = bed(-0.1, -1.6); add(box(1.35, 0.34, 0.9), col('#5f9ac0'), 0.52, 0.9, 0.12, b); bed(1.2, -2.75).scale.setScalar(0.85);
    const iv = G(-1.25, 0, -2.2, g); cyl(0.02, 0.02, 2.0, MAT.steel, 0, 1.0, 0, iv, 6); add(box(0.3, 0.02, 0.02), MAT.steel, 0, 2.0, 0, iv); add(box(0.15, 0.26, 0.05), toon({ color: '#dff2ff' }), 0.12, 1.84, 0, iv); wire(iv, [0.12, 1.7, 0], [0.5, 0.95, 0.4], 0.12, 0.008, MAT.white);
    for (const x of [-2.4, -2.1, -1.8]) add(box(0.28, 2.2, 0.06), col('#6fb0a8'), x, 1.5, -2.9 + Math.abs(x + 2.1) * 0.2, g); window_(1.2, 1.1, 0.2, 2.05, -3.08, g); sign([TEXT.ward], '#2f8f6a', '#ffffff', 1.0, 0.34, 1.9, 2.55, -3.08, g, { size: 130 });
    const mo = G(1.75, 1.35, -2.95, g); add(box(0.6, 0.45, 0.2), MAT.white, 0, 0, 0, mo); add(box(0.5, 0.34, 0.02), MAT.black, 0, 0, 0.11, mo); add(box(0.5, 1.1, 0.3), MAT.steel, 0, -0.8, 0, mo); table(g, -1.75, -0.9, 0.55, 0.45, 0.7, MAT.white); cyl(0.06, 0.06, 0.18, col('#c86a2a'), -1.8, 0.83, -0.9, g); cyl(0.05, 0.05, 0.14, MAT.white, -1.62, 0.81, -0.85, g); }

  // ================= towers: mobile towers switching off =================
  { const g = set('towers'); plane(400, 400, col('#161f3c'), 0, 0, -100, g, -Math.PI / 2); ST.tw = [];
    const steel = col('#c2cad8'), redd = col('#c0392b'); const tower = (x, z, h, base) => { const t = G(x, base, z, g), w = h * 0.075; for (const [a, b] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const l = cyl(0.05 + h * 0.003, 0.08 + h * 0.004, h, steel, a * w * 0.62, h / 2, b * w * 0.62, t, 6); l.rotation.set(-b * 0.045, 0, a * 0.045); } const n = 8; for (let i = 1; i < n; i++) { const y = i * h / n, s = w * 2 * (1 - 0.6 * i / n) ; for (const b of [-1, 1]) { const q = add(box(s, 0.08, 0.08), i % 2 ? redd : steel, 0, y, b * s / 2, t); const q2 = add(box(0.08, 0.08, s), i % 2 ? redd : steel, b * s / 2, y, 0, t); const d = add(box(Math.hypot(s, h / n), 0.05, 0.05), steel, 0, y - h / n / 2, b * s / 2, t); d.rotation.z = (i % 2 ? 1 : -1) * Math.atan2(h / n, s); } }
      for (let k = 0; k < 3; k++) { const a = k * 2.09 + 0.5, pn = add(box(0.4, 1.6, 0.14), MAT.white, Math.sin(a) * 0.65, h - 1.2, Math.cos(a) * 0.65, t); pn.rotation.y = a; } const L = bulb(t, 0, h + 0.3, 0, '#ff4a3a', 0.22); ST.tw.push({ L, p: [x, base + h + 0.3, z] }); };
    [[-2.6, -3, 15, 6], [4.2, -9, 15, 7], [-7, -16, 16, 8], [1.2, -22, 16, 9], [9.5, -24, 17, 8], [-12, -32, 17, 9], [-3.5, -38, 18, 9], [6.5, -42, 18, 9], [15, -46, 18, 9], [-17, -52, 18, 9], [0, -58, 19, 9], [11, -64, 19, 9]].forEach(([x, z, h, b]) => { tower(x, z, h, b); add(box(7, b, 6), [NF[1][0], NF[1][0], topD, topD, NF[1][0], NF[1][0]], x, b / 2, z, g, { cast: false }); });
    const r = P.rng(33); for (let i = 0; i < 70; i++) { const x = (r() - 0.5) * 110, z = 2 - r() * 90; if (ST.tw.some((t) => Math.hypot(t.p[0] - x, t.p[2] - z) < 7)) continue; const h = 4 + r() * 6, v = (r() * 8) | 0; add(box(6, h, 5.5), [NF[v][0], NF[v][0], topD, topD, NF[v][0], NF[v][0]], x, h / 2, z, g, { cast: false }); }
    ST.update.towers = (W) => ST.tw.forEach((t, i) => { t.L.visible = W.twOn(i); }); }

  // ================= stairs: cut-open stairwell, 8th to 3rd floor =================
  { const g = set('stairs'); const st = col('#b8ab98'), wallS = mat(wallpaper('#8fa4b8', 12), 3, 8); add(box(9, 22, 0.15), wallS, 0, 7, -1.7, g); for (const s of [-1, 1]) add(box(0.3, 22, 2.2), col('#a5563f'), s * 3.35, 7, -0.7, g);
    const n = 8, run = 4 / n, rise = 1.5 / n; for (let k = -1; k < 11; k++) { const y0 = 15 - k * 1.5, dir = k % 2 === 0 ? 1 : -1; // k even: left -> right
      add(box(1.25, 0.2, 1.7), st, -dir * 2.62, y0 - 0.1, -0.75, g); for (let i = 0; i < n; i++) add(box(run + 0.02, 0.2 + rise, 0.8), st, dir * (-2 + (i + 0.5) * run), y0 - (i + 1) * rise - 0.02, k % 2 === 0 ? -0.35 : -1.2, g);
      const rail = add(box(Math.hypot(4, 1.5), 0.07, 0.07), MAT.woodD, 0, y0 - 0.75 + 0.9, k % 2 === 0 ? -0.78 : -1.62, g); rail.rotation.z = -dir * Math.atan2(1.5, 4); for (let i = 0; i < 5; i++) add(box(0.04, 0.9, 0.04), MAT.black, dir * (-1.8 + i * 0.9), y0 - (0.2 + i * 0.9) * 0.375 + 0.45, k % 2 === 0 ? -0.78 : -1.62, g);
      if (k % 2 === 0 && 8 - k / 2 > 1) sign([bd(8 - k / 2) + TEXT.floor], '#f2c14e', '#241726', 0.9, 0.42, -2.62, y0 + 1.75, -1.6, g, { size: 150 }); else if (Math.abs(k % 2) === 1) window_(0.85, 0.85, 2.62, y0 + 1.55, -1.6, g); }
    plane(0.8, 0.33, logoM, -0.6, 17.35, -1.6, g); sign([TEXT.stair], '#c0392b', '#ffffff', 0.9, 0.34, 0.9, 16.6, -1.6, g, { size: 110 }); }

  // ================= landing: 3rd floor, the light is back =================
  { const g = set('landing'); room(g, 5, 6, 3.1, mat(wallpaper('#ecd9b4', 13), 2, 2), MAT.tile, -3.0); add(box(5, 0.1, 6), MAT.white, 0, 3.15, 0, g, { cast: false });
    const d = G(-0.95, 0, -2.86, g); add(box(1.9, 2.55, 0.06), col('#6f7b8c'), 0, 1.27, 0, d); plane(1.1, 2.2, signM(steelTex(4, '#cdd8e4')), 0, 1.1, 0.04, d); for (const s of [-0.68, 0.68]) add(box(0.28, 2.2, 0.08), steelM(1, 1, '#a9b5c4'), s, 1.1, 0.05, d); sign([bd(3) + TEXT.floor], '#f2c14e', '#241726', 0.9, 0.36, 0, 2.78, 0.02, d, { size: 180 });
    window_(1.35, 1.45, 1.35, 1.85, -2.88, g, true); plane(0.8, 0.33, logoM, 1.35, 2.86, -2.88, g); ST.landBulb = bulb(g, 0.3, 2.75, -1.6, '#fff0c0', 0.1); cyl(0.01, 0.01, 0.4, MAT.black, 0.3, 2.95, -1.6, g, 5); plant(g, 2.1, -2.3, 1.2); plant(g, -2.15, -2.2, 1.1); add(box(0.9, 0.5, 0.35), MAT.woodD, 1.2, 0.25, -2.7, g); for (let i = 0; i < 3; i++) add(box(0.2, 0.1, 0.28), col(['#c0392b', '#f4f1ea', '#2f4a8a'][i]), 0.92 + i * 0.28, 0.55, -2.68, g); add(box(1.1, 0.02, 0.6), col('#7a2f36'), -0.95, 0.01, -2.3, g); }
  return { S, ST };
}
