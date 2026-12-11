// JR "sundarban-na-thakle": hand-drawn cartoon animals and props (canvas 2D), same flat plum-ink style as the cast.
// Every function draws around the origin (feet/ground at y = +h), the caller translates/scales.
const INK = '#241726';
const ell = (g, x, y, rx, ry, rot, fill, lw = 7, stroke = INK) => { g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const line = (g, pts, lw = 7, col = INK) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.lineWidth = lw; g.strokeStyle = col; g.lineCap = g.lineJoin = 'round'; g.stroke(); };
const poly = (g, pts, fill, lw = 7) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.lineJoin = 'round'; g.stroke(); } };
const leg = (g, x, y, len, sw, w, col) => { const a = sw * 0.35; const kx = x + Math.sin(a) * len * 0.5, ky = y + Math.cos(a) * len * 0.5; line(g, [[x, y], [kx, ky], [kx - Math.sin(a) * 6, y + len]], w + 8); line(g, [[x, y], [kx, ky], [kx - Math.sin(a) * 6, y + len]], w, col); ell(g, kx - Math.sin(a) * 6 + 6, y + len, w * 0.7, w * 0.4, 0, col, 5); };

/** Royal Bengal tiger, side view facing right, ~560 px long, feet at y = 170. o: { t walk phase 0..1, walking, mouth (0..1 snarl), look (-1 back) } */
export function tiger(g, o = {}) {
  const t = o.t || 0, wk = o.walking ? 1 : 0, s = (k) => Math.sin((t + k) * Math.PI * 2) * wk;
  const OR = '#e8862e', WH = '#fbf3e4';
  g.save();
  // far legs
  leg(g, -150, 30, 140, s(0.5), 26, '#c96f22'); leg(g, 120, 30, 140, s(0), 26, '#c96f22');
  // tail
  line(g, [[-220, -10], [-290, -60], [-300, -130], [-270, -160]], 34); line(g, [[-220, -10], [-290, -60], [-300, -130], [-270, -160]], 20, OR);
  [[-262, -42], [-292, -92], [-290, -140]].forEach(([x, y]) => line(g, [[x - 14, y - 4], [x + 14, y + 4]], 7));
  // body
  ell(g, 0, 0, 240, 82, 0, OR, 0);
  g.save(); g.beginPath(); g.ellipse(0, 0, 240, 82, 0, 0, Math.PI * 2); g.clip();
  ell(g, 0, 70, 220, 40, 0, WH, 0);
  for (let k = -5; k <= 5; k++) { const x = k * 40; g.fillStyle = INK; g.beginPath(); g.moveTo(x - 10, -90); g.quadraticCurveTo(x + 18, -30, x - 4, 20); g.lineTo(x + 8, 18); g.quadraticCurveTo(x + 30, -30, x + 6, -90); g.fill(); }
  g.restore(); ell(g, 0, 0, 240, 82, 0, null, 8);
  // near legs
  leg(g, -120, 40, 132, s(0), 30, OR); leg(g, 150, 40, 132, s(0.5), 30, OR);
  // head
  g.save(); g.translate(250, -60); if (o.look === -1) g.scale(-1, 1);
  ell(g, -20, -40, 30, 30, 0, OR, 7); ell(g, -20, -40, 14, 14, 0, WH, 0); // ear
  ell(g, 0, 0, 92, 80, 0, OR, 8);
  g.save(); g.beginPath(); g.ellipse(0, 0, 92, 80, 0, 0, Math.PI * 2); g.clip();
  ell(g, 50, 40, 60, 44, 0, WH, 0); ell(g, -40, 50, 40, 30, 0, WH, 0);
  [[-30, -70, -20, -30], [0, -80, 6, -40], [-70, -30, -40, -10]].forEach(([a, b, c, d]) => line(g, [[a, b], [c, d]], 11));
  g.restore(); ell(g, 0, 0, 92, 80, 0, null, 8);
  ell(g, 30, -18, 13, 15, 0, '#f2c14e', 5); ell(g, 34, -18, 6, 9, 0, INK, 0); ell(g, 37, -22, 3, 3, 0, '#fff', 0);
  poly(g, [[78, 6], [96, 4], [88, 20]], '#c0392b', 5);
  if (o.mouth) { poly(g, [[60, 40], [96, 30], [90, 40 + 24 * o.mouth], [64, 50]], '#7a1f28', 5); line(g, [[70, 38], [72, 46]], 4, '#fff'); }
  else line(g, [[88, 22], [80, 40], [60, 42]], 5);
  for (const yy of [24, 34]) line(g, [[70, yy], [110, yy - 6]], 3);
  g.restore();
  g.restore();
}

