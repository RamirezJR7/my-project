// JR "internet-7-din": all sets of the short. Every set is built at the origin; only the current shot's set is visible.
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
  const busSideM = signM(busSide(TEXT, logoImg)), busSideN = signM(busSide(TEXT, logoImg, '#2f8f6a', '#f2c14e', true)), busFrontM = signM(busFront(TEXT));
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

  // ================= street: Mirpur shop row (hook morning / agent noon / grocery afternoon / night notifications) =================
  { const g = set('street');
    plane(60, 14, MAT.asphaltN, 0, 0.01, 2, g, -Math.PI / 2);
    add(box(60, 0.16, 3.0), MAT.path, 0, 0.08, -4.0, g, { cast: false }); // footpath in front of the shops
    // shop row at z=-6 facing +z: [..., agent(-1.6), atm(0.7), grocery(2.7), ...]
    const r = P.rng(3);
    const shopFront = (x, w, signC, opts = {}) => { const grp = new THREE.Group(); grp.position.set(x, 0, -6); g.add(grp);
      add(box(w, 3.4, 0.3), col(opts.wall || '#e3d6bd'), 0, 1.7, -0.6, grp); // back wall inside
      for (const sx of [-w / 2, w / 2]) add(box(0.25, 3.4, 1.4), col('#cfc2a8'), sx, 1.7, 0, grp);
      plane(w + 0.25, 0.9, signM(signC), 0, 3.0, 0.72, grp); add(box(w + 0.3, 1.0, 0.12), MAT.woodD, 0, 3.0, 0.64, grp);
      const aw = add(box(w + 0.4, 0.06, 1.2), col(opts.awn || '#3f9a6a'), 0, 2.45, 1.1, grp); aw.rotation.x = -0.25;
      return grp; };
    // building mass above the whole row
    for (let i = 0; i < 9; i++) { const w = 4.4, x = -16 + i * 4.4; building(g, x, -9.0, w, 6, 14 + ((i * 37) % 9), 30 + i, BASES[i % 8], { balcony: true, clothes: true, tank: i % 2 === 0 }).position.y = 3.4; }
    // agent shop (pink sign, plain text, no logo)
    const ag = shopFront(-1.6, 2.2, signTex([TEXT.agentSign, TEXT.agentSub], '#d81b6a', '#ffffff', 1024, 400, { sizes: [150, 70] }), { awn: '#e8559a' }); ST.agentShop = ag;
    add(box(1.8, 1.0, 0.55), MAT.woodL, 0, 0.5, 0.35, ag); add(box(1.9, 0.06, 0.6), col('#c84a86'), 0, 1.03, 0.35, ag);
    plane(1.7, 0.9, signM(shelfGoods(8, '#f4e6ee')), 0, 1.9, -0.44, ag);
    add(box(0.4, 0.25, 0.3), MAT.black, -0.55, 1.18, 0.35, ag); // cash box
    plane(0.7, 0.32, signM(signTex([TEXT.flexi], '#fff3d6', '#c0392b', 512, 220)), 0.55, 1.35, 0.66, ag);
    // ATM booth (glass front)
    const at = shopFront(2.95, 1.7, signTex([TEXT.atmSign], '#1f4f8a', '#ffffff', 1024, 320, { size: 170 }), { wall: '#dde6ee', awn: '#2f6fb5' });
    for (let k = 0; k < 2; k++) plane(0.75, 2.3, MAT.glass, -0.4 + k * 0.8, 1.2, 0.68, at);
    add(box(0.06, 2.4, 0.06), MAT.steel, 0, 1.2, 0.7, at);
    const atmM = add(box(0.7, 1.5, 0.5), col('#c8ccd2'), 0, 0.75, -0.2, at);
    const outSign = new THREE.Group(); outSign.position.set(0.0, 0, 1.25); at.add(outSign); ST.atmStand = outSign;
    add(box(0.06, 1.2, 0.06), MAT.black, -0.35, 0.6, 0, outSign); add(box(0.06, 1.2, 0.06), MAT.black, 0.35, 0.6, 0, outSign);
    plane(0.95, 0.62, signM(signTex([TEXT.atmOff, TEXT.atmOffEn], '#ffffff', '#c0392b', 640, 420, { sizes: [130, 56] })), 0, 1.4, 0.04, outSign); add(box(1.0, 0.68, 0.04), MAT.black, 0, 1.4, 0, outSign);
    // grocery (corner shop)
    const gr = shopFront(0.75, 2.4, signTex([TEXT.grocerySign], '#f2c14e', '#241726', 1024, 320, { size: 150 }), { awn: '#c0392b' });
    plane(2.2, 1.7, signM(shelfGoods(12)), 0, 1.7, -0.44, gr);
    add(box(2.0, 0.9, 0.6), MAT.woodL, 0, 0.45, 0.4, gr); add(box(2.1, 0.06, 0.65), col('#8a5a34'), 0, 0.93, 0.4, gr);
    for (let i = 0; i < 3; i++) { const sk = add(new THREE.CylinderGeometry(0.22, 0.25, 0.6, 10), MAT.sack, -0.85 + i * 0.5, 0.3, 1.05, gr); }
    const cashSign = new THREE.Group(); cashSign.position.set(0, 1.95, 1.05); gr.add(cashSign); ST.cashSign = cashSign;
    plane(1.5, 0.94, signM(paperSign([TEXT.cashOnly])), 0, 0, 0, cashSign); wire(gr, [-0.7, 2.62, 1.05], [-0.6, 2.42, 1.05], 0.01, 0.008); wire(gr, [0.7, 2.62, 1.05], [0.6, 2.42, 1.05], 0.01, 0.008);
    // JR logo on a crate in front of the grocery
    const crate = add(box(0.7, 0.45, 0.45), MAT.woodL, 0.9, 0.23, 1.35, gr); plane(0.62, 0.27, logoM, 0.9, 0.24, 1.58, gr);
    // neighbouring shops (plain)
    shopFront(-4.4, 2.8, signTex([TEXT.shopTailor], '#3f6f8f', '#ffffff'), { awn: '#e08a2e' }); shopFront(5.6, 2.8, signTex([TEXT.shopPharma], '#2f8f6a', '#ffffff'), { awn: '#2f8f6a' });
    shopFront(-7.4, 2.8, signTex([TEXT.shopHotel], '#8e3a2a', '#ffffff'), { awn: '#d94b4b' }); shopFront(8.6, 2.8, signTex([TEXT.shopMobile], '#4a3a8a', '#ffffff'), { awn: '#8e5aa8' });
    // shop bulbs (lit only at night via ST.streetBulbs)
    ST.streetBulbs = []; for (const x of [-7.4, -4.4, -1.6, 0.75, 2.95, 5.6, 8.6]) ST.streetBulbs.push(bulb(g, x, 2.4, -4.9, '#ffd27a', 0.08));
    // poles + wires on the near side, rickshaws on the road
    const tops = []; for (let x = -13.5; x <= 13.5; x += 9) tops.push(pole(g, x, -3.0, 7.5, true));
    for (let i = 0; i < tops.length - 1; i++) for (const dy of [0, -0.25, -0.5]) wire(g, [tops[i][0], tops[i][1] + dy, tops[i][2]], [tops[i + 1][0], tops[i + 1][1] + dy, tops[i + 1][2]], 0.6);
    ST.streetRick = [rickshaw(g, -5.5, 1.5, 0, '#2f6fb5'), rickshaw(g, 6.5, 3.2, Math.PI, '#e08a2e')];
    // far side of the road (behind the camera seen in reverse/side shots)
    for (let i = 0; i < 8; i++) building(g, -16 + i * 4.6, 12, 4.4, 6, 12 + (i % 3) * 4, 60 + i, BASES[(i + 3) % 8], { balcony: true, shopRow: true });
  }

  // ================= tower: mobile tower over the night city =================
  { const g = set('tower'); plane(400, 400, MAT.concreteD, 0, 0, -100, g, -Math.PI / 2);
    add(box(10, 0.4, 10), MAT.concrete, 0, 9.8, -6, g); building(g, 0, -6, 10, 10, 9.8, 400, '#d4cfc4', { warm: true, lit: 0.6, parapet: false });
    const tw = new THREE.Group(); tw.position.set(0, 10, -6); g.add(tw); ST.towerTop = [0, 25, -6];
    const legs = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
    for (const [lx, lz] of legs) { const l = add(new THREE.CylinderGeometry(0.06, 0.09, 15, 6), col('#b8bcc4'), lx * 0.7, 7.5, lz * 0.7, tw); l.rotation.set(-lz * 0.045, 0, lx * 0.045); }
    for (let y = 1; y < 15; y += 1.5) { const s = 1.4 - y * 0.06; for (let k = 0; k < 4; k++) { const b = add(box(s * 1.05, 0.05, 0.05), col('#d8dce2'), 0, y, 0, tw); b.rotation.y = k * Math.PI / 2; b.position.set(Math.sin(k * Math.PI / 2) * s / 2, y, Math.cos(k * Math.PI / 2) * s / 2); } }
    for (let k = 0; k < 3; k++) { const a = k * 2.09 + 0.6, pn = add(box(0.35, 1.4, 0.12), MAT.white, Math.sin(a) * 0.55, 13.5, Math.cos(a) * 0.55, tw); pn.rotation.y = a; }
    const dish = add(new THREE.SphereGeometry(0.45, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2.4), MAT.white, 0.5, 11.5, 0.5, tw); dish.rotation.x = Math.PI / 2;
    ST.towerLight = bulb(tw, 0, 15.2, 0, '#ff3b2f', 0.14);
    cityRing(g, 41, 70, 18, 120, 0, { warm: true, lit: 0.55 });
    for (let i = 0; i < 10; i++) { const x = -20 + i * 4.5; building(g, x, -22 - (i % 3) * 5, 4, 4, 6 + (i * 13) % 9, 450 + i, BASES[i % 8], { warm: true, lit: 0.6 }); }
  }

  // ================= mess: Sakib's mess room (morning / night) =================
  { const g = set('mess'); room(g, 6, 5, 3.0, MAT.wallD, MAT.tile, -3.0);
    add(box(6, 0.1, 5), MAT.white, 0, 3.05, -0.5, g, { cast: false });
    // bed (left) with sheet + pillow
    add(box(1.2, 0.45, 2.1), MAT.woodD, -2.2, 0.22, -1.9, g); add(box(1.15, 0.14, 2.05), col('#8fb6d8'), -2.2, 0.52, -1.9, g); add(box(0.7, 0.14, 0.4), MAT.white, -2.2, 0.66, -2.7, g);
    // study table (back wall) with books, lamp, laptop
    table(g, 0.6, -2.5, 1.6, 0.7, 0.76, MAT.woodL);
    for (let i = 0; i < 5; i++) add(box(0.08, 0.28 + (i % 2) * 0.06, 0.22), col(['#c0392b', '#2f6fb5', '#f2c14e', '#4aa36b', '#8e5aa8'][i]), -0.05 + i * 0.09, 0.95, -2.7, g);
    const lp = new THREE.Group(); lp.position.set(1.25, 0.8, -2.65); g.add(lp); add(new THREE.CylinderGeometry(0.1, 0.12, 0.04, 12), MAT.black, 0, 0, 0, lp); add(new THREE.CylinderGeometry(0.015, 0.015, 0.45, 6), MAT.black, 0, 0.22, 0, lp);
    add(new THREE.ConeGeometry(0.14, 0.16, 12, 1, true), col('#2f6fb5'), 0, 0.46, 0.05, lp); ST.lampBulb = bulb(lp, 0, 0.42, 0.06, '#fff0c0', 0.05);
    const lap = new THREE.Group(); lap.position.set(0.55, 0.8, -2.45); g.add(lap); add(box(0.5, 0.025, 0.34), col('#3a3f46'), 0, 0.012, 0, lap);
    const scr = new THREE.Group(); scr.position.set(0, 0.02, -0.17); scr.rotation.x = -0.25; lap.add(scr); add(box(0.5, 0.33, 0.02), col('#3a3f46'), 0, 0.165, 0, scr);
    const lb = dynBoard(0.46, 0.29, 768); plane(0.46, 0.29, lb.m, 0, 0.165, 0.012, scr); ST.laptop = lb;
    { const [kc, kg] = cv(256, 160); kg.fillStyle = '#2a2e34'; kg.fillRect(0, 0, 256, 160); kg.fillStyle = '#4a4f58'; for (let y = 0; y < 4; y++) for (let x = 0; x < 12; x++) kg.fillRect(8 + x * 20, 8 + y * 18, 16, 14); kg.fillRect(80, 100, 96, 50); plane(0.46, 0.29, toon({ map: T(kc) }), 0, 0.026, 0.01, lap, -Math.PI / 2); }
    chair(g, 0.6, -1.7, Math.PI, MAT.woodD);
    // wall clock (dynamic hands), window, posters, clothes line, fan, shoes
    const ck = dynBoard(0.55, 0.55, 512); plane(0.55, 0.55, ck.m, 2.2, 2.25, -2.88, g); ST.messClock = ck;
    ST.messWin = plane(1.2, 1.1, flatTex(facade(77, '#a8c8e2', 2, 2)), -0.9, 1.95, -2.89, g); add(box(1.3, 0.08, 0.1), MAT.woodD, -0.9, 1.38, -2.86, g);
    ST.messWinNight = plane(1.2, 1.1, glow('#1a2550'), -0.9, 1.95, -2.885, g);
    plane(0.6, 0.82, signM(posterTex(3, [TEXT.posterGoal, TEXT.posterGoal2], '#f2c14e', '#241726')), 1.5, 2.1, -2.89, g);
    plane(0.9, 0.38, logoM, -2.2, 2.3, -2.89, g); // JR poster over the bed
    plane(0.5, 0.7, signM(posterTex(9, [TEXT.posterCal], '#e2f4e6', '#2f6f4a')), 2.9, 1.6, -1.6, g, 0, -Math.PI / 2);
    wire(g, [-2.9, 2.6, -0.6], [-2.9, 2.6, -2.8], 0.12, 0.01); for (let i = 0; i < 3; i++) add(box(0.04, 0.6, 0.45), col(['#d94b4b', '#f4f1ea', '#3d7bd9'][i]), -2.86, 2.22, -1.0 - i * 0.6, g);
    ST.messFan = fan(g, 0, 2.85, -1.2);
    for (const sx of [1.8, 2.05]) add(box(0.16, 0.1, 0.32), MAT.white, sx, 0.05, -0.9, g);
    add(box(0.5, 0.6, 0.4), col('#7a5a3a'), 2.5, 0.3, -2.6, g); add(box(0.42, 0.35, 0.3), col('#4a6a8a'), 2.5, 0.78, -2.6, g); // trunk + bag
  }

  // ================= atm: inside the ATM booth =================
  { const g = set('atm'); room(g, 3.4, 4, 3.0, MAT.wallB, MAT.tileB, -2.6);
    add(box(3.4, 0.1, 4), MAT.white, 0, 3.05, -0.6, g, { cast: false });
    const am = new THREE.Group(); am.position.set(0.25, 0, -2.2); g.add(am);
    add(box(0.9, 1.75, 0.6), col('#c8ccd2'), 0, 0.875, 0, am); add(box(0.92, 0.35, 0.65), col('#1f4f8a'), 0, 1.92, 0, am);
    const sb = dynBoard(0.62, 0.42, 768); const scr = plane(0.62, 0.42, sb.m, 0, 1.38, 0.31, am); scr.rotation.x = -0.15; ST.atmScreen = sb;
    plane(0.8, 0.28, signM(signTex([TEXT.atmSign], '#1f4f8a', '#ffffff', 768, 260, { size: 130, border: false })), 0, 1.92, 0.33, am);
    add(box(0.5, 0.05, 0.28), col('#8a8f98'), 0, 1.04, 0.38, am); for (let i = 0; i < 12; i++) add(box(0.07, 0.02, 0.06), MAT.black, -0.12 + (i % 3) * 0.09, 1.08, 0.3 + Math.floor(i / 3) * 0.06, am);
    add(box(0.3, 0.03, 0.05), MAT.black, 0.25, 1.2, 0.31, am); // card slot
    // poster, AC, dustbin, CCTV
    plane(0.6, 0.85, signM(posterTex(5, [TEXT.posterSafe, TEXT.posterPin], '#fbe0c8', '#8e3a2a')), -1.1, 1.7, -2.49, g);
    add(box(0.9, 0.3, 0.25), MAT.white, 1.0, 2.6, -2.45, g); add(new THREE.CylinderGeometry(0.15, 0.13, 0.4, 10), col('#4a5a6a'), 1.3, 0.2, -2.1, g);
    const cam = add(box(0.18, 0.1, 0.1), MAT.white, -1.5, 2.8, -1.0, g); ST.atmLed = bulb(g, -1.5, 2.8, -0.94, '#ff3b2f', 0.02);
    add(box(0.45, 0.5, 0.45), MAT.woodD, -0.95, 0.25, -1.2, g); // guard's stool
    skip(add(box(1.6, 0.05, 0.12), glow('#eaf6ff'), 0, 2.98, -1.0, g, { cast: false }));
    plane(0.55, 0.4, logoM, -1.69, 2.2, -0.9, g, 0, Math.PI / 2); // JR sticker on the side wall
  }

  // ================= road: main road, afternoon (rickshaw bargaining) =================
  { const g = set('road');
    plane(14, 140, MAT.asphalt, 0, 0.01, -50, g, -Math.PI / 2); add(box(0.5, 0.3, 120), col('#d8d2c0'), 0, 0.15, -55, g);
    for (const s of [-1, 1]) add(box(3, 0.18, 140), MAT.path, s * 8.5, 0.09, -50, g, { cast: false });
    const r = P.rng(5);
    for (const s of [-1, 1]) { let z = 6; while (z > -110) { const w = 6 + r() * 4, h = 10 + r() * 16; building(g, s * (10 + w / 2), z - w / 2, w, 9, h, 100 + (z | 0) + s * 7, BASES[(r() * 8) | 0], { balcony: true, clothes: true, shopRow: true, tank: r() < 0.5 }); z -= w + 0.2; } }
    const tops = []; for (let z = 4; z > -90; z -= 14) tops.push(pole(g, -6.8, z));
    for (let i = 0; i < tops.length - 1; i++) for (const dy of [0, -0.3]) wire(g, [tops[i][0], tops[i][1] + dy, tops[i][2]], [tops[i + 1][0], tops[i + 1][1] + dy, tops[i + 1][2]], 0.6);
    ST.heroRick = rickshaw(g, 1.6, -2.2, -0.35, '#c0392b');
    ST.roadRick = [rickshaw(g, -2.5, -12, Math.PI / 2, '#2f6fb5'), rickshaw(g, 3.0, -20, -Math.PI / 2, '#e08a2e'), rickshaw(g, -3.2, -30, Math.PI / 2, '#4aa36b')];
    ST.roadRick.forEach((m) => { m.userData.z0 = m.position.z; });
    ST.roadBus = bus(g, -4.0, -40, Math.PI / 2); ST.roadBus.userData.z0 = -40;
    // billboard with the JR logo
    const bb = new THREE.Group(); bb.position.set(6.0, 0, -9); bb.rotation.y = -0.5; g.add(bb); add(box(0.2, 5, 0.2), MAT.pole, 0, 2.5, 0, bb); add(box(4.2, 2.0, 0.15), MAT.black, 0, 5.6, 0, bb); plane(4.0, 1.8, logoM, 0, 5.6, 0.09, bb);
    tree(g, -8.5, -6, 6, 1.1); tree(g, 8.6, -16, 6, 1.2);
  }

  // ================= tea: roadside tea stall at dusk =================
  { const g = set('tea'); plane(60, 30, MAT.asphaltN, 0, 0, -6, g, -Math.PI / 2);
    const st = new THREE.Group(); st.position.set(0.3, 0, -2.8); g.add(st); add(tbox(2.6, 2.5, 0.12, 2), MAT.tin, 0, 1.25, -0.8, st); add(box(1.8, 0.9, 0.6), MAT.woodL, 0, 0.45, 0, st);
    const aw = add(box(2.9, 0.05, 1.3), MAT.tin, 0, 2.45, -0.25, st); aw.rotation.x = -0.18;
    add(new THREE.CylinderGeometry(0.16, 0.2, 0.3, 12), MAT.steel, -0.5, 1.05, 0, st); add(new THREE.CylinderGeometry(0.2, 0.18, 0.15, 10), MAT.black, -0.5, 0.95, 0, st);
    for (let i = 0; i < 4; i++) add(new THREE.CylinderGeometry(0.15, 0.15, 0.3, 10), toon({ color: '#f2e2b0', transparent: true, opacity: 0.75 }), 0.1 + i * 0.3, 1.05, -0.1, st);
    plane(1.5, 0.42, signM(signTex([TEXT.teaSign], '#c0392b', '#ffffff')), 0, 2.15, -0.73, st);
    plane(0.8, 0.34, logoM, 0.85, 1.6, -0.73, st);
    // newspaper rack (no news today)
    plane(0.5, 0.36, signM(signTex([TEXT.paperHead], '#f4f1ea', '#241726', 512, 360, { size: 70 })), -0.95, 1.5, -0.73, st);
    bulb(st, 0, 2.2, 0.2, '#ffd27a', 0.07);
    const bench = new THREE.Group(); bench.position.set(-1.6, 0, -1.4); g.add(bench); add(box(1.8, 0.07, 0.35), MAT.wood, 0, 0.45, 0, bench); for (const sx of [-0.8, 0.8]) add(box(0.07, 0.45, 0.3), MAT.wood, sx, 0.22, 0, bench);
    for (let i = 0; i < 7; i++) { building(g, -9 + i * 3, -8.5, 2.8, 2.6, 6 + (i % 3) * 3, 500 + i, BASES[i % 8], { warm: true, lit: 0.6, shopRow: true }); }
    const t1 = pole(g, 3.5, -4.2, 7.5, true), t2 = pole(g, -4.5, -4.2, 7.5, true); wire(g, t1, t2, 0.5); wire(g, [t1[0], t1[1] - 0.3, t1[2]], [t2[0], t2[1] - 0.3, t2[2]], 0.6);
    rickshaw(g, 3.0, -2.0, -1.2, '#c0392b'); plant(g, 2.2, -3.4, 1.1);
  }

  // ================= office: empty software office (five days) =================
  { const g = set('office'); room(g, 9, 7, 3.4, MAT.wallC, MAT.tile, -3.4);
    add(box(9, 0.1, 7), MAT.white, 0, 3.45, 0.1, g, { cast: false });
    const cb = dynBoard(2.6, 1.5); plane(2.6, 1.5, cb.m, 0, 2.15, -3.28, g); add(box(2.8, 1.7, 0.06), MAT.black, 0, 2.15, -3.31, g); ST.board = cb;
    plane(1.1, 0.46, logoM, 3.2, 2.7, -3.28, g);
    plane(0.8, 1.1, signM(posterTex(11, [TEXT.posterCode, TEXT.posterCode2], '#bcd6ee', '#1f4f8a')), -3.3, 2.0, -3.28, g);
    for (let row = 0; row < 3; row++) for (let k = 0; k < 3; k++) { const x = -2.6 + k * 2.6, z = -2.1 + row * 1.7; table(g, x, z, 1.8, 0.75, 0.76, MAT.white);
      for (const sx of [-0.45, 0.45]) { add(box(0.55, 0.36, 0.04), MAT.black, x + sx, 1.0, z - 0.2, g); add(box(0.06, 0.18, 0.06), MAT.black, x + sx, 0.85, z - 0.2, g); chair(g, x + sx, z + 0.55, 0, col('#3a4152')); } }
    for (const x of [-2.8, 0, 2.8]) skip(add(box(1.4, 0.05, 0.14), glow('#eaf2ff'), x, 3.38, -1.2, g, { cast: false }));
    plant(g, -4.0, -2.9, 1.2); plant(g, 4.0, -2.9, 1.2);
  }

  // ================= roof: mess rooftop (dawn call / night ending) =================
  { const g = set('roof');
    add(box(12, 0.4, 10), mat(P.stone(32, 30, 4, 66, 128, 128), 4, 4), 0, -0.2, 0, g);
    add(box(12, 1.0, 0.25), MAT.concrete, 0, 0.5, -3.6, g); add(box(0.25, 1.0, 8), MAT.concrete, -5.9, 0.5, 0.4, g); add(box(0.25, 1.0, 8), MAT.concrete, 5.9, 0.5, 0.4, g);
    add(new THREE.CylinderGeometry(0.8, 0.8, 1.5, 14), MAT.tank, -4.2, 0.75, 2.2, g);
    for (let i = 0; i < 3; i++) plant(g, 3.2 + i * 0.7, -3.0, 1);
    const p1 = [-5.4, 1.8, -1.2], p2 = [-2.2, 1.8, -1.2]; add(box(0.06, 1.8, 0.06), MAT.steel, p1[0], 0.9, p1[2], g); add(box(0.06, 1.8, 0.06), MAT.steel, p2[0], 0.9, p2[2], g); wire(g, p1, p2, 0.15, 0.012);
    ST.roofCloth = []; const cl = ['#d94b4b', '#3d7bd9', '#f2c14e']; for (let i = 0; i < 3; i++) ST.roofCloth.push(add(box(0.7, 0.8, 0.02), col(cl[i]), -5.0 + i * 0.95, 1.3, -1.2, g));
    const r = P.rng(101);
    for (let i = 0; i < 90; i++) { const x = (r() - 0.5) * 240, z = -8 - r() * 220; if (Math.abs(x) < 8 && z > -14) continue; const h = 6 + r() * 30; building(g, x, z, 6 + r() * 6, 6 + r() * 4, h, 900 + i, BASES[i % 8], { tank: r() < 0.4, warm: true, lit: 0.45 }).position.y -= 12; }
    plane(600, 600, MAT.concreteD, 0, -12, 0, g, -Math.PI / 2);
    // the "one wire" for the ending: glowing tube through four icon boards (bank, shop, bus, laptop)
    const pts = [[-3.2, 2.2, -2.6], [-1.2, 3.1, -4.2], [1.0, 2.5, -3.4], [3.0, 3.3, -4.8], [5.0, 2.4, -6]].map((p) => new THREE.Vector3(...p));
    const wm = new THREE.MeshBasicMaterial({ color: '#ffd23a', toneMapped: false, transparent: true, opacity: 0 }); const wt = add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 80, 0.045, 6), wm, 0, 0, 0, g, { cast: false }); skip(wt); ST.wireM = wm; ST.wireT = wt;
    ST.wireIcons = pts.slice(0, 4).map((p) => [p.x, p.y, p.z]);
  }

  // ================= yard: Bogura village courtyard (morning) =================
  { const g = set('yard'); ground(g, MAT.dirt);
    { const r = P.rng(3); for (let i = 0; i < 8; i++) { const h = add(new THREE.SphereGeometry(14 + r() * 10, 12, 8), col(i % 2 ? '#6f9a48' : '#86ad60'), -60 + i * 16, -8, -70 - r() * 20, g, { cast: false }); h.scale.y = 0.6; } }
    const hut = (x, z, rotY, w = 3.4, d = 2.6) => { const h = new THREE.Group(); h.position.set(x, 0, z); h.rotation.y = rotY; g.add(h); add(tbox(w, 2.2, d, 2), MAT.mud, 0, 1.1, 0, h); const rf = add(new THREE.ConeGeometry(Math.hypot(w, d) * 0.62, 1.3, 4), MAT.tin, 0, 2.85, 0, h); rf.rotation.y = Math.PI / 4; rf.scale.set(w / Math.hypot(w, d) * 1.414, 1, d / Math.hypot(w, d) * 1.414);
      add(box(0.8, 1.6, 0.05), MAT.woodD, 0.4, 0.8, d / 2 + 0.03, h); add(box(0.6, 0.5, 0.05), MAT.black, -w * 0.28, 1.4, d / 2 + 0.03, h); return h; };
    hut(-1.4, -4.6, 0.1); hut(3.8, -6.2, -0.4, 3.0, 2.4);
    plane(1.1, 0.46, logoM, -0.7, 2.0, -3.27, g);
    for (const [x, z, s] of [[-4.2, -3.0, 1.2], [5.8, -3.4, 1.1], [-7, -9, 1.5], [8, -11, 1.6], [0.8, -12, 1.4]]) tree(g, x, z, 6, s);
    add(new THREE.ConeGeometry(1.0, 2.2, 10), MAT.hay, 4.1, 1.1, -3.0, g);
    // tubewell
    const tw = new THREE.Group(); tw.position.set(2.0, 0, -2.4); g.add(tw); add(box(0.9, 0.12, 0.9), MAT.concrete, 0, 0.06, 0, tw); add(new THREE.CylinderGeometry(0.07, 0.07, 0.9, 8), col('#2f6f4a'), 0, 0.55, 0, tw); add(box(0.3, 0.08, 0.08), col('#2f6f4a'), 0.15, 0.82, 0, tw); add(box(0.55, 0.04, 0.04), col('#2f6f4a'), -0.25, 1.02, 0, tw).rotation.z = -0.3;
    wire(g, [-5.5, 1.8, -2.2], [-2.6, 1.8, -2.4], 0.2, 0.01); for (let i = 0; i < 3; i++) add(box(0.6, 0.7, 0.02), col(['#c25a7a', '#f2c14e', '#2f8f5a'][i]), -5.0 + i * 0.8, 1.45, -2.25, g);
    for (let x = -6; x <= -3.5; x += 0.22) add(new THREE.CylinderGeometry(0.025, 0.03, 1.1, 5), MAT.bamboo, x, 0.55, -1.2, g);
    add(new THREE.CylinderGeometry(0.22, 0.26, 0.42, 10), MAT.bamboo, -0.6, 0.21, -1.4, g); // mora stool
  }

  // ================= busstand: village bus counter (evening) =================
  { const g = set('busstand'); ground(g, MAT.dirt); plane(140, 8, MAT.asphaltN, 0, 0.01, -0.2, g, -Math.PI / 2);
    // counter booth
    const cb = new THREE.Group(); cb.position.set(-2.4, 0, -3.4); g.add(cb); add(tbox(2.4, 2.4, 1.6, 2), col('#e0d2b0'), 0, 1.2, 0, cb); add(box(2.7, 0.08, 2.0), MAT.tin, 0, 2.5, 0.1, cb);
    plane(2.3, 0.62, signM(signTex([TEXT.counter, TEXT.route], '#2f8f6a', '#ffffff', 1024, 360, { sizes: [110, 90] })), 0, 2.05, 0.81, cb);
    add(box(1.0, 0.7, 0.05), MAT.black, 0, 1.25, 0.81, cb); bulb(cb, 0.9, 2.3, 0.9, '#ffd27a', 0.07);
    ST.villageBus = bus(g, 2.3, -5.4, 0); // bus parked along x, door side toward camera
    tree(g, -6, -6, 6, 1.4); tree(g, 7.5, -9, 6.5, 1.5); for (let i = 0; i < 6; i++) tree(g, -20 + i * 8, -20 - (i % 2) * 4, 6, 1.3);
    const t1 = pole(g, -5, -1.6, 7, true), t2 = pole(g, 6, -1.6, 7, true); wire(g, t1, t2, 0.5);
    add(box(1.6, 0.45, 0.4), MAT.wood, 0.2, 0.22, -2.2, g); // bench
  }

  // ================= highway: night highway, the bus rolls =================
  { const g = set('highway'); ground(g, toon({ color: '#3a5a3a' }), 300, 300); plane(9, 600, MAT.asphalt, 0, 0.02, -200, g, -Math.PI / 2);
    for (let z = 0; z > -300; z -= 24) { const t = pole(g, 5.2, z, 7, true); }
    ST.hwBus = bus(g, -1.8, -10, -Math.PI / 2, true); // front faces -z
    for (let i = 0; i < 40; i++) { const r = P.rng(i + 3); tree(g, (i % 2 ? 1 : -1) * (12 + r() * 20), -i * 8, 5 + r() * 2, 1 + r() * 0.4); }
    ST.hwTruck = new THREE.Group(); g.add(ST.hwTruck); add(box(2.3, 2.8, 7), col('#c0392b'), 0, 1.8, 0, ST.hwTruck); for (const wx of [-0.8, 0.8]) skip(add(new THREE.SphereGeometry(0.17, 10, 8), glow('#fff4c8'), wx, 0.9, 3.52, ST.hwTruck, { cast: false }));
    ST.hwMoon = skip(add(new THREE.CircleGeometry(6, 24), glow('#fff3c8'), 40, 70, -250, g, { cast: false }));
  }

  // ================= terminal: Gabtoli bus terminal (dawn) =================
  { const g = set('terminal'); plane(80, 80, MAT.asphaltN, 0, 0, -20, g, -Math.PI / 2);
    for (let i = 0; i < 3; i++) bus(g, -5 + i * 3.2, -9, Math.PI / 2);
    ST.termBus = bus(g, 3.2, -4.2, 0);
    const sg = new THREE.Group(); sg.position.set(-1.2, 0, -14); g.add(sg); for (const sx of [-4, 4]) add(box(0.3, 5, 0.3), MAT.steel, sx, 2.5, 0, sg); add(box(8.6, 1.4, 0.2), col('#1f4f8a'), 0, 5.2, 0, sg);
    plane(8.2, 1.2, signM(signTex([TEXT.terminal], '#1f4f8a', '#ffffff', 2048, 300, { size: 170 })), 0, 5.2, 0.12, sg);
    for (let i = 0; i < 8; i++) building(g, -18 + i * 5, -22, 4.6, 5, 10 + (i % 3) * 5, 700 + i, BASES[i % 8], { balcony: true });
    const t1 = pole(g, -6, -2, 7.5, true), t2 = pole(g, 7, -2, 7.5, true); wire(g, t1, t2, 0.5);
    add(box(1.4, 1.1, 0.7), col('#e08a2e'), -3.6, 0.55, -2.8, g); plane(1.2, 0.4, signM(signTex([TEXT.teaSign], '#c0392b', '#ffffff')), -3.6, 1.35, -2.44, g); // small tea cart
  }
  return { S, ST };
}
