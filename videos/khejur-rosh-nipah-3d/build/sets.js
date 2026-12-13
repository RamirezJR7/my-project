// JR "khejur-rosh-nipah": all sets of the short. Every set is built at the origin; only the current shot's set is visible.
// Original designs; no real brands. Painted canvas textures in the kit's flat style.
import * as THREE from './lib/three.module.js';
import * as P from './paint.js';

const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const BN = (s, w = 800) => `${w} ${s}px BnSans`;
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

// ---------- painters ----------
function palmBark(seed = 3) { // date-palm trunk: diamond leaf-base scars
  const [c, g] = cv(256, 512), r = P.rng(seed); g.fillStyle = '#7a5a3a'; g.fillRect(0, 0, 256, 512);
  for (let y = 0; y < 512; y += 40) for (let x = ((y / 40) % 2) * 32 - 32; x < 256; x += 64) {
    g.fillStyle = r() < 0.5 ? '#8a6a44' : '#6a4a30'; g.beginPath(); g.moveTo(x + 32, y); g.lineTo(x + 64, y + 20); g.lineTo(x + 32, y + 40); g.lineTo(x, y + 20); g.closePath(); g.fill();
    g.strokeStyle = '#3a2618'; g.lineWidth = 4; g.stroke(); }
  return c;
}
function mud(seed = 4, base = '#c9a06a') { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = base; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(${r() < 0.5 ? '90,60,30' : '255,240,210'},${0.06 + r() * 0.08})`; g.beginPath(); g.ellipse(r() * 512, r() * 512, 10 + r() * 50, 6 + r() * 20, r() * 3, 0, 7); g.fill(); }
  g.fillStyle = 'rgba(80,50,30,.25)'; g.fillRect(0, 470, 512, 42); return c; }
function tin(seed = 5) { const [c, g] = cv(512, 512); g.fillStyle = '#8a9aa8'; g.fillRect(0, 0, 512, 512); for (let x = 0; x < 512; x += 32) { g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(x, 0, 10, 512); g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(x + 14, 0, 6, 512); } for (let i = 0; i < 18; i++) { g.fillStyle = 'rgba(140,70,40,.25)'; g.fillRect((i * 131) % 512, (i * 71) % 512, 30, 60); } return c; }
function thatch() { const [c, g] = cv(512, 512); g.fillStyle = '#c8a35a'; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 400; i++) { g.strokeStyle = i % 3 ? 'rgba(120,90,40,.5)' : 'rgba(250,220,150,.5)'; g.lineWidth = 3; const x = (i * 37) % 512, y = (i * 59) % 512; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 6, y + 50); g.stroke(); } return c; }
function kantha() { const [c, g] = cv(512, 512), cs = ['#c0392b', '#f2c14e', '#2f6fb5', '#4aa36b', '#e08a2e']; for (let i = 0; i < 8; i++) { g.fillStyle = cs[i % 5]; g.fillRect(0, i * 64, 512, 64); } g.strokeStyle = '#fff6d8'; g.lineWidth = 3; g.setLineDash([10, 8]); for (let i = 0; i < 16; i++) { g.beginPath(); g.moveTo(0, i * 32 + 16); g.lineTo(512, i * 32 + 16); g.stroke(); } return c; }
function signTex(lines, bg, fg, w = 1024, h = 320, opts = {}) {
  const [c, g] = cv(w, h); g.fillStyle = bg; g.fillRect(0, 0, w, h);
  g.strokeStyle = opts.border || '#241726'; g.lineWidth = 18; g.strokeRect(9, 9, w - 18, h - 18);
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
  const n = lines.length; lines.forEach((t, i) => { let s = opts.size || h * 0.5 / n; g.font = BN(s); while (g.measureText(t).width > w * 0.86 && s > 10) { s -= 4; g.font = BN(s); } g.fillText(t, w / 2, h * (i + 0.55) / n); });
  return c;
}
function floorTiles(a = '#d9cdb8', b = '#c9bba3') { const [c, g] = cv(512, 512); for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.fillStyle = (x + y) % 2 ? a : b; g.fillRect(x * 128, y * 128, 128, 128); } g.strokeStyle = 'rgba(36,23,38,.35)'; g.lineWidth = 4; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 512); g.moveTo(0, i * 128); g.lineTo(512, i * 128); g.stroke(); } return c; }
function wallpaper(col = '#e9d8b8', seed = 4) { const [c, g] = cv(512, 512), r = P.rng(seed); g.fillStyle = col; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(0,0,0,.04)'; g.fillRect(r() * 512, r() * 512, 40 + r() * 80, 4); } return c; }
function logoPlaque(img, bg = '#fbf5e6') { const [c, g] = cv(1024, 420); g.fillStyle = bg; g.fillRect(0, 0, 1024, 420); g.strokeStyle = '#241726'; g.lineWidth = 16; g.strokeRect(8, 8, 1008, 404);
  const s = Math.min(900 / img.width, 330 / img.height); g.drawImage(img, 512 - img.width * s / 2, 210 - img.height * s / 2, img.width * s, img.height * s); return c; }
function medBoxes(seed = 6) { const [c, g] = cv(1024, 512), r = P.rng(seed), cs = ['#e9f2fb', '#fff3d6', '#f8e6ee', '#e2f4e6', '#fbe0c8']; g.fillStyle = '#e8dcc4'; g.fillRect(0, 0, 1024, 512);
  for (let row = 0; row < 3; row++) { let x = 10; while (x < 1000) { const w = 50 + r() * 60, h = 90 + r() * 50, y = (row + 1) * 168 - h - 10; g.fillStyle = cs[(r() * 5) | 0]; g.fillRect(x, y, w, h); g.strokeStyle = '#241726'; g.lineWidth = 4; g.strokeRect(x, y, w, h); g.fillStyle = ['#c0392b', '#2f6fb5', '#4aa36b'][(r() * 3) | 0]; g.fillRect(x + 6, y + 14, w - 12, 12); x += w + 6; } g.fillStyle = '#8a5a34'; g.fillRect(0, (row + 1) * 168 - 10, 1024, 14); }
  return c; }
function calendarTex(TEXT) { // Dec..Apr highlighted with pot icons
  const [c, g] = cv(1024, 1024); g.fillStyle = '#fbf7ea'; g.fillRect(0, 0, 1024, 1024); g.strokeStyle = '#241726'; g.lineWidth = 18; g.strokeRect(9, 9, 1006, 1006);
  g.fillStyle = '#c0392b'; g.fillRect(18, 18, 988, 190); g.fillStyle = '#fff'; let fs = 84; g.font = BN(fs); while (g.measureText(TEXT.calTitle).width > 940) { fs -= 4; g.font = BN(fs); } g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(TEXT.calTitle, 512, 113);
  TEXT.months.forEach((m, i) => { const x = 60 + (i % 3) * 310, y = 230 + Math.floor(i / 3) * 195, on = TEXT.season.includes(i);
    g.fillStyle = on ? '#f2c14e' : '#eee6d4'; g.fillRect(x, y, 280, 170); g.lineWidth = 8; g.strokeStyle = '#241726'; g.strokeRect(x, y, 280, 170);
    g.fillStyle = '#241726'; g.font = BN(58); g.fillText(m, x + 140, y + 55);
    if (on) { g.fillStyle = '#b5653a'; g.beginPath(); g.ellipse(x + 140, y + 125, 42, 34, 0, 0, 7); g.fill(); g.lineWidth = 6; g.stroke(); g.fillStyle = '#8a4a2a'; g.fillRect(x + 118, y + 82, 44, 14); } });
  return c; }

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
  const ghost = (c, o = 0.3) => toon({ color: c, transparent: true, opacity: o, depthWrite: false });
  const canvasTex = (w, h, fn) => { const [c, g] = cv(w, h); fn(g, w, h); return c; };
  const MAT = {
    mud: mat(mud(), 2, 1), mud2: mat(mud(8, '#b88a58'), 2, 1), tin: mat(tin(), 2, 2), thatch: mat(thatch(), 2, 2), bark: mat(palmBark(), 1, 3),
    dirt: M.dirt, grass: M.grass, wood: col('#8a5a34'), woodL: col('#b98a58'), woodD: col('#5a3a24'), bamboo: col('#d8b56a'), red: col('#c0392b'), white: col('#f4f1ea'), black: col('#2a2630'),
    clay: col('#b5653a'), clayD: col('#8a4a2a'), steel: col('#9aa3ad'), frond: col('#4f8a3a'), frond2: col('#6a9a42'), leaf: col('#4a8a42'), trunk: col('#6a4a32'), hay: col('#d9b85a'),
    tile: mat(floorTiles(), 3, 3), tileB: mat(floorTiles('#bcd0d8', '#a9bec8'), 3, 3), wallA: mat(wallpaper('#efdcb6'), 2, 2), wallB: mat(wallpaper('#d6e4e0', 7), 2, 2), wallC: mat(wallpaper('#f0e6d6', 9), 2, 2),
    kantha: mat(kantha(), 1, 1), glass: toon({ color: '#9cc6e6', transparent: true, opacity: 0.5 }), sapM: col('#efe0b4'),
  };
  // ---- reusable builders ----
  const palm = (parent, x, z, h = 6, seed = 1, opts = {}) => { // date palm: scarred trunk, drooping fronds; opts.cut: shaved face + pipe + pot
    const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = opts.rot || 0; parent.add(g); const r = P.rng(seed);
    const tr = add(new THREE.CylinderGeometry(0.2, 0.27, h, 10), MAT.bark, 0, h / 2, 0, g); tr.rotation.z = (r() - 0.5) * 0.06;
    const crown = new THREE.Group(); crown.position.set(0, h, 0); g.add(crown);
    for (let k = 0; k < 16; k++) { const f = new THREE.Group(); f.rotation.order = 'YXZ'; f.rotation.y = k * 0.39 + r() * 0.2; f.rotation.x = Math.min(opts.droop ?? 9, (k % 2 ? 0.5 : -0.15) + r() * 0.5); crown.add(f);
      const len = 1.8 + r() * 0.7, fr = add(box(0.06, 0.04, len), MAT.trunk, 0, 0, len / 2, f, { cast: true });
      const lf = add(box(0.5, 0.02, len * 0.85), k % 3 ? MAT.frond : MAT.frond2, 0, -0.02, len * 0.55, f); lf.rotation.z = 0.0; }
    add(new THREE.SphereGeometry(0.32, 10, 8), MAT.trunk, 0, h - 0.05, 0, g);
    if (opts.cut) { // shaved face at h-0.6 facing +z, bamboo pipe, pot hung under it
      const cy = opts.cutY ?? h - 0.7;       const pipe = add(new THREE.CylinderGeometry(0.025, 0.025, 0.4, 6), MAT.bamboo, 0, cy - 0.3, 0.42, g); pipe.rotation.x = 1.1;
      const pot = new THREE.Group(); pot.position.set(0, cy - 0.72, 0.55); g.add(pot);
      const body = add(new THREE.SphereGeometry(0.22, 14, 10), MAT.clay, 0, 0, 0, pot); body.scale.y = 0.95;
      add(new THREE.CylinderGeometry(0.1, 0.13, 0.12, 12), MAT.clayD, 0, 0.24, 0, pot);
      add(new THREE.TorusGeometry(0.29, 0.012, 5, 20), MAT.trunk, 0, cy - 0.46, 0.27, g).rotation.x = Math.PI / 2; // rope ring around trunk
      const rope = add(new THREE.CylinderGeometry(0.008, 0.008, 0.3, 4), MAT.trunk, 0, 0.42, -0.05, pot); rope.rotation.x = -0.4;
      const skirt = new THREE.Group(); skirt.position.copy(pot.position); skirt.position.y += 0.08; g.add(skirt); skirt.visible = false;
      for (let k = 0; k < 22; k++) { const a = k / 22 * Math.PI * 2; const s = add(new THREE.CylinderGeometry(0.012, 0.012, 0.95, 4), MAT.bamboo, Math.cos(a) * 0.33, 0.15, Math.sin(a) * 0.33, skirt); s.rotation.set(Math.sin(a) * 0.18, 0, -Math.cos(a) * 0.18); }
      for (const yy of [-0.2, 0.45]) { const rg = add(new THREE.TorusGeometry(0.33 + (yy < 0 ? 0.04 : -0.06), 0.012, 4, 22), MAT.trunk, 0, yy, 0, skirt); rg.rotation.x = Math.PI / 2; }
      return { g, pot, skirt, cy };
    }
    return { g };
  };
  const hut = (parent, x, z, rotY = 0, w = 3.4, d = 2.6, roofM = MAT.tin, wallM = MAT.mud) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; parent.add(g);
    add(tbox(w, 2.2, d, 2), wallM, 0, 1.1, 0, g); const rf = add(new THREE.ConeGeometry(Math.hypot(w, d) * 0.62, 1.3, 4), roofM, 0, 2.85, 0, g); rf.rotation.y = Math.PI / 4; rf.scale.set(w / Math.hypot(w, d) * 1.414, 1, d / Math.hypot(w, d) * 1.414);
    add(box(0.8, 1.6, 0.05), MAT.woodD, 0.4, 0.8, d / 2 + 0.03, g); add(box(0.6, 0.5, 0.05), MAT.black, -w * 0.28, 1.4, d / 2 + 0.03, g); return g; };
  const tree = (parent, x, z, h = 5, s = 1, leaf = MAT.leaf) => { add(new THREE.CylinderGeometry(0.14 * s, 0.2 * s, h * 0.5, 7), MAT.trunk, x, h * 0.25, z, parent); const c = add(new THREE.SphereGeometry(1.4 * s, 12, 9), leaf, x, h * 0.62, z, parent); c.scale.y = 0.85; return c; };
  const banana = (parent, x, z, s = 1) => { add(new THREE.CylinderGeometry(0.1 * s, 0.14 * s, 2.2 * s, 8), col('#8a9a4a'), x, 1.1 * s, z, parent); for (let k = 0; k < 6; k++) { const lf = add(box(0.35 * s, 0.03, 1.5 * s), col(k % 2 ? '#5c9a3c' : '#6aaa48'), x, 2.2 * s, z, parent); lf.geometry.translate(0, 0, 0.7 * s); lf.rotation.set(-0.5, k * 1.05, 0); } };
  const haystack = (parent, x, z, s = 1) => { add(new THREE.ConeGeometry(1.1 * s, 2.4 * s, 10), MAT.hay, x, 1.2 * s, z, parent); add(new THREE.CylinderGeometry(0.04, 0.04, 0.8 * s, 5), MAT.trunk, x, 2.6 * s, z, parent); };
  const fence = (parent, x0, x1, z, h = 1.1) => { for (let x = x0; x <= x1; x += 0.22) add(new THREE.CylinderGeometry(0.025, 0.03, h, 5), MAT.bamboo, x, h / 2, z, parent); for (const y of [0.35, 0.85]) { const b = add(new THREE.CylinderGeometry(0.02, 0.02, x1 - x0, 5), MAT.bamboo, (x0 + x1) / 2, y * h, z, parent); b.rotation.z = Math.PI / 2; } };
  const table = (parent, x, z, w = 1.6, d = 0.9, h = 0.76, m = MAT.wood) => { const g = new THREE.Group(); g.position.set(x, 0, z); parent.add(g); add(box(w, 0.07, d), m, 0, h, 0, g); for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(box(0.07, h, 0.07), m, sx * (w / 2 - 0.08), h / 2, sz * (d / 2 - 0.08), g); return g; };
  const clayPot = (parent, x, y, z, s = 1) => { const b = add(new THREE.SphereGeometry(0.22 * s, 12, 9), MAT.clay, x, y + 0.2 * s, z, parent); b.scale.y = 0.9; add(new THREE.CylinderGeometry(0.1 * s, 0.13 * s, 0.1 * s, 10), MAT.clayD, x, y + 0.42 * s, z, parent); return b; };
  const cup = (parent, x, y, z, s = 1) => { add(new THREE.CylinderGeometry(0.045 * s, 0.038 * s, 0.12 * s, 10), MAT.glass, x, y + 0.06 * s, z, parent, { cast: false }); add(new THREE.CylinderGeometry(0.04 * s, 0.035 * s, 0.08 * s, 10), MAT.sapM, x, y + 0.045 * s, z, parent, { cast: false }); };
  const bulb = (parent, x, y, z, c = '#fff4d6', r = 0.07) => skip(add(new THREE.SphereGeometry(r, 10, 8), glow(c), x, y, z, parent, { cast: false }));
  const ground = (g, m = MAT.dirt, w = 120, d = 120) => { const gr = add(new THREE.PlaneGeometry(w, d), m, 0, 0, -d / 2 + 10, g, { cast: false }); gr.rotation.x = -Math.PI / 2; return gr; };
  const hills = (g, seed, n = 8, c1 = '#6f9a48', c2 = '#86ad60') => { const r = P.rng(seed); for (let i = 0; i < n; i++) { const h = add(new THREE.SphereGeometry(14 + r() * 10, 12, 8), col(i % 2 ? c1 : c2), -60 + i * 16, -8, -70 - r() * 20, g, { cast: false }); h.scale.y = 0.6; } };
  const field = (g, seed, z0 = -6, z1 = -40, n = 60) => { const r = P.rng(seed); for (let i = 0; i < n; i++) { const x = (r() - 0.5) * 40, z = z0 + (z1 - z0) * r(); const t = add(new THREE.SphereGeometry(0.2 + r() * 0.2, 6, 4), col(r() < 0.5 ? '#9aa84a' : '#b8a85a'), x, 0.02, z, g, { cast: false }); t.scale.y = 0.4; } };
  const room = (g, w, d, h, wallM, floorM, z0 = -3.2) => { add(tbox(w, h, 0.2, 2), wallM, 0, h / 2, z0, g); for (const s of [-1, 1]) add(tbox(0.2, h, d, 2), wallM, s * w / 2, h / 2, z0 + d / 2, g); const fl = add(new THREE.PlaneGeometry(w, d + 2), floorM, 0, 0, z0 + d / 2, g, { cast: false }); fl.rotation.x = -Math.PI / 2; };
  const dynBoard = (w, h, px = 1024) => { const [c, g2] = cv(px, Math.round(px * h / w)); const t = T(c); return { c, g: g2, t, m: toon({ map: t }), last: '' }; };
  const logoM = signM(logoPlaque(logoImg));
  const winTex = (top, bot, extra) => canvasTex(512, 512, (g) => { const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, top); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, 512, 512); if (extra) extra(g); g.strokeStyle = '#3a2a22'; g.lineWidth = 26; g.strokeRect(0, 0, 512, 512); g.lineWidth = 14; g.beginPath(); g.moveTo(256, 0); g.lineTo(256, 512); g.moveTo(0, 256); g.lineTo(512, 256); g.stroke(); });
  const moonStars = (g) => { g.fillStyle = '#fff6d8'; g.beginPath(); g.arc(380, 120, 52, 0, 7); g.fill(); for (let i = 0; i < 30; i++) { g.fillStyle = '#fff'; g.fillRect((i * 97) % 512, (i * 53) % 220, 3, 3); } };
  const palmsLine = (g) => { for (let i = 0; i < 6; i++) { const x = 30 + i * 90; g.strokeStyle = '#2f4a2a'; g.lineWidth = 8; g.beginPath(); g.moveTo(x, 512); g.lineTo(x + 6, 330); g.stroke(); for (let k = 0; k < 7; k++) { g.beginPath(); g.moveTo(x + 6, 330); g.quadraticCurveTo(x + 6 + Math.cos(k) * 40, 300, x + 6 + Math.cos(k * 0.9) * 70, 330 + Math.sin(k) * 20); g.stroke(); } } };
  const moon = (g, x, y, z) => skip(add(new THREE.CircleGeometry(4, 24), glow('#fff3c8'), x, y, z, g, { cast: false }));
  const stars = (g, seed) => { const r = P.rng(seed), sm = glow('#ffffff'); for (let i = 0; i < 160; i++) { const a = (r() - 0.5) * 2.4, e = 0.15 + r() * 0.9, d = 300; skip(add(new THREE.SphereGeometry(0.5 + r() * 0.7, 4, 3), sm, Math.sin(a) * Math.cos(e) * d, Math.sin(e) * d, -Math.cos(a) * Math.cos(e) * d, g, { cast: false })); } };

  // ================= yard: village courtyard (morning fog + sunrise end) =================
  { const g = set('yard'); ground(g, MAT.dirt); hills(g, 3);
    hut(g, -1.6, -5.2, 0.1, 3.6, 2.6, MAT.tin); hut(g, 3.6, -6.5, -0.4, 3.0, 2.4, MAT.thatch, MAT.mud2);
    plane(1.2, 0.5, logoM, -1.6 + 0.9, 2.0, -3.87, g); // JR logo plaque on the hut wall
    palm(g, -3.4, -3.2, 6.5, 2); palm(g, 2.4, -3.6, 5.6, 3); palm(g, 5.2, -9, 7, 4); palm(g, -6.5, -9, 6.2, 5); palm(g, 0.6, -12, 7.2, 6);
    haystack(g, 4.3, -3.2, 1.0); fence(g, -6, -2.4, -2.2); banana(g, -5.2, -4.4, 1.1); tree(g, 8, -12, 6, 1.4); tree(g, -9, -14, 7, 1.6);
    const mora = new THREE.Group(); mora.position.set(-1.3, 0, -1.6); g.add(mora); add(new THREE.CylinderGeometry(0.22, 0.26, 0.42, 10), MAT.bamboo, 0, 0.21, 0, mora);
    // bhar: bamboo pole on two posts with sap pots hanging (seller's load)
    const bh = new THREE.Group(); bh.position.set(1.4, 0, -2.4); g.add(bh); const pl = add(new THREE.CylinderGeometry(0.03, 0.03, 2.0, 6), MAT.bamboo, 0, 1.0, 0, bh); pl.rotation.z = Math.PI / 2;
    for (const sx of [-0.85, 0.85]) { add(new THREE.CylinderGeometry(0.03, 0.03, 1.0, 5), MAT.bamboo, sx, 0.5, -0.15, bh); clayPot(bh, sx * 0.7, 0.32, 0, 1.0); }
    clayPot(g, 0.6, 0, -2.0, 0.9); clayPot(g, 0.95, 0, -1.85, 0.75);
    // morning fog billboards (soft white planes, no ink)
    for (let i = 0; i < 6; i++) { const f = skip(add(new THREE.PlaneGeometry(14, 2.2), ghost('#ffffff', 0.32), -6 + i * 2.4, 1.0 + (i % 2) * 0.6, -7 - i * 1.6, g, { cast: false })); }
    // breakfast bowls for the ending (shown only in the end shot)
    const bowls = new THREE.Group(); bowls.position.set(0.2, 0, -1.3); g.add(bowls); ST.bowls = bowls; bowls.visible = false;
    table(bowls, 0, 0, 1.4, 0.7, 0.5, MAT.woodL); for (const [x, z] of [[-0.45, 0.1], [0, -0.1], [0.45, 0.1]]) { add(new THREE.SphereGeometry(0.13, 12, 8, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), MAT.white, x, 0.68, z, bowls); add(new THREE.CircleGeometry(0.11, 14), MAT.sapM, x, 0.66, z, bowls).rotation.x = -Math.PI / 2; }
    add(new THREE.CylinderGeometry(0.24, 0.2, 0.3, 14), MAT.steel, 0, 0.7, -0.25, bowls);
  }

  // ================= lab: explain (night-blue) =================
  { const g = set('lab'); room(g, 7, 6, 3.6, MAT.wallB, MAT.tileB, -3.0);
    const bench = table(g, 0, -1.6, 3.2, 1.0, 0.9, MAT.white);
    const ms = new THREE.Group(); ms.position.set(-1.1, 0.94, -1.7); g.add(ms); add(box(0.35, 0.06, 0.3), MAT.black, 0, 0.03, 0, ms); add(box(0.08, 0.6, 0.08), MAT.black, -0.1, 0.33, 0, ms);
    const tube = add(new THREE.CylinderGeometry(0.06, 0.05, 0.4, 10), MAT.black, 0.02, 0.55, 0, ms); tube.rotation.z = -0.4; add(box(0.3, 0.03, 0.25), MAT.steel, 0.05, 0.25, 0, ms);
    for (let i = 0; i < 5; i++) add(new THREE.CylinderGeometry(0.04, 0.04, 0.22, 8), toon({ color: ['#7ac74f', '#f2c14e', '#7fb2d9', '#e88ac0', '#f4f1ea'][i], transparent: true, opacity: 0.8 }), 0.75 + i * 0.12, 1.05, -1.85, g);
    for (const y of [1.6, 2.2, 2.8]) { add(box(3.0, 0.05, 0.35), MAT.woodL, 1.6, y, -2.75, g); for (let i = 0; i < 9; i++) add(new THREE.CylinderGeometry(0.06, 0.06, 0.24 + (i % 3) * 0.05, 8), toon({ color: ['#9cc6e6', '#d8e8d0', '#f2e2b0'][i % 3], transparent: true, opacity: 0.85 }), 0.4 + i * 0.3, y + 0.15, -2.7, g); }
    plane(1.4, 1.1, flatTex(winTex('#0e1430', '#26365e', (gg) => { moonStars(gg); palmsLine(gg); })), -2.0, 2.1, -2.88, g);
    for (const x of [-1.5, 1.5]) skip(add(box(1.2, 0.05, 0.12), glow('#eaf6ff'), x, 3.5, -1.5, g, { cast: false }));
  }

  // ================= grove: date-palm grove (afternoon / night / IR / dusk) =================
  { const g = set('grove'); ground(g, MAT.grass); hills(g, 9); field(g, 11);
    const hero = palm(g, 0, -2.2, 5.2, 11, { cut: true, cutY: 2.78, droop: 0.45 }); ST.pot = hero.pot; ST.skirt = hero.skirt; ST.cutY = hero.cy;
    ST.ladder = new THREE.Group(); g.add(ST.ladder);
    const r = P.rng(12); const spots = [];
    for (let i = 0; i < 16; i++) { let x, z, ok = false; for (let t = 0; t < 30 && !ok; t++) { x = (r() - 0.5) * 22; z = -3 - r() * 22; ok = Math.hypot(x, z + 2.2) > 2.2 && spots.every(([a, b]) => Math.hypot(a - x, b - z) > 2.2) && !(Math.abs(x) < 1.6 && z > -5); } if (!ok) continue; spots.push([x, z]);
      const p = palm(g, x, z, 4.6 + r() * 3.0, 20 + i, { cut: i % 3 === 0, cutY: 2.6 + r(), droop: 0.6 }); }
    const trapPalm = palm(g, 1.5, -0.4, 5.6, 40, { droop: 0.3 }); // the palm with the camera trap
    const trap = new THREE.Group(); trap.position.set(1.27, 2.05, -0.59); trap.rotation.y = 0.74; g.add(trap); ST.trap = trap; trap.visible = false;
    add(box(0.22, 0.3, 0.14), col('#7a8a52'), 0, 0, 0, trap); add(new THREE.CylinderGeometry(0.07, 0.07, 0.04, 14), col('#c9ccd2'), 0, 0.04, -0.08, trap).rotation.x = Math.PI / 2; add(new THREE.CylinderGeometry(0.045, 0.045, 0.05, 14), MAT.black, 0, 0.04, -0.09, trap).rotation.x = Math.PI / 2; for (let k = 0; k < 3; k++) add(new THREE.SphereGeometry(0.014, 6, 5), col('#6a2a2a'), -0.05 + k * 0.05, -0.08, -0.075, trap);
    const strap = add(new THREE.TorusGeometry(0.27, 0.015, 4, 20), MAT.black, 0, 0, 0.3, trap); strap.rotation.x = Math.PI / 2;
    ST.trapLed = skip(add(new THREE.SphereGeometry(0.018, 6, 5), glow('#ff3020'), 0.07, 0.11, -0.08, trap, { cast: false }));
    hut(g, -6, -12, 0.5, 3.4, 2.6, MAT.thatch, MAT.mud2); hut(g, 7, -16, -0.3); haystack(g, -3.4, -6.5, 0.9); tree(g, -10, -20, 7, 1.6); tree(g, 11, -22, 7, 1.8);
    ST.moon = moon(g, -30, 60, -200); ST.stars = new THREE.Group(); g.add(ST.stars); stars(ST.stars, 3);
    // climbing rope loop the gachhi uses (visible in the afternoon)
    const loop = add(new THREE.TorusGeometry(0.42, 0.02, 4, 20), MAT.trunk, 0, 1.2, -2.0, g); loop.rotation.x = Math.PI / 2 - 0.3; ST.loop = loop;
    const sickle = add(box(0.03, 0.02, 0.3), MAT.steel, 0, 0, 0, g); sickle.visible = false;
    for (let i = 0; i < 3; i++) clayPot(g, -1.3 + i * 0.35, 0, -1.6 + (i % 2) * 0.2, 0.75); // empty pots waiting at the foot
  }

  // ================= banyan: bats roost at night =================
  { const g = set('banyan'); ground(g, MAT.grass); hills(g, 21, 8, '#2f4a3a', '#3a5a44');
    const tr = add(new THREE.CylinderGeometry(0.7, 1.0, 4.5, 12), MAT.trunk, 0.6, 2.25, -8, g);
    for (let k = 0; k < 7; k++) { const a = k * 0.9; const br = add(new THREE.CylinderGeometry(0.12, 0.28, 3.6, 7), MAT.trunk, Math.cos(a) * 1.6, 4.6, -6.5 + Math.sin(a) * 1.0, g); br.rotation.set(Math.sin(a) * 0.9, 0, -Math.cos(a) * 0.9); }
    for (let k = 0; k < 9; k++) { const c = add(new THREE.SphereGeometry(2.0 + (k % 3) * 0.4, 12, 9), col(k % 2 ? '#2f5a34' : '#3a6a3a'), -4 + (k % 5) * 2, 6.4 + (k % 2) * 0.8, -7.5 + Math.floor(k / 5) * 1.5, g); c.scale.y = 0.6; }
    for (let k = 0; k < 10; k++) add(new THREE.CylinderGeometry(0.03, 0.03, 3.5, 4), MAT.trunk, -3.5 + k * 0.8, 3.0, -5.4 - (k % 3) * 0.4, g); // aerial roots
    // the bare branch the bats hang from (in front of the canopy)
    const limb = add(new THREE.CylinderGeometry(0.08, 0.11, 4.0, 8), MAT.trunk, 0.1, 2.9, -2.6, g); limb.rotation.z = Math.PI / 2 + 0.05;
    const lp = add(new THREE.CylinderGeometry(0.1, 0.13, 3.2, 8), MAT.trunk, 1.9, 4.0, -4.6, g); lp.rotation.set(0.6, 0, 0.5);
    moon(g, 40, 70, -200); stars(g, 5); hut(g, -7, -14, 0.3, 3.4, 2.6, MAT.thatch, MAT.mud2); palm(g, 6, -10, 6, 7); palm(g, -9, -9, 5.5, 8); palm(g, 9, -15, 7, 9);
    hut(g, 4.5, -16, -0.5);
  }

  // ================= stall: morning sap stall at the bazaar (+ afternoon calendar) =================
  { const g = set('stall'); ground(g, MAT.dirt);
    const st = new THREE.Group(); st.position.set(0, 0, -2.4); g.add(st);
    add(box(2.6, 0.8, 0.7), MAT.woodL, 0, 0.4, 0, st); add(tbox(2.8, 2.6, 0.12, 2), MAT.tin, 0, 1.3, -0.9, st);
    const aw = add(box(3.0, 0.05, 1.4), MAT.tin, 0, 2.55, -0.25, st); aw.rotation.x = -0.18; for (const sx of [-1.35, 1.35]) add(box(0.07, 2.5, 0.07), MAT.woodD, sx, 1.25, 0.4, st);
    plane(1.8, 0.48, signM(signTex([TEXT.stallSign], '#f2c14e', '#241726')), 0, 2.2, -0.82, st);
    plane(0.9, 0.38, logoM, 0.9, 1.6, -0.83, st);
    for (let i = 0; i < 3; i++) clayPot(st, -1.0 + i * 0.45, 0.8, -0.1, 0.9); for (let i = 0; i < 6; i++) cup(st, 0.3 + (i % 3) * 0.2, 0.8, 0.1 + Math.floor(i / 3) * 0.14, 1.4);
    // calendar on the stall wall (for the afternoon shot)
    plane(0.9, 0.9, signM(calendarTex(TEXT)), -0.85, 1.55, -0.83, st);
    // neighbours: vegetable stall, tea kettle, bicycle-van, shop row behind
    const vs = new THREE.Group(); vs.position.set(-3.3, 0, -3.2); g.add(vs); add(box(1.6, 0.6, 0.8), MAT.wood, 0, 0.3, 0, vs); for (let i = 0; i < 14; i++) add(new THREE.SphereGeometry(0.1, 8, 6), col(['#c0392b', '#4aa36b', '#e08a2e', '#8e5aa8'][i % 4]), -0.6 + (i % 7) * 0.2, 0.68, -0.2 + Math.floor(i / 7) * 0.3, vs);
    const van = new THREE.Group(); van.position.set(3.2, 0, -2.8); van.rotation.y = -0.5; g.add(van); add(box(1.4, 0.08, 1.0), MAT.woodL, 0, 0.62, 0, van);
    for (const [wx, wz] of [[-0.5, 0.55], [-0.5, -0.55], [0.9, 0]]) { const w = add(new THREE.TorusGeometry(0.28, 0.035, 6, 18), MAT.black, wx, 0.3, wz, van); }
    for (let i = 0; i < 3; i++) clayPot(van, -0.4 + i * 0.4, 0.66, 0, 0.8);
    const bases = ['#e8c9a0', '#d9e2cf', '#f0d7c4', '#cfd8e6', '#e9e0b8'];
    for (let i = 0; i < 7; i++) { const w = 2.4 + (i % 3) * 0.6; add(tbox(w, 3.2 + (i % 2) * 1.2, 2, 2), col(bases[i % 5]), -8 + i * 2.7, (3.2 + (i % 2) * 1.2) / 2, -8, g); add(box(w * 0.8, 0.5, 0.05), col(['#c0392b', '#2f6fb5', '#4aa36b'][i % 3]), -8 + i * 2.7, 2.3, -6.97, g); }
    tree(g, 6, -9, 6, 1.3); palm(g, -6, -6, 6, 31); for (let i = 0; i < 4; i++) bulb(g, -1.2 + i * 0.8, 2.3, -1.9, '#fff0c0', 0.05);
  }

  // ================= sickroom: tin room at night (lantern) =================
  { const g = set('sickroom'); room(g, 6, 5, 3.0, MAT.tin, MAT.dirt, -3.0);
    const bd = new THREE.Group(); bd.position.set(-0.4, 0, -2.0); g.add(bd); add(box(2.0, 0.08, 1.3), col('#c9a06a'), 0, 0.48, 0, bd); for (const sx of [-0.92, 0.92]) for (const sz of [-0.58, 0.58]) add(box(0.08, 0.48, 0.08), MAT.wood, sx, 0.24, sz, bd);
    add(box(1.95, 0.1, 1.25), MAT.kantha, 0, 0.57, 0, bd); add(box(0.5, 0.14, 0.35), MAT.white, -0.65, 0.68, -0.35, bd);
    const lan = new THREE.Group(); lan.position.set(1.5, 0, -2.3); g.add(lan); add(box(0.5, 0.6, 0.5), MAT.wood, 0, 0.3, 0, lan); add(new THREE.CylinderGeometry(0.08, 0.1, 0.25, 8), ghost('#ffe0a0', 0.7), 0, 0.75, 0, lan); bulb(lan, 0, 0.75, 0, '#ffd27a', 0.06);
    add(new THREE.CylinderGeometry(0.1, 0.1, 0.22, 10), MAT.steel, 1.35, 0.71, -2.3, g); // water glass/tin mug
    const p1 = [-2.9, 2.0, -2.4], p2 = [-2.9, 2.0, 0.4]; ['#c25a7a', '#3d7bd9', '#f2c14e'].forEach((c, i) => add(box(0.02, 0.6, 0.45), col(c), -2.88, 1.65, -1.9 + i * 0.6, g));
    for (let i = 0; i < 3; i++) { const pt = add(new THREE.SphereGeometry(0.18 + i * 0.03, 12, 10), MAT.clay, 2.4, 0.18 + i * 0.36, -2.6, g); pt.scale.y = 0.9; }
    plane(0.9, 0.9, flatTex(winTex('#0b1026', '#1f2c55', (gg) => { moonStars(gg); palmsLine(gg); })), 0.4, 1.8, -2.88, g);
    add(box(0.8, 0.05, 0.25), MAT.woodD, -1.6, 1.9, -2.85, g); for (let i = 0; i < 4; i++) add(box(0.1, 0.25, 0.15), col(['#c0392b', '#2f6fb5', '#f2c14e', '#4aa36b'][i]), -1.9 + i * 0.18, 2.05, -2.82, g);
  }

  // ================= ward: hospital isolation room (day) =================
  { const g = set('ward'); room(g, 7, 6, 3.4, MAT.wallC, MAT.tile, -3.2);
    const b = new THREE.Group(); b.position.set(-0.6, 0, -2.2); g.add(b); add(box(1.1, 0.08, 2.0), MAT.steel, 0, 0.6, 0, b); for (const sx of [-0.5, 0.5]) for (const sz of [-0.95, 0.95]) add(box(0.05, 0.6, 0.05), MAT.steel, sx, 0.3, sz, b);
    add(box(1.05, 0.12, 1.9), col('#7fb2d9'), 0, 0.7, 0.05, b); add(box(0.5, 0.12, 0.35), MAT.white, 0, 0.8, -0.75, b);
    const lump = add(new THREE.CapsuleGeometry(0.26, 0.9, 4, 10), col('#7fb2d9'), 0, 0.88, 0.2, b); lump.rotation.x = Math.PI / 2; lump.scale.set(1.35, 1, 0.55);
    add(new THREE.SphereGeometry(0.17, 12, 10), col('#c48a5f'), 0, 0.93, -0.62, b);
    const iv = new THREE.Group(); iv.position.set(-1.4, 0, -2.8); g.add(iv); add(new THREE.CylinderGeometry(0.02, 0.02, 2.0, 6), MAT.steel, 0, 1.0, 0, iv); add(box(0.18, 0.28, 0.06), ghost('#dff2ff', 0.8), 0, 1.85, 0, iv);
    plane(1.4, 1.2, flatTex(winTex('#8fc0ec', '#e8f0f8', (gg) => palmsLine(gg))), 1.6, 2.0, -3.08, g);
    plane(0.9, 1.2, signM(signTex([TEXT.isoSign, TEXT.isoSub], '#fff3d6', '#c0392b', 512, 680)), -0.6, 2.2, -3.08, g);
    add(box(0.6, 0.9, 0.45), MAT.white, 1.4, 0.45, -2.6, g); add(box(0.04, 0.4, 0.04), MAT.steel, 1.4, 1.1, -2.6, g);
    for (const x of [-1.5, 1.5]) skip(add(box(1.2, 0.05, 0.12), glow('#eaf6ff'), x, 3.35, -1.5, g, { cast: false }));
  }

  // ================= office: health office at dusk with the data board =================
  { const g = set('office'); room(g, 8, 6, 3.6, MAT.wallA, MAT.tile, -3.2);
    const cb = dynBoard(2.0, 1.25); plane(2.0, 1.25, cb.m, -1.2, 2.2, -3.08, g); add(box(2.15, 1.4, 0.06), MAT.wood, -1.2, 2.2, -3.14, g); ST.board = cb;
    { // wall dressing around the chart spot (no empty wall): pinboard with notes, clock, health poster, water filter
      const pin = canvasTex(1024, 448, (gg) => { gg.fillStyle = '#c9a06a'; gg.fillRect(0, 0, 1024, 448); gg.strokeStyle = '#6a4a32'; gg.lineWidth = 22; gg.strokeRect(11, 11, 1002, 426); const r = P.rng(77), cs = ['#fbf5e6', '#f2c14e', '#bcd6ee', '#f8d0dc', '#d9efd2'];
        for (let i = 0; i < 9; i++) { const x = 50 + (i % 5) * 190 + r() * 20, y = 40 + Math.floor(i / 5) * 200 + r() * 20; gg.save(); gg.translate(x + 70, y + 80); gg.rotate((r() - 0.5) * 0.2); gg.fillStyle = cs[i % 5]; gg.fillRect(-70, -80, 140, 160); gg.fillStyle = '#9a9384'; for (let k = 0; k < 4; k++) gg.fillRect(-50, -40 + k * 28, 100 - (k % 2) * 30, 8); gg.fillStyle = '#c0392b'; gg.beginPath(); gg.arc(0, -66, 9, 0, 7); gg.fill(); gg.restore(); } });
      plane(1.8, 0.8, signM(pin), 1.0, 1.15, -3.06, g);
      const clk = canvasTex(256, 256, (gg) => { gg.fillStyle = '#241726'; gg.beginPath(); gg.arc(128, 128, 124, 0, 7); gg.fill(); gg.fillStyle = '#fbf5e6'; gg.beginPath(); gg.arc(128, 128, 110, 0, 7); gg.fill(); gg.strokeStyle = '#241726'; gg.lineWidth = 10; gg.lineCap = 'round'; gg.beginPath(); gg.moveTo(128, 128); gg.lineTo(128, 60); gg.moveTo(128, 128); gg.lineTo(180, 150); gg.stroke(); });
      const ck = plane(0.42, 0.42, toon({ map: T(clk), transparent: true, alphaTest: 0.5 }), 0.15, 2.95, -3.06, g);
      plane(0.7, 0.95, signM(signTex([TEXT.posterA, TEXT.posterB], '#e2f4e6', '#2f6f4a', 512, 700)), 2.2, 2.15, -3.06, g);
      const wf = new THREE.Group(); wf.position.set(2.0, 0, -2.75); g.add(wf); add(box(0.45, 0.8, 0.4), MAT.white, 0, 0.4, 0, wf); add(new THREE.CylinderGeometry(0.17, 0.17, 0.45, 12), toon({ color: '#9cc6e6', transparent: true, opacity: 0.8 }), 0, 1.03, 0, wf);
    }
    table(g, -1.6, -1.8, 1.6, 0.8, 0.76, MAT.woodL); add(box(0.5, 0.32, 0.04), MAT.black, -1.6, 1.0, -2.0, g); for (let i = 0; i < 4; i++) add(box(0.3, 0.06, 0.4), col(['#f2c14e', '#7fb2d9', '#e8823a', '#f4f1ea'][i]), -1.15, 0.82 + i * 0.06, -1.7, g);
    for (const y of [0.6, 1.3, 2.0]) { add(box(1.2, 0.05, 0.4), MAT.wood, 2.8, y, -2.8, g); for (let i = 0; i < 6; i++) add(box(0.14, 0.32, 0.3), col(['#c0392b', '#2f6fb5', '#f2c14e', '#4aa36b', '#8e5aa8', '#e08a2e'][(i + y * 10) % 6 | 0]), 2.35 + i * 0.18, y + 0.18, -2.8, g); }
    plane(1.1, 1.1, flatTex(winTex('#3b3f7a', '#ff9e6e', (gg) => palmsLine(gg))), -2.9, 2.0, -3.08, g);
    const pl = new THREE.Group(); g.add(pl); add(new THREE.CylinderGeometry(0.2, 0.14, 0.32, 10), MAT.clay, -3.3, 0.16, -2.6, pl); for (let k = 0; k < 5; k++) { const l = add(new THREE.SphereGeometry(0.18, 8, 6), MAT.leaf, -3.3 + Math.cos(k * 1.26) * 0.12, 0.48 + (k % 2) * 0.14, -2.6 + Math.sin(k * 1.26) * 0.12, pl); l.scale.set(1, 1.5, 0.6); }
    for (const x of [-1.5, 1.5]) skip(add(box(1.2, 0.05, 0.12), glow('#fff4dc'), x, 3.5, -1.5, g, { cast: false }));
  }

  // ================= pharmacy (day) =================
  { const g = set('pharmacy'); room(g, 7, 6, 3.4, MAT.wallB, MAT.tileB, -3.2);
    plane(5.8, 2.6, signM(medBoxes()), 0, 1.75, -3.08, g);
    add(box(4.0, 1.0, 0.6), MAT.white, 0, 0.5, -1.1, g); add(box(4.1, 0.06, 0.7), col('#2f8f6a'), 0, 1.03, -1.1, g);
    // the two labelled empty slots (vaccine / medicine)
    plane(0.85, 0.56, signM(signTex([TEXT.vaccine, TEXT.none], '#fbf5e6', '#c0392b', 640, 420)), -0.5, 2.45, -3.0, g);
    plane(0.85, 0.56, signM(signTex([TEXT.medicine, TEXT.none], '#fbf5e6', '#c0392b', 640, 420)), 0.5, 2.45, -3.0, g);
    plane(1.6, 0.42, signM(signTex([TEXT.pharmacy], '#2f8f6a', '#ffffff')), 0, 3.15, -3.06, g);
    plane(0.9, 0.38, logoM, 2.4, 3.1, -3.06, g);
    for (let i = 0; i < 5; i++) add(box(0.16, 0.12, 0.1), col(['#e9f2fb', '#fff3d6', '#f8e6ee'][i % 3]), -1.4 + i * 0.25, 1.12, -1.0, g);
    add(box(0.3, 0.25, 0.25), MAT.black, 1.5, 1.18, -1.1, g); // cash box
    for (const x of [-1.5, 1.5]) skip(add(box(1.2, 0.05, 0.12), glow('#eaf6ff'), x, 3.35, -1.5, g, { cast: false }));
  }

  // ================= teastall: roadside tea stall at evening =================
  { const g = set('teastall'); ground(g, MAT.dirt);
    const st = new THREE.Group(); st.position.set(0.3, 0, -2.8); g.add(st); add(tbox(2.6, 2.5, 0.12, 2), MAT.tin, 0, 1.25, -0.8, st); add(box(1.8, 0.9, 0.6), MAT.woodL, 0, 0.45, 0, st);
    const aw = add(box(2.9, 0.05, 1.3), MAT.tin, 0, 2.45, -0.25, st); aw.rotation.x = -0.18;
    const ket = add(new THREE.CylinderGeometry(0.16, 0.2, 0.3, 12), MAT.steel, -0.5, 1.05, 0, st); add(new THREE.CylinderGeometry(0.2, 0.18, 0.15, 10), MAT.black, -0.5, 0.95, 0, st);
    for (let i = 0; i < 4; i++) add(new THREE.CylinderGeometry(0.15, 0.15, 0.3, 10), toon({ color: '#f2e2b0', transparent: true, opacity: 0.75 }), 0.1 + i * 0.3, 1.05, -0.1, st); // biscuit jars
    plane(1.5, 0.42, signM(signTex([TEXT.teaSign], '#c0392b', '#ffffff')), 0, 2.15, -0.73, st);
    plane(0.8, 0.34, logoM, 0.85, 1.6, -0.73, st);
    bulb(st, 0, 2.2, 0.2, '#ffd27a', 0.07);
    const bench = new THREE.Group(); bench.position.set(-1.6, 0, -1.4); g.add(bench); add(box(1.8, 0.07, 0.35), MAT.wood, 0, 0.45, 0, bench); for (const sx of [-0.8, 0.8]) add(box(0.07, 0.45, 0.3), MAT.wood, sx, 0.22, 0, bench);
    const bases = ['#5a5a7a', '#6a5a6a', '#4a5a6a']; for (let i = 0; i < 6; i++) { add(tbox(2.6, 3.4 + (i % 2), 2, 2), col(bases[i % 3]), -7 + i * 2.8, (3.4 + (i % 2)) / 2, -7, g); for (let k = 0; k < 3; k++) skip(add(box(0.4, 0.5, 0.02), glow(k % 2 ? '#ffd58a' : '#8fb0d8'), -7.6 + i * 2.8 + k * 0.6, 2.2 + (k % 2) * 0.9, -5.98, g, { cast: false })); }
    const pole = (x, z) => { add(new THREE.CylinderGeometry(0.09, 0.13, 7.5, 8), col('#7d7a74'), x, 3.75, z, g); add(box(1.4, 0.1, 0.1), col('#7d7a74'), x, 7.0, z, g); }; pole(3.5, -4.2); pole(-4.5, -4.2);
    for (const y of [6.9, 6.6]) { const w = add(new THREE.CylinderGeometry(0.015, 0.015, 8, 4), MAT.black, -0.5, y - 0.3, -4.2, g); w.rotation.z = Math.PI / 2; }
    ST.rickshaw = new THREE.Group(); ST.rickshaw.position.set(3.0, 0, -2.0); ST.rickshaw.rotation.y = -1.2; g.add(ST.rickshaw);
    for (const [wx, wz] of [[-0.55, 0.55], [-0.55, -0.55], [1.05, 0]]) add(new THREE.TorusGeometry(0.33, 0.04, 6, 20), MAT.black, wx, 0.36, wz, ST.rickshaw);
    add(box(0.8, 0.08, 1.0), col('#2f6fb5'), -0.55, 0.75, 0, ST.rickshaw); const hd = add(new THREE.SphereGeometry(0.62, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), col('#c0392b'), -0.75, 1.35, 0, ST.rickshaw); hd.scale.set(0.9, 0.9, 0.85); hd.rotation.z = 0.5;
    add(box(1.4, 0.05, 0.05), MAT.black, 0.3, 0.8, 0, ST.rickshaw);
  }

  // ================= kitchen: clay stove, boiling sap (morning) =================
  { const g = set('kitchen'); ground(g, MAT.dirt); room(g, 6, 5, 2.6, MAT.mud, MAT.dirt, -3.0);
    const ch = new THREE.Group(); ch.position.set(0.1, 0, -1.7); g.add(ch); add(new THREE.CylinderGeometry(0.42, 0.5, 0.45, 14), MAT.mud2, 0, 0.22, 0, ch);
    skip(add(new THREE.CircleGeometry(0.16, 12), glow('#ff8a2a'), 0, 0.18, 0.47, ch, { cast: false }));
    const dek = add(new THREE.CylinderGeometry(0.36, 0.3, 0.36, 16), MAT.steel, 0, 0.63, 0, ch); const sap = add(new THREE.CircleGeometry(0.34, 16), MAT.sapM, 0, 0.8, 0, ch); sap.rotation.x = -Math.PI / 2; ST.boilSap = sap;
    const spoon = add(new THREE.CylinderGeometry(0.015, 0.015, 0.8, 5), MAT.woodD, -0.2, 0.95, 0, ch); spoon.rotation.z = 0.6; ST.spoon = spoon;
    for (let i = 0; i < 6; i++) add(box(0.08, 0.08, 0.7), MAT.trunk, -1.3 + (i % 3) * 0.12, 0.04 + Math.floor(i / 3) * 0.08, -1.6, g); // firewood
    for (let i = 0; i < 4; i++) clayPot(g, 1.4 + (i % 2) * 0.4, 0, -2.5 + Math.floor(i / 2) * 0.4, 0.75);
    add(box(1.4, 0.05, 0.3), MAT.woodD, -1.4, 1.6, -2.85, g); for (let i = 0; i < 5; i++) add(new THREE.CylinderGeometry(0.08, 0.08, 0.18, 10), col(['#c0392b', '#f2c14e', '#9aa3ad', '#4aa36b', '#e08a2e'][i]), -1.9 + i * 0.25, 1.72, -2.82, g);
    plane(1.0, 0.8, flatTex(winTex('#8fc0ec', '#ffe2b0', (gg) => palmsLine(gg))), 1.3, 1.6, -2.88, g);
  }

  // ================= orchard: mango tree, fallen fruit, tubewell (day) =================
  { const g = set('orchard'); ground(g, MAT.grass); hills(g, 41); field(g, 42, -8, -40, 40);
    const tr = add(new THREE.CylinderGeometry(0.28, 0.4, 3.2, 10), MAT.trunk, -1.6, 1.6, -3.4, g);
    for (let k = 0; k < 6; k++) { const c = add(new THREE.SphereGeometry(1.4, 12, 9), col(k % 2 ? '#3f7a3a' : '#4a8a42'), -1.6 + Math.cos(k) * 1.2, 3.6 + (k % 2) * 0.5, -3.4 + Math.sin(k) * 0.8, g); c.scale.y = 0.8; }
    for (let k = 0; k < 10; k++) add(new THREE.SphereGeometry(0.08, 8, 6), col('#f2b234'), -2.6 + (k % 5) * 0.5, 2.8 + (k % 3) * 0.3, -2.6 - (k % 2) * 0.4, g);
    // tubewell on a small concrete platform
    const tw = new THREE.Group(); tw.position.set(1.3, 0, -2.0); g.add(tw); add(box(1.4, 0.12, 1.4), col('#b9b4aa'), 0, 0.06, 0, tw);
    add(new THREE.CylinderGeometry(0.07, 0.07, 0.9, 10), col('#3f7a5a'), 0, 0.55, -0.35, tw); add(new THREE.CylinderGeometry(0.11, 0.11, 0.3, 10), col('#3f7a5a'), 0, 1.05, -0.35, tw);
    const sp = add(new THREE.CylinderGeometry(0.035, 0.035, 0.35, 8), col('#3f7a5a'), 0, 0.95, -0.15, tw); sp.rotation.x = Math.PI / 2 - 0.3;
    const hd = add(box(0.05, 0.05, 0.7), col('#3f7a5a'), 0, 1.2, -0.65, tw); hd.rotation.x = -0.4; ST.handle = hd;
    add(new THREE.CylinderGeometry(0.18, 0.15, 0.25, 12), MAT.steel, 0, 0.24, 0.05, tw); // bucket
    hut(g, 4.5, -8, -0.4, 3.4, 2.6, MAT.tin); palm(g, 6.5, -6, 6, 51); palm(g, -6, -9, 6.5, 52); banana(g, 3.2, -4.6, 1.1); banana(g, -4.4, -4.2, 1.0); fence(g, -6, -3, -2.2);
  }
  return { S, ST };
}