/** Spotted deer (chital), side view facing right, ~360 px long, feet at y = 210. o: { t, walking, head (0..1 down = grazing), male } */
export function deer(g, o = {}) {
  const t = o.t || 0, wk = o.walking ? 1 : 0, s = (k) => Math.sin((t + k) * Math.PI * 2) * wk, BR = '#c9864a';
  g.save();
  leg(g, -100, 20, 190, s(0.5), 14, '#a86a38'); leg(g, 100, 20, 190, s(0), 14, '#a86a38');
  ell(g, -160, -20, 22, 14, -0.6, '#fbf3e4', 5); // tail
  ell(g, 0, 0, 160, 58, 0, BR, 8);
  g.save(); g.beginPath(); g.ellipse(0, 0, 160, 58, 0, 0, Math.PI * 2); g.clip(); ell(g, 0, 52, 150, 22, 0, '#f4e6cc', 0);
  for (let i = 0; i < 26; i++) { const x = -130 + (i * 53) % 260, y = -34 + ((i * 29) % 50); ell(g, x, y, 7, 5, 0, '#fbf3e4', 0); } g.restore(); ell(g, 0, 0, 160, 58, 0, null, 8);
  leg(g, -80, 26, 184, s(0), 16, BR); leg(g, 120, 26, 184, s(0.5), 16, BR);
  const hd = o.head || 0; g.save(); g.translate(140, -20); g.rotate(-0.9 + hd * 1.9);
  poly(g, [[-10, -30], [140, -36], [150, 30], [-10, 30]], BR, 8);
  g.translate(160, 0); g.rotate(0.9 - hd * 1.4);
  if (o.male !== false) { line(g, [[-10, -40], [-30, -130], [-60, -170]], 9, '#6a4a2a'); line(g, [[-24, -100], [10, -140]], 8, '#6a4a2a'); line(g, [[10, -40], [10, -130], [30, -170]], 9, '#6a4a2a'); line(g, [[10, -96], [-20, -130]], 8, '#6a4a2a'); }
  ell(g, -14, -40, 16, 30, -0.6, BR, 6); ell(g, 20, 0, 50, 34, 0.2, BR, 8); ell(g, 62, 14, 10, 8, 0, INK, 0); ell(g, 18, -8, 7, 8, 0, INK, 0); ell(g, 20, -10, 2.5, 2.5, 0, '#fff', 0);
  g.restore();
  g.restore();
}

/** Mugger/saltwater crocodile, side view facing right, ~620 px, belly at y = 40. o: { jaw (0..1), t (tail sway) } */
export function croc(g, o = {}) {
  const GR = '#6a8a4a', t = o.t || 0, j = o.jaw || 0;
  g.save();
  const tail = []; for (let i = 0; i <= 10; i++) { const x = -150 - i * 30; tail.push([x, Math.sin(t * 6.28 + i * 0.5) * i * 2]); }
  poly(g, [[-150, -40], ...tail.map(([x, y], i) => [x, y - 40 + i * 3.6]), ...tail.reverse().map(([x, y], i) => [x, y + 30 - (10 - i) * 2])], GR, 8);
  for (let i = 0; i < 7; i++) poly(g, [[-140 - i * 40, -40 + i * 2], [-125 - i * 40, -62 + i * 2], [-110 - i * 40, -40 + i * 2]], '#5a7a3a', 5);
  for (const lx of [-90, 80]) { line(g, [[lx, 20], [lx + 20, 60], [lx + 40, 64]], 26); line(g, [[lx, 20], [lx + 20, 60], [lx + 40, 64]], 16, GR); }
  ell(g, 0, 0, 170, 46, 0, GR, 8);
  g.save(); g.beginPath(); g.ellipse(0, 0, 170, 46, 0, 0, Math.PI * 2); g.clip(); ell(g, 0, 40, 160, 18, 0, '#d8d0a0', 0); for (let k = -4; k <= 4; k++) line(g, [[k * 36, -46], [k * 36 + 6, -20]], 4, '#4a6a32'); g.restore(); ell(g, 0, 0, 170, 46, 0, null, 8);
  g.save(); g.translate(150, -6);
  poly(g, [[0, -24], [210, -6], [214, 10], [0, 14]], GR, 8); // upper jaw
  g.save(); g.rotate(j * 0.45); poly(g, [[0, 14], [206, 16], [200, 30], [0, 32]], '#7a9a5a', 7); g.restore();
  for (let k = 0; k < 8; k++) poly(g, [[30 + k * 22, 12], [38 + k * 22, 22], [46 + k * 22, 12]], '#fbf3e4', 3);
  ell(g, 28, -30, 18, 14, 0, GR, 6); ell(g, 30, -32, 8, 7, 0, '#f2c14e', 0); ell(g, 31, -32, 2.5, 6, 0, INK, 0);
  g.restore();
  g.restore();
}

