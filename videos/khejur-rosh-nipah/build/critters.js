// JR "khejur-rosh-nipah": hand-drawn props and animals (canvas 2D), same flat plum-ink style as the cast.
// Every function draws around the origin; the caller translates/scales.
const INK = '#241726';
const ell = (g, x, y, rx, ry, rot, fill, lw = 6, stroke = INK) => { g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = stroke; g.stroke(); } };
const line = (g, pts, lw = 6, col = INK) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.lineWidth = lw; g.strokeStyle = col; g.lineCap = g.lineJoin = 'round'; g.stroke(); };
const poly = (g, pts, fill, lw = 6) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.lineJoin = 'round'; g.stroke(); } };

/** Fruit bat (flying fox), front view, ~600 px wide when wings open.
 * o: { t wing phase 0..1, fold (0 open .. 1 folded), hang (upside down), lick (0..1 tongue), happy, body } */
export function bat(g, o = {}) {
  const t = o.t || 0, fold = o.fold ?? 0, body = o.body || '#4a3428', wing = o.wing || '#3a2a30', fur = o.fur || '#b5653a';
  g.save(); if (o.hang) g.scale(1, -1);
  const flap = Math.sin(t * Math.PI * 2) * (1 - fold);
  for (const s of [-1, 1]) { // wings
    g.save(); g.scale(s, 1);
    const span = 60 + 250 * (1 - fold), lift = -60 * flap;
    const tip = [span, -40 + lift], f1 = [span * 0.62, 70 + lift * 0.5], f2 = [span * 0.3, 95];
    poly(g, [[30, -40], [span * 0.45, -70 + lift * 0.7], tip, [span * 0.82, 40 + lift * 0.7], f1, [span * 0.48, 60 + lift * 0.3], f2, [40, 80]], wing, 7);
    line(g, [[30, -40], [span * 0.45, -70 + lift * 0.7], tip], 5, '#120b12');
    line(g, [[span * 0.45, -70 + lift * 0.7], f1], 4, '#120b12'); line(g, [[span * 0.45, -70 + lift * 0.7], f2], 4, '#120b12');
    g.restore();
  }
  ell(g, 0, 20, 62, 92, 0, body, 7); // body
  ell(g, 0, -10, 46, 40, 0, fur, 0);  // furry chest/mantle
  // head (fox-like)
  ell(g, 0, -86, 48, 44, 0, fur, 7);
  poly(g, [[-38, -112], [-50, -168], [-14, -126]], body, 6); poly(g, [[38, -112], [50, -168], [14, -126]], body, 6);
  poly(g, [[-22, -70], [22, -70], [0, -30]], fur, 6); // snout
  ell(g, 0, -36, 9, 6, 0, INK, 0);
  ell(g, -18, -94, 11, 12, 0, '#151015', 0); ell(g, 18, -94, 11, 12, 0, '#151015', 0);
  ell(g, -15, -98, 4, 4, 0, '#fff', 0); ell(g, 15, -98, 4, 4, 0, '#fff', 0);
  if (o.happy) line(g, [[-14, -56], [0, -48], [14, -56]], 4);
  if (o.lick) { const L = 20 + 60 * o.lick; poly(g, [[-9, -34], [9, -34], [6, -34 + L], [-6, -34 + L]], '#e8708a', 4); }
  for (const s of [-1, 1]) line(g, [[s * 28, 100], [s * 34, 140], [s * 22, 152]], 6); // feet
  g.restore();
}

/** Nipah-like virus particle: round body with knob spikes. o: { r, col, spin, face } */
export function virus(g, o = {}) {
  const r = o.r || 90, col = o.col || '#7ac74f', spin = o.spin || 0;
  g.save(); g.rotate(spin);
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; line(g, [[Math.cos(a) * r * 0.9, Math.sin(a) * r * 0.9], [Math.cos(a) * r * 1.38, Math.sin(a) * r * 1.38]], 8); ell(g, Math.cos(a) * r * 1.42, Math.sin(a) * r * 1.42, r * 0.16, r * 0.16, 0, '#f2c14e', 5); }
  ell(g, 0, 0, r, r, 0, col, 8);
  for (let i = 0; i < 5; i++) { const a = i * 1.3 + 0.4; ell(g, Math.cos(a) * r * 0.5, Math.sin(a) * r * 0.5, r * 0.14, r * 0.1, a, '#4f9a38', 0); }
  g.restore();
  if (o.face) { ell(g, -r * 0.3, -r * 0.15, r * 0.12, r * 0.16, 0, '#151015', 0); ell(g, r * 0.3, -r * 0.15, r * 0.12, r * 0.16, 0, '#151015', 0); line(g, [[-r * 0.3, r * 0.35], [0, r * 0.22], [r * 0.3, r * 0.35]], 6); line(g, [[-r * 0.5, -r * 0.45], [-r * 0.15, -r * 0.32]], 6); line(g, [[r * 0.5, -r * 0.45], [r * 0.15, -r * 0.32]], 6); }
}

