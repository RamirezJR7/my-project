// JR "mosha-na-thakle": hand-drawn cartoon critters (canvas 2D), shared by sets (textures) and story (FX cards).
// Every function draws around the origin; the caller translates/scales. Ink = plum, same flat style as the cast.
const INK = '#241726';
const ell = (g, x, y, rx, ry, rot, fill, lw = 6, stroke = INK) => { g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const line = (g, pts, lw = 6, col = INK) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.lineWidth = lw; g.strokeStyle = col; g.lineCap = g.lineJoin = 'round'; g.stroke(); };

/** Side-view mosquito facing right, ~420 px long. o: { t (wing phase 0..1), male, stripes, body, blood (0..1), pollen } */
export function mosq(g, o = {}) {
  const t = o.t || 0, body = o.body || '#3a3036', wingA = -0.55 + 0.45 * Math.sin(t * Math.PI * 2);
  g.save();
  // legs (behind)
  for (let i = 0; i < 6; i++) { const bx = -18 + i * 14, k = i % 2 ? 1 : -1; line(g, [[bx, 18], [bx - 30 + i * 6, 80 + k * 6], [bx - 70 + i * 22, 175]], 5); }
  // far wing
  g.save(); g.translate(-6, -30); g.rotate(wingA - 0.25); ell(g, -90, 0, 100, 26, 0, 'rgba(205,230,245,.55)', 4); g.restore();
  // abdomen
  const ab = o.blood ? mixHex(body, '#c0392b', o.blood) : body;
  g.save(); g.translate(-125, 22); g.rotate(-0.12);
  ell(g, 0, 0, 120, 34 + (o.blood || 0) * 10, 0, ab, 0);
  if (o.stripes !== false) { g.save(); g.beginPath(); g.ellipse(0, 0, 120, 34 + (o.blood || 0) * 10, 0, 0, Math.PI * 2); g.clip(); g.fillStyle = '#f4f2ec'; for (let k = -3; k <= 3; k++) g.fillRect(k * 34 - 5, -60, 12, 120); g.restore(); }
  ell(g, 0, 0, 120, 34 + (o.blood || 0) * 10, 0, null, 6);
  g.restore();
  // thorax + lyre mark (Aedes look)
  ell(g, 0, 0, 56, 46, 0, body, 6);
  if (o.stripes !== false) { line(g, [[-26, -18], [-8, -32], [14, -30]], 5, '#f4f2ec'); line(g, [[-26, 12], [-6, 0], [18, 4]], 5, '#f4f2ec'); }
  // head, eye, proboscis, antennae
  ell(g, 66, -6, 28, 26, 0, body, 6);
  ell(g, 74, -12, 14, 14, 0, '#151015', 0); ell(g, 79, -17, 5, 5, 0, '#ffffff', 0);
  line(g, [[90, 2], [150, 22], [205, 40]], 6);
  const ant = (dx) => { line(g, [[72, -28], [100 + dx, -82], [118 + dx, -120]], 4);
    if (o.male) for (let k = 0; k < 9; k++) { const u = k / 8, x = 72 + (118 + dx - 72) * u, y = -28 + (-120 + 28) * u; line(g, [[x - 14, y - 4], [x + 14, y + 4]], 3); } };
  ant(0); ant(-26);
  if (o.male) { line(g, [[88, 4], [128, 30], [160, 44]], 4); }
  if (o.pollen) { ell(g, 60, -40, 13, 9, 0.3, '#f2c14e', 4); ell(g, 80, -38, 11, 8, -0.2, '#f2c14e', 4); }
  // near wing
  g.save(); g.translate(-2, -34); g.rotate(wingA); ell(g, -96, 0, 108, 28, 0, 'rgba(225,242,252,.7)', 5); line(g, [[-170, 0], [-30, 0]], 2, 'rgba(36,23,38,.5)'); g.restore();
  g.restore();
}
function mixHex(a, b, k) { const p = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)); const A = p(a), B = p(b); return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * k)).join(',')})`; }

/** Plump shorebird facing right, ~260 px. o: { t (flap phase), fly, col, belly, peck (0..1) } */
export function bird(g, o = {}) {
  const col = o.col || '#8a6a4a', belly = o.belly || '#f1e8d8', peck = o.peck || 0;
  g.save();
  if (!o.fly) { line(g, [[-10, 50], [-14, 120]], 6, '#c9874a'); line(g, [[20, 50], [24, 120]], 6, '#c9874a'); }
  ell(g, 0, 0, 92, 62, 0, col, 7);
  g.save(); g.beginPath(); g.ellipse(0, 0, 92, 62, 0, 0, Math.PI * 2); g.clip(); ell(g, 20, 40, 80, 40, 0, belly, 0); g.restore(); ell(g, 0, 0, 92, 62, 0, null, 7);
  line(g, [[-88, -6], [-140, -24], [-130, 10], [-88, 8]], 6); // tail
  g.save(); g.translate(78, -40 + peck * 40); g.rotate(peck * 0.8);
  ell(g, 0, 0, 40, 38, 0, col, 7); ell(g, 12, -8, 8, 8, 0, '#151015', 0); ell(g, 15, -11, 3, 3, 0, '#fff', 0);
  g.beginPath(); g.moveTo(34, -6); g.lineTo(86, 6); g.lineTo(34, 10); g.closePath(); g.fillStyle = '#e8a33a'; g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); g.restore();
  if (o.fly) { const a = Math.sin((o.t || 0) * Math.PI * 2); g.beginPath(); g.moveTo(-30, -20); g.lineTo(10 - 10 * a, -20 - 130 * a); g.lineTo(40, -20); g.closePath(); g.fillStyle = col; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); }
  else ell(g, -10, -4, 52, 30, -0.15, mixHex(col.length === 7 ? col : '#8a6a4a', '#241726', 0.25), 5);
  g.restore();
}
/** Fish facing right, ~300 px. */
export function fish(g, o = {}) {
  const col = o.col || '#5fa8bf';
  g.save(); g.beginPath(); g.moveTo(-120, 0); g.lineTo(-190, -55); g.lineTo(-180, 0); g.lineTo(-190, 55); g.closePath(); g.fillStyle = col; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke();
  ell(g, 0, 0, 140, 60, 0, col, 7);
  g.save(); g.beginPath(); g.ellipse(0, 0, 140, 60, 0, 0, Math.PI * 2); g.clip(); ell(g, 0, 34, 130, 30, 0, '#e9f1f2', 0); g.strokeStyle = 'rgba(36,23,38,.35)'; g.lineWidth = 3; for (let k = -3; k < 3; k++) { g.beginPath(); g.arc(k * 30, -6, 18, -1.2, 1.2); g.stroke(); } g.restore();
  ell(g, 0, 0, 140, 60, 0, null, 7);
  ell(g, 86, -14, 13, 13, 0, '#fff', 4); ell(g, 90, -14, 6, 6, 0, '#151015', 0);
  line(g, [[118, 14], [100, 20]], 5);
  g.restore();
}
/** Mosquito larva hanging head-down from the surface (siphon up), ~160 px tall. t = wiggle phase. */
export function larva(g, o = {}) {
  const t = o.t || 0, s = Math.sin(t * Math.PI * 2);
  g.save(); const pts = []; for (let i = 0; i <= 8; i++) { const u = i / 8; pts.push([s * 26 * Math.sin(u * Math.PI) , -80 + u * 150]); }
  line(g, pts, 26, INK); line(g, pts, 18, o.col || '#6b5a44');
  for (let i = 1; i < 8; i++) line(g, [[pts[i][0] - 12, pts[i][1]], [pts[i][0] + 12, pts[i][1]]], 3, INK);
  line(g, [[0, -80], [6, -112]], 8, INK);
  ell(g, pts[8][0], 78, 20, 17, 0, '#4a3c2e', 5);
  g.restore();
}
/** Dragonfly nymph (water), ~260 px. */
export function nymph(g, o = {}) {
  const t = o.t || 0;
  g.save();
  for (let i = 0; i < 3; i++) for (const s of [-1, 1]) line(g, [[-20 + i * 30, 0], [-40 + i * 34, s * 50], [-70 + i * 44, s * (80 + 6 * Math.sin(t * 6.28 + i))]], 6);
  ell(g, -60, 0, 90, 34, 0, '#6a7a3a', 7); for (let k = -2; k <= 2; k++) line(g, [[-60 + k * 26, -30], [-60 + k * 26, 30]], 3);
  ell(g, 40, 0, 44, 36, 0, '#7a8a46', 7); ell(g, 74, -22, 16, 14, 0, '#2a3a1a', 4); ell(g, 74, 22, 16, 14, 0, '#2a3a1a', 4);
  g.restore();
}
/** Adult dragonfly, top-ish view, ~420 px. t = wing phase. */
export function dragonfly(g, o = {}) {
  const t = o.t || 0, a = 0.18 * Math.sin(t * Math.PI * 2), col = o.col || '#2f8fb5';
  g.save();
  for (const [y, r] of [[-28, -0.35 + a], [-22, 0.35 - a]]) for (const s of [-1, 1]) { g.save(); g.translate(20 + (y + 28) * 2, 0); g.rotate(s * (Math.PI / 2 + r)); ell(g, 0, -95, 26, 95, 0, 'rgba(220,240,250,.6)', 4); g.restore(); }
  line(g, [[-220, 0], [10, 0]], 16, INK); line(g, [[-218, 0], [8, 0]], 9, col);
  ell(g, 40, 0, 40, 26, 0, col, 6); ell(g, 86, -14, 16, 16, 0, '#1a3a4a', 5); ell(g, 86, 14, 16, 16, 0, '#1a3a4a', 5);
  g.restore();
}
/** Small orchid stem with greenish flowers (bog orchid look), ~700 px tall. */
export function orchid(g, o = {}) {
  g.save(); line(g, [[0, 330], [6, 0], [0, -330]], 12, INK); line(g, [[0, 330], [6, 0], [0, -330]], 7, '#5c8a3c');
  for (const s of [-1, 1]) { g.beginPath(); g.moveTo(0, 320); g.quadraticCurveTo(s * 120, 230, s * 30, 120); g.quadraticCurveTo(s * 20, 220, 0, 320); g.fillStyle = '#4f8a3a'; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); }
  for (let i = 0; i < 6; i++) { const y = -300 + i * 70, s = i % 2 ? 1 : -1; g.save(); g.translate(s * 26, y);
    ell(g, s * 16, 0, 30, 20, s * 0.4, '#b9d88a', 5); ell(g, s * 40, 14, 12, 24, s * 0.2, '#d6e8a8', 4); ell(g, s * 4, -18, 14, 10, 0, '#cfe39a', 4); g.restore(); }
  g.restore();
}
export const INKC = INK;