/** Fiddler crab, front view, ~180 px wide. o: { t (claw wave 0..1) } */
export function crab(g, o = {}) {
  const t = o.t || 0, R = '#d0452e';
  g.save();
  for (const sd of [-1, 1]) for (let k = 0; k < 3; k++) line(g, [[sd * 40, 10 + k * 8], [sd * (80 + k * 6), 0 + k * 10], [sd * (96 + k * 8), 40 + k * 8]], 8, R), line(g, [[sd * 40, 10 + k * 8], [sd * (80 + k * 6), 0 + k * 10], [sd * (96 + k * 8), 40 + k * 8]], 3);
  ell(g, 0, 0, 62, 40, 0, R, 7);
  const a = -0.6 + 0.5 * Math.sin(t * Math.PI * 2);
  g.save(); g.translate(56, -12); g.rotate(a); line(g, [[0, 0], [30, -30]], 10, R); ell(g, 44, -44, 30, 20, -0.7, '#f2e6c8', 7); g.restore();
  line(g, [[-50, -10], [-70, -30]], 9, R); ell(g, -74, -36, 12, 9, -0.5, R, 5);
  for (const sd of [-1, 1]) { line(g, [[sd * 14, -34], [sd * 18, -58]], 5); ell(g, sd * 18, -62, 8, 8, 0, '#151015', 0); }
  g.restore();
}

/** Mudskipper on mud, facing right, ~200 px. */
export function mudskipper(g, o = {}) {
  g.save(); g.rotate(-0.08);
  poly(g, [[-90, 0], [-130, -26], [-122, 0], [-130, 22]], '#8a7a5a', 6);
  ell(g, 0, 0, 92, 30, 0, '#8a7a5a', 7); ell(g, 0, 14, 80, 12, 0, '#c8bca0', 0);
  for (let i = 0; i < 9; i++) ell(g, -60 + i * 14, -8, 4, 3, 0, '#3f8fb0', 0);
  poly(g, [[-20, -28], [-6, -60], [30, -58], [36, -28]], '#9a8a6a', 5);
  for (const dx of [50, 70]) { ell(g, dx, -30, 14, 14, 0, '#8a7a5a', 5); ell(g, dx + 2, -32, 7, 7, 0, INK, 0); ell(g, dx + 4, -34, 2.5, 2.5, 0, '#fff', 0); }
  line(g, [[-10, 26], [10, 44], [30, 46]], 6);
  g.restore();
}

/** Breaking sea wave, side view travelling right, ~700 x 420 px (base at y = 200). o: { t foam phase, h height 0..1 } */
export function wave(g, o = {}) {
  const t = o.t || 0, h = o.h ?? 1, H = 340 * h;
  g.save();
  const gr = g.createLinearGradient(0, 200 - H, 0, 200); gr.addColorStop(0, '#5fb0cf'); gr.addColorStop(1, '#2f6f8f');
  g.beginPath(); g.moveTo(-360, 200); g.bezierCurveTo(-300, 200 - H * 0.25, -120, 200 - H * 0.6, 40, 200 - H);
  g.bezierCurveTo(160, 200 - H * 1.08, 260, 200 - H * 0.9, 250, 200 - H * 0.62); g.bezierCurveTo(220, 200 - H * 0.72, 170, 200 - H * 0.7, 160, 200 - H * 0.52);
  g.bezierCurveTo(200, 200 - H * 0.3, 300, 200 - H * 0.1, 360, 200); g.closePath(); g.fillStyle = gr; g.fill(); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  // foam on the crest
  for (let i = 0; i < 7; i++) { const k = i / 6, x = -40 + k * 300 + 10 * Math.sin((t + k) * 6.28), y = 200 - H * (0.98 - 0.4 * k * k); ell(g, x, y, 26 + 10 * Math.sin(i + t * 6.28), 18, 0, '#f4fbff', 5); }
  g.strokeStyle = 'rgba(255,255,255,.55)'; g.lineWidth = 6; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(-250 + i * 70, 190 - i * 18 * h); g.quadraticCurveTo(-180 + i * 70, 170 - i * 30 * h, -120 + i * 70, 180 - i * 22 * h); g.stroke(); }
  g.restore();
}