/** Drop of sap/urine. */
export function drop(g, col = '#f3e6c4', k = 1) { g.save(); g.scale(k, k); poly(g, [[0, -60], [30, 0], [26, 26], [0, 40], [-26, 26], [-30, 0]], col, 6); ell(g, -8, 6, 6, 10, 0.3, 'rgba(255,255,255,.7)', 0); g.restore(); }

/** Glass of date-palm sap; fill 0..1; steam for boiled. */
export function glass(g, o = {}) {
  const fill = o.fill ?? 0.8, col = o.col || '#efe0b4';
  poly(g, [[-90, -150], [90, -150], [72, 150], [-72, 150]], 'rgba(220,240,250,.55)', 8);
  const y = 150 - 300 * fill; g.save(); g.beginPath(); g.moveTo(-90, -150); g.lineTo(90, -150); g.lineTo(72, 150); g.lineTo(-72, 150); g.closePath(); g.clip();
  g.fillStyle = col; g.fillRect(-100, y, 200, 320); g.fillStyle = 'rgba(255,255,255,.4)'; g.fillRect(-100, y, 200, 14); g.restore();
  poly(g, [[-90, -150], [90, -150], [72, 150], [-72, 150]], null, 8);
  line(g, [[-60, -120], [-50, 120]], 6, 'rgba(255,255,255,.8)');
}

/** Clay pot (হাঁড়ি). o: { skirt } bamboo skirt over it */
export function claypot(g, o = {}) {
  ell(g, 0, 40, 140, 120, 0, '#b5653a', 8);
  ell(g, 0, -70, 70, 22, 0, '#8a4a2a', 7);
  line(g, [[-120, 20], [120, 20]], 5, '#8a4a2a');
  if (o.skirt) { g.save(); for (let k = -6; k <= 6; k++) line(g, [[k * 22, -170], [k * 30, 120]], 10, '#d8b56a'); line(g, [[-150, -100], [150, -100]], 8, '#8a6a3a'); line(g, [[-190, 60], [190, 60]], 8, '#8a6a3a'); g.restore(); }
}

/** Fruit lying on the ground. o: { kind 'mango'|'guava', bitten } */
export function fruit(g, o = {}) {
  const c = o.kind === 'guava' ? '#9ccf4a' : '#f2b234';
  ell(g, 0, 0, 120, 90, 0.2, c, 8);
  line(g, [[60, -70], [90, -120]], 8, '#5a3b2a');
  ell(g, 120, -125, 40, 18, -0.5, '#4f8a3a', 6);
  if (o.bitten) { g.save(); g.globalCompositeOperation = 'destination-out'; for (let k = 0; k < 4; k++) ell(g, -100 + k * 22, -40 + k * 10, 34, 30, 0, '#000', 0); g.restore();
    for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(-100 + k * 22, -40 + k * 10, 34, 0.2, 2.6); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); } }
  if (o.peeled) { ell(g, -30, -10, 70, 40, 0.2, '#ffe27a', 0); }
}

/** Thermometer. */
export function thermo(g, k = 1) { g.save(); g.scale(k, k); poly(g, [[-22, -200], [22, -200], [22, 120], [-22, 120]], '#f4f2ec', 6); ell(g, 0, 150, 46, 46, 0, '#e23b30', 6); g.fillStyle = '#e23b30'; g.fillRect(-10, -150, 20, 280); g.restore(); }

/** Little person icon for the 10-person chart. o: { lost } */
export function person(g, o = {}) {
  const c = o.lost ? '#8a8490' : '#3d7bd9';
  ell(g, 0, -120, 48, 48, 0, c, 7);
  poly(g, [[-70, -50], [70, -50], [80, 140], [-80, 140]], c, 7);
  if (o.lost) { g.fillStyle = INK; g.font = '800 90px BnSans'; g.textAlign = 'center'; g.textBaseline = 'middle'; }
}

/** Comment-bubble icon. */
export function commentIcon(g) { poly(g, [[-160, -110], [160, -110], [160, 80], [-20, 80], [-90, 150], [-80, 80], [-160, 80]], '#3d7bd9', 10); for (let k = 0; k < 3; k++) ell(g, -70 + k * 70, -15, 22, 22, 0, '#ffffff', 0); }

/** Steam wisps; t 0..1 */
export function steam(g, t = 0) { for (let k = 0; k < 3; k++) { const ph = (t + k / 3) % 1, x0 = -60 + k * 60; g.globalAlpha = Math.sin(ph * Math.PI) * 0.85; line(g, [[x0, 0 - ph * 200], [x0 + 26, -60 - ph * 200], [x0 - 10, -120 - ph * 200], [x0 + 20, -180 - ph * 200]], 16, '#ffffff'); } g.globalAlpha = 1; }

/** Infra-red camera trap (box) seen from the front: REC dot blinking. */
export function camTrap(g, rec = true) { poly(g, [[-120, -160], [120, -160], [120, 160], [-120, 160]], '#4a5a3a', 8); ell(g, 0, -40, 60, 60, 0, '#1a1a22', 8); ell(g, 0, -40, 30, 30, 0, '#3a4a6a', 0); for (let k = 0; k < 6; k++) ell(g, -70 + k * 28, 90, 9, 9, 0, '#7a2a2a', 3); if (rec) ell(g, 80, -120, 16, 16, 0, '#e23b30', 4); }
