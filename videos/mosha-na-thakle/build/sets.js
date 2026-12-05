// JR "mosha-na-thakle": all sets of the short (14 places). Every set is built at the origin; only the current shot's set is visible.
// Original designs; no real brands. Painted canvas textures in the kit's flat style.
import * as THREE from './lib/three.module.js';
import * as P from './paint.js';
import { mosq, larva } from './bugs.js';

const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const BN = (s, w = 800) => `${w} ${s}px BnSans`;
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

// ---------- painters ----------
function facade(seed, base, rows, cols, opts = {}) {
  const [c, g] = cv(512, Math.round(512 * Math.max(0.5, Math.min(3, opts.aspect || 1.6)))), r = P.rng(seed), H = c.height;
  g.fillStyle = base; g.fillRect(0, 0, 512, H);
  for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(0,0,0,${0.03 + r() * 0.05})`; g.fillRect(r() * 512, r() * H, 6 + r() * 30, 20 + r() * 80); } // stains
  const mx = 34, my = 30, cw = (512 - 2 * mx) / cols, rh = (H - 2 * my) / rows;
  for (let y = 0; y < rows; y++) {
    g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(0, my + y * rh + rh - 8, 512, 8); // slab line
    for (let x = 0; x < cols; x++) {
      const wx = mx + x * cw + cw * 0.18, wy = my + y * rh + rh * 0.18, ww = cw * 0.64, wh = rh * 0.56;
      if (opts.shopRow && y === rows - 1) continue;
      g.fillStyle = '#2a2f45'; g.fillRect(wx, wy, ww, wh);
      g.fillStyle = r() < 0.35 ? (opts.warm ? '#ffd58a' : '#7fa6c9') : '#3a4566'; g.fillRect(wx + 4, wy + 4, ww - 8, wh - 8);
      g.strokeStyle = '#1b1822'; g.lineWidth = 4; g.strokeRect(wx, wy, ww, wh); g.beginPath(); g.moveTo(wx + ww / 2, wy); g.lineTo(wx + ww / 2, wy + wh); g.stroke();
      if (opts.grill) { g.strokeStyle = 'rgba(30,28,34,.8)'; g.lineWidth = 2; for (let k = 1; k < 5; k++) { g.beginPath(); g.moveTo(wx + k * ww / 5, wy); g.lineTo(wx + k * ww / 5, wy + wh); g.stroke(); } }
      if (r() < 0.25) { g.fillStyle = '#d8d6cf'; g.fillRect(wx + ww * 0.15, wy + wh + 4, ww * 0.5, rh * 0.14); g.strokeStyle = '#1b1822'; g.lineWidth = 3; g.strokeRect(wx + ww * 0.15, wy + wh + 4, ww * 0.5, rh * 0.14); } // AC unit
      if (opts.balcony && r() < 0.5) { g.fillStyle = 'rgba(30,28,34,.85)'; g.fillRect(wx - 6, wy + wh * 0.7, ww + 12, 5); for (let k = 0; k <= 6; k++) g.fillRect(wx - 6 + k * (ww + 12) / 6, wy + wh * 0.7, 3, wh * 0.3 + 6); }
      if (opts.clothes && r() < 0.3) { const cols_ = ['#d94b4b', '#3d7bd9', '#f2c14e', '#4aa36b']; for (let k = 0; k < 3; k++) { g.fillStyle = cols_[(r() * 4) | 0]; g.fillRect(wx + k * ww / 3, wy + wh * 0.72, ww / 3 - 4, rh * 0.22); } }
    }
  }
  if (opts.shopRow) { const y = my + (rows - 1) * rh; g.fillStyle = '#5a4a3a'; g.fillRect(mx, y + 10, 512 - 2 * mx, rh - 18); g.fillStyle = '#7a7470'; for (let k = 0; k < 14; k++) g.fillRect(mx + 4, y + 16 + k * (rh - 30) / 14, 512 - 2 * mx - 8, 3); }
  g.strokeStyle = 'rgba(20,16,22,.55)'; g.lineWidth = 6; g.strokeRect(0, 0, 512, H);
  return c;
}
function brick(seed = 3, base = [168, 84, 60]) {
  const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = '#d8cbb4'; g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y += 32) for (let x = -64 + ((y / 32) % 2) * 32; x < 512; x += 64) {
    const k = 0.82 + r() * 0.3; g.fillStyle = `rgb(${base.map((v) => Math.min(255, v * k | 0)).join(',')})`; g.fillRect(x + 3, y + 3, 58, 26);
  }
  return c;
}
function cracked(c0, seed = 1, n = 3) { // ink cracks over a texture
  const [c, g] = cv(c0.width, c0.height), r = P.rng(seed); g.drawImage(c0, 0, 0);
  g.strokeStyle = '#1a1416'; g.lineCap = 'round';
  for (let i = 0; i < n; i++) { let x = c.width * (0.2 + r() * 0.6), y = c.height * (0.1 + r() * 0.3); g.lineWidth = 7; g.beginPath(); g.moveTo(x, y);
    for (let k = 0; k < 7; k++) { x += (r() - 0.5) * 90; y += 40 + r() * 70; g.lineTo(x, y); } g.stroke(); }
  return c;
}
function signTex(lines, bg, fg, w = 1024, h = 320, opts = {}) {
  const [c, g] = cv(w, h); g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.strokeStyle = opts.border || '#241726'; g.lineWidth = 18; g.strokeRect(9, 9, w - 18, h - 18);
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
  const n = lines.length; lines.forEach((t, i) => { let s = opts.size || h * 0.5 / n; g.font = BN(s); while (g.measureText(t).width > w * 0.86 && s > 10) { s -= 4; g.font = BN(s); } g.fillText(t, w / 2, h * (i + 0.55) / n); });
  return c;
}
function clockTex(hh = 10, mm = 38) {
  const [c, g] = cv(512, 512); g.fillStyle = '#241726'; g.beginPath(); g.arc(256, 256, 250, 0, 7); g.fill();
  g.fillStyle = '#fbf5e6'; g.beginPath(); g.arc(256, 256, 226, 0, 7); g.fill();
  g.fillStyle = '#241726'; g.font = BN(64); g.textAlign = 'center'; g.textBaseline = 'middle';
  for (let i = 1; i <= 12; i++) { const a = i / 12 * Math.PI * 2 - Math.PI / 2; g.fillText(bnDigits(i), 256 + Math.cos(a) * 180, 262 + Math.sin(a) * 180); }
  const hand = (a, L, w) => { g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(256, 256); g.lineTo(256 + Math.cos(a) * L, 256 + Math.sin(a) * L); g.stroke(); };
  g.strokeStyle = '#241726'; hand((hh % 12 + mm / 60) / 12 * Math.PI * 2 - Math.PI / 2, 110, 18); hand(mm / 60 * Math.PI * 2 - Math.PI / 2, 165, 11);
  g.fillStyle = '#c0392b'; g.beginPath(); g.arc(256, 256, 16, 0, 7); g.fill();
  return c;
}
function mapTex(TEXT) {
  const [c, g] = cv(2048, 2048), r = P.rng(5);
  g.fillStyle = '#9fcf7a'; g.fillRect(0, 0, 2048, 2048);
  for (let i = 0; i < 140; i++) { g.fillStyle = `rgba(${r() < 0.5 ? '120,170,80' : '170,205,120'},.5)`; g.beginPath(); g.ellipse(r() * 2048, r() * 2048, 40 + r() * 120, 30 + r() * 80, r() * 3, 0, 7); g.fill(); }
  const river = (pts, w) => { g.strokeStyle = '#241726'; g.lineWidth = w + 12; g.lineCap = g.lineJoin = 'round'; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); g.strokeStyle = '#5fa8d8'; g.lineWidth = w; g.stroke(); };
  river([[200, 0], [330, 400], [380, 800], [520, 1200], [600, 1600], [700, 2048]], 40);   // Buriganga/Turag side (west)
  river([[1500, 0], [1450, 500], [1520, 900], [1420, 1300], [1300, 1700], [1200, 2048]], 56); // Meghna side (east)
  river([[900, 0], [980, 420], [1100, 760], [1240, 980], [1400, 1100]], 26);               // Shitalakshya-ish
  const city = (x, y, rad, col) => { g.fillStyle = col; g.strokeStyle = '#241726'; g.lineWidth = 8; g.beginPath(); g.arc(x, y, rad, 0, 7); g.fill(); g.stroke(); };
  city(720, 1180, 120, '#f2c14e'); city(1260, 620, 60, '#f0a35a'); city(860, 1520, 60, '#f0a35a');
  g.fillStyle = '#241726'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = BN(110); g.fillText(TEXT.dhaka, 720, 1360);
  g.font = BN(84); g.fillText(TEXT.narsingdi, 1320, 470); g.fillText(TEXT.narayanganj, 880, 1660);
  g.strokeStyle = 'rgba(36,23,38,.35)'; g.lineWidth = 6; g.setLineDash([24, 18]); g.strokeRect(60, 60, 1928, 1928);
  return c;
}
function earthTex(seed = 7) {
  const [c, g] = cv(512, 512), r = P.rng(seed), bands = ['#8a5a3a', '#a8714a', '#6e4a34', '#b88a5a', '#7a5238'];
  for (let i = 0; i < 8; i++) { g.fillStyle = bands[i % 5]; g.beginPath(); g.moveTo(0, i * 64); for (let x = 0; x <= 512; x += 32) g.lineTo(x, i * 64 + Math.sin(x * 0.02 + i) * 8); g.lineTo(512, 512); g.lineTo(0, 512); g.fill(); }
  for (let i = 0; i < 160; i++) { g.fillStyle = `rgba(40,24,14,${0.2 + r() * 0.3})`; g.beginPath(); g.ellipse(r() * 512, r() * 512, 2 + r() * 6, 2 + r() * 4, 0, 0, 7); g.fill(); }
  return c;
}
function plateTex(label, col) {
  const [c, g] = cv(1024, 256); g.fillStyle = col; g.fillRect(0, 0, 1024, 256);
  for (let i = 0; i < 8; i++) { g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(0, i * 32 + 14, 1024, 6); }
  g.fillStyle = '#fffaf0'; g.strokeStyle = '#241726'; g.lineWidth = 14; g.font = BN(120); g.textAlign = 'center'; g.textBaseline = 'middle';
  g.strokeText(label, 512, 132); g.fillText(label, 512, 132); return c;
}
function plateTop(label, col) {
  const [c, g] = cv(1024, 1024); g.fillStyle = col; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 12; i++) { g.strokeStyle = 'rgba(0,0,0,.1)'; g.lineWidth = 10; g.beginPath(); g.moveTo(0, i * 90 + 30); g.bezierCurveTo(300, i * 90 + 60, 700, i * 90, 1024, i * 90 + 40); g.stroke(); }
  g.fillStyle = '#fffaf0'; g.strokeStyle = '#241726'; g.lineWidth = 18; g.font = BN(170); g.textAlign = 'center'; g.textBaseline = 'middle';
  g.strokeText(label, 512, 512); g.fillText(label, 512, 512); return c;
}
function paperTex(lines) {
  const [c, g] = cv(512, 680); g.fillStyle = '#fbf7ea'; g.fillRect(0, 0, 512, 680);
  g.strokeStyle = '#241726'; g.lineWidth = 12; g.strokeRect(6, 6, 500, 668);
  g.fillStyle = '#241726'; g.font = BN(70); g.textAlign = 'center'; g.fillText(lines[0], 256, 120); g.font = BN(56); if (lines[1]) g.fillText(lines[1], 256, 200);
  g.fillStyle = '#9a9384'; for (let i = 0; i < 9; i++) g.fillRect(70, 270 + i * 40, 372 - (i % 3) * 60, 12);
  return c;
}
function logoPlaque(img, bg = '#fbf5e6') { const [c, g] = cv(1024, 420); g.fillStyle = bg; g.fillRect(0, 0, 1024, 420); g.strokeStyle = '#241726'; g.lineWidth = 16; g.strokeRect(8, 8, 1008, 404);
  const s = Math.min(900 / img.width, 330 / img.height); g.drawImage(img, 512 - img.width * s / 2, 210 - img.height * s / 2, img.width * s, img.height * s); return c; }
function floorTiles(seed = 2, a = '#d9cdb8', b = '#c9bba3') { const [c, g] = cv(512, 512); for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.fillStyle = (x + y) % 2 ? a : b; g.fillRect(x * 128, y * 128, 128, 128); } g.strokeStyle = 'rgba(36,23,38,.35)'; g.lineWidth = 4; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 512); g.moveTo(0, i * 128); g.lineTo(512, i * 128); g.stroke(); } return c; }
function asphalt(seed = 3) { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = '#5b5a60'; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? '#4f4e55' : '#68676d'; g.fillRect(r() * 512, r() * 512, 3, 3); } g.fillStyle = '#efe6c8'; for (let y = 0; y < 512; y += 128) g.fillRect(246, y + 20, 20, 70); return c; }
function wallpaper(col = '#e9d8b8', seed = 4) { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = col; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(0,0,0,.04)'; g.fillRect(r() * 512, r() * 512, 40 + r() * 80, 4); } return c; }

// ---------- build ----------
export function buildSets(K) {
  const { add, tbox, box, toon, M, scene, TEXT, logoImg } = K;
  const T = (c, rx = 1, ry = 1) => P.tex(c, rx, ry);
  const mat = (c, rx, ry, extra = {}) => toon({ map: T(c, rx, ry), ...extra });
  const col = (c) => toon({ color: c });
  const S = {}; const set = (id) => { const g = new THREE.Group(); g.visible = false; scene.add(g); S[id] = g; return g; };
  const ST = {}; // per-set animated parts
  const plane = (w, h, m, x, y, z, parent, rotX = 0, rotY = 0, opts = {}) => { const p = add(new THREE.PlaneGeometry(w, h), m, x, y, z, parent, { cast: false, ...opts }); p.rotation.set(rotX, rotY, 0); return p; };
  const flatM = (c) => new THREE.MeshBasicMaterial({ map: T(c), toneMapped: false, transparent: true, alphaTest: 0.5 });
  const signM = (c) => toon({ map: T(c) });

  const MAT = {
    asphalt: mat(asphalt(), 2, 10), path: mat(P.stone(21, 30, 8, 70, 96, 96), 4, 20), dirt: M.dirt, grass: M.grass,
    concrete: col('#b9b4aa'), concreteD: col('#8e8a82'), steel: col('#9aa3ad'), glass: toon({ color: '#9cc6e6', transparent: true, opacity: 0.55 }),
    wood: col('#8a5a34'), woodL: col('#b98a58'), red: col('#c0392b'), white: col('#f4f1ea'), black: col('#2a2630'), tank: col('#2f3136'),
    tile: mat(floorTiles(), 3, 3), tileB: mat(floorTiles(5, '#bcd0d8', '#a9bec8'), 3, 3), brick: mat(brick(), 2, 2), brickOld: mat(brick(9, [150, 90, 70]), 2, 2),
    wallA: mat(wallpaper('#efdcb6'), 2, 2), wallB: mat(wallpaper('#d6e4e0', 7), 2, 2), wallC: mat(wallpaper('#f0e6d6', 9), 2, 2),
    pole: col('#7d7a74'), wire: col('#1e1c22'), sand: col('#e3c98d'), green: col('#5c8a3c'), leaf: col('#4f8a3a'), trunk: col('#6a4a32'),
  };
  const FCACHE = new Map();
  const fac = (seed, base, rows, cols, o = {}, unique = false) => {
    const key = [base, rows, cols, !!o.balcony, !!o.warm, !!o.grill, !!o.clothes, !!o.shopRow, seed % 4].join('|');
    if (!unique && FCACHE.has(key)) return FCACHE.get(key);
    const c = facade(seed, base, rows, cols, o), v = { side: toon({ map: T(c) }), top: MAT.concreteD }; if (!unique) FCACHE.set(key, v); return v; };
  const building = (parent, x, z, w, d, h, seed, base, o = {}) => {
    const rows = Math.max(2, Math.round(h / 3.1)), cols = Math.max(2, Math.round(w / 2.4));
    const F = fac(seed, base, rows, cols, { aspect: h / w, ...o });
    const grp = new THREE.Group(); grp.position.set(x, 0, z); parent.add(grp);
    add(box(w, h, d), [F.side, F.side, F.top, F.top, F.side, F.side], 0, h / 2, 0, grp);
    if (o.parapet !== false) add(box(w + 0.1, 0.5, d + 0.1), MAT.concreteD, 0, h + 0.25, 0, grp);
    if (o.tank) add(new THREE.CylinderGeometry(0.7, 0.7, 1.2, 12), MAT.tank, w * 0.25, h + 0.6, 0, grp);
    return grp;
  };
  const tree = (parent, x, z, h = 5, s = 1) => { add(new THREE.CylinderGeometry(0.14 * s, 0.2 * s, h * 0.5, 7), MAT.trunk, x, h * 0.25, z, parent); const c = add(new THREE.SphereGeometry(1.4 * s, 12, 9), MAT.leaf, x, h * 0.62, z, parent); c.scale.y = 0.85; return c; };
  const pole = (parent, x, z, h = 7.5) => { add(new THREE.CylinderGeometry(0.09, 0.13, h, 8), MAT.pole, x, h / 2, z, parent); add(box(1.4, 0.1, 0.1), MAT.pole, x, h - 0.5, z, parent); add(new THREE.CylinderGeometry(0.22, 0.22, 0.5, 10), MAT.black, x + 0.25, h - 1.2, z, parent); return [x, h - 0.5, z]; };
  const wire = (parent, a, b, sag = 0.5, rad = 0.018) => { const pts = []; for (let i = 0; i <= 16; i++) { const t = i / 16; pts.push(new THREE.Vector3(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - Math.sin(t * Math.PI) * sag, a[2] + (b[2] - a[2]) * t)); }
    return add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 20, rad, 5), MAT.wire, 0, 0, 0, parent, { cast: false }); };
  const rickshaw = (parent, x, z, rotY = 0, hood = '#c0392b') => {
    const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; parent.add(g);
    for (const [wx, wz] of [[-0.55, 0.55], [-0.55, -0.55]]) { const w = add(new THREE.TorusGeometry(0.33, 0.04, 6, 20), MAT.black, wx, 0.36, wz, g); }
    const fw = add(new THREE.TorusGeometry(0.33, 0.04, 6, 20), MAT.black, 1.05, 0.36, 0, g);
    add(box(0.9, 0.08, 1.0), col('#3d7bd9'), -0.55, 0.75, 0, g); add(box(0.5, 0.35, 0.95), col('#e8a33a'), -0.6, 0.95, 0, g);
    add(box(0.12, 0.55, 0.95), col('#e8a33a'), -0.95, 1.2, 0, g);
    const h = add(new THREE.SphereGeometry(0.62, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), col(hood), -0.75, 1.35, 0, g); h.scale.set(0.9, 0.9, 0.85); h.rotation.z = 0.5;
    add(box(1.4, 0.06, 0.06), MAT.steel, 0.35, 0.72, 0, g); add(box(0.32, 0.06, 0.24), MAT.black, 0.75, 1.0, 0, g); add(box(0.06, 0.7, 0.06), MAT.steel, 1.05, 0.75, 0, g); add(box(0.06, 0.06, 0.6), MAT.steel, 1.05, 1.1, 0, g);
    return g;
  };
  const table = (parent, x, z, w = 1.6, d = 0.9, h = 0.76, m = MAT.wood) => { const g = new THREE.Group(); g.position.set(x, 0, z); parent.add(g); add(box(w, 0.07, d), m, 0, h, 0, g); for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(box(0.07, h, 0.07), m, sx * (w / 2 - 0.08), h / 2, sz * (d / 2 - 0.08), g); return g; };
  const cupboard = (parent, x, z, w, h, d, m = MAT.woodL) => { const g = add(box(w, h, d), m, x, h / 2, z, parent); return g; };

  // ---------- extra helpers (mosha-na-thakle) ----------
  const { waterMat, waterNd } = K;
  const ghost = (c, o = 0.3) => { const m = toon({ color: c, transparent: true, opacity: o, depthWrite: false }); return m; };
  const skip = (m) => { m.userData.ndSkip = true; m.castShadow = false; return m; };
  const glow = (c) => new THREE.MeshBasicMaterial({ color: c, toneMapped: false });
  const flatTex = (c) => new THREE.MeshBasicMaterial({ map: T(c), toneMapped: false });
  const canvasTex = (w, h, fn) => { const [c, g] = cv(w, h); fn(g, w, h); return c; };
  const net = (parent, x, y, z, w, h, d) => { // mosquito net: see-through box + inked frame
    const grp = new THREE.Group(); grp.position.set(x, y, z); parent.add(grp);
    skip(add(box(w, h, d), ghost('#f4f6fa', 0.32), 0, h / 2, 0, grp, { cast: false }));
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(box(0.025, h, 0.025), MAT.white, sx * w / 2, h / 2, sz * d / 2, grp);
    for (const sz of [-1, 1]) add(box(w, 0.025, 0.025), MAT.white, 0, h, sz * d / 2, grp);
    for (const sx of [-1, 1]) add(box(0.025, 0.025, d), MAT.white, sx * w / 2, h, 0, grp);
    return grp; };
  const books = (parent, x0, y, z, w, seed, depth = 0.22) => { const r = P.rng(seed), cols = ['#c0392b', '#2f6fb5', '#f2c14e', '#4aa36b', '#8e5aa8', '#e08a2e', '#3a8a8a', '#b8573f'];
    let x = x0; while (x < x0 + w - 0.06) { const bw = 0.04 + r() * 0.05, bh = 0.2 + r() * 0.12; add(box(bw, bh, depth), col(cols[(r() * 8) | 0]), x + bw / 2, y + bh / 2, z, parent, { cast: false }); x += bw + 0.004; } };
  const potPlant = (parent, x, z, s = 1, leaf = '#4f8a3a', y = 0) => { add(new THREE.CylinderGeometry(0.2 * s, 0.14 * s, 0.32 * s, 10), col('#b5653a'), x, y + 0.16 * s, z, parent);
    for (let k = 0; k < 5; k++) { const a = k * 1.26; const l = add(new THREE.SphereGeometry(0.16 * s, 8, 6), col(leaf), x + Math.cos(a) * 0.12 * s, y + (0.42 + (k % 2) * 0.12) * s, z + Math.sin(a) * 0.12 * s, parent); l.scale.set(1, 1.5, 0.6); l.rotation.y = a; } };
  const bulb = (parent, x, y, z, c = '#fff4d6', r = 0.07) => skip(add(new THREE.SphereGeometry(r, 10, 8), glow(c), x, y, z, parent, { cast: false }));
  const posterTex = (title, sub, bg, fg, mos = true, male = false) => canvasTex(512, 700, (g) => { g.fillStyle = bg; g.fillRect(0, 0, 512, 700); g.strokeStyle = '#241726'; g.lineWidth = 14; g.strokeRect(7, 7, 498, 686);
    g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; let s = 96; g.font = BN(s); while (g.measureText(title).width > 450 && s > 30) { s -= 4; g.font = BN(s); } g.fillText(title, 256, 110);
    if (mos) { g.save(); g.translate(270, 380); g.scale(0.85, 0.85); mosq(g, { t: 0.2, male }); g.restore(); }
    if (sub) { g.font = BN(46); g.fillText(sub, 256, 630); } });
  const winTex = (top, bot, extra) => canvasTex(512, 512, (g) => { const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, top); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, 512, 512); if (extra) extra(g); g.strokeStyle = '#3a2a22'; g.lineWidth = 26; g.strokeRect(0, 0, 512, 512); g.lineWidth = 14; g.beginPath(); g.moveTo(256, 0); g.lineTo(256, 512); g.moveTo(0, 256); g.lineTo(512, 256); g.stroke(); });
  const cityLine = (lit) => (g) => { const r = P.rng(lit ? 5 : 6); for (let i = 0; i < 9; i++) { const w = 40 + r() * 50, h = 120 + r() * 220, x = i * 58 - 10; g.fillStyle = lit ? '#1f2440' : '#9fb0c4'; g.fillRect(x, 512 - h, w, h);
      for (let y = 512 - h + 14; y < 500; y += 26) for (let xx = x + 8; xx < x + w - 8; xx += 16) if (r() < (lit ? 0.4 : 0.5)) { g.fillStyle = lit ? '#ffd58a' : '#dfe8f2'; g.fillRect(xx, y, 8, 12); } } };
  const moon = (g) => { g.fillStyle = '#fff6d8'; g.beginPath(); g.arc(380, 120, 52, 0, 7); g.fill(); for (let i = 0; i < 30; i++) { g.fillStyle = '#fff'; g.fillRect((i * 97) % 512, (i * 53) % 220, 3, 3); } };
  const fan = (parent, x, y, z) => { const f = new THREE.Group(); f.position.set(x, y, z); parent.add(f); add(new THREE.CylinderGeometry(0.13, 0.13, 0.1, 12), MAT.white, 0, 0, 0, f); for (let k = 0; k < 3; k++) { const b = add(box(1.0, 0.02, 0.15), MAT.white, 0, 0, 0, f); b.rotation.y = k * 2.094; b.geometry.translate(0.55, 0, 0); } add(new THREE.CylinderGeometry(0.02, 0.02, 0.3, 6), MAT.steel, 0, 0.18, 0, f); return f; };
  const room = (g, w, d, h, wallM, floorM, z0 = -3.2, ceil = true) => { // back wall at z0, side walls, floor, ceiling
    plane(w, d, floorM, 0, 0, z0 + d / 2, g, -Math.PI / 2);
    add(box(w, h, 0.2), wallM, 0, h / 2, z0 - 0.1, g); add(box(0.2, h, d), wallM, -w / 2, h / 2, z0 + d / 2, g); add(box(0.2, h, d), wallM, w / 2, h / 2, z0 + d / 2, g);
    if (ceil) add(box(w, 0.2, d), MAT.white, 0, h + 0.1, z0 + d / 2, g, { cast: false }); };
  const dynBoard = (w, h, px = 1024) => { const [c, g2] = cv(px, Math.round(px * h / w)); const t = T(c); return { c, g: g2, t, m: toon({ map: t }), last: '' }; };

  // ================= 1 ward: hospital dengue ward at night =================
  { const g = set('ward');
    room(g, 8, 9, 3.3, mat(wallpaper('#cfe3d6', 3), 2, 2), MAT.tile, -4.2);
    for (const [bx, bz] of [[-1.3, -3.05], [1.3, -3.05], [-3.4, -3.05], [3.4, -3.05]]) {
      const b = new THREE.Group(); b.position.set(bx, 0, bz); g.add(b);
      add(box(1.05, 0.08, 2.0), MAT.steel, 0, 0.55, 0, b); for (const sx of [-0.48, 0.48]) for (const sz of [-0.95, 0.95]) add(box(0.05, 0.55, 0.05), MAT.steel, sx, 0.27, sz, b);
      add(box(1.0, 0.16, 1.9), MAT.white, 0, 0.67, 0, b); add(box(0.6, 0.12, 0.34), col('#f4f6fa'), 0, 0.81, -0.72, b);
      const lump = add(new THREE.CapsuleGeometry(0.26, 0.9, 4, 10), col('#7fb2d9'), 0, 0.86, 0.15, b); lump.rotation.x = Math.PI / 2; lump.scale.set(1.35, 1, 0.55);
      add(new THREE.SphereGeometry(0.15, 10, 8), col('#b97d55'), 0, 0.92, -0.62, b);
      net(b, 0, 0.6, 0, 1.25, 1.55, 2.15);
      add(box(0.04, 1.9, 0.04), MAT.steel, 0.62, 0.95, 0.75, b); add(box(0.16, 0.24, 0.05), ghost('#e9f6ff', 0.8), 0.62, 1.85, 0.75, b); // saline
    }
    const cb = dynBoard(2.4, 1.2); plane(2.4, 1.2, cb.m, 0, 2.5, -4.08, g); add(box(2.55, 1.35, 0.06), MAT.wood, 0, 2.5, -4.14, g); ST.wardBoard = cb;
    plane(0.95, 1.15, signM(posterTex(TEXT.posterWater[0], TEXT.posterWater[1], '#fff3d6', '#241726')), -2.35, 2.1, -4.08, g);
    plane(1.2, 0.5, signM(logoPlaque(logoImg, '#ffffff')), 2.35, 2.45, -4.08, g); // JR notice plaque
    plane(0.5, 0.5, flatM(clockTex(2, 15)), 2.35, 1.75, -4.07, g);
    plane(1.1, 1.0, flatTex(winTex('#0e1430', '#26365e', (gg) => { moon(gg); cityLine(true)(gg); })), -3.4, 2.3, -4.08, g);
    for (const x of [-2, 2]) { skip(add(box(1.2, 0.05, 0.12), glow('#eaf6ff'), x, 3.25, -1.5, g, { cast: false })); }
    const tr = new THREE.Group(); tr.position.set(-2.4, 0, -0.6); g.add(tr); add(box(0.7, 0.05, 0.45), MAT.steel, 0, 0.85, 0, tr); add(box(0.7, 0.05, 0.45), MAT.steel, 0, 0.35, 0, tr); for (const sx of [-0.32, 0.32]) for (const sz of [-0.2, 0.2]) add(box(0.03, 0.85, 0.03), MAT.steel, sx, 0.43, sz, tr);
    add(box(0.25, 0.15, 0.2), col('#f4f2ec'), -0.15, 0.95, 0, tr); add(new THREE.CylinderGeometry(0.05, 0.05, 0.2, 10), col('#7fb2d9'), 0.15, 0.97, 0, tr);
    add(box(1.4, 0.45, 0.4), MAT.woodL, 2.7, 0.22, -0.4, g); potPlant(g, 3.4, -3.9, 1.2);
    fan(g, 0, 3.05, -0.6); fan(g, 0, 3.05, -2.8);
  }
  // ================= 2 bedroom: Dhaka flat, morning =================
  { const g = set('bedroom');
    room(g, 6, 7, 3.0, mat(wallpaper('#f0dfc0', 5), 2, 2), mat(P.planks(5), 2, 2), -3.2);
    const bd = new THREE.Group(); bd.position.set(-0.85, 0, -2.3); g.add(bd);
    add(box(2.0, 0.42, 1.5), MAT.wood, 0, 0.21, 0, bd); add(box(1.9, 0.16, 1.4), col('#e9eef4'), 0, 0.5, 0, bd); add(box(2.0, 0.9, 0.1), MAT.wood, 0, 0.65, -0.78, bd);
    add(box(0.6, 0.14, 0.4), col('#f6f1e4'), -0.55, 0.64, -0.45, bd); add(box(1.2, 0.08, 0.9), col('#c25a7a'), 0.35, 0.6, 0.2, bd);
    const tied = skip(add(new THREE.ConeGeometry(0.42, 1.5, 12, 1, true), ghost('#f4f6fa', 0.45), 0, 2.15, 0, bd, { cast: false })); tied.material.side = THREE.DoubleSide;
    add(new THREE.TorusGeometry(0.1, 0.02, 6, 12), MAT.white, 0, 2.9, 0, bd).rotation.x = Math.PI / 2;
    plane(1.3, 1.3, flatTex(winTex('#8fc0ec', '#ffe2b0', (gg) => { gg.fillStyle = '#fff3c4'; gg.beginPath(); gg.arc(140, 380, 60, 0, 7); gg.fill(); cityLine(false)(gg); })), 1.35, 1.75, -3.18, g);
    for (const sx of [0.55, 2.15]) add(box(0.3, 1.7, 0.05), col('#4f8fb0'), sx, 1.75, -3.1, g);
    const cal = canvasTex(512, 640, (gg) => { gg.fillStyle = '#fbf7ea'; gg.fillRect(0, 0, 512, 640); gg.fillStyle = '#c0392b'; gg.fillRect(0, 0, 512, 150); gg.fillStyle = '#fff'; gg.font = BN(80); gg.textAlign = 'center'; gg.textBaseline = 'middle'; gg.fillText(TEXT.december, 256, 78);
      gg.fillStyle = '#241726'; gg.font = BN(40); for (let i = 0; i < 31; i++) gg.fillText(bnDigits(i + 1), 50 + (i % 7) * 69, 200 + Math.floor(i / 7) * 88); });
    plane(0.55, 0.7, signM(cal), -1.9, 1.95, -3.18, g);
    add(box(0.9, 0.05, 0.25), MAT.wood, -2.3, 1.35, -3.05, g); books(g, -2.7, 1.38, -3.05, 0.8, 21);
    const tb = table(g, 1.7, -2.5, 0.8, 0.5, 0.7, MAT.woodL); add(new THREE.CylinderGeometry(0.09, 0.09, 0.14, 12), MAT.red, 1.55, 0.8, -2.5, g); add(new THREE.CylinderGeometry(0.05, 0.05, 0.16, 10), MAT.glass, 1.85, 0.8, -2.45, g);
    const coil = add(new THREE.TorusGeometry(0.1, 0.018, 6, 24), col('#3f7a3a'), 0.25, 0.03, -1.9, g); coil.rotation.x = Math.PI / 2; add(new THREE.CylinderGeometry(0.14, 0.14, 0.015, 14), MAT.steel, 0.25, 0.008, -1.9, g);
    ST.bedFan = fan(g, 0, 2.85, -1.2);
    add(box(0.05, 1.1, 0.05), MAT.wood, -2.75, 1.6, -2.0, g); add(box(0.6, 0.75, 0.04), col('#e8823a'), -2.72, 1.6, -1.6, g).rotation.y = Math.PI / 2;
    add(box(1.6, 0.02, 1.0), col('#3a8a8a'), 0.5, 0.012, -1.2, g, { cast: false });
  }
  // ================= 3 clinic street (day) =================
  { const g = set('clinic');
    plane(16, 60, MAT.asphalt, 0, 0.0, -10, g, -Math.PI / 2);
    add(box(16, 0.16, 3), MAT.path.clone(), 0, 0.08, -4.0, g, { cast: false });
    add(box(9, 6.2, 0.5), col('#f2e8d2'), 0, 3.1, -5.8, g);
    add(box(9.2, 0.3, 0.7), MAT.concreteD, 0, 6.3, -5.7, g);
    plane(4.2, 0.9, signM(signTex([TEXT.clinic], '#2f8f6a', '#ffffff', 1024, 220)), 0, 5.2, -5.53, g);
    add(box(1.4, 2.4, 0.1), col('#5a7a9a'), 0, 1.2, -5.52, g); add(box(1.5, 0.1, 0.2), MAT.concreteD, 0, 2.45, -5.5, g);
    ST.posters = [];
    TEXT.diseases.forEach((d, i) => { const pv = new THREE.Group(); pv.position.set([-2.3, -1.15, 1.25][i], 3.55, -5.5); g.add(pv);
      const p = plane(1.0, 1.36, signM(posterTex(d, TEXT.diseaseSub, ['#fff3d6', '#e9f2fb', '#f8e6ee'][i], '#241726')), 0, -0.68, 0.0, pv); ST.posters.push(pv); pv.userData.y0 = pv.position.y; });
    plane(1.1, 0.46, signM(logoPlaque(logoImg, '#fff3d6')), 3.4, 1.65, -5.53, g);
    const ph = new THREE.Group(); ph.position.set(-3.2, 0, -4.4); g.add(ph); add(box(1.6, 1.1, 0.7), MAT.woodL, 0, 0.55, 0, ph); add(box(1.7, 0.08, 0.8), col('#2f8f6a'), 0, 2.2, 0.1, ph); for (const sx of [-0.78, 0.78]) add(box(0.06, 1.1, 0.06), MAT.wood, sx, 1.65, 0.3, ph);
    plane(1.4, 0.4, signM(signTex([TEXT.pharmacy], '#ffffff', '#2f8f6a', 768, 220)), 0, 2.5, 0.16, ph);
    for (let i = 0; i < 5; i++) add(box(0.14, 0.2, 0.1), col(['#c0392b', '#2f6fb5', '#f2c14e', '#4aa36b', '#e08a2e'][i]), -0.55 + i * 0.27, 1.21, 0.1, ph);
    rickshaw(g, 2.6, -2.2, 0.3, '#c0392b');
    tree(g, 5.6, -4.2, 6, 1.2); tree(g, -6.0, -4.6, 6.5, 1.3);
    const t1 = pole(g, 4.6, -3.6), t2 = pole(g, -4.8, -3.6); wire(g, t1, t2, 0.6); wire(g, [t1[0], t1[1] - 0.3, t1[2]], [t2[0], t2[1] - 0.3, t2[2]], 0.8);
    const r = P.rng(33), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8'];
    for (let i = 0; i < 10; i++) building(g, -22 + i * 5, -12 - r() * 6, 4.6, 6, 9 + r() * 12, 300 + i, bases[i % 5], { balcony: true, clothes: true, tank: r() < 0.5 });
  }
  // ================= 4 globe (night-blue explain) =================
  { const g = set('globe');
    const land = [
      [[-17, 15], [-5, 36], [10, 37], [32, 31], [43, 12], [51, 11], [40, -15], [35, -34], [20, -35], [12, -17], [9, 4], [-8, 5], [-17, 15]],
      [[-10, 36], [-9, 43], [-5, 48], [5, 52], [10, 58], [20, 70], [60, 70], [100, 77], [140, 72], [180, 68], [170, 60], [140, 50], [130, 35], [120, 22], [105, 10], [100, 15], [90, 22], [80, 8], [72, 20], [57, 25], [48, 30], [35, 35], [28, 41], [15, 38], [-10, 36]],
      [[-165, 65], [-140, 70], [-95, 72], [-60, 60], [-52, 47], [-75, 35], [-81, 25], [-97, 18], [-87, 15], [-80, 8], [-105, 22], [-118, 33], [-125, 48], [-150, 60], [-165, 65]],
      [[-80, 8], [-62, 10], [-50, 0], [-35, -7], [-40, -22], [-55, -35], [-68, -55], [-73, -40], [-71, -18], [-81, -5], [-80, 8]],
      [[114, -22], [130, -12], [142, -11], [153, -27], [146, -39], [135, -35], [115, -34], [114, -22]],
      [[-55, 60], [-20, 70], [-25, 82], [-60, 82], [-55, 60]], [[44, -13], [50, -16], [48, -25], [44, -22], [44, -13]]];
    const globeTex = (dots) => canvasTex(2048, 1024, (gg) => { gg.fillStyle = '#3f86c6'; gg.fillRect(0, 0, 2048, 1024);
      for (let i = 0; i < 9; i++) { gg.strokeStyle = 'rgba(255,255,255,.12)'; gg.lineWidth = 3; gg.beginPath(); gg.moveTo(0, i * 128); gg.lineTo(2048, i * 128); gg.stroke(); }
      const X = (lo) => (lo + 180) / 360 * 2048, Y = (la) => (90 - la) / 180 * 1024;
      for (const poly of land) { gg.beginPath(); poly.forEach(([lo, la], i) => (i ? gg.lineTo(X(lo), Y(la)) : gg.moveTo(X(lo), Y(la)))); gg.closePath(); gg.fillStyle = '#7cc06a'; gg.fill(); gg.lineWidth = 10; gg.strokeStyle = '#241726'; gg.stroke(); }
      if (dots) { const r = P.rng(8); for (let i = 0; i < 70; i++) { const lo = -12 + r() * 50, la = -18 + r() * 30; if (lo > 38 && la > 5) continue; gg.fillStyle = '#e23b30'; gg.beginPath(); gg.arc(X(lo), Y(la), 9 + r() * 9, 0, 7); gg.fill(); gg.lineWidth = 3; gg.strokeStyle = '#241726'; gg.stroke(); }
        for (let i = 0; i < 10; i++) { const lo = 70 + r() * 40, la = 5 + r() * 20; gg.fillStyle = '#e23b30'; gg.beginPath(); gg.arc(X(lo), Y(la), 8, 0, 7); gg.fill(); } } });
    const gm = new THREE.Group(); gm.position.set(0, 2.0, -4); g.add(gm); ST.globe = gm;
    ST.globeMats = [toon({ map: T(globeTex(false)) }), toon({ map: T(globeTex(true)) })];
    ST.globeMesh = add(new THREE.SphereGeometry(2.0, 48, 32), ST.globeMats[0], 0, 0, 0, gm);
    const ring = add(new THREE.TorusGeometry(2.6, 0.03, 6, 80), col('#f2c14e'), 0, 0, 0, g); ring.position.copy(gm.position); ring.rotation.set(1.25, 0.2, 0); ST.ring = ring;
    add(new THREE.CylinderGeometry(0.08, 0.08, 1.4, 10), MAT.steel, 0, -0.7 + 2.0 - 2.0, -4, g).position.y = -0.25;
    add(new THREE.CylinderGeometry(0.9, 1.1, 0.25, 24), col('#5a4a6a'), 0, -0.95, -4, g);
    const r = P.rng(44); const sm = glow('#ffffff');
    for (let i = 0; i < 260; i++) { const a = r() * Math.PI * 2, e = (r() - 0.3) * 1.4, d = 60 + r() * 40; skip(add(new THREE.SphereGeometry(0.12 + r() * 0.18, 5, 4), sm, Math.cos(a) * Math.cos(e) * d, 2 + Math.sin(e) * d, -Math.abs(Math.sin(a) * Math.cos(e) * d) - 10, g, { cast: false })); }
    add(new THREE.SphereGeometry(0.6, 20, 14), col('#e6e2d6'), 3.2, 5.0, -10, g);
    const sat = new THREE.Group(); sat.position.set(-2.6, 4.4, -6); g.add(sat); ST.sat = sat; add(box(0.3, 0.3, 0.3), col('#c9ccd2'), 0, 0, 0, sat); add(box(1.2, 0.02, 0.35), col('#2f5f9f'), 0, 0, 0, sat);
  }
  // ================= 5 village room at night (lantern) =================
  { const g = set('village');
    const tin = canvasTex(512, 512, (gg) => { gg.fillStyle = '#8a9aa8'; gg.fillRect(0, 0, 512, 512); for (let x = 0; x < 512; x += 32) { gg.fillStyle = 'rgba(0,0,0,.18)'; gg.fillRect(x, 0, 10, 512); gg.fillStyle = 'rgba(255,255,255,.12)'; gg.fillRect(x + 14, 0, 6, 512); } for (let i = 0; i < 18; i++) { gg.fillStyle = 'rgba(140,70,40,.25)'; gg.fillRect((i * 131) % 512, (i * 71) % 512, 30, 60); } });
    room(g, 6, 6, 2.8, mat(tin, 2, 2), M.dirt, -3.0, false);
    add(box(6.2, 0.1, 6.2), mat(tin, 2, 2), 0, 2.9, 0, g, { cast: false });
    const bd = new THREE.Group(); bd.position.set(-0.55, 0, -2.0); g.add(bd); ST.vbed = bd;
    add(box(1.9, 0.08, 1.3), col('#c9a06a'), 0, 0.48, 0, bd); for (const sx of [-0.88, 0.88]) for (const sz of [-0.58, 0.58]) add(box(0.08, 0.48, 0.08), MAT.wood, sx, 0.24, sz, bd);
    const kantha = canvasTex(512, 512, (gg) => { const cs = ['#c0392b', '#f2c14e', '#2f6fb5', '#4aa36b', '#e08a2e']; for (let i = 0; i < 8; i++) { gg.fillStyle = cs[i % 5]; gg.fillRect(0, i * 64, 512, 64); } gg.strokeStyle = '#fff6d8'; gg.lineWidth = 3; gg.setLineDash([10, 8]); for (let i = 0; i < 16; i++) { gg.beginPath(); gg.moveTo(0, i * 32 + 16); gg.lineTo(512, i * 32 + 16); gg.stroke(); } });
    add(box(1.8, 0.1, 1.2), mat(kantha, 1, 1), 0, 0.57, 0.02, bd); add(box(0.5, 0.12, 0.35), col('#f6f1e4'), -0.6, 0.68, -0.35, bd);
    ST.vnet = net(bd, 0, 0.55, 0, 1.95, 1.4, 1.35);
    const lantern = new THREE.Group(); lantern.position.set(1.15, 0, -2.2); g.add(lantern); add(box(0.4, 0.5, 0.4), MAT.wood, 0, 0.25, 0, lantern);
    add(new THREE.CylinderGeometry(0.1, 0.12, 0.08, 10), MAT.iron, 0, 0.54, 0, lantern); skip(add(new THREE.SphereGeometry(0.1, 12, 10), glow('#ffc870'), 0, 0.68, 0, lantern)); add(new THREE.TorusGeometry(0.09, 0.012, 6, 12), MAT.iron, 0, 0.86, 0, lantern);
    const coilG = new THREE.Group(); coilG.position.set(0.75, 0, -1.1); g.add(coilG); ST.coil = coilG;
    add(new THREE.CylinderGeometry(0.16, 0.16, 0.015, 14), MAT.steel, 0, 0.008, 0, coilG); const ci = add(new THREE.TorusGeometry(0.11, 0.02, 6, 24), col('#3f7a3a'), 0, 0.03, 0, coilG); ci.rotation.x = Math.PI / 2;
    ST.ember = skip(add(new THREE.SphereGeometry(0.02, 6, 5), glow('#ff7a3a'), 0.11, 0.04, 0, coilG, { cast: false }));
    plane(0.9, 0.8, flatTex(winTex('#0b1026', '#1f2c55', moon)), 1.4, 1.7, -2.98, g);
    const p1 = [-2.9, 2.0, -2.4], p2 = [-2.9, 2.0, 0.6]; wire(g, p1, p2, 0.12, 0.01); ['#c25a7a', '#3d7bd9', '#f2c14e'].forEach((c, i) => add(box(0.02, 0.6, 0.45), col(c), -2.88, 1.65, -1.9 + i * 0.6, g));
    add(box(0.7, 0.45, 0.45), col('#6a3a2a'), -2.2, 0.22, -2.6, g); add(box(0.72, 0.04, 0.47), MAT.bronze, -2.2, 0.46, -2.6, g);
    for (let i = 0; i < 3; i++) { const pt = add(new THREE.SphereGeometry(0.18 + i * 0.03, 12, 10), col('#a8603a'), 2.4, 0.18 + i * 0.36, -2.6, g); pt.scale.y = 0.9; }
    plane(0.45, 0.55, signM(canvasTex(512, 640, (gg) => { gg.fillStyle = '#fbf7ea'; gg.fillRect(0, 0, 512, 640); gg.fillStyle = '#4aa36b'; gg.fillRect(0, 0, 512, 260); gg.fillStyle = '#241726'; gg.font = BN(60); gg.textAlign = 'center'; gg.fillText(TEXT.december, 256, 330); for (let i = 0; i < 20; i++) gg.fillRect(60 + (i % 5) * 84, 380 + Math.floor(i / 5) * 60, 40, 30); })), -1.4, 1.95, -2.98, g);
  }
  // ================= 6 museum hall with specimen frames =================
  { const g = set('museum');
    room(g, 9, 8, 4.2, mat(wallpaper('#2f5a4f', 11), 2, 2), MAT.tile, -4.0);
    const cs = ['#3a3036', '#5a4030', '#2f4a3a', '#6a5a2a', '#4a3a5a', '#7a3a2a'];
    for (let r_ = 0; r_ < 4; r_++) for (let c_ = 0; c_ < 7; c_++) { const k = r_ * 7 + c_, x = -2.4 + c_ * 0.8, y = 1.0 + r_ * 0.72;
      const tx = canvasTex(256, 256, (gg) => { gg.fillStyle = '#f3ead8'; gg.fillRect(0, 0, 256, 256); gg.save(); gg.translate(150, 120); gg.scale(0.36, 0.36); gg.rotate((k % 5 - 2) * 0.1); mosq(gg, { t: (k * 0.13) % 1, male: k % 3 === 0, stripes: k % 2 === 0, body: cs[k % 6] }); gg.restore(); gg.fillStyle = '#9a9384'; gg.fillRect(60, 214, 136, 10); gg.strokeStyle = '#6a4a32'; gg.lineWidth = 18; gg.strokeRect(0, 0, 256, 256); });
      plane(0.6, 0.6, signM(tx), x, y, -3.88, g); }
    plane(4.6, 0.7, signM(signTex([TEXT.museumTitle], '#f2c14e', '#241726', 1400, 220)), 0, 3.85, -3.87, g);
    const cs2 = new THREE.Group(); cs2.position.set(1.4, 0, -1.6); g.add(cs2); add(box(1.0, 0.9, 0.7), MAT.wood, 0, 0.45, 0, cs2); skip(add(box(0.9, 0.5, 0.6), ghost('#dff2ff', 0.3), 0, 1.15, 0, cs2, { cast: false }));
    const sp = add(new THREE.CylinderGeometry(0.04, 0.04, 0.3, 8), MAT.steel, 0, 1.05, 0, cs2);
    potPlant(g, -3.8, -3.4, 1.6); potPlant(g, 3.8, -3.4, 1.6, '#3f7a3a');
    add(box(1.6, 0.42, 0.45), MAT.woodL, -2.6, 0.21, -1.0, g); plane(0.9, 0.4, signM(logoPlaque(logoImg, '#f3ead8')), 3.6, 1.6, -3.88, g);
    for (const x of [-2, 2]) skip(add(box(1.4, 0.05, 0.6), glow('#fff8e6'), x, 4.3, -1.5, g, { cast: false }));
  }
  // ================= 7 garden at dusk (flowers, hedge, lamp) =================
  { const g = set('garden');
    plane(60, 60, mat(P.grass(17), 12, 12), 0, 0, -10, g, -Math.PI / 2);
    for (let i = 0; i < 14; i++) { const h = add(new THREE.SphereGeometry(0.9, 10, 8), col(i % 2 ? '#3f7a3a' : '#4a8a42'), -6.5 + i, 0.75, -3.6, g); h.scale.set(0.8, 1.0, 0.7); }
    const fl = (x, z, h, c, s = 1) => { add(new THREE.CylinderGeometry(0.02 * s, 0.025 * s, h, 6), col('#4f8a3a'), x, h / 2, z, g); for (let k = 0; k < 5; k++) { const a = k * 1.256; const p = add(new THREE.SphereGeometry(0.09 * s, 8, 6), col(c), x + Math.cos(a) * 0.09 * s, h, z + Math.sin(a) * 0.09 * s, g); p.scale.set(1.2, 0.5, 1.2); } add(new THREE.SphereGeometry(0.05 * s, 8, 6), col('#f2c14e'), x, h + 0.03, z, g);
      add(new THREE.SphereGeometry(0.08 * s, 6, 5), col('#4f8a3a'), x + 0.08 * s, h * 0.5, z, g).scale.set(1.6, 0.5, 1); };
    const r = P.rng(71), fc = ['#e2574c', '#f2c14e', '#e88ac0', '#ffffff', '#c25a7a', '#f08a3a'];
    for (let i = 0; i < 46; i++) { const x = (r() - 0.5) * 5, z = -0.6 - r() * 2.6; if (Math.abs(x - 0.75) < 0.35 && z > -1.1) continue; fl(x, z, 0.35 + r() * 0.5, fc[i % 6], 0.9 + r() * 0.5); }
    ST.bigFlower = [0.75, 0.95, -0.75]; fl(0.75, -0.75, 0.93, '#e2574c', 0.9);
    const lp = new THREE.Group(); lp.position.set(-1.9, 0, -2.4); g.add(lp); add(new THREE.CylinderGeometry(0.05, 0.07, 2.4, 8), MAT.iron, 0, 1.2, 0, lp); skip(add(new THREE.SphereGeometry(0.16, 12, 10), glow('#ffd99a'), 0, 2.5, 0, lp));
    const bases = ['#f0d7c4', '#e8c9a0', '#d9e2cf'];
    for (let i = 0; i < 5; i++) building(g, -9 + i * 4.4, -9, 4, 5, 6 + (i % 3) * 3, 120 + i, bases[i % 3], { warm: true, balcony: true });
    tree(g, 3.6, -5.2, 5, 1.3); tree(g, -4.4, -5.6, 5.5, 1.2);
    add(box(0.9, 0.06, 0.35), MAT.wood, 2.2, 0.42, -2.0, g); for (const sx of [-0.4, 0.4]) add(box(0.05, 0.42, 0.3), MAT.iron, 2.2 + sx, 0.21, -2.0, g);
  }
  // ================= 8 village pond (day) =================
  { const g = set('pond');
    plane(80, 80, mat(P.grass(27), 16, 16), 0, 0.0, -10, g, -Math.PI / 2);
    const wm = add(new THREE.CircleGeometry(4.2, 40), waterMat, 0, 0.03, -3.2, g, { cast: false }); wm.rotation.x = -Math.PI / 2; wm.scale.set(1.4, 1, 1); wm.userData.nd = waterNd;
    const bank = add(new THREE.TorusGeometry(4.2, 0.25, 6, 40), M.dirt, 0, 0.0, -3.2, g); bank.rotation.x = Math.PI / 2; bank.scale.set(1.4, 1, 1);
    for (let i = 0; i < 9; i++) { const a = i * 0.7 + 0.3, d = 1.2 + (i % 3) * 0.9; const lpd = add(new THREE.CylinderGeometry(0.22, 0.22, 0.02, 14, 1, false, 0, 5.6), col('#4f9a42'), Math.cos(a) * d * 1.3, 0.05, -3.2 + Math.sin(a) * d * 0.8, g, { cast: false }); }
    const banana = (x, z, s = 1) => { add(new THREE.CylinderGeometry(0.1 * s, 0.14 * s, 2.2 * s, 8), col('#8a9a4a'), x, 1.1 * s, z, g); for (let k = 0; k < 6; k++) { const lf = add(box(0.35 * s, 0.03, 1.5 * s), col(k % 2 ? '#5c9a3c' : '#6aaa48'), x, 2.2 * s, z, g); lf.geometry.translate(0, 0, 0.7 * s); lf.rotation.set(-0.5, k * 1.05, 0); } };
    banana(-5.2, -5.5, 1.2); banana(-4.0, -6.8, 1.0); banana(5.4, -5.8, 1.1); banana(6.4, -3.6, 0.9);
    const hut = new THREE.Group(); hut.position.set(2.2, 0, -9.5); g.add(hut); add(box(3.4, 2.2, 2.6), col('#c9a06a'), 0, 1.1, 0, hut); const rf = add(new THREE.ConeGeometry(2.8, 1.4, 4), col('#8a9aa8'), 0, 2.9, 0, hut); rf.rotation.y = Math.PI / 4; rf.scale.set(1.0, 1, 0.8);
    add(box(0.8, 1.5, 0.05), MAT.door, 0, 0.75, 1.32, hut);
    for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, x = Math.cos(a) * 4.5 * 1.4, z = -3.2 + Math.sin(a) * 4.5; if (z > -0.6) continue; for (let k = 0; k < 3; k++) add(new THREE.CylinderGeometry(0.012, 0.02, 0.7 + k * 0.15, 4), col('#6a8a3a'), x + k * 0.06, 0.35, z, g); }
    for (let i = 0; i < 8; i++) tree(g, -14 + i * 4, -15 - (i % 2) * 3, 6, 1.4);
    ST.duck = add(new THREE.SphereGeometry(0.16, 10, 8), col('#f4f2ec'), -2.0, 0.12, -4.2, g); add(new THREE.SphereGeometry(0.09, 8, 6), col('#f4f2ec'), 0.15, 0.13, 0, ST.duck).position.set(0.14, 0.12, 0);
  }
  // ================= 9 tundra (bright summer day) =================
  const tundraGround = canvasTex(1024, 1024, (gg) => { gg.fillStyle = '#8aa85a'; gg.fillRect(0, 0, 1024, 1024); const r = P.rng(91), cs = ['#6f8f48', '#a8b468', '#b5653a', '#9a8a5a', '#c8a86a', '#5f7f3a'];
    for (let i = 0; i < 700; i++) { gg.fillStyle = cs[(r() * 6) | 0]; gg.beginPath(); gg.ellipse(r() * 1024, r() * 1024, 8 + r() * 30, 6 + r() * 18, r() * 3, 0, 7); gg.fill(); } });
  const tundraBase = (g, seed) => {
    plane(400, 400, mat(tundraGround, 60, 60), 0, 0, -50, g, -Math.PI / 2);
    const r = P.rng(seed);
    for (let i = 0; i < 6; i++) { const m = add(new THREE.ConeGeometry(30 + r() * 20, 40 + r() * 30, 7), col('#8fa0b8'), -150 + i * 60, 18, -220 - r() * 60, g, { cast: false }); const s = add(new THREE.ConeGeometry(12, 14, 7), MAT.white, 0, 0, 0, g, { cast: false }); s.position.set(m.position.x, m.position.y + 18 + (m.geometry.parameters.height - 40) / 2, m.position.z); }
    for (let i = 0; i < 40; i++) { const x = (r() - 0.5) * 30, z = -2 - r() * 30; const t = add(new THREE.SphereGeometry(0.25 + r() * 0.3, 7, 5), col(r() < 0.5 ? '#6f8f48' : '#a89a5a'), x, 0.02, z, g); t.scale.y = 0.45; }
    for (let i = 0; i < 26; i++) { const x = (r() - 0.5) * 12, z = -1 - r() * 12; add(new THREE.CylinderGeometry(0.008, 0.008, 0.35, 4), col('#7a8a4a'), x, 0.17, z, g, { cast: false }); add(new THREE.SphereGeometry(0.05, 6, 5), MAT.white, x, 0.37, z, g, { cast: false }); }
    for (let i = 0; i < 7; i++) { const rk = add(new THREE.DodecahedronGeometry(0.3 + r() * 0.5), col('#8a8a86'), (r() - 0.5) * 20, 0.1, -3 - r() * 20, g); rk.scale.y = 0.6; }
  };
  { const g = set('tundra'); tundraBase(g, 5);
    for (const [x, z, s] of [[-2.6, -6, 2.2], [3.4, -9, 3], [0.6, -14, 4]]) { const w = add(new THREE.CircleGeometry(s, 28), waterMat, x, 0.03, z, g, { cast: false }); w.rotation.x = -Math.PI / 2; w.scale.set(1.3, 1, 1); w.userData.nd = waterNd; }
    const tent = new THREE.Group(); tent.position.set(2.6, 0, -4.6); g.add(tent); const tc = add(new THREE.ConeGeometry(1.0, 1.5, 4), col('#e8823a'), 0, 0.75, 0, tent); tc.rotation.y = Math.PI / 4;
    const fp = add(new THREE.CylinderGeometry(0.03, 0.03, 2.4, 6), MAT.steel, -1.8, 1.2, -3.2, g); add(box(0.5, 0.32, 0.02), col('#2f6fb5'), -1.53, 2.2, -3.2, g);
    add(box(0.5, 0.35, 0.35), col('#c0392b'), 1.4, 0.17, -2.6, g); add(box(0.35, 0.5, 0.35), col('#3a4152'), 1.9, 0.25, -2.8, g);
  }
  // ================= 10 tundra lake at evening (camp) =================
  { const g = set('tundra2'); tundraBase(g, 9);
    const w = add(new THREE.CircleGeometry(9, 40), waterMat, 1, 0.03, -12, g, { cast: false }); w.rotation.x = -Math.PI / 2; w.scale.set(1.6, 1, 1); w.userData.nd = waterNd;
    const tent = new THREE.Group(); tent.position.set(-2.4, 0, -3.8); g.add(tent); const tc = add(new THREE.ConeGeometry(1.1, 1.6, 4), col('#2f8f83'), 0, 0.8, 0, tent); tc.rotation.y = Math.PI / 4;
    const tri = new THREE.Group(); tri.position.set(1.7, 0, -2.4); g.add(tri); for (let k = 0; k < 3; k++) { const l = add(new THREE.CylinderGeometry(0.02, 0.02, 1.3, 5), MAT.iron, Math.cos(k * 2.09) * 0.2, 0.62, Math.sin(k * 2.09) * 0.2, tri); l.rotation.set(Math.sin(k * 2.09) * 0.3, 0, -Math.cos(k * 2.09) * 0.3); }
    add(box(0.3, 0.18, 0.18), MAT.black, 0, 1.3, 0, tri);
    add(box(0.8, 0.3, 0.4), col('#c0392b'), -1.0, 0.15, -2.2, g); skip(add(new THREE.SphereGeometry(0.08, 8, 6), glow('#ffc870'), -1.0, 0.4, -2.2, g));
  }
  // ================= 11 orchid bog in the forest (dusk) =================
  { const g = set('orchid');
    plane(80, 80, mat(P.mossy(P.dirt(55), 56, 1.6), 10, 10), 0, 0, -10, g, -Math.PI / 2);
    const r = P.rng(57);
    for (let i = 0; i < 40; i++) { const x = (r() - 0.5) * 30, z = -3 - r() * 28; if (Math.abs(x) < 1.5 && z > -5) continue; const h = 5 + r() * 6; add(new THREE.CylinderGeometry(0.1, 0.16, h * 0.4, 6), MAT.trunk, x, h * 0.2, z, g); add(new THREE.ConeGeometry(1.0 + r() * 0.5, h * 0.8, 8), col(r() < 0.5 ? '#2f5a3a' : '#3a6a3f'), x, h * 0.55, z, g); }
    for (let i = 0; i < 30; i++) { const x = (r() - 0.5) * 6, z = -0.5 - r() * 4; const f = add(new THREE.ConeGeometry(0.25, 0.5, 5), col('#4f8a3a'), x, 0.2, z, g); f.rotation.z = (r() - 0.5) * 0.6; }
    const lg = add(new THREE.CylinderGeometry(0.22, 0.25, 3.2, 10), col('#6a4a32'), -1.4, 0.2, -2.6, g); lg.rotation.z = Math.PI / 2; lg.rotation.y = 0.5;
    for (const [x, z, h] of [[0.15, -0.9, 0.5], [-0.35, -1.4, 0.42], [0.6, -1.7, 0.46], [-0.7, -0.7, 0.36]]) { add(new THREE.CylinderGeometry(0.012, 0.016, h, 5), col('#5c8a3c'), x, h / 2, z, g); for (let k = 0; k < 5; k++) add(new THREE.SphereGeometry(0.03, 6, 5), col('#cfe39a'), x + (k % 2 ? 0.03 : -0.03), h - 0.18 + k * 0.04, z, g); }
    const w = add(new THREE.CircleGeometry(1.2, 24), waterMat, 1.6, 0.02, -2.8, g, { cast: false }); w.rotation.x = -Math.PI / 2; w.userData.nd = waterNd;
  }
  // ================= 12 library (evening lamp) =================
  { const g = set('library');
    room(g, 7, 7, 3.6, mat(wallpaper('#d9c49a', 12), 2, 2), mat(P.planks(8), 2, 2), -3.4);
    for (const sx of [-2.2, 0, 2.2]) { const sh = new THREE.Group(); sh.position.set(sx, 0, -3.1); g.add(sh); add(box(2.0, 3.2, 0.06), MAT.wood, 0, 1.6, -0.2, sh); for (let k = 0; k < 6; k++) { add(box(2.0, 0.04, 0.42), MAT.wood, 0, 0.1 + k * 0.55, 0, sh); books(sh, -0.95, 0.12 + k * 0.55, 0.02, 1.9, 300 + k * 7 + sx * 10, 0.3); } for (const ex of [-1, 1]) add(box(0.06, 3.2, 0.45), MAT.wood, ex, 1.6, 0, sh); }
    const tb = table(g, 0, -1.0, 1.8, 1.0, 0.78, MAT.wood);
    const jr = canvasTex(1024, 700, (gg) => { gg.fillStyle = '#fbf7ea'; gg.fillRect(0, 0, 1024, 700); gg.fillStyle = '#c0392b'; gg.fillRect(0, 0, 500, 120); gg.fillStyle = '#fff'; gg.font = BN(70); gg.textAlign = 'center'; gg.textBaseline = 'middle'; gg.fillText(TEXT.journal, 250, 62);
      gg.fillStyle = '#241726'; gg.font = BN(56); gg.fillText(TEXT.journalHead, 250, 200); gg.fillStyle = '#9a9384'; for (let i = 0; i < 9; i++) gg.fillRect(40, 270 + i * 44, 420 - (i % 3) * 50, 14);
      gg.save(); gg.translate(780, 300); gg.scale(0.65, 0.65); mosq(gg, { t: 0.3 }); gg.restore(); gg.strokeStyle = '#e23b30'; gg.lineWidth = 20; gg.beginPath(); gg.arc(760, 300, 170, 0, 7); gg.moveTo(640, 180); gg.lineTo(880, 420); gg.stroke();
      gg.fillStyle = '#9a9384'; for (let i = 0; i < 4; i++) gg.fillRect(560, 520 + i * 40, 400 - (i % 2) * 80, 14); gg.fillStyle = 'rgba(36,23,38,.25)'; gg.fillRect(508, 0, 8, 700); });
    plane(0.95, 0.65, signM(jr), 0.05, 0.825, -0.95, g, -Math.PI / 2);
    const lamp = new THREE.Group(); lamp.position.set(-0.65, 0.82, -1.3); g.add(lamp); add(new THREE.CylinderGeometry(0.1, 0.12, 0.04, 12), MAT.bronze, 0, 0.02, 0, lamp); add(new THREE.CylinderGeometry(0.015, 0.015, 0.4, 6), MAT.bronze, 0, 0.22, 0, lamp);
    const sh_ = add(new THREE.CylinderGeometry(0.08, 0.2, 0.16, 14, 1, true), col('#2f6f4a'), 0, 0.44, 0, lamp); sh_.material.side = THREE.DoubleSide; bulb(lamp, 0, 0.4, 0, '#fff0c8', 0.06);
    const jar = new THREE.Group(); jar.position.set(0.68, 0.82, -1.25); g.add(jar); ST.jar = jar; skip(add(new THREE.CylinderGeometry(0.17, 0.17, 0.38, 18, 1, true), ghost('#dff2ff', 0.35), 0, 0.19, 0, jar, { cast: false })); add(new THREE.CylinderGeometry(0.18, 0.18, 0.03, 18), MAT.wood, 0, 0.395, 0, jar); add(new THREE.CylinderGeometry(0.16, 0.16, 0.05, 18), col('#5c8a3c'), 0, 0.03, 0, jar);
    add(box(0.05, 1.2, 1.0), MAT.wood, 3.38, 1.9, -1.0, g); plane(0.9, 1.1, flatTex(winTex('#2b3a66', '#e8a070', (gg) => { gg.fillStyle = '#1f3a2a'; for (let i = 0; i < 6; i++) { gg.beginPath(); gg.arc(i * 100, 470, 90, 0, 7); gg.fill(); } })), 3.37, 1.9, -1.0, g, 0, -Math.PI / 2);
    add(box(0.5, 0.06, 0.5), MAT.wood, 1.6, 0.46, -0.6, g); for (const sx of [-0.2, 0.2]) for (const sz of [-0.2, 0.2]) add(box(0.04, 0.46, 0.04), MAT.wood, 1.6 + sx, 0.23, -0.6 + sz, g); add(box(0.5, 0.6, 0.05), MAT.wood, 1.6, 0.78, -0.82, g);
    potPlant(g, -2.9, -1.6, 1.4);
  }
  // ================= 13 lab (day) =================
  { const g = set('lab');
    room(g, 8, 7, 3.2, mat(wallpaper('#dbe6ec', 13), 2, 2), MAT.tileB, -3.4);
    add(box(5.2, 0.9, 0.8), MAT.white, 0, 0.45, -2.85, g); add(box(5.3, 0.05, 0.85), col('#3a3f46'), 0, 0.92, -2.85, g);
    ST.cages = [];
    TEXT.species.forEach((sp, i) => { const cg = new THREE.Group(); cg.position.set(-1.8 + i * 1.2, 0.95, -2.85); g.add(cg); ST.cages.push(cg);
      skip(add(box(0.8, 0.7, 0.6), ghost('#f4f6fa', 0.28), 0, 0.35, 0, cg, { cast: false }));
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(box(0.03, 0.7, 0.03), MAT.steel, sx * 0.4, 0.35, sz * 0.3, cg);
      for (const sy of [0, 0.7]) { add(box(0.83, 0.03, 0.03), MAT.steel, 0, sy, 0.3, cg); add(box(0.83, 0.03, 0.03), MAT.steel, 0, sy, -0.3, cg); add(box(0.03, 0.03, 0.6), MAT.steel, 0.4, sy, 0, cg); add(box(0.03, 0.03, 0.6), MAT.steel, -0.4, sy, 0, cg); }
      plane(0.8, 0.22, signM(signTex([sp], i < 2 ? '#fde3df' : '#eef4ea', '#241726', 768, 210)), 0, -0.2, 0.42, cg); });
    const mic = new THREE.Group(); mic.position.set(-2.9, 0.95, -1.6); g.add(mic); add(box(0.4, 0.05, 0.3), MAT.black, 0, 0.03, 0, mic); add(box(0.06, 0.5, 0.06), MAT.black, -0.12, 0.28, 0, mic); const tube = add(new THREE.CylinderGeometry(0.05, 0.05, 0.4, 10), col('#e8e4dc'), 0.0, 0.5, 0, mic); tube.rotation.z = -0.5;
    table(g, -2.9, -1.6, 1.0, 0.7, 0.92, MAT.white);
    for (let i = 0; i < 4; i++) { add(new THREE.ConeGeometry(0.08, 0.2, 10), ghost(['#7fd0e8', '#e8a0c0', '#a8e07a', '#f2c14e'][i], 0.75), 2.2 + i * 0.22, 1.05, -2.6, g); }
    plane(1.1, 0.46, signM(logoPlaque(logoImg, '#ffffff')), 1.8, 2.3, -3.28, g);
    plane(1.6, 0.4, signM(signTex([TEXT.labSign], '#2f6fb5', '#ffffff', 1024, 256)), -1.2, 2.45, -3.28, g);
    for (const x of [-2, 2]) skip(add(box(1.4, 0.05, 0.5), glow('#ffffff'), x, 3.15, -1.2, g, { cast: false }));
    potPlant(g, 3.4, -3.0, 1.3);
    const cyc = canvasTex(1024, 512, (gg) => { gg.fillStyle = '#fbf7ea'; gg.fillRect(0, 0, 1024, 512); gg.strokeStyle = '#241726'; gg.lineWidth = 14; gg.strokeRect(7, 7, 1010, 498);
      gg.fillStyle = '#f4efe2'; for (let i = 0; i < 5; i++) { gg.beginPath(); gg.ellipse(110 + (i % 3) * 30, 230 + Math.floor(i / 3) * 40, 14, 22, 0.4, 0, 7); gg.fill(); gg.lineWidth = 5; gg.stroke(); }
      gg.save(); gg.translate(400, 250); gg.scale(0.7, 0.7); larva(gg, { t: 0.2 }); gg.restore(); gg.save(); gg.translate(790, 250); gg.scale(0.55, 0.55); mosq(gg, { t: 0.2 }); gg.restore();
      gg.lineWidth = 10; for (const x of [200, 520]) { gg.beginPath(); gg.moveTo(x, 250); gg.lineTo(x + 70, 250); gg.stroke(); gg.beginPath(); gg.moveTo(x + 50, 230); gg.lineTo(x + 72, 250); gg.lineTo(x + 50, 270); gg.stroke(); } });
    plane(1.8, 0.9, signM(cyc), 0.4, 2.35, -3.28, g);
    add(box(1.2, 0.04, 0.3), MAT.white, -2.9, 2.0, -3.2, g); for (let i = 0; i < 5; i++) add(new THREE.CylinderGeometry(0.06, 0.06, 0.22, 10), ghost(['#7fd0e8', '#e8a0c0', '#a8e07a', '#f2c14e', '#c8b0f0'][i], 0.8), -3.35 + i * 0.22, 2.13, -3.2, g);
  }
  // ================= 14 balcony (afternoon) =================
  { const g = set('balcony');
    plane(4.4, 3.2, MAT.tile, 0, 0, -0.6, g, -Math.PI / 2);
    add(box(0.2, 3.0, 3.4), MAT.wallC, -2.2, 1.5, -0.6, g); add(box(0.2, 3.0, 3.4), MAT.wallC, 2.2, 1.5, -0.6, g); add(box(4.6, 0.2, 3.4), MAT.white, 0, 3.05, -0.6, g, { cast: false });
    add(box(4.4, 0.9, 0.15), MAT.concrete, 0, 0.45, -2.2, g);
    for (let k = 0; k <= 22; k++) add(box(0.025, 2.05, 0.025), MAT.black, -2.1 + k * 0.19, 1.95, -2.2, g); for (const y of [1.0, 2.0, 2.95]) add(box(4.4, 0.03, 0.03), MAT.black, 0, y, -2.2, g);
    for (let i = 0; i < 5; i++) potPlant(g, -1.8 + i * 0.6, -1.95, 0.9 + (i % 2) * 0.3, i % 2 ? '#3f7a3a' : '#5c9a3c', 0.9);
    const p1 = [-2.1, 2.6, -1.2], p2 = [2.1, 2.6, -1.2]; wire(g, p1, p2, 0.08, 0.01); ['#e2574c', '#f2c14e', '#7fb2d9', '#4aa36b'].forEach((c, i) => add(box(0.45, 0.6, 0.02), col(c), -1.4 + i * 0.85, 2.25, -1.2, g));
    // the corner: big pot with a water tray, and a forgotten cup
    potPlant(g, 1.5, -0.9, 1.6, '#4f8a3a');
    add(new THREE.CylinderGeometry(0.3, 0.28, 0.04, 18), col('#b5653a'), 1.5, 0.02, -0.9, g);
    const cup = new THREE.Group(); cup.position.set(0.85, 0, -0.35); g.add(cup); ST.cup = cup;
    const cm = add(new THREE.CylinderGeometry(0.075, 0.06, 0.15, 20, 1, true), MAT.white, 0, 0.075, 0, cup); cm.material = cm.material.clone(); cm.material.side = THREE.DoubleSide;
    add(new THREE.CylinderGeometry(0.06, 0.06, 0.01, 16), MAT.white, 0, 0.005, 0, cup); const hdl = add(new THREE.TorusGeometry(0.04, 0.012, 6, 12, Math.PI), MAT.white, 0.08, 0.08, 0, cup); hdl.rotation.z = -Math.PI / 2;
    ST.cupMats = [0, 1, 2].map((k) => new THREE.MeshBasicMaterial({ toneMapped: false, map: T(canvasTex(512, 512, (gg) => { gg.fillStyle = '#8fbcbc'; gg.fillRect(0, 0, 512, 512); gg.fillStyle = 'rgba(255,255,255,.35)'; gg.beginPath(); gg.ellipse(170, 150, 120, 40, -0.5, 0, 7); gg.fill();
      [[150, 260, 0.2], [300, 200, 1.4], [330, 360, 2.6], [210, 380, 3.9], [380, 290, 5.0]].forEach(([x, y, r], i) => { gg.save(); gg.translate(x, y); gg.rotate(r); gg.scale(0.55, 0.55); larva(gg, { t: (k / 3 + i * 0.27) % 1 }); gg.restore(); }); })) }));
    const wsurf = add(new THREE.CircleGeometry(0.07, 24), ST.cupMats[0], 0, 0.125, 0, cup, { cast: false }); wsurf.rotation.x = -Math.PI / 2; ST.cupWater = wsurf;
    add(new THREE.CylinderGeometry(0.18, 0.18, 0.4, 14), col('#2f6fb5'), -1.7, 0.2, -0.2, g);
    const r = P.rng(141), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8', '#f2c9b8'];
    for (let i = 0; i < 22; i++) { const x = -30 + (i % 11) * 6 + r() * 2, z = -14 - Math.floor(i / 11) * 12 - r() * 4; building(g, x, z, 5, 6, 10 + r() * 20, 400 + i, bases[i % 6], { balcony: true, clothes: true, tank: r() < 0.5 }).position.y -= 8; }
    plane(400, 400, MAT.concreteD, 0, -8, -40, g, -Math.PI / 2);
    plane(1.0, 0.42, signM(logoPlaque(logoImg, '#fff3d6')), -2.08, 1.7, -0.6, g, 0, Math.PI / 2);
  }
  return { S, ST };
}