/** Cyclone seen from a satellite: white spiral with an eye, ~500 px. o: { rot } */
export function cyclone(g, o = {}) {
  g.save(); g.rotate(o.rot || 0);
  for (let arm = 0; arm < 4; arm++) { g.save(); g.rotate(arm * Math.PI / 2); g.beginPath();
    for (let i = 0; i <= 40; i++) { const k = i / 40, a = k * 3.2, r = 40 + k * 210; const x = Math.cos(a) * r, y = Math.sin(a) * r; i ? g.lineTo(x, y) : g.moveTo(x, y); }
    for (let i = 40; i >= 0; i--) { const k = i / 40, a = k * 3.2 + 0.5 * (1 - k) + 0.25, r = 40 + k * 200; g.lineTo(Math.cos(a) * r, Math.sin(a) * r); }
    g.closePath(); g.fillStyle = 'rgba(250,252,255,.92)'; g.fill(); g.lineWidth = 6; g.strokeStyle = 'rgba(36,23,38,.6)'; g.stroke(); g.restore(); }
  ell(g, 0, 0, 70, 70, 0, 'rgba(250,252,255,.95)', 5); ell(g, 0, 0, 24, 24, 0, '#2a3a5a', 5);
  g.restore();
}

/** Mangrove sapling, ~300 px tall, base at y = 0. o: { k grow 0..1, sway } */
export function sapling(g, o = {}) {
  const k = o.k ?? 1, sw = o.sway || 0;
  g.save(); g.scale(k, k);
  line(g, [[0, 0], [sw * 10, -120], [sw * 20, -230]], 12, '#6a4a32');
  const lv = (x, y, a) => { g.save(); g.translate(x, y); g.rotate(a); ell(g, 34, 0, 36, 14, 0, '#5c9a3c', 5); line(g, [[4, 0], [64, 0]], 3, '#3a6a2a'); g.restore(); };
  lv(sw * 10, -120, -0.5); lv(sw * 10, -120, -2.6); lv(sw * 16, -180, -0.3); lv(sw * 16, -180, -2.9); lv(sw * 20, -230, -1.4); lv(sw * 20, -230, -1.9);
  for (const sd of [-1, 1]) line(g, [[0, -20], [sd * 30, 0]], 6, '#6a4a32');
  g.restore();
}

/** Comment-bubble icon (speech bubble with three dots), ~300 px. */
export function commentIcon(g) {
  g.save(); g.beginPath(); g.roundRect(-150, -110, 300, 190, 40); g.moveTo(-60, 80); g.lineTo(-100, 150); g.lineTo(-10, 80); g.fillStyle = '#ffffff'; g.fill(); g.lineWidth = 14; g.strokeStyle = INK; g.stroke();
  for (let i = -1; i <= 1; i++) ell(g, i * 70, -14, 20, 20, 0, '#2f8f6a', 0);
  g.restore();
}

/** Candle on a saucer, ~120 px tall. o: { t flicker } */
export function candle(g, o = {}) {
  const t = o.t || 0; g.save();
  ell(g, 0, 60, 50, 12, 0, '#d8d0c0', 5); poly(g, [[-16, 60], [-16, -30], [16, -30], [16, 60]], '#fbf3e4', 6);
  const fl = 1 + 0.15 * Math.sin(t * 6.28); g.save(); g.translate(0, -40); g.scale(1, fl);
  ell(g, 0, -20, 14, 28, 0, '#ffb43a', 4); ell(g, 0, -14, 6, 14, 0, '#fff4c0', 0); g.restore();
  g.restore();
}
