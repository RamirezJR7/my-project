// JR "dhaka-bhumikompo": all sets of the short. Every set is built at the origin and only the current shot's set is visible.
// Original designs; no real brands. Painted canvas textures in the kit's flat style.
import * as THREE from './lib/three.module.js';
import * as P from './paint.js';

const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const BN = (s, w = 800) => `${w} ${s}px BnSans`;
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);


// ---------- lungs (x-ray box + fx icon): dots 0..1 grey particles, blood 0..1 red vessels ----------
export function drawLungs(g, w, h, dots = 0, blood = 0, xray = true) {
  g.save(); g.scale(w / 1000, h / 1000);
  if (xray) { g.fillStyle = '#0e1622'; g.fillRect(0, 0, 1000, 1000); g.strokeStyle = 'rgba(200,220,240,.25)'; g.lineWidth = 14;
    for (let i = 0; i < 6; i++) { const y = 300 + i * 95; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(500, y - 30); g.quadraticCurveTo(500 + s * 380, y - 60, 500 + s * 400, y + 70); g.stroke(); } }
    g.fillStyle = 'rgba(200,220,240,.35)'; g.fillRect(480, 120, 40, 820); }
  const lobe = (s) => { g.beginPath(); g.moveTo(500 + s * 40, 260); g.bezierCurveTo(500 + s * 330, 170, 500 + s * 380, 620, 500 + s * 330, 830); g.bezierCurveTo(500 + s * 250, 870, 500 + s * 90, 860, 500 + s * 60, 780); g.bezierCurveTo(500 + s * 40, 600, 500 + s * 50, 400, 500 + s * 40, 260); g.closePath(); };
  for (const s of [-1, 1]) { lobe(s); g.fillStyle = xray ? 'rgba(150,185,210,.55)' : '#f2a7a7'; g.fill(); g.lineWidth = 16; g.strokeStyle = xray ? 'rgba(220,235,250,.9)' : '#241726'; g.stroke(); }
  g.strokeStyle = xray ? 'rgba(220,235,250,.9)' : '#241726'; g.lineWidth = 34; g.lineCap = 'round'; g.beginPath(); g.moveTo(500, 60); g.lineTo(500, 300); g.moveTo(500, 300); g.lineTo(380, 380); g.moveTo(500, 300); g.lineTo(620, 380); g.stroke();
  g.lineWidth = 12; for (const s of [-1, 1]) for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(500 + s * 120, 380); g.lineTo(500 + s * (180 + k * 30), 450 + k * 90); g.stroke(); }
  if (blood > 0) { g.globalAlpha = Math.min(1, blood); g.strokeStyle = '#e23b30'; g.lineWidth = 10;
    for (const s of [-1, 1]) for (let k = 0; k < 5; k++) { g.beginPath(); g.moveTo(500 + s * 150, 420 + k * 20); g.bezierCurveTo(500 + s * 220, 480 + k * 40, 500 + s * 260, 560 + k * 50, 500 + s * (230 + k * 12), 700 + k * 25); g.stroke(); }
    g.globalAlpha = 1; }
  const n = Math.round(dots * 160), r = P.rng(77);
  for (let i = 0; i < n; i++) { const s = i % 2 ? 1 : -1, y = 300 + r() * 520, x = 500 + s * (90 + r() * 230 * Math.sin(Math.min(1, (y - 250) / 300) * 1.4)); g.fillStyle = i % 3 ? '#3a3430' : '#6a625a'; g.beginPath(); g.arc(x, y, 9 + r() * 6, 0, 7); g.fill(); }
  if (blood > 0.2) for (let i = 0; i < Math.round(blood * 24); i++) { const s = i % 2 ? 1 : -1, t = r(); g.fillStyle = '#3a3430'; g.beginPath(); g.arc(500 + s * (170 + t * 80), 460 + t * 300, 9, 0, 7); g.fill(); }
  g.restore();
}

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
  const dyn0 = (w, h) => { const [c, g] = cv(w, h); const t = T(c); return { c, g, t, last: '' }; };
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

  // ================= 1 street (morning, tea stall, clock 10:38) =================
  { const g = set('street');
    plane(14, 120, MAT.asphalt, 0, 0.01, -40, g, -Math.PI / 2);
    for (const s of [-1, 1]) add(box(3, 0.18, 120), MAT.path.clone(), s * 8.5, 0.09, -40, g, { cast: false });
    const r = P.rng(3), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8', '#f2c9b8', '#d4cfc4'];
    for (const s of [-1, 1]) { let z = 8; while (z > -100) { const w = 6 + r() * 4, h = 10 + r() * 14; building(g, s * (10 + w / 2), z - w / 2, w, 9, h, 10 + (z | 0) + s * 7, bases[(r() * 7) | 0], { balcony: true, clothes: true, shopRow: true, tank: r() < 0.5 }); z -= w + 0.2; } }
    // tea stall (left, near)
    const st = new THREE.Group(); st.position.set(-5.2, 0, -3.2); g.add(st); ST.stall = st;
    add(box(2.6, 1.0, 0.9), MAT.woodL, 0, 0.5, 0, st); add(box(2.7, 0.06, 1.0), MAT.wood, 0, 1.03, 0, st);
    add(box(2.8, 2.6, 0.12), col('#e3cfa8'), 0, 1.3, -1.35, st);
    for (const sx of [-1.3, 1.3]) add(box(0.1, 2.6, 0.1), MAT.wood, sx, 1.3, 0.45, st);
    const awn = add(box(3.2, 0.08, 1.9), col('#3f9a6a'), 0, 2.65, -0.4, st); awn.rotation.x = -0.12;
    const sign = plane(2.6, 0.85, signM(logoPlaque(logoImg, '#fff3d6')), 0, 3.2, 0.12, st); ST.stallSign = sign;
    const kettle = add(new THREE.CylinderGeometry(0.16, 0.22, 0.34, 12), MAT.steel, -0.8, 1.23, 0.1, st);
    const jars = []; for (let i = 0; i < 4; i++) jars.push(add(new THREE.CylinderGeometry(0.11, 0.11, 0.3, 10), MAT.glass, -0.2 + i * 0.28, 1.21, 0.15, st));
    const cups = []; for (let i = 0; i < 3; i++) cups.push(add(new THREE.CylinderGeometry(0.05, 0.04, 0.09, 10), MAT.white, 0.75 + i * 0.13, 1.1, 0.25, st));
    ST.rattle = [kettle, ...jars, ...cups].map((m) => [m, m.position.clone()]);
    const clock = plane(0.7, 0.7, flatM(clockTex(9, 28)), 0.6, 2.0, -1.28, st); ST.clock = clock;
    // poles + wires
    const tops = []; for (let z = 4; z > -90; z -= 14) tops.push(pole(g, 6.8, z));
    for (let i = 0; i < tops.length - 1; i++) for (const dy of [0, -0.25, -0.5]) wire(g, [tops[i][0], tops[i][1] + dy, tops[i][2]], [tops[i + 1][0], tops[i + 1][1] + dy, tops[i + 1][2]], 0.6);
    ST.rick = [rickshaw(g, 2.2, -9, Math.PI / 2, '#c0392b'), rickshaw(g, -1.8, -18, -Math.PI / 2, '#2f6fb5'), rickshaw(g, 2.8, -30, Math.PI / 2, '#e08a2e')];
    ST.rick.forEach((m) => { m.userData.z0 = m.position.z; });
  }
  { const g = S.street; const bd = new THREE.Group(); bd.position.set(3.2, 0, -8.5); bd.rotation.y = -0.35; g.add(bd);
    for (const sx of [-1.3, 1.3]) add(box(0.16, 3.2, 0.16), MAT.steel, sx, 1.6, 0, bd);
    add(box(3.2, 2.0, 0.25), MAT.black, 0, 4.0, 0, bd); const a = dyn0(1024, 640); ST.aqi = a; plane(3.0, 1.86, new THREE.MeshBasicMaterial({ map: a.t, toneMapped: false }), 0, 4.0, 0.14, bd); }
  // ================= 3 Old Dhaka lane =================
  { const g = set('lane');
    plane(4.2, 60, MAT.path, 0, 0.01, -20, g, -Math.PI / 2);
    const bases = ['#d9b48f', '#c9a27a', '#e0c9a8', '#b88f6a', '#d4bfa0'], r = P.rng(8);
    for (const s of [-1, 1]) { let z = 6; let i = 0; while (z > -50) { const w = 4 + r() * 2, h = 9 + r() * 5; building(g, s * (2.1 + 3), z - w / 2, w, 6, h, 40 + i * 3 + (s > 0 ? 1 : 0), bases[(i + (s > 0)) % 5], { balcony: true, grill: true, clothes: true, tank: r() < 0.3 }); z -= w + 0.05; i++; } }
    // the balcony that breaks (right side, near): slab + railing as a pivoted group
    const bal = new THREE.Group(); bal.position.set(2.15, 6.2, -5.5); g.add(bal); ST.bal = bal;
    add(box(1.0, 0.16, 2.4), MAT.concrete, -0.5, 0, 0, bal);
    const rail = new THREE.Group(); rail.position.set(-1.0, 0.08, 0); bal.add(rail); ST.rail = rail;
    add(box(0.06, 0.06, 2.4), MAT.black, 0, 0.95, 0, rail); for (let k = 0; k <= 8; k++) add(box(0.04, 0.95, 0.04), MAT.black, 0, 0.48, -1.2 + k * 0.3, rail);
    // parapet chunk on the left roof
    const chunk = add(box(0.5, 0.5, 1.4), MAT.concreteD, -2.35, 10.0, -9.5, g); ST.chunk = chunk; ST.chunk0 = chunk.position.clone();
    const tops = [[-1.9, 7.2, 2], [1.9, 6.8, -6], [-1.9, 7.4, -14], [1.9, 7.0, -22], [-1.9, 7.3, -30]];
    for (let i = 0; i < tops.length - 1; i++) { wire(g, tops[i], tops[i + 1], 0.4); wire(g, [tops[i][0], tops[i][1] - 0.3, tops[i][2]], [-tops[i + 1][0], tops[i + 1][1] - 0.2, tops[i + 1][2] - 3], 0.6); }
    rickshaw(g, -0.9, -14, 0.2, '#2f6fb5');
  }
  // ================= 4 rooftop (overcast, cracked parapet) =================
  { const g = set('roof');
    add(box(14, 0.4, 14), mat(P.stone(31, 30, 4, 64, 128, 128), 4, 4), 0, -0.2, 0, g);
    const parM = mat(cracked(P.plaster(30, 30), 3, 2), 1, 1);
    add(box(14, 1.05, 0.25), parM, 0, 0.52, -4.2, g); add(box(0.25, 1.05, 10), MAT.concrete, -6.9, 0.52, 0.8, g); add(box(0.25, 1.05, 10), MAT.concrete, 6.9, 0.52, 0.8, g);
    { const [c, g2] = cv(512, 512); g2.strokeStyle = '#1a1416'; g2.lineCap = g2.lineJoin = 'round'; g2.lineWidth = 16; g2.beginPath(); g2.moveTo(250, 0); [[290, 90], [230, 170], [300, 260], [250, 350], [320, 430], [280, 512]].forEach(([x, y]) => g2.lineTo(x, y)); g2.stroke();
      g2.lineWidth = 9; g2.beginPath(); g2.moveTo(230, 170); g2.lineTo(150, 230); g2.lineTo(110, 320); g2.moveTo(300, 260); g2.lineTo(400, 300); g2.stroke();
      plane(1.05, 1.05, new THREE.MeshBasicMaterial({ map: T(c), transparent: true, alphaTest: 0.4 }), 0.05, 0.52, -4.06, g); }
    add(new THREE.CylinderGeometry(0.8, 0.8, 1.5, 14), MAT.tank, 4.6, 0.75, 2.5, g);
    const p1 = [-6.2, 1.8, -0.6], p2 = [-2.6, 1.8, -0.6]; add(box(0.06, 1.8, 0.06), MAT.steel, p1[0], 0.9, p1[2], g); add(box(0.06, 1.8, 0.06), MAT.steel, p2[0], 0.9, p2[2], g); wire(g, p1, p2, 0.15, 0.012);
    const cl = ['#d94b4b', '#3d7bd9', '#f2c14e', '#7fb2d9']; ST.cloth = []; for (let i = 0; i < 4; i++) ST.cloth.push(add(box(0.7, 0.8, 0.02), col(cl[i]), -5.8 + i * 0.85, 1.3, -0.6, g));
    for (let i = 0; i < 3; i++) { add(new THREE.CylinderGeometry(0.25, 0.18, 0.4, 10), col('#b5653a'), -5.5 + i * 0.7, 0.2, -3.5, g); add(new THREE.SphereGeometry(0.32, 10, 8), MAT.leaf, -5.5 + i * 0.7, 0.62, -3.5, g); }
    const r = P.rng(12), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8'];
    for (let i = 0; i < 26; i++) { const x = (r() - 0.5) * 120, z = -12 - r() * 90, w = 7 + r() * 8, h = -2 + r() * 20; if (Math.abs(x) < 9 && z > -20) continue; building(g, x, z, w, 8, Math.max(3, h + 14) , 70 + i, bases[i % 5], { tank: r() < 0.5 }).position.y -= 14; }
  }
  // ================= 7 skyline (dusk, today's Dhaka) =================
  { const g = set('skyline');
    plane(600, 600, MAT.concreteD, 0, 0, 0, g, -Math.PI / 2);
    const r = P.rng(21), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8', '#f2c9b8', '#d4cfc4', '#c9d6c0'];
    for (let i = 0; i < 120; i++) { const x = (r() - 0.5) * 220, z = -14 - r() * 112; if (Math.abs(x) < 7 && z > -26) continue; const w = 6 + r() * 7, h = 10 + r() * 40 * (1 - Math.min(1, Math.abs(x) / 160));
      building(g, x, z, w, 6 + r() * 5, h, 200 + i, bases[i % 8], { warm: true, tank: r() < 0.3 }); }
    // the row of ten (foreground) used for "four in ten"
    ST.ten = []; for (let i = 0; i < 10; i++) { const x = -9 + i * 2.0, h = 6 + ((i * 37) % 5); const grp = new THREE.Group(); grp.position.set(x, 0, -6); g.add(grp);
      const F = fac(300 + i, '#f4efe4', Math.round(h / 3), 2, { aspect: h / 1.6, warm: true }, true); add(box(1.6, h, 1.6), [F.side, F.side, F.top, F.top, F.side, F.side], 0, h / 2, 0, grp); ST.ten.push(grp); }
    // fault line (glowing red) toward the north
    const fl = []; for (let i = 0; i <= 12; i++) fl.push(new THREE.Vector3(-90 + i * 15, 0.3, -150 + Math.sin(i * 1.3) * 6));
    const fm = new THREE.MeshBasicMaterial({ color: '#ff3b2f', toneMapped: false, transparent: true, opacity: 0 }); const ft = add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(fl), 60, 2.2, 6), fm, 0, 0, 0, g, { cast: false }); ft.userData.nd = null; ST.fault = fm;
  }
  // ================= 8 construction site on a filled pond =================
  { const g = set('site');
    plane(300, 300, MAT.grass, 0, -0.02, 0, g, -Math.PI / 2);
    const pond = add(new THREE.CircleGeometry(9, 40), K.waterMat, 2, 0.02, -6, g, { cast: false }); pond.rotation.x = -Math.PI / 2; pond.userData.nd = K.waterNd;
    const sand = add(new THREE.SphereGeometry(6, 28, 12, 0, Math.PI * 2, 0, Math.PI / 2), MAT.sand, -1.5, 0, -4, g); sand.scale.set(1, 0.2, 0.9); ST.sand = sand;
    const pipe = []; for (let i = 0; i <= 8; i++) pipe.push(new THREE.Vector3(12 - i * 1.6, 0.3 + Math.sin(i * 0.8) * 0.1, -14 + i * 1.2));
    add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pipe), 40, 0.22, 8), col('#3a3f46'), 0, 0, 0, g);
    // concrete frame on the sand
    const fr = new THREE.Group(); fr.position.set(-2.2, 0.6, -4.5); g.add(fr); ST.frame = fr;
    for (let fl = 0; fl < 4; fl++) { add(box(5.6, 0.22, 4.2), MAT.concrete, 0, 3 * (fl + 1), 0, fr); for (const sx of [-2.6, 0, 2.6]) for (const sz of [-1.9, 1.9]) add(box(0.3, 3, 0.3), MAT.concrete, sx, 3 * fl + 1.5, sz, fr); }
    for (let k = 0; k < 6; k++) add(new THREE.CylinderGeometry(0.03, 0.03, 1.6, 5), MAT.black, -2.6 + k * 1.04, 13.0, 1.9, fr);
    // hoarding with JR logo + the building-code board
    const hd = new THREE.Group(); hd.position.set(5.2, 0, 1.0); hd.rotation.y = -0.55; g.add(hd);
    add(box(3.6, 1.8, 0.1), MAT.wood, 0, 1.9, -0.06, hd); plane(3.4, 1.5, signM(logoPlaque(logoImg, '#ffe9a8')), 0, 1.9, 0.0, hd); for (const sx of [-1.6, 1.6]) add(box(0.12, 1.0, 0.12), MAT.wood, sx, 0.5, -0.06, hd);
    const cb = new THREE.Group(); cb.position.set(1.4, 0, 2.6); cb.rotation.y = -0.2; g.add(cb); ST.codeBoard = cb;
    add(box(0.1, 1.5, 0.1), MAT.wood, 0, 0.75, 0, cb); add(box(1.1, 0.9, 0.06), MAT.woodL, 0, 1.75, 0, cb);
    for (let i = 0; i < 10; i++) { const a = i * 0.7, d = 18 + (i % 3) * 6, tz = -10 + Math.sin(a) * d - 8; if (tz > -8) continue; tree(g, Math.cos(a) * d, tz, 6, 1.3); }
    const r = P.rng(41), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6'];
    for (let i = 0; i < 12; i++) building(g, -40 + i * 7.5, -38 - r() * 10, 6, 6, 12 + r() * 16, 500 + i, bases[i % 4], {});
  }
  // ================= 10/11 living room (evening) =================
  { const g = set('room');
    plane(10, 10, mat(P.planks(5), 2, 2), 0, 0, 0, g, -Math.PI / 2);
    add(box(10, 3.2, 0.2), MAT.wallB, 0, 1.6, -3.5, g); add(box(0.2, 3.2, 8), MAT.wallB, -4.2, 1.6, 0.4, g); add(box(0.2, 3.2, 8), MAT.wallB, 4.2, 1.6, 0.4, g);
    add(box(10, 0.2, 8), MAT.wallC, 0, 3.25, 0.4, g, { cast: false });
    // window (night outside) + curtains
    plane(1.6, 1.2, toon({ color: '#2b3a66' }), -1.6, 1.8, -3.39, g); add(box(1.75, 0.08, 0.1), MAT.wood, -1.6, 2.45, -3.36, g); add(box(1.75, 0.08, 0.1), MAT.wood, -1.6, 1.18, -3.36, g);
    for (const sx of [-2.55, -0.65]) add(box(0.4, 1.8, 0.06), col('#c25a7a'), sx, 1.75, -3.3, g);
    // sofa
    add(box(2.2, 0.45, 0.9), col('#3f6f8f'), 1.6, 0.22, -2.7, g); add(box(2.2, 0.6, 0.2), col('#355f7a'), 1.6, 0.75, -3.1, g); for (const sx of [0.55, 2.65]) add(box(0.2, 0.6, 0.9), col('#355f7a'), sx, 0.5, -2.7, g);
    // shelf with items (they fall)
    const sh = new THREE.Group(); sh.position.set(-3.85, 0, -1.2); g.add(sh);
    add(box(0.5, 2.0, 1.4), MAT.woodL, 0, 1.0, 0, sh);
    ST.shelf = []; [['#c0392b', 0.18, 0.4], ['#3d7bd9', 0.14, 0.3], ['#f2c14e', 0.12, 0.26]].forEach(([c, rad, h], i) => { const m = add(new THREE.CylinderGeometry(rad * 0.6, rad, h, 12), col(c), 0.05, 2.0 + h / 2, -0.45 + i * 0.45, sh); m.userData.p0 = m.position.clone(); ST.shelf.push(m); });
    // TV on a stand
    add(box(1.4, 0.5, 0.45), MAT.wood, 1.6, 0.25, 2.8, g); const tv = add(box(1.3, 0.75, 0.06), MAT.black, 1.6, 0.95, 2.8, g);
    // ceiling fan + lamp
    const fan = new THREE.Group(); fan.position.set(0, 3.0, 0); g.add(fan); ST.fan = fan; add(new THREE.CylinderGeometry(0.15, 0.15, 0.12, 12), MAT.white, 0, 0, 0, fan); for (let k = 0; k < 3; k++) { const b = add(box(1.1, 0.02, 0.16), MAT.white, 0, 0, 0, fan); b.rotation.y = k * 2.094; b.geometry.translate(0.6, 0, 0); }
    add(new THREE.CylinderGeometry(0.02, 0.02, 0.25, 6), MAT.steel, 0, 3.15, 0, g);
    // dining table (the hiding table)
    ST.table = table(g, 0.3, 0.4, 1.7, 1.0, 0.76, MAT.wood);
    for (const [cx, cz] of [[-0.8, 0.4], [1.4, 0.4]]) { add(box(0.45, 0.06, 0.45), MAT.wood, cx, 0.46, cz, g); add(box(0.45, 0.5, 0.06), MAT.wood, cx + (cx < 0 ? -0.2 : 0.2), 0.75, cz, g).rotation.y = Math.PI / 2; for (const sx of [-0.18, 0.18]) for (const sz of [-0.18, 0.18]) add(box(0.05, 0.46, 0.05), MAT.wood, cx + sx, 0.23, cz + sz, g); }
    // door (where the runner heads)
    add(box(1.0, 2.1, 0.08), col('#7a4a2a'), 3.0, 1.05, -3.38, g);
  }
  // ================= 13 street with poles, brick wall, open ground =================
  { const g = set('street2');
    plane(10, 120, MAT.asphalt, 0, 0.01, -40, g, -Math.PI / 2);
    plane(200, 200, MAT.grass, 0, -0.01, -40, g, -Math.PI / 2);
    add(box(0.4, 2.6, 40), MAT.brick, -4.6, 1.3, -6, g);
    const t1 = pole(g, -3.6, -2), t2 = pole(g, -3.6, -14), t3 = pole(g, -3.6, -26); wire(g, t1, t2, 0.7); wire(g, t2, t3, 0.7); wire(g, [t1[0], t1[1] - 0.3, t1[2]], [t2[0], t2[1] - 0.3, t2[2]], 0.9); ST.poles = [t1, t2];
    // open field on the right
    plane(30, 30, mat(P.grass(77), 6, 6), 16, 0.02, -10, g, -Math.PI / 2);
    for (let i = 0; i < 8; i++) tree(g, 26 + (i % 3) * 3, -24 + i * 4, 6, 1.3);
    const r = P.rng(71); for (let i = 0; i < 10; i++) building(g, -12 - r() * 6, -6 - i * 8, 6, 7, 10 + r() * 12, 700 + i, ['#e8c9a0', '#d9e2cf', '#f0d7c4'][i % 3], { balcony: true });
  }
  // ================= 14b field (after the shaking) =================
  { const g = set('field');
    plane(300, 300, mat(P.grass(88), 30, 30), 0, 0, 0, g, -Math.PI / 2);
    for (let i = 0; i < 14; i++) { const a = i / 14 * 6.28, d = 24 + (i % 3) * 5; tree(g, Math.cos(a) * d, Math.sin(a) * d - 6, 6 + (i % 2), 1.4); }
    const r = P.rng(91); for (let i = 0; i < 9; i++) building(g, -36 + i * 9, -40 - r() * 8, 7, 7, 12 + r() * 10, 800 + i, ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6'][i % 4], { balcony: true });
  }
  // ================= 15 sunrise rooftop =================
  { const g = set('sunrise');
    add(box(12, 0.4, 10), mat(P.stone(32, 30, 4, 66, 128, 128), 4, 4), 0, -0.2, 0, g);
    add(box(12, 1.0, 0.25), MAT.concrete, 0, 0.5, -3.6, g);
    add(new THREE.CylinderGeometry(0.8, 0.8, 1.5, 14), MAT.tank, -4.2, 0.75, 2.2, g);
    for (let i = 0; i < 3; i++) { add(new THREE.CylinderGeometry(0.25, 0.18, 0.4, 10), col('#b5653a'), 3.2 + i * 0.7, 0.2, -3.0, g); add(new THREE.SphereGeometry(0.34, 10, 8), col(['#e2574c', '#f2c14e', '#4f8a3a'][i]), 3.2 + i * 0.7, 0.62, -3.0, g); }
    const r = P.rng(101), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8', '#f2c9b8'];
    for (let i = 0; i < 90; i++) { const x = (r() - 0.5) * 240, z = -8 - r() * 220; if (Math.abs(x) < 8 && z > -14) continue; const h = 6 + r() * 30; building(g, x, z, 6 + r() * 6, 6 + r() * 4, h, 900 + i, bases[i % 6], { tank: r() < 0.4 }).position.y -= 12; }
    plane(600, 600, MAT.concreteD, 0, -12, 0, g, -Math.PI / 2);
  }
  // ======================================================================
  // JR "dhaka-batash-bish" sets (smog / winter air). Added on top of the dhaka-bhumikompo sets.
  // ======================================================================
  const glassM = (c, o = 0.35) => { const m = new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, depthWrite: false }); return m; };
  const ghost = (m) => { m.userData.ndSkip = true; m.castShadow = false; return m; };
  const dyn = (w, h) => { const [c, g] = cv(w, h); const t = T(c); return { c, g, t, last: '' }; };
  const smokeM = [col('#4a4650'), col('#6b6670'), col('#8a8590'), col('#2e2b33')], lightM = [col('#d6d0c8'), col('#c2bab0'), col('#e2ddd6')];
  const puffs = (parent, n, seed, o) => { // smoke puffs that rise along a column; positions set per frame in main.js
    const r = P.rng(seed), arr = [];
    for (let i = 0; i < n; i++) { const m = add(new THREE.SphereGeometry(1, 12, 9), (o.light ? lightM[i % 3] : smokeM[o.dark ? (i % 2 ? 3 : 0) : i % 3]), 0, 0, 0, parent, { cast: false });
      m.userData.ph = i / n; m.userData.j = [r() - 0.5, r() - 0.5, r()]; arr.push(m); }
    return { arr, ...o };
  };
  const plant = (parent, x, z, s = 1, y = 0) => { add(new THREE.CylinderGeometry(0.2 * s, 0.15 * s, 0.35 * s, 10), col('#b5653a'), x, y + 0.17 * s, z, parent); add(new THREE.SphereGeometry(0.3 * s, 10, 8), MAT.leaf, x, y + 0.52 * s, z, parent); };
  const frameOn = (parent, w, h, x, y, z, m, rotY = 0) => { const g2 = new THREE.Group(); g2.position.set(x, y, z); g2.rotation.y = rotY; parent.add(g2); add(box(w + 0.12, h + 0.12, 0.05), MAT.wood, 0, 0, -0.03, g2); plane(w, h, m, 0, 0, 0.0, g2); return g2; };
  const posterTex = (lines, bg, fg) => signTex(lines, bg, fg, 512, 700, { size: 70 });

  // ---------- lungs painter (x-ray box + small icon) ----------
  // dots 0..1 = how many grey particles sit in the lungs; blood 0..1 shows red vessels with dots
  // (exported for story.js fx cards too)
  // ================= A bedroom with a window onto the smoggy street =================
  { const g = set('bedroom');
    plane(9, 9, mat(P.planks(15), 2, 2), 0, 0, 0, g, -Math.PI / 2);
    // back wall with a window opening (x -1.1..1.1, y 0.9..2.4)
    const wm = MAT.wallA; add(box(3.4, 3.2, 0.2), wm, -2.8, 1.6, -3, g); add(box(3.4, 3.2, 0.2), wm, 2.8, 1.6, -3, g); add(box(2.2, 0.9, 0.2), wm, 0, 0.45, -3, g); add(box(2.2, 0.8, 0.2), wm, 0, 2.8, -3, g);
    add(box(0.2, 3.2, 8), MAT.wallA, -4.4, 1.6, 0.9, g); add(box(9, 0.2, 8), MAT.wallC, 0, 3.25, 0.9, g, { cast: false });
    add(box(2.4, 0.1, 0.35), MAT.wood, 0, 0.88, -2.85, g); // sill
    for (let k = 1; k < 6; k++) add(box(0.03, 1.5, 0.03), MAT.black, -1.1 + k * 0.367, 1.65, -3.02, g); // grill
    add(box(2.2, 0.03, 0.03), MAT.black, 0, 1.65, -3.02, g);
    // two wooden shutters on hinges (open = folded against the wall inside)
    ST.shut = [-1, 1].map((s) => { const h = new THREE.Group(); h.position.set(s * 1.1, 1.65, -2.86); g.add(h); add(box(1.1, 1.5, 0.05), col('#3f7a8a'), -s * 0.55, 0, 0, h); for (let k = 0; k < 6; k++) add(box(0.95, 0.04, 0.06), col('#2f5f6c'), -s * 0.55, -0.6 + k * 0.24, 0.02, h); h.userData.s = s; return h; });
    for (const sx of [-1.55, 1.55]) add(box(0.5, 2.3, 0.06), col('#c25a7a'), sx, 1.75, -2.82, g);
    add(box(3.0, 0.06, 0.06), MAT.steel, 0, 2.95, -2.8, g);
    // bed (right), table + lamp (left), wall clock, poster with JR logo, shelf with plants
    add(box(2.0, 0.45, 2.6), MAT.wood, 2.9, 0.22, -1.4, g); add(box(1.9, 0.18, 2.5), col('#e8e2d4'), 2.9, 0.54, -1.4, g); add(box(1.9, 0.2, 1.4), col('#4f7ab8'), 2.9, 0.72, -0.8, g); add(box(0.9, 0.18, 0.45), MAT.white, 2.9, 0.72, -2.4, g);
    table(g, -3.2, -2.2, 1.4, 0.7, 0.75, MAT.woodL); add(new THREE.CylinderGeometry(0.05, 0.12, 0.4, 10), MAT.black, -3.6, 0.98, -2.3, g); add(new THREE.ConeGeometry(0.22, 0.25, 12, 1, true), col('#f2c14e'), -3.6, 1.25, -2.3, g);
    add(box(0.35, 0.25, 0.05), MAT.black, -3.0, 0.9, -2.45, g); // books
    plane(0.55, 0.55, flatM(clockTex(9, 28)), 2.6, 2.4, -2.88, g);
    frameOn(g, 1.2, 0.5, -2.8, 2.2, -2.88, signM(logoPlaque(logoImg, '#fff3d6')));
    add(box(1.4, 0.06, 0.3), MAT.wood, 2.9, 1.7, -2.8, g); plant(g, 2.5, -2.8, 0.6, 1.73); plant(g, 3.2, -2.8, 0.5, 1.73);
    add(box(0.8, 1.6, 0.5), MAT.woodL, -4.0, 0.8, 0.6, g); // almirah
    // outside: a street of buildings fading into the smog
    plane(60, 120, MAT.concreteD, 0, -6, -40, g, -Math.PI / 2);
    const r = P.rng(131), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8'];
    for (let i = 0; i < 22; i++) { const x = (i % 2 ? 1 : -1) * (5 + r() * 9), z = -9 - (i >> 1) * 7 - r() * 3, h = 14 + r() * 18; building(g, x, z, 6 + r() * 3, 6, h, 1300 + i, bases[i % 5], { balcony: true, clothes: true, tank: r() < 0.4 }).position.y = -6; }
  }
  // ================= B AQI scale (explain stage) =================
  { const g = set('scale');
    plane(200, 200, col('#22283f'), 0, 0, 0, g, -Math.PI / 2);
    const cols = ['#4caf50', '#f2d230', '#f08a24', '#e23b30', '#8e44ad', '#7b1e2e'], rng = ['০-৫০', '৫১-১০০', '১০১-১৫০', '১৫১-২০০', '২০১-৩০০', '৩০০+'];
    ST.blocks = cols.map((c, i) => { const h = 0.7 + i * 0.42, x = -3.75 + i * 1.5; const face = toon({ map: T(signTex([rng[i]], c, i === 1 ? '#241726' : '#ffffff', 512, 256, { border: '#241726' })) });
      const m = add(box(1.44, h, 1.2), [col(c), col(c), col(c), col(c), face, col(c)], x, h / 2, 0, g); return { m, x, h }; });
    add(box(9.4, 0.15, 1.6), col('#3a4166'), 0, 0.07, 0, g);
    // AQI pin (drops onto the last block)
    const pin = new THREE.Group(); g.add(pin); ST.aqiPin = pin;
    add(new THREE.ConeGeometry(0.22, 0.8, 14), MAT.white, 0, 0.4, 0, pin).rotation.x = Math.PI;
    const pinTex = signTex(['৩৮৬'], '#ffffff', '#7b1e2e', 512, 256); const pb = new THREE.Group(); pb.position.y = 1.25; pin.add(pb);
    add(box(1.3, 0.62, 0.12), MAT.black, 0, 0, -0.03, pb); plane(1.22, 0.56, toon({ map: T(pinTex) }), 0, 0, 0.04, pb);
    // stage dressing: spotlights + city cut-outs behind
    for (let i = 0; i < 5; i++) { add(new THREE.CylinderGeometry(0.05, 0.05, 6, 6), MAT.steel, -6 + i * 3, 3, -4, g); add(new THREE.CylinderGeometry(0.25, 0.35, 0.5, 10), MAT.black, -6 + i * 3, 6, -3.8, g); }
    const r = P.rng(141); for (let i = 0; i < 16; i++) { const h = 2 + r() * 5; add(box(1.4 + r(), h, 0.2), col('#2f3756'), -10 + i * 1.35, h / 2, -6 - r() * 2, g); }
  }
  // ================= C micro: a hair and PM2.5 particles =================
  { const g = set('micro');
    plane(200, 200, col('#2a3558'), 0, -2, 0, g, -Math.PI / 2); add(new THREE.CircleGeometry(3.2, 48), col('#3a4a78'), 0, 1.5, -2.6, g, { cast: false });
    const pts = []; for (let i = 0; i <= 20; i++) pts.push(new THREE.Vector3(-6 + i * 0.6, 1.55 + Math.sin(i * 0.35) * 0.12, -0.6 - Math.sin(i * 0.2) * 0.2));
    add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 80, 0.35, 16), col('#4a3222'), 0, 0, 0, g);
    for (let i = 0; i < 12; i++) { const p = pts[4 + i]; const ring = add(new THREE.TorusGeometry(0.352, 0.012, 6, 24), col('#3a2418'), p.x, p.y, p.z, g); ring.rotation.y = Math.PI / 2; }
    const r = P.rng(151); ST.pm = [];
    for (let i = 0; i < 46; i++) { const m = add(new THREE.SphereGeometry(0.012 + r() * 0.008, 10, 8), col(['#9a9590', '#b8b2aa', '#7a746e'][i % 3]), 0, 0, 0, g, { cast: false }); m.userData.p0 = new THREE.Vector3(-0.55 + r() * 1.1, 1.0 + r() * 1.15, -0.05 + r() * 0.8); m.userData.ph = r() * 6.28; ST.pm.push(m); }
    // a "lens" ring + microscope backdrop
    add(new THREE.TorusGeometry(5.5, 0.25, 8, 60), col('#3a4166'), 0, 1.5, -3, g);
  }
  // ================= D clinic: doctor + x-ray light box =================
  { const g = set('clinic');
    plane(10, 10, MAT.tileB, 0, 0, 0, g, -Math.PI / 2);
    add(box(10, 3.2, 0.2), mat(wallpaper('#d6e8ee', 13), 2, 2), 0, 1.6, -3, g); add(box(0.2, 3.2, 8), mat(wallpaper('#d6e8ee', 14), 2, 2), -4.4, 1.6, 0.9, g); add(box(10, 0.2, 8), MAT.wallC, 0, 3.25, 0.9, g, { cast: false });
    const xr = dyn(1024, 1024); ST.xray = xr; add(box(2.0, 2.0, 0.12), MAT.steel, 0.6, 1.75, -2.86, g); plane(1.86, 1.86, new THREE.MeshBasicMaterial({ map: xr.t, toneMapped: false }), 0.6, 1.75, -2.79, g);
    table(g, -2.0, -1.6, 1.6, 0.8, 0.76, MAT.woodL); add(box(0.4, 0.3, 0.3), MAT.white, -2.4, 0.93, -1.7, g); add(new THREE.CylinderGeometry(0.08, 0.08, 0.18, 10), col('#3d7bd9'), -1.6, 0.86, -1.5, g);
    frameOn(g, 0.9, 1.2, -2.6, 1.9, -2.88, signM(posterTex(['ফুসফুস', 'বাঁচান'], '#fff6e0', '#c0392b')));
    frameOn(g, 1.0, 0.42, 2.7, 2.3, -2.88, signM(logoPlaque(logoImg, '#ffffff')));
    add(box(0.9, 1.8, 0.45), MAT.white, 3.4, 0.9, -2.6, g); for (let k = 0; k < 3; k++) add(box(0.8, 0.04, 0.4), MAT.steel, 3.4, 0.5 + k * 0.5, -2.35, g);
    plant(g, -3.8, -2.4, 1.1); add(box(1.6, 0.5, 0.7), col('#3f6f8f'), 2.8, 0.25, 1.6, g); // couch
    add(new THREE.CylinderGeometry(0.02, 0.02, 1.6, 6), MAT.steel, 2.0, 0.8, -2.2, g); add(box(0.5, 0.3, 0.06), MAT.white, 2.0, 1.75, -2.2, g); // stand
  }
  // ================= E inversion diorama (cold layer, warm lid, pot lid) =================
  { const g = set('inversion');
    plane(200, 200, col('#1a2038'), 0, -1.2, 0, g, -Math.PI / 2);
    add(new THREE.CylinderGeometry(4.2, 4.0, 0.6, 48), MAT.wood, 0, -0.3, 0, g); add(new THREE.CylinderGeometry(4.1, 4.1, 0.04, 48), col('#6f7a5a'), 0, 0.02, 0, g);
    const r = P.rng(161), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#f2c9b8'];
    for (let i = 0; i < 34; i++) { const a = r() * 6.28, d = 0.6 + Math.sqrt(r()) * 2.9, h = 0.25 + r() * 0.9; add(box(0.32, h, 0.32), col(bases[i % 5]), Math.cos(a) * d, h / 2, Math.sin(a) * d, g); }
    ST.chim = [[-1.6, -1.2], [1.2, -1.9], [2.0, 0.9], [-0.6, 1.6]].map(([x, z]) => { add(new THREE.CylinderGeometry(0.08, 0.11, 1.1, 8), MAT.brick, x, 0.55, z, g); return [x, 1.1, z]; });
    ST.invPuffs = ST.chim.map((c, i) => ({ c, ...puffs(g, 9, 170 + i, {}) }));
    for (let i = 0; i < 6; i++) tree(g, Math.cos(i) * 3.6, Math.sin(i) * 3.6, 0.9, 0.18);
    const cold = ghost(add(new THREE.CylinderGeometry(4.05, 4.05, 1.5, 48, 1, true), glassM('#6fb4ff', 0.28), 0, 0.8, 0, g, { cast: false })); ST.cold = cold;
    const coldTop = ghost(add(new THREE.CircleGeometry(4.05, 48), glassM('#6fb4ff', 0.18), 0, 1.55, 0, g, { cast: false })); coldTop.rotation.x = -Math.PI / 2; ST.coldTop = coldTop;
    const warm = ghost(add(new THREE.CylinderGeometry(4.05, 4.05, 0.55, 48), glassM('#ff9a4a', 0.42), 0, 2.4, 0, g, { cast: false })); ST.warm = warm;
    // aluminium pot lid (হাঁড়ির ঢাকনা)
    const lid = new THREE.Group(); g.add(lid); ST.lid = lid;
    const lm = col('#c9ced6'); const dome = add(new THREE.SphereGeometry(4.3, 40, 12, 0, Math.PI * 2, 0, Math.PI / 2), lm, 0, 0, 0, lid); dome.scale.y = 0.22;
    add(new THREE.TorusGeometry(4.3, 0.08, 8, 60), col('#a9aeb6'), 0, 0, 0, lid).rotation.x = Math.PI / 2;
    add(new THREE.CylinderGeometry(0.25, 0.35, 0.35, 16), col('#2a2630'), 0, 1.1, 0, lid);
  }
  // ================= F brick kiln (ইটভাটা) =================
  { const g = set('kiln');
    plane(400, 400, MAT.dirt, 0, 0, 0, g, -Math.PI / 2);
    add(box(16, 2.2, 9), MAT.brick, 0, 1.1, -16, g); add(box(16.4, 0.3, 9.4), col('#5a4a44'), 0, 2.35, -16, g);
    const ch = add(new THREE.CylinderGeometry(0.9, 1.5, 24, 16), mat(brick(17, [160, 80, 58]), 2, 8), 0, 12, -16, g);
    add(new THREE.CylinderGeometry(1.0, 1.0, 0.6, 16), col('#3a2a26'), 0, 24.2, -16, g);
    ST.kilnPuffs = puffs(g, 16, 181, { dark: true, base: [0, 24.4, -16] });
    const r = P.rng(182); for (let i = 0; i < 14; i++) { const x = (i % 2 ? 1 : -1) * (2.6 + r() * 6), z = -2 - (i >> 1) * 1.6, w = 1 + r() * 0.8, h = 0.6 + r() * 0.9; add(box(w, h, 0.9), MAT.brick, x, h / 2, z, g); }
    plane(3.2, 1.2, signM(logoPlaque(logoImg, '#ffe9a8')), 6, 3.0, -11.4, g); add(box(3.4, 1.4, 0.1), MAT.wood, 6, 3.0, -11.48, g); for (const sx of [4.6, 7.4]) add(box(0.12, 2.4, 0.12), MAT.wood, sx, 1.2, -11.5, g);
    for (let i = 0; i < 9; i++) tree(g, -40 + i * 10, -40 - (i % 3) * 6, 6, 1.4);
    add(new THREE.CylinderGeometry(0.6, 1.0, 18, 12), mat(brick(18, [150, 80, 60]), 1, 6), -34, 9, -60, g); ST.kilnPuffs2 = puffs(g, 10, 183, { dark: true, base: [-34, 18.2, -60] });
  }
  // ================= G traffic: bus with black exhaust, CNG, flyover =================
  { const g = set('traffic');
    plane(16, 160, MAT.asphalt, 0, 0.01, -50, g, -Math.PI / 2); plane(300, 300, MAT.concreteD, 0, -0.01, -50, g, -Math.PI / 2);
    for (const s of [-1, 1]) add(box(2.5, 0.18, 160), MAT.path.clone(), s * 9.2, 0.09, -50, g, { cast: false });
    add(box(0.4, 0.4, 120), col('#e3d9b8'), 0, 0.2, -60, g);
    const r = P.rng(191), bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8'];
    for (const s of [-1, 1]) { let z = 10; while (z > -100) { const w = 6 + r() * 4, h = 12 + r() * 16; building(g, s * (11 + w / 2), z - w / 2, w, 9, h, 1900 + (z | 0) + s * 3, bases[(r() * 5) | 0], { balcony: true, shopRow: true, tank: r() < 0.4 }); z -= w + 0.4; } }
    // flyover across the road
    add(box(80, 1.2, 6), MAT.concrete, 0, 8, -40, g); for (const x of [-12, 12]) add(box(1.6, 8, 1.6), MAT.concreteD, x, 4, -40, g);
    add(box(80, 0.6, 0.3), col('#c0392b'), 0, 8.9, -37, g);
    // bus (moves forward), exhaust at the back-left
    const bus = new THREE.Group(); g.add(bus); ST.bus = bus;
    const bw = toon({ map: T(signTex(['  '], '#2f8f5a', '#fff', 1024, 256)) });
    add(box(2.5, 2.6, 9), col('#2f8f5a'), 0, 1.75, 0, bus); add(box(2.52, 0.9, 8.4), col('#cfe6ee'), 0, 2.4, 0.2, bus); add(box(2.56, 0.25, 9.04), col('#e8c13a'), 0, 1.2, 0, bus);
    for (let k = 0; k < 7; k++) add(box(2.58, 0.9, 0.08), col('#1f5f3c'), 0, 2.4, -3.8 + k * 1.2, bus);
    for (const [wx, wz] of [[-1.25, 3], [1.25, 3], [-1.25, -3], [1.25, -3]]) add(new THREE.CylinderGeometry(0.5, 0.5, 0.3, 16), MAT.black, wx, 0.5, wz, bus).rotation.z = Math.PI / 2;
    add(new THREE.CylinderGeometry(0.08, 0.08, 0.4, 8), MAT.black, -0.9, 0.5, 4.6, bus).rotation.x = Math.PI / 2;
    ST.busPuffs = puffs(g, 14, 192, { dark: true });
    // CNG + car + rickshaws
    const cng = new THREE.Group(); g.add(cng); cng.position.set(3.4, 0, -6); ST.cng = cng;
    add(box(1.3, 1.5, 2.4), col('#3f9a3a'), 0, 1.0, 0, cng); add(box(1.32, 0.6, 1.4), col('#cfe6ee'), 0, 1.35, 0.2, cng); for (const [wx, wz] of [[0, -1.0], [-0.6, 0.8], [0.6, 0.8]]) add(new THREE.CylinderGeometry(0.28, 0.28, 0.2, 12), MAT.black, wx, 0.28, wz, cng).rotation.z = Math.PI / 2;
    const car = new THREE.Group(); g.add(car); car.position.set(4.2, 0, -16); ST.car = car;
    add(box(1.8, 0.8, 4.0), col('#d9d9de'), 0, 0.7, 0, car); add(box(1.6, 0.6, 2.0), col('#9cc6e6'), 0, 1.35, -0.2, car); for (const [wx, wz] of [[-0.9, 1.3], [0.9, 1.3], [-0.9, -1.3], [0.9, -1.3]]) add(new THREE.CylinderGeometry(0.35, 0.35, 0.2, 12), MAT.black, wx, 0.35, wz, car).rotation.z = Math.PI / 2;
    ST.trRick = [rickshaw(g, -5.5, -4, -Math.PI / 2, '#2f6fb5'), rickshaw(g, -4.5, -14, -Math.PI / 2, '#e08a2e')];
    const tops = []; for (let z = 6; z > -80; z -= 14) tops.push(pole(g, 8.0, z)); for (let i = 0; i < tops.length - 1; i++) for (const dy of [0, -0.3]) wire(g, [tops[i][0], tops[i][1] + dy, tops[i][2]], [tops[i + 1][0], tops[i + 1][1] + dy, tops[i + 1][2]], 0.6);
    plane(3.0, 1.1, signM(logoPlaque(logoImg, '#fff3d6')), -9.6, 3.4, -10, g, 0, Math.PI / 2);
  }
  // ================= H wind map (north-west wind across the border) =================
  { const g = set('wind');
    plane(400, 400, mat(P.grass(201), 40, 40), 0, 0, 0, g, -Math.PI / 2);
    const fld = ['#c9b45a', '#8fb04a', '#b8c46a', '#a7934a']; const r = P.rng(202);
    for (let i = 0; i < 40; i++) { const m = plane(6 + r() * 6, 5 + r() * 6, col(fld[i % 4]), -40 + (i % 8) * 11 + r() * 2, 0.02 + i * 0.0005, -40 + (i >> 3) * 12 + r() * 2, g, -Math.PI / 2); m.receiveShadow = true; }
    // border: dashed white line from north to south at x = -8 (bending a little)
    for (let i = 0; i < 40; i++) { const z = -60 + i * 3, x = -8 + Math.sin(z * 0.05) * 3; add(box(0.5, 0.12, 1.6), MAT.white, x, 0.08, z, g, { cast: false }); }
    // river (blue band) and Dhaka cluster
    plane(4, 160, K.waterMat, 14, 0.04, -20, g, -Math.PI / 2, 0.2).userData.nd = K.waterNd;
    const cx = 8, cz = 10; ST.dhakaAt = [cx, 0, cz]; for (let i = 0; i < 30; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * 4, h = 0.6 + r() * 2.6; add(box(0.7, h, 0.7), col(['#e8c9a0', '#cfd8e6', '#f2c9b8', '#f4efe4'][i % 4]), cx + Math.cos(a) * d, h / 2, cz + Math.sin(a) * d, g); }
    for (let i = 0; i < 30; i++) { const x = -50 + r() * 100, z = -60 + r() * 90; if (Math.abs(x - cx) < 7 && Math.abs(z - cz) < 7) continue; tree(g, x, z, 3, 0.7); }
    // compass (N arrow) on the ground
    const cp = new THREE.Group(); cp.position.set(16, 0.1, 16); g.add(cp); add(new THREE.CylinderGeometry(2.2, 2.2, 0.1, 32), MAT.white, 0, 0, 0, cp); const na = add(new THREE.ConeGeometry(0.6, 3.2, 3), MAT.red, 0, 0.2, -0.6, cp); na.rotation.x = -Math.PI / 2;
    plane(1.6, 1.6, flatM(signTex(['উ'], '#ffffff', '#241726', 256, 256)), 0, 0.2, -2.9, cp, -Math.PI / 2);
    // wind arrows (flat, grey, translucent) that sweep from the north-west
    const sh = new THREE.Shape(); sh.moveTo(-3, -0.6); sh.lineTo(1.2, -0.6); sh.lineTo(1.2, -1.5); sh.lineTo(3.2, 0); sh.lineTo(1.2, 1.5); sh.lineTo(1.2, 0.6); sh.lineTo(-3, 0.6); sh.closePath();
    const ag = new THREE.ExtrudeGeometry(sh, { depth: 0.25, bevelEnabled: false }); ag.rotateX(-Math.PI / 2);
    ST.arrows = []; for (let i = 0; i < 7; i++) { const m = add(ag, toon({ color: '#d9d4cc' }), 0, 0, 0, g, { cast: true }); m.userData.ph = i / 7; m.userData.lane = (i % 3) - 1; ST.arrows.push(m); }
    ST.windPuffs = puffs(g, 18, 203, { light: true });
  }
  // ================= I classroom with the life-years board =================
  { const g = set('classroom');
    plane(12, 10, mat(P.planks(16), 2, 2), 0, 0, 0, g, -Math.PI / 2);
    add(box(12, 3.4, 0.2), mat(wallpaper('#efe2c4', 17), 2, 2), 0, 1.7, -3.2, g); add(box(0.2, 3.4, 9), mat(wallpaper('#efe2c4', 18), 2, 2), 5.2, 1.7, 1.0, g); add(box(12, 0.2, 9), MAT.wallC, 0, 3.4, 1, g, { cast: false });
    const bd = dyn(1100, 1050); ST.board = bd; add(box(2.36, 2.26, 0.1), MAT.wood, -0.6, 1.95, -3.06, g); plane(2.2, 2.1, toon({ map: bd.t }), -0.6, 1.95, -3.0, g);
    // windows on the left wall with smog outside
    add(box(0.2, 3.4, 9), mat(wallpaper('#efe2c4', 19), 2, 2), -5.2, 1.7, 1.0, g);
    for (const z of [-1.6, 1.4]) { plane(1.6, 1.3, toon({ color: '#c9c2b4' }), -5.08, 2.0, z, g, 0, Math.PI / 2); add(box(0.1, 1.4, 0.08), MAT.wood, -5.06, 2.0, z, g); }
    frameOn(g, 1.1, 0.45, 3.0, 2.6, -3.08, signM(logoPlaque(logoImg, '#ffffff')));
    frameOn(g, 0.8, 1.1, 3.4, 1.5, -3.08, signM(posterTex(['মানচিত্র'], '#e8f2e0', '#2f6f4a')));
    for (let i = 0; i < 4; i++) { const x = -3 + (i % 2) * 3.2, z = 0.4 + (i >> 1) * 1.8; table(g, x, z, 1.4, 0.6, 0.72, MAT.woodL); add(box(1.3, 0.4, 0.3), MAT.wood, x, 0.45, z + 0.6, g); }
    add(box(1.2, 0.8, 0.6), MAT.wood, 2.6, 0.4, -2.2, g); add(new THREE.CylinderGeometry(0.1, 0.12, 0.25, 10), col('#3d7bd9'), 2.4, 0.92, -2.2, g);
    plant(g, 4.5, -2.6, 1.2);
  }
  // ================= J hourglass + calendar (added to the living room) =================
  { const g = S.room; const hg = new THREE.Group(); hg.position.set(0.3, 0.8, 0.4); g.add(hg); ST.hg = hg;
    add(new THREE.CylinderGeometry(0.28, 0.28, 0.05, 20), MAT.wood, 0, 0.02, 0, hg); add(new THREE.CylinderGeometry(0.28, 0.28, 0.05, 20), MAT.wood, 0, 1.02, 0, hg);
    for (const [a, b] of [[0.22, 0.2], [-0.22, 0.2]]) add(new THREE.CylinderGeometry(0.025, 0.025, 1.0, 6), MAT.wood, a, 0.52, b, hg), add(new THREE.CylinderGeometry(0.025, 0.025, 1.0, 6), MAT.wood, a, 0.52, -b, hg);
    ghost(add(new THREE.ConeGeometry(0.22, 0.46, 20, 1, true), glassM('#cfe8ff', 0.3), 0, 0.27, 0, hg)).rotation.x = Math.PI; ghost(add(new THREE.ConeGeometry(0.22, 0.46, 20, 1, true), glassM('#cfe8ff', 0.3), 0, 0.77, 0, hg));
    ST.sandTop = add(new THREE.ConeGeometry(0.19, 0.38, 20), col('#d9b26a'), 0, 0.76, 0, hg); ST.sandTop.rotation.x = Math.PI;
    ST.sandBot = add(new THREE.ConeGeometry(0.2, 0.2, 20), col('#d9b26a'), 0, 0.14, 0, hg);
    ST.sandStream = add(new THREE.CylinderGeometry(0.01, 0.01, 0.4, 6), col('#d9b26a'), 0, 0.42, 0, hg, { cast: false });
    const cal = dyn(512, 640); ST.cal = cal; add(box(0.8, 1.0, 0.04), MAT.wood, 1.0, 2.0, -3.37, g); plane(0.74, 0.94, toon({ map: cal.t }), 1.0, 2.0, -3.34, g);
  }
  // ================= K building gate (mask on) =================
  { const g = set('gate');
    plane(10, 10, MAT.tile, 0, 0, 0, g, -Math.PI / 2);
    add(box(10, 3.4, 0.2), MAT.wallB, 0, 1.7, -3, g); add(box(0.2, 3.4, 8), MAT.wallB, -4.4, 1.7, 0.9, g); add(box(10, 0.2, 8), MAT.wallC, 0, 3.4, 0.9, g, { cast: false });
    // grill gate on the right (to the street, smog outside)
    add(box(0.2, 3.4, 8), MAT.wallB, 4.4, 1.7, 2.6, g);
    plane(3.2, 2.6, toon({ color: '#c3bcae' }), 3.0, 1.3, -2.85, g); for (let k = 0; k <= 12; k++) add(box(0.04, 2.6, 0.04), MAT.black, 1.4 + k * 0.27, 1.3, -2.8, g); add(box(3.4, 0.06, 0.06), MAT.black, 3.0, 2.6, -2.8, g); add(box(3.4, 0.06, 0.06), MAT.black, 3.0, 0.05, -2.8, g);
    // mirror, shoe rack, letter boxes, notice board with JR logo, plant
    frameOn(g, 0.8, 1.2, -1.2, 1.7, -2.86, toon({ color: '#bcd8e8' }));
    add(box(1.4, 0.7, 0.4), MAT.woodL, -3.2, 0.35, -2.6, g); for (let k = 0; k < 4; k++) add(box(0.24, 0.12, 0.34), col(['#3a2a26', '#c0392b', '#2f3a55', '#e8a33a'][k]), -3.7 + k * 0.32, 0.76, -2.6, g);
    for (let k = 0; k < 6; k++) add(box(0.3, 0.3, 0.15), col('#7d8a96'), -3.6 + (k % 3) * 0.34, 1.8 + (k >> 2 ? 0.34 : 0) * 1 + (k >= 3 ? 0.34 : 0), -2.86, g);
    frameOn(g, 1.2, 0.5, 0.6, 2.5, -2.86, signM(logoPlaque(logoImg, '#fff3d6')));
    plant(g, 1.1, -2.5, 1.1); add(box(0.5, 0.02, 0.8), col('#8a3a3a'), -0.2, 0.01, -1.2, g); // door mat
    add(new THREE.CylinderGeometry(0.03, 0.03, 0.5, 6), MAT.steel, -3.3, 2.6, -2.8, g); add(box(0.5, 0.3, 0.05), col('#f4f1ea'), -3.3, 2.3, -2.8, g); // light switch board-ish
  }
  // ================= L kitchen table + phone with the AQI app =================
  { const g = set('kitchen');
    plane(10, 10, MAT.tile, 0, 0, 0, g, -Math.PI / 2);
    add(box(10, 3.2, 0.2), mat(floorTiles(23, '#f2efe6', '#e0dccf'), 6, 4), 0, 1.6, -2.4, g);
    add(box(3.2, 0.9, 0.7), MAT.woodL, -2.6, 0.45, -1.95, g); add(box(3.3, 0.06, 0.75), col('#d7d2c8'), -2.6, 0.93, -1.95, g);
    add(new THREE.CylinderGeometry(0.14, 0.18, 0.3, 12), MAT.steel, -3.2, 1.1, -1.9, g); for (let k = 0; k < 4; k++) add(new THREE.CylinderGeometry(0.08, 0.08, 0.22, 10), MAT.glass, -2.4 + k * 0.22, 1.07, -2.1, g);
    plane(1.0, 0.8, toon({ color: '#c9c2b4' }), 1.6, 1.9, -2.28, g); add(box(1.1, 0.06, 0.12), MAT.wood, 1.6, 1.48, -2.26, g);
    table(g, 0, 0, 1.6, 1.0, 0.8, MAT.wood);
    const ph = new THREE.Group(); ph.position.set(0, 0.83, 0.15); ph.rotation.x = -0.35; g.add(ph); ST.phone = ph;
    add(box(0.42, 0.82, 0.04), MAT.black, 0, 0.41, 0, ph); const scr = dyn(512, 1024); ST.screen = scr; plane(0.38, 0.76, new THREE.MeshBasicMaterial({ map: scr.t, toneMapped: false }), 0, 0.41, 0.025, ph);
    add(box(0.3, 0.06, 0.2), MAT.steel, 0, 0.03, 0.05, g).position.set(0, 0.84, 0.2);
    add(new THREE.CylinderGeometry(0.07, 0.06, 0.12, 12), MAT.white, 0.5, 0.88, 0.2, g); add(new THREE.CylinderGeometry(0.12, 0.12, 0.01, 16), MAT.white, 0.5, 0.82, 0.2, g);
    add(new THREE.SphereGeometry(0.12, 10, 8), col('#e2574c'), -0.5, 0.92, 0.1, g); add(new THREE.SphereGeometry(0.1, 10, 8), col('#f2c14e'), -0.36, 0.9, -0.05, g);
    frameOn(g, 1.0, 0.42, -2.6, 2.2, -2.28, signM(logoPlaque(logoImg, '#ffffff')));
  }
  // ================= M leaf pile in the lane =================
  { const g = S.lane; const pile = new THREE.Group(); pile.position.set(-0.6, 0, -6.5); g.add(pile); ST.pile = pile;
    add(new THREE.ConeGeometry(0.8, 0.6, 16), col('#a0783a'), 0, 0.3, 0, pile); const r = P.rng(211);
    for (let i = 0; i < 18; i++) { const a = r() * 6.28, d = r() * 0.8; add(box(0.14, 0.02, 0.08), col(['#c98a3a', '#8a6a2a', '#d9b26a'][i % 3]), Math.cos(a) * d, 0.05 + r() * 0.4 * (1 - d), Math.sin(a) * d, pile).rotation.y = r() * 3; }
    ST.burnPuffs = puffs(g, 10, 212, { base: [-0.6, 0.5, -6.5] });
    ST.fire = add(new THREE.ConeGeometry(0.25, 0.5, 10), new THREE.MeshBasicMaterial({ color: '#ff8a2a', toneMapped: false }), -0.6, 0.75, -6.5, g, { cast: false }); ST.fire.userData.ndSkip = true;
    add(box(0.5, 0.5, 0.5), col('#5a7a9a'), 1.2, 0.25, -8.2, g); // dustbin-ish
  }
  // ================= N river at sunrise (fog lifts) =================
  { const g = set('river');
    const wp = plane(60, 300, K.waterMat, 0, 0.0, -60, g, -Math.PI / 2); wp.userData.nd = K.waterNd;
    for (const s of [-1, 1]) { add(box(60, 0.8, 300), mat(P.grass(221 + s), 20, 80), s * 50, 0.1, -60, g); }
    const r = P.rng(222); for (let i = 0; i < 26; i++) { const s = i % 2 ? 1 : -1; tree(g, s * (22 + r() * 18), -10 - (i >> 1) * 9, 6 + r() * 3, 1.3 + r() * 0.4); }
    for (let i = 0; i < 6; i++) { const s = i % 2 ? 1 : -1; add(box(3, 2.5, 3), MAT.wallC, s * (26 + r() * 6), 1.6, -30 - i * 14, g); add(new THREE.ConeGeometry(2.6, 1.6, 4), col('#8a4a2a'), s * (26 + r() * 6), 3.6, -30 - i * 14, g).rotation.y = 0.78; }
    const boat = (x, z, rot) => { const b = new THREE.Group(); b.position.set(x, 0.05, z); b.rotation.y = rot; g.add(b); const h = add(new THREE.CylinderGeometry(0.7, 0.7, 4.5, 16, 1, false, 0, Math.PI), col('#6a4a2a'), 0, 0.35, 0, b); h.rotation.set(Math.PI / 2, 0, Math.PI / 2 + Math.PI); h.scale.set(1, 1, 0.55);
      add(box(1.2, 0.6, 1.4), col('#c9a46a'), 0, 0.55, 0.2, b); add(new THREE.CylinderGeometry(0.03, 0.03, 3, 6), MAT.wood, 0.6, 1.4, -1.6, b).rotation.z = 0.5; return b; };
    ST.boats = [boat(-3, -14, 0.3), boat(6, -40, -0.2), boat(-8, -70, 0.1)];
    plane(2.6, 1.0, signM(logoPlaque(logoImg, '#fff3d6')), -21, 2.0, -6, g, 0, Math.PI / 2 - 0.4); add(box(0.12, 2.2, 0.12), MAT.wood, -21, 1.0, -6, g);
    for (let i = 0; i < 5; i++) { const b = add(box(0.5, 0.06, 0.15), MAT.black, -6 + i * 3, 9 + (i % 2), -30 - i * 4, g, { cast: false }); ST['bird' + i] = b; }
  }

  // ================= O rain on street2 + umbrella; park furniture on the field =================
  { const g = S.street2; const rg = new THREE.Group(); g.add(rg); ST.rain = rg; const r = P.rng(231), rm = new THREE.MeshBasicMaterial({ color: '#dfeaf6', transparent: true, opacity: 0.7 });
    ST.drops = []; for (let i = 0; i < 520; i++) { const m = add(box(0.012, 0.42, 0.012), rm, -7 + r() * 14, r() * 12, -14 + r() * 19, rg, { cast: false }); m.userData.ndSkip = true; m.userData.y0 = m.position.y; ST.drops.push(m); }
    const u = new THREE.Group(); g.add(u); ST.umb = u; add(new THREE.ConeGeometry(0.85, 0.35, 16, 1, true), col('#2f6fb5'), 0, 2.45, 0, u); add(new THREE.CylinderGeometry(0.015, 0.015, 1.3, 6), MAT.black, 0, 1.8, 0, u);
    ST.puddles = []; for (let i = 0; i < 5; i++) { const m = add(new THREE.CircleGeometry(0.6 + r() * 0.5, 20), toon({ color: '#7f97ad' }), -2.5 + r() * 5, 0.025, -1 - r() * 8, g, { cast: false }); m.rotation.x = -Math.PI / 2; ST.puddles.push(m); }
    for (let i = 0; i < 3; i++) plant(g, 2.2 + i * 0.6, -3.4, 0.9);
    const shop = new THREE.Group(); shop.position.set(-3.4, 0, -6); g.add(shop); add(box(1.6, 2.2, 1.2), col('#d9b48f'), 0, 1.1, 0, shop); add(box(1.9, 0.08, 1.5), col('#c0392b'), 0, 2.3, 0.15, shop); plane(1.4, 0.5, signM(logoPlaque(logoImg, '#fff3d6')), 0, 2.65, 0.62, shop); }
  { const g = S.field; plane(2.4, 120, MAT.path, 0, 0.03, -20, g, -Math.PI / 2);
    for (const z of [-3, -9, -15]) for (const s of [-1, 1]) { const b = new THREE.Group(); b.position.set(s * 2.2, 0, z); b.rotation.y = s * Math.PI / 2; g.add(b); add(box(1.6, 0.08, 0.5), MAT.wood, 0, 0.45, 0, b); add(box(1.6, 0.4, 0.06), MAT.wood, 0, 0.75, -0.22, b); for (const sx of [-0.7, 0.7]) add(box(0.06, 0.45, 0.45), MAT.black, sx, 0.22, 0, b); }
    for (let i = 0; i < 6; i++) { const z = -1 - i * 5, x = (i % 2 ? 1 : -1) * 1.6; add(new THREE.CylinderGeometry(0.05, 0.07, 3.2, 8), MAT.black, x, 1.6, z, g); add(new THREE.SphereGeometry(0.18, 10, 8), col('#fff2c8'), x, 3.25, z, g); }
    const r = P.rng(241); for (let i = 0; i < 16; i++) { const s = i % 2 ? 1 : -1; add(new THREE.SphereGeometry(0.5 + r() * 0.3, 10, 8), MAT.leaf, s * (3.4 + r() * 4), 0.35, -2 - i * 2.5, g); }
    for (let i = 0; i < 6; i++) tree(g, (i % 2 ? 1 : -1) * (6 + (i % 3) * 2), -4 - i * 4, 5.5, 1.2);
    plane(2.4, 0.9, signM(logoPlaque(logoImg, '#fff3d6')), -3.2, 1.6, -6, g, 0, 0.6); add(box(0.1, 1.6, 0.1), MAT.wood, -3.2, 0.8, -6.05, g); }
  // ======================================================================
  // JR "bijoy-dibos-1971" sets (Victory Day 1971). Added on top of the earlier sets.
  // ======================================================================
  const flagTex = (map1971 = false, w = 600, h = 360) => { const [c, g2] = cv(w, h); g2.fillStyle = '#006a4e'; g2.fillRect(0, 0, w, h); g2.fillStyle = '#f42a41'; g2.beginPath(); g2.arc(w * 0.45, h / 2, h * 0.3, 0, 7); g2.fill();
    if (map1971) { g2.fillStyle = '#f2c14e'; g2.beginPath(); const cx = w * 0.45, cy = h / 2, k = h * 0.0022; [[-40, -70], [10, -80], [30, -40], [55, -30], [45, 10], [60, 50], [30, 70], [5, 45], [-20, 60], [-35, 20], [-55, 0], [-45, -40]].forEach(([x, y], i) => i ? g2.lineTo(cx + x * k * 10 / 3, cy + y * k * 10 / 3) : g2.moveTo(cx + x * k * 10 / 3, cy + y * k * 10 / 3)); g2.closePath(); g2.fill(); }
    return c; };
  const FLAG71 = toon({ map: T(flagTex(true)), side: THREE.DoubleSide }), FLAGNOW = toon({ map: T(flagTex(false)), side: THREE.DoubleSide });
  const flagPole = (parent, x, z, h = 6, m = FLAGNOW, s = 1) => { add(new THREE.CylinderGeometry(0.05, 0.07, h, 8), MAT.steel, x, h / 2, z, parent); const fl = new THREE.Group(); fl.position.set(x, h - 0.6 * s, z); parent.add(fl);
    const geo = new THREE.PlaneGeometry(1.6 * s, 0.96 * s, 12, 1); geo.translate(0.8 * s, 0, 0); const m_ = add(geo, m, 0, 0, 0, fl, { cast: false }); m_.userData.wave = true; m_.userData.p0 = geo.attributes.position.array.slice(); return m_; };
  ST.waves = [];
  const hut = (parent, x, z, rot = 0, s = 1) => { const g2 = new THREE.Group(); g2.position.set(x, 0, z); g2.rotation.y = rot; g2.scale.setScalar(s); parent.add(g2);
    add(box(3, 2, 2.4), col('#b98a58'), 0, 1, 0, g2); const rf = add(new THREE.ConeGeometry(2.6, 1.6, 4), col('#8a6a3a'), 0, 2.8, 0, g2); rf.rotation.y = Math.PI / 4; rf.scale.z = 0.8;
    add(box(0.7, 1.3, 0.05), col('#4a3220'), 0.4, 0.65, 1.21, g2); return g2; };
  const tent = (parent, x, z, rot = 0, c = '#6b7a4a') => { const t = add(new THREE.ConeGeometry(1.6, 1.8, 4), col(c), x, 0.9, z, parent); t.rotation.y = rot + Math.PI / 4; return t; };
  const crateBox = (parent, x, z, s = 0.6) => add(box(s, s * 0.7, s), MAT.woodL, x, s * 0.35, z, parent);
  const rails = (parent, R, n, y = 1.0) => { for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; add(new THREE.CylinderGeometry(0.05, 0.05, y, 6), MAT.white, Math.cos(a) * R, y / 2, Math.sin(a) * R - 6, parent); }
    for (const yy of [y * 0.55, y * 0.95]) { const tor = add(new THREE.TorusGeometry(R, 0.04, 6, 120), MAT.white, 0, yy, -6, parent, { cast: false }); tor.rotation.x = Math.PI / 2; } };

  // ================= P racecourse 1971 (table, rails, flags, counter board) =================
  { const g = set('racecourse');
    plane(400, 400, mat(P.grass(301), 40, 40), 0, 0, 0, g, -Math.PI / 2);
    plane(60, 60, mat(P.dirt(302), 6, 6), 0, 0.01, -6, g, -Math.PI / 2).visible = false;
    rails(g, 26, 90);
    const tb = new THREE.Group(); tb.position.set(0, 0, 0); g.add(tb); ST.rcTable = tb;
    add(box(1.6, 0.06, 0.85), MAT.wood, 0, 0.78, 0, tb); add(box(1.66, 0.28, 0.9), col('#f4f1ea'), 0, 0.66, 0, tb); for (const sx of [-0.72, 0.72]) for (const sz of [-0.36, 0.36]) add(box(0.06, 0.76, 0.06), MAT.wood, sx, 0.38, sz, tb);
    for (const sx of [-0.45, 0.45]) { const ch = new THREE.Group(); ch.position.set(sx, 0, -0.75); tb.add(ch); add(box(0.45, 0.05, 0.45), MAT.wood, 0, 0.46, 0, ch); add(box(0.45, 0.5, 0.05), MAT.wood, 0, 0.72, -0.2, ch); for (const a of [-0.2, 0.2]) for (const b of [-0.2, 0.2]) add(box(0.04, 0.46, 0.04), MAT.wood, a, 0.23, b, ch); }
    const doc = dyn0(768, 1024); ST.rcDoc = doc; const dp = plane(0.32, 0.42, toon({ map: doc.t }), 0.05, 0.815, 0.05, tb, -Math.PI / 2); dp.rotation.z = 0.15;
    const pen = new THREE.Group(); tb.add(pen); ST.pen = pen; add(new THREE.CylinderGeometry(0.008, 0.008, 0.15, 8), MAT.black, 0, 0, 0, pen).rotation.z = 1.2; ST.penBase = new THREE.Vector3(0.2, 0.83, 0.1);
    const r = P.rng(303); for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; tree(g, Math.cos(a) * 40, Math.sin(a) * 40 - 6, 7 + r() * 3, 1.6); }
    const bases = ['#d9b48f', '#e0c9a8', '#c9a27a', '#d4bfa0']; for (let i = 0; i < 12; i++) { const b_ = new THREE.Group(); b_.position.set(-55 + i * 10, 0, -70 - r() * 8); g.add(b_); const h = 5 + r() * 3; add(box(8, h, 6), mat(brick(3200 + i, [170 - (i % 3) * 12, 110, 80]), 2, 1), 0, h / 2, 0, b_); add(box(8.3, 0.4, 6.3), col('#e8dcc4'), 0, h + 0.2, 0, b_); for (let k = 0; k < 4; k++) add(box(0.9, 1.3, 0.1), MAT.black, -3 + k * 2, h * 0.55, 3.02, b_); }
    for (let i = 0; i < 20; i++) tree(g, -60 + i * 6.3, -58 - (i % 3) * 3, 7 + (i % 4), 1.5);
    // counter board (POW count)
    const cb = new THREE.Group(); cb.position.set(-5.5, 0, -7); cb.rotation.y = 0.4; g.add(cb); for (const sx of [-1.6, 1.6]) add(box(0.14, 2.0, 0.14), MAT.wood, sx, 1.0, 0, cb);
    add(box(3.6, 2.0, 0.15), MAT.wood, 0, 2.6, -0.05, cb); const cnt = dyn0(1024, 560); ST.rcCount = cnt; plane(3.4, 1.86, toon({ map: cnt.t }), 0, 2.6, 0.04, cb); ST.rcBoard = cb;
    ST.waves.push(flagPole(g, 3.5, -3.5, 6, FLAG71), flagPole(g, -3.2, -4.5, 6, FLAG71));
    plane(2.4, 0.9, signM(logoPlaque(logoImg, '#efe3c4')), 6.5, 1.4, -9, g, 0, -0.4); add(box(0.1, 1.4, 0.1), MAT.wood, 6.5, 0.7, -9.05, g);
  }
  // ================= Q village at dusk (huts, paddy, palms) =================
  { const g = set('village');
    plane(400, 400, mat(P.grass(311), 40, 40), 0, 0, 0, g, -Math.PI / 2);
    const r = P.rng(312); for (let i = 0; i < 18; i++) { const m = plane(5 + r() * 3, 4 + r() * 3, col(['#7fa84a', '#9ab65a', '#6f9a40'][i % 3]), -14 + (i % 6) * 5.5, 0.02, -6 - (i / 6 | 0) * 5.5, g, -Math.PI / 2); }
    for (let i = 0; i < 12; i++) { const x = -14 + (i % 6) * 5.5 + 2.6, z = -6 - (i / 6 | 0) * 5.5 + 2.6; add(box(5.4, 0.15, 0.3), MAT.dirt, x - 2.6, 0.07, z, g); }
    hut(g, -7, -14, 0.3); hut(g, 6, -16, -0.4, 1.1); hut(g, -1, -22, 0.1, 0.9);
    for (let i = 0; i < 8; i++) { const x = (i % 2 ? 1 : -1) * (9 + r() * 6), z = -8 - i * 3.5; add(new THREE.CylinderGeometry(0.12, 0.16, 6, 7), MAT.trunk, x, 3, z, g); for (let k = 0; k < 6; k++) { const lf = add(new THREE.ConeGeometry(0.25, 2.2, 4), MAT.leaf, x, 6, z, g); lf.rotation.set(1.2, k * 1.05, 0); lf.position.x += Math.cos(k * 1.05) * 0.8; lf.position.z += Math.sin(k * 1.05) * 0.8; } }
    add(box(1.2, 0.05, 30), MAT.dirt, 0.6, 0.03, -2, g); // field path
    for (let i = 0; i < 4; i++) add(new THREE.SphereGeometry(0.6, 10, 8), MAT.leaf, -3 + i * 2.4, 0.4, -3.5, g);
  }
  // ================= R forest at night =================
  { const g = set('forest');
    plane(200, 200, mat(P.dirt(321), 20, 20), 0, 0, 0, g, -Math.PI / 2);
    const r = P.rng(322); for (let i = 0; i < 70; i++) { const x = -14 + r() * 28, z = -3 - r() * 26; if (Math.abs(x) < 2.2 && z > -9) continue; tree(g, x, z, 5 + r() * 4, 1 + r() * 0.6); }
    for (let i = 0; i < 30; i++) { const x = -8 + r() * 16, z = -1 - r() * 12; if (Math.abs(x - 0.2) < 1.6 && z > -6) continue; add(new THREE.SphereGeometry(0.45 + r() * 0.4, 9, 7), MAT.leaf, x, 0.3, z, g); }
    const moon = add(new THREE.SphereGeometry(6, 16, 12), new THREE.MeshBasicMaterial({ color: '#f4f0d8', fog: false }), 40, 70, -160, g, { cast: false }); moon.userData.ndSkip = true;
  }
  // ================= S joint-forces camp at dawn =================
  { const g = set('camp');
    plane(300, 300, mat(P.grass(331), 30, 30), 0, 0, 0, g, -Math.PI / 2);
    tent(g, -4, -5, 0.2); tent(g, 4.2, -6, -0.3, '#7a8a5a'); tent(g, -1, -11, 0.1); tent(g, 6, -12, 0.4, '#7a8a5a');
    for (let i = 0; i < 5; i++) crateBox(g, -2.6 + i * 0.7, -3.2, 0.55);
    ST.waves.push(flagPole(g, 1.8, -4.5, 5.5, FLAG71));
    const r = P.rng(332); for (let i = 0; i < 16; i++) { const a = r() * 6.28, d = 20 + r() * 15; tree(g, Math.cos(a) * d, Math.sin(a) * d - 8, 6 + r() * 2, 1.4); }
    add(new THREE.CylinderGeometry(0.35, 0.45, 0.25, 10), col('#4a4a4a'), 2.8, 0.12, -1.8, g); // fire ring
    plane(2.2, 0.85, signM(logoPlaque(logoImg, '#efe3c4')), -5.6, 1.3, -2.5, g, 0, 0.5); add(box(0.1, 1.3, 0.1), MAT.wood, -5.6, 0.65, -2.55, g);
  }
  // ================= T salute ground: cannons at sunrise =================
  { const g = set('salute');
    plane(300, 300, mat(P.grass(341), 30, 30), 0, 0, 0, g, -Math.PI / 2);
    ST.cannons = []; for (let i = 0; i < 4; i++) { const c = new THREE.Group(); c.position.set(-4.5 + i * 3, 0, -6); g.add(c);
      for (const s of [-1, 1]) { const w = add(new THREE.TorusGeometry(0.5, 0.08, 8, 20), MAT.wood, s * 0.55, 0.55, 0, c); w.rotation.y = Math.PI / 2; }
      add(box(1.0, 0.25, 0.6), col('#3a4a2a'), 0, 0.55, 0.3, c); const brl = add(new THREE.CylinderGeometry(0.16, 0.22, 2.0, 12), col('#2f3a24'), 0, 0.9, -0.5, c); brl.rotation.x = 1.25; ST.cannons.push(c); }
    ST.salutePuffs = [0, 1, 2, 3].map((i) => puffs(g, 6, 350 + i, { light: true, base: [-4.5 + i * 3, 1.3, -7.4] }));
    ST.waves.push(flagPole(g, -7.5, -4, 7, FLAGNOW), flagPole(g, 7.5, -4, 7, FLAGNOW));
    const r = P.rng(342); for (let i = 0; i < 14; i++) { const a = r() * 6.28, d = 24 + r() * 14; tree(g, Math.cos(a) * d, Math.sin(a) * d - 10, 6 + r() * 2, 1.5); }
    const cnt = dyn0(512, 512); ST.salCount = cnt; const sb = new THREE.Group(); sb.position.set(2.2, 0, -1.0); sb.rotation.y = -0.4; g.add(sb); add(box(0.1, 1.3, 0.1), MAT.wood, 0, 0.65, 0, sb); add(box(1.2, 1.2, 0.1), MAT.wood, 0, 1.9, -0.06, sb); plane(1.1, 1.1, toon({ map: cnt.t }), 0, 1.9, 0.0, sb); ST.salBoard = sb;
  }
  // ================= U national memorial (Savar): seven triangular planes, flowers =================
  { const g = set('soudho');
    plane(300, 300, mat(P.grass(361), 30, 30), 0, 0, 0, g, -Math.PI / 2);
    add(box(16, 0.3, 10), mat(P.stone(362, 30, 6, 70, 128, 128), 4, 3), 0, 0.15, -10, g);
    const mono = new THREE.Group(); mono.position.set(0, 0.3, -12); g.add(mono);
    for (let i = 0; i < 7; i++) { const h = 9 + i * 4.2, w = 9 - i * 0.9, d = 0.6 + i * 0.75; const sh = new THREE.Shape(); sh.moveTo(-w / 2, 0); sh.lineTo(w / 2, 0); sh.lineTo(0, h); sh.closePath();
      const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.35, bevelEnabled: false }); const m = add(geo, col(['#e6dccb', '#ddd2bf', '#e9e0d0'][i % 3]), 0, 0, -d, mono); m.rotation.y = 0; m.scale.x = i % 2 ? -1 : 1; }
    // flower altar + wreaths
    add(box(5, 0.4, 1.4), col('#c9bba3'), 0, 0.5, -5.5, g); ST.wreaths = [];
    for (let i = 0; i < 6; i++) { const w = add(new THREE.TorusGeometry(0.42, 0.14, 8, 18), col(['#e23b30', '#f2c14e', '#f4f1ea', '#e08a2e'][i % 4]), -2 + i * 0.8, 0.95, -5.0, g); w.rotation.x = -0.2; ST.wreaths.push(w); }
    for (let i = 0; i < 20; i++) add(new THREE.SphereGeometry(0.12, 8, 6), col(['#e23b30', '#f2c14e', '#f4f1ea'][i % 3]), -2.2 + (i % 10) * 0.48, 0.78, -5.6 + (i / 10 | 0) * 0.25, g);
    const r = P.rng(363); for (let i = 0; i < 18; i++) { const s = i % 2 ? 1 : -1; tree(g, s * (12 + r() * 10), -4 - i * 2.2, 6 + r() * 2, 1.4); }
    plane(4, 120, MAT.path, 0, 0.02, 40, g, -Math.PI / 2);
    ST.waves.push(flagPole(g, -5.5, -3, 6, FLAGNOW), flagPole(g, 5.5, -3, 6, FLAGNOW));
  }
  // ================= V present-day Suhrawardy Udyan: glass tower in the park (field set) =================
  { const g = S.field; const tw = new THREE.Group(); tw.position.set(0, 0, -30); g.add(tw); ST.tower = tw;
    ghost(add(box(3, 50, 3), glassM('#bfe3f2', 0.45), 0, 25, 0, tw)); add(box(3.2, 0.4, 3.2), MAT.steel, 0, 50.2, 0, tw); for (const [x, z] of [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]) add(box(0.12, 50, 0.12), MAT.steel, x, 25, z, tw);
    add(box(14, 0.5, 14), col('#d8d2c4'), 0, 0.25, 0, tw); ST.parkFlags = [flagPole(g, -3.8, -10, 6, FLAGNOW), flagPole(g, 3.8, -10, 6, FLAGNOW)]; ST.parkFlags.forEach((m) => ST.waves.push(m)); ST.parkPoles = g.children.slice(-4);
  }
  // ================= W 1971 calendar + radio in the room =================
  { const g = S.room; const rd = new THREE.Group(); rd.position.set(-0.3, 0.8, 0.35); g.add(rd); ST.radio = rd;
    add(box(0.6, 0.38, 0.22), col('#7a4a2a'), 0, 0.19, 0, rd); add(new THREE.CylinderGeometry(0.1, 0.1, 0.02, 16), col('#d9c9a0'), 0.15, 0.2, 0.115, rd).rotation.x = Math.PI / 2; add(box(0.25, 0.2, 0.02), col('#c9b48a'), -0.12, 0.2, 0.115, rd); add(new THREE.CylinderGeometry(0.008, 0.008, 0.6, 6), MAT.steel, 0.22, 0.6, -0.05, rd).rotation.z = 0.4; }
  return { S, ST };
}
