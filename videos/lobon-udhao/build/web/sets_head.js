// JR "prithibi-ek-second": all sets of the short. Every set is built at the origin; only the current shot's set is visible.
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
  const logoM = signM(logoPlaque(logoImg, '#1b2440'));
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

