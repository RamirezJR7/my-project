// JR "bidyut-lift": hand-drawn props (canvas 2D) in the cast's flat plum-ink style. Each draws around the origin.
const INK = '#241726';
const bn = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);
const rr = (g, x, y, w, h, r, fill, lw = 8) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } };
const ell = (g, x, y, rx, ry, fill, lw = 6) => { g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } };
const line = (g, pts, lw = 8, col = INK) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.lineWidth = lw; g.strokeStyle = col; g.lineCap = g.lineJoin = 'round'; g.stroke(); };
const txt = (g, s, x, y, size, col = INK, maxW = 1e9) => { let k = size; g.font = `800 ${k}px BnSans`; while (g.measureText(s).width > maxW && k > 10) { k -= 2; g.font = `800 ${k}px BnSans`; } g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, x, y); };
const wifi = (g, x, y, k, col, off) => { g.save(); g.translate(x, y); g.scale(k, k); g.lineCap = 'round';
  for (let i = 1; i <= 3; i++) { g.beginPath(); g.arc(0, 0, i * 30, -Math.PI * 0.78, -Math.PI * 0.22); g.lineWidth = 14; g.strokeStyle = col; g.stroke(); } ell(g, 0, 0, 9, 9, col, 0);
  if (off) { line(g, [[-70, -95], [70, 15]], 22, '#ffffff'); line(g, [[-70, -95], [70, 15]], 12, '#e23b30'); } g.restore(); };

/** Phone, screen toward viewer. o.state: noint | msg | app | call | notif | fail ; o.n notification count ; o.t anim 0..1 */
export function phone(g, o = {}) {
  const st = o.state || 'noint';
  rr(g, -160, -300, 320, 600, 46, '#1e1c24', 10);
  rr(g, -140, -262, 280, 510, 18, st === 'call' ? '#1f6a46' : st === 'noint' || st === 'fail' ? '#f4f1ea' : '#eef3fb', 0);
  ell(g, 0, 274, 18, 8, '#3a3842', 0); rr(g, -40, -284, 80, 10, 5, '#3a3842', 0);
  // status bar
  g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(-140, -262, 280, 34); txt(g, '১০:৪২', -92, -245, 22, '#241726');
  for (let i = 0; i < 4; i++) { g.fillStyle = st === 'call' || st === 'notif' ? '#241726' : i < 1 ? '#241726' : 'rgba(36,23,38,.25)'; g.fillRect(70 + i * 14, -236 - i * 5, 9, 6 + i * 5); }
  if (st === 'noint') {
    wifi(g, 0, -40, 1.25, '#8a8794', true);
    txt(g, 'ইন্টারনেট নেই', 0, 60, 46, '#c0392b', 250);
    txt(g, 'No Internet', 0, 115, 30, '#6a6672');
    rr(g, -90, 160, 180, 54, 27, '#d9d4cc', 0); txt(g, 'আবার চেষ্টা', 0, 188, 26, '#4a4652');
  } else if (st === 'fail') {
    ell(g, 0, -40, 80, 80, '#e23b30', 0); line(g, [[-32, -72], [32, -8]], 16, '#fff'); line(g, [[32, -72], [-32, -8]], 16, '#fff');
    txt(g, o.label || 'লেনদেন ব্যর্থ', 0, 90, 42, '#c0392b', 250);
    txt(g, 'নেটওয়ার্ক নেই', 0, 145, 30, '#6a6672', 250);
  } else if (st === 'msg') {
    txt(g, 'মা', 0, -190, 34, '#241726');
    rr(g, -120, -120, 230, 120, 22, '#ffffff', 5); txt(g, 'আজই বিকাশে', -6, -84, 30, '#241726', 210); txt(g, 'টাকা পাঠাব', -6, -40, 30, '#241726', 210);
    rr(g, -120, 30, 150, 54, 22, '#d6f0de', 5); txt(g, 'আচ্ছা মা', -45, 57, 26, '#241726');
  } else if (st === 'app') {
    rr(g, -110, -200, 220, 220, 30, '#2f8f6a', 6); txt(g, 'রাইড', 0, -120, 46, '#ffffff'); txt(g, 'অ্যাপ', 0, -60, 40, '#ffffff');
    const a = (o.t || 0) * Math.PI * 2; g.beginPath(); g.arc(0, 90, 40, a, a + 4.2); g.lineWidth = 12; g.strokeStyle = '#8a8794'; g.lineCap = 'round'; g.stroke();
    txt(g, 'সংযোগ নেই', 0, 180, 38, '#c0392b', 250);
  } else if (st === 'call') {
    ell(g, 0, -120, 70, 70, '#e8dcc4', 6); txt(g, 'মা', 0, -118, 54, '#241726'); txt(g, 'কল চলছে', 0, -10, 34, '#ffffff'); txt(g, '০২:১৫', 0, 40, 30, '#cfeedd');
    ell(g, 0, 170, 46, 46, '#e23b30', 0); line(g, [[-22, 170], [22, 170]], 14, '#fff');
  } else if (st === 'notif') {
    const n = o.n || 0, rows = Math.min(6, Math.ceil(n / 12));
    const cols = ['#3d7bd9', '#2f9a5a', '#d81b6a', '#f2c14e', '#8e5aa8', '#e08a2e'], names = ['মেসেজ', 'ইমেইল', 'পেমেন্ট', 'খবর', 'ক্লায়েন্ট', 'ভিডিও'];
    for (let i = 0; i < rows; i++) { const y = -205 + i * 74; rr(g, -128, y, 256, 62, 14, '#ffffff', 4); ell(g, -96, y + 31, 20, 20, cols[i], 0); txt(g, names[i], 10, y + 31, 28, '#241726', 150); }
    if (n > 0) { ell(g, 118, -250, 62, 46, '#e23b30', 7); txt(g, bn(n), 118, -248, n >= 100 ? 40 : 48, '#ffffff', 108); }
  }
}

/** Rafi's phone in the blackout. o.st: batt | calling | cut | dead | torch | ma | callma */
export function phoneB(g, o = {}) {
  const st = o.st, dark = st === 'dead';
  rr(g, -160, -300, 320, 600, 46, '#1e1c24', 12);
  if (st === 'torch') { rr(g, -140, -280, 280, 560, 34, '#3a4f8a', 0); rr(g, -116, -256, 110, 150, 26, '#1e2a4a', 6); ell(g, -62, -212, 26, 26, '#10131c', 5); ell(g, -62, -146, 26, 26, '#ffffff', 5); return; }
  rr(g, -140, -270, 280, 530, 22, dark ? '#0b0d14' : st === 'cut' ? '#fbe9e7' : st === 'batt' ? '#16203e' : '#dff3e6', 0);
  if (dark) { line(g, [[-90, -200], [-20, -240]], 8, 'rgba(255,255,255,.18)'); return; }
  if (st === 'batt') { rr(g, -100, -190, 190, 110, 20, null, 0); g.lineWidth = 16; g.strokeStyle = '#ffffff'; g.beginPath(); g.roundRect(-100, -190, 190, 110, 20); g.stroke(); rr(g, 96, -160, 20, 50, 6, '#ffffff', 0); rr(g, -84, -174, 26, 78, 8, o.t ? '#ff3b2f' : '#8a1f1a', 0); txt(g, '৪%', 0, 60, 190, '#ff5a4a', 270); txt(g, 'চার্জ কম', 0, 190, 56, '#ffffff', 250); }
  if (st === 'calling' || st === 'ma' || st === 'callma') { ell(g, 0, -130, 86, 86, '#e9dfc8', 8); txt(g, st === 'ma' ? 'রাফি' : 'মা', 0, -126, st === 'ma' ? 56 : 88, '#8a2f3a', 150); txt(g, st === 'callma' ? 'মাকে ফোন করুন' : 'কল চলছে...', 0, 10, st === 'callma' ? 60 : 50, '#241726', 256); const r = 62 + 10 * Math.sin((o.t || 0) * 6.283); ell(g, 0, 150, r, r, '#2f9a5a', 8); g.save(); g.translate(0, 150); g.rotate(-0.6); rr(g, -34, -12, 68, 20, 10, '#ffffff', 0); rr(g, -38, -10, 22, 34, 8, '#ffffff', 0); rr(g, 16, -10, 22, 34, 8, '#ffffff', 0); g.restore(); }
  if (st === 'cut') { ell(g, 0, -120, 92, 92, '#e23b30', 8); line(g, [[-40, -160], [40, -80]], 24, '#fff'); line(g, [[40, -160], [-40, -80]], 24, '#fff'); txt(g, 'লাইন কেটে গেছে', 0, 50, 60, '#c0392b', 262); for (let i = 0; i < 4; i++) rr(g, -72 + i * 40, 180 - i * 22, 26, 30 + i * 22, 5, '#c8c4c0', 5); line(g, [[-90, 100], [90, 226]], 12, '#e23b30'); }
}
/** Hurricane lamp hanging from the hand at the origin. o.t flicker */
export function harican(g, o = {}) {
  const f = 1 + 0.08 * Math.sin((o.t || 0) * 6.283);
  g.beginPath(); g.arc(0, 62, 62, Math.PI * 1.08, Math.PI * 1.92); g.lineWidth = 9; g.strokeStyle = INK; g.stroke();
  for (const s of [-1, 1]) line(g, [[s * 58, 50], [s * 62, 190]], 13, INK); for (const s of [-1, 1]) line(g, [[s * 58, 50], [s * 62, 190]], 6, '#c0392b');
  rr(g, -34, 30, 68, 34, 10, '#c0392b', 8);
  const gr = g.createRadialGradient(0, 130, 6, 0, 128, 62); gr.addColorStop(0, '#fffbe0'); gr.addColorStop(0.5, '#ffd86a'); gr.addColorStop(1, '#ffb038'); ell(g, 0, 126, 50, 62, gr, 8);
  g.save(); g.translate(0, 158); g.scale(1, f); g.beginPath(); g.moveTo(0, -56); g.bezierCurveTo(24, -20, 20, 4, 0, 6); g.bezierCurveTo(-20, 4, -24, -20, 0, -56); g.fillStyle = '#fff'; g.fill(); g.lineWidth = 5; g.strokeStyle = '#ff7a1a'; g.stroke(); g.restore();
  rr(g, -62, 186, 124, 46, 14, '#c0392b', 9); rr(g, -74, 226, 148, 18, 8, '#8a2620', 8);
}
/** Big hand with a pointing finger coming from below-right, fingertip at the origin. */
export function finger(g) {
  const pts = [[-34, 30], [-30, -8], [0, -22], [30, -8], [44, 150], [120, 150], [190, 230], [260, 520], [20, 520], [-60, 330], [-90, 210], [-30, 200]]; g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.lineJoin = 'round'; g.lineWidth = 26; g.strokeStyle = INK; g.stroke(); g.fillStyle = '#c48a5f'; g.fill(); g.lineWidth = 12; g.strokeStyle = '#c48a5f'; g.stroke();
  for (const [a, b] of [[[60, 160], [66, 240]], [[112, 170], [116, 250]]]) line(g, [a, b], 9); rr(g, -18, -8, 38, 34, 14, '#e8b890', 5); rr(g, -10, 440, 300, 120, 20, '#e8893a', 12);
}
/** Clock; o.a = turns of the minute hand */
export function clockP(g, o = {}) { ell(g, 0, 0, 200, 200, '#fbf5e6', 20); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; line(g, [[Math.cos(a) * 160, Math.sin(a) * 160], [Math.cos(a) * 178, Math.sin(a) * 178]], 12); } const h = (a, l, w, c) => line(g, [[0, 0], [Math.sin(a) * l, -Math.cos(a) * l]], w, c); h((o.a || 0) * 6.283 / 12 + 4.2, 90, 24, INK); h((o.a || 0) * 6.283, 145, 15, '#c0392b'); ell(g, 0, 0, 16, 16, INK, 0); }
/** Red up/down arrow pair */
export function updown(g) { for (const s of [-1, 1]) { g.beginPath(); [[0, s * 260], [120, s * 130], [50, s * 130], [50, s * 40], [-50, s * 40], [-50, s * 130], [-120, s * 130]].forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fillStyle = '#ff4a3a'; g.fill(); g.lineWidth = 18; g.strokeStyle = INK; g.lineJoin = 'round'; g.stroke(); } }
/** Speech bubble with two lines, tail to the lower side. o.flip */
export function say(g, o = {}) { const L = o.lines, w = 560, h = 120 * L.length + 60; rr(g, -w / 2, -h, w, h, 60, '#ffffff', 14); g.fillStyle = '#ffffff'; const s = o.flip ? -1 : 1; g.beginPath(); g.moveTo(s * 40, -8); g.lineTo(s * 150, 90); g.lineTo(s * 130, -8); g.fill(); line(g, [[s * 40, 0], [s * 150, 90], [s * 130, 0]], 13); L.forEach((t, i) => txt(g, t, 0, -h + 90 + i * 120, 100, INK, w - 60)); }

/** Wall/desk calendar page: July 2024 with a big day number. o.day, o.red (circle) */
export function calendar(g, o = {}) {
  rr(g, -230, -260, 460, 520, 26, '#fbf5e6', 12);
  g.fillStyle = '#c0392b'; g.beginPath(); g.roundRect(-224, -254, 448, 130, [20, 20, 0, 0]); g.fill();
  txt(g, 'জুলাই ২০২৪', 0, -190, 66, '#ffffff', 420);
  for (const x of [-120, 120]) { ell(g, x, -262, 20, 20, '#d8d2c4', 6); rr(g, x - 7, -300, 14, 50, 6, '#8a8794', 4); }
  txt(g, bn(o.day ?? 18), 0, 50, 230, '#241726');
  if (o.cross) { line(g, [[-150, -60], [150, 180]], 26, 'rgba(226,59,48,.85)'); line(g, [[150, -60], [-150, 180]], 26, 'rgba(226,59,48,.85)'); }
  if (o.label) { rr(g, -190, 180, 380, 64, 18, '#241726', 0); txt(g, o.label, 0, 213, 40, '#ffffff', 350); }
}

/** Open wallet with one 20-taka note. */
export function wallet(g, o = {}) {
  rr(g, -250, -120, 500, 290, 40, '#6a4a32', 10); line(g, [[0, -120], [0, 170]], 8, '#4a3220');
  g.save(); g.translate(40, -40 - (o.lift || 0)); g.rotate(-0.08);
  rr(g, -200, -100, 400, 190, 12, '#8fc9a0', 8); rr(g, -180, -82, 360, 154, 8, null, 4);
  ell(g, 110, -6, 52, 52, '#b8e2c4', 4); txt(g, '২০', -80, -16, 96, '#1f5a3a'); txt(g, 'টাকা', 110, -4, 34, '#1f5a3a');
  g.restore();
  rr(g, -250, 40, 500, 130, 30, '#7a5a40', 10);
}

/** Envelope (closed), cash inside. */
export function envelope(g, o = {}) {
  rr(g, -250, -150, 500, 300, 16, '#f4ead2', 10); line(g, [[-246, -146], [0, 30], [246, -146]], 9);
  line(g, [[-246, 146], [-60, -10]], 6, 'rgba(36,23,38,.4)'); line(g, [[246, 146], [60, -10]], 6, 'rgba(36,23,38,.4)');
  if (o.cash) { g.save(); g.translate(0, -150); rr(g, -150, -60, 300, 80, 8, '#d9a7c7', 6); txt(g, '৫০০', -70, -20, 44, '#6a2a5a'); g.restore(); }
  rr(g, -150, 50, 300, 70, 10, '#ffffff', 5); txt(g, o.to || 'সাকিব, ঢাকা', 0, 86, 40, '#241726', 280);
}

/** Signal rings around a point; o.t phase; o.off -> grey + red cross. */
export function signal(g, o = {}) {
  for (let i = 0; i < 3; i++) { const r = ((o.t || 0) + i / 3) % 1; g.globalAlpha = o.off ? 0.35 : 1 - r;
    g.beginPath(); g.arc(0, 0, 60 + r * 220, -Math.PI * 0.85, -Math.PI * 0.15); g.lineWidth = 22; g.strokeStyle = o.off ? '#8a8794' : '#5fd0ff'; g.lineCap = 'round'; g.stroke();
    g.beginPath(); g.arc(0, 0, 60 + r * 220, Math.PI * 0.15, Math.PI * 0.85); g.stroke(); }
  g.globalAlpha = 1;
  if (o.off) { line(g, [[-130, -130], [130, 130]], 60, INK); line(g, [[130, -130], [-130, 130]], 60, INK); line(g, [[-130, -130], [130, 130]], 36, '#e23b30'); line(g, [[130, -130], [-130, 130]], 36, '#e23b30'); }
}

/** Round icon for the "one wire" ending. kind: bank | shop | bus | laptop | news */
export function icon(g, o = {}) {
  ell(g, 0, 0, 190, 190, o.bg || '#fbf5e6', 14); const k = o.kind;
  if (k === 'bank') { line(g, [[-120, -40], [0, -120], [120, -40], [-120, -40]], 12); g.fillStyle = '#f2c14e'; g.beginPath(); g.moveTo(-120, -40); g.lineTo(0, -120); g.lineTo(120, -40); g.fill(); line(g, [[-120, -40], [0, -120], [120, -40], [-120, -40]], 12);
    for (const x of [-80, -27, 27, 80]) rr(g, x - 12, -30, 24, 110, 4, '#ffffff', 6); rr(g, -130, 80, 260, 26, 6, '#c0392b', 8); txt(g, '৳', 0, -62, 50, INK); }
  if (k === 'shop') { rr(g, -120, -40, 240, 150, 8, '#ffffff', 10); for (let i = 0; i < 4; i++) { g.fillStyle = i % 2 ? '#ffffff' : '#c0392b'; g.fillRect(-130 + i * 65, -110, 65, 70); } rr(g, -130, -110, 260, 70, 6, null, 10); rr(g, -40, 20, 80, 90, 4, '#8a5a34', 8); }
  if (k === 'bus') { rr(g, -130, -90, 260, 160, 24, '#2f8f6a', 10); for (const x of [-95, -30, 35]) rr(g, x, -65, 55, 55, 6, '#9cc0dc', 6); rr(g, -130, 10, 260, 18, 4, '#f2c14e', 0); ell(g, -75, 80, 28, 28, '#241726', 0); ell(g, 75, 80, 28, 28, '#241726', 0); }
  if (k === 'laptop') { rr(g, -110, -100, 220, 140, 10, '#3a3f46', 10); rr(g, -92, -84, 184, 108, 4, '#9cc6e6', 0); rr(g, -150, 50, 300, 30, 10, '#5a5f66', 8); }
  if (k === 'news') { rr(g, -110, -110, 220, 220, 10, '#ffffff', 10); rr(g, -85, -85, 170, 50, 4, '#241726', 0); for (let i = 0; i < 4; i++) rr(g, -85, -15 + i * 30, 170 - (i % 2) * 50, 12, 4, '#8a8794', 0); }
  if (o.label) { rr(g, -170, 150, 340, 84, 20, '#241726', 0); txt(g, o.label, 0, 193, 50, '#ffffff', 310); }
}

/** Ride-fare speech: rounded bubble with money text. */
export function fare(g, o = {}) {
  rr(g, -230, -110, 460, 220, 60, o.bg || '#ffffff', 12); g.fillStyle = o.bg || '#ffffff'; g.beginPath(); g.moveTo(o.left ? -120 : 60, 100); g.lineTo(o.left ? -170 : 140, 190); g.lineTo(o.left ? -40 : 140, 104); g.fill();
  line(g, [[o.left ? -120 : 60, 106], [o.left ? -170 : 140, 190], [o.left ? -40 : 140, 106]], 12);
  txt(g, o.txt || '', 0, 6, 110, o.fg || INK, 400);
}

/** A tear drop. */
export function tear(g, k = 1) { g.save(); g.scale(k, k); g.beginPath(); g.moveTo(0, -70); g.bezierCurveTo(40, -10, 46, 40, 0, 50); g.bezierCurveTo(-46, 40, -40, -10, 0, -70); g.fillStyle = '#9fd4ff'; g.fill(); g.lineWidth = 7; g.strokeStyle = INK; g.stroke(); g.restore(); }

/** Speech bubble with a big glyph (? or !) */
export function bubble(g, o = {}) {
  ell(g, 0, 0, 150, 150, '#ffffff', 16); g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(-40, 120); g.lineTo(-100, 230); g.lineTo(30, 135); g.fill(); line(g, [[-46, 128], [-100, 230], [24, 140]], 14);
  txt(g, o.txt || '?', 0, 14, o.size || 200, o.col || INK, 260);
}
export function tick(g, k = 1) { g.save(); g.scale(k, k); for (const [w, c] of [[90, INK], [60, '#2f9a5a']]) line(g, [[-170, 10], [-50, 140], [190, -150]], w, c); g.restore(); }
export function cross(g, k = 1) { g.save(); g.scale(k, k); for (const [w, c] of [[90, INK], [62, '#e23b30']]) { line(g, [[-170, -170], [170, 170]], w, c); line(g, [[170, -170], [-170, 170]], w, c); } g.restore(); }
export function commentIcon(g) { g.beginPath(); [[-160, -110], [160, -110], [160, 80], [-20, 80], [-90, 150], [-80, 80], [-160, 80]].forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fillStyle = '#3d7bd9'; g.fill(); g.lineWidth = 10; g.strokeStyle = INK; g.stroke(); for (let k = 0; k < 3; k++) ell(g, -70 + k * 70, -15, 22, 22, '#ffffff', 0); }

/** Glass of tea in the hand. */
export function cup(g) { g.beginPath(); g.moveTo(-60, -170); g.lineTo(60, -170); g.lineTo(46, 20); g.lineTo(-46, 20); g.closePath(); g.fillStyle = '#e8f2f2'; g.fill(); g.lineWidth = 14; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.moveTo(-50, -115); g.lineTo(50, -115); g.lineTo(40, 10); g.lineTo(-40, 10); g.closePath(); g.fillStyle = '#b8692e'; g.fill(); }
/** Speedometer: o.v value 0..1500, o.txt, o.unit */
export function gauge(g, o = {}) {
  const A0 = Math.PI * 0.85, A1 = Math.PI * 2.15, k = o.v / 1600; ell(g, 0, 0, 262, 262, '#fbf5e6', 18);
  g.lineCap = 'butt'; for (const [a, b, c] of [[0, 0.5, '#2f9a5a'], [0.5, 0.8, '#f2c14e'], [0.8, 1, '#e23b30']]) { g.beginPath(); g.arc(0, 0, 212, A0 + (A1 - A0) * a, A0 + (A1 - A0) * b); g.lineWidth = 44; g.strokeStyle = c; g.stroke(); }
  for (let i = 0; i <= 8; i++) { const a = A0 + (A1 - A0) * i / 8; line(g, [[Math.cos(a) * 178, Math.sin(a) * 178], [Math.cos(a) * 150, Math.sin(a) * 150]], 9); }
  const a = A0 + (A1 - A0) * k; line(g, [[0, 0], [Math.cos(a) * 170, Math.sin(a) * 170]], 20, '#c0392b'); ell(g, 0, 0, 24, 24, INK, 0);
  rr(g, -160, 56, 320, 126, 26, INK, 0); txt(g, o.txt, 0, 132, 100, '#FFD166', 290); txt(g, o.unit, 0, 218, 42, INK, 230);
}
/** Air streaks; o.t phase, o.n, o.col */
export function streaks(g, o = {}) { const n = o.n || 14; g.lineCap = 'round'; for (let i = 0; i < n; i++) { const y = -480 + (i * 0.618 % 1) * 960, L = 90 + (i * 0.377 % 1) * 220, x = 420 - ((o.t * (1 + (i * 0.29 % 1)) + i * 0.41) % 1) * 1100; g.beginPath(); g.moveTo(x, y); g.lineTo(x + L, y); g.lineWidth = 5 + (i % 3) * 3; g.strokeStyle = o.col || 'rgba(255,255,255,.85)'; g.stroke(); } }
/** Ring of arrows. o.dir -1 inward, +1 outward; o.t pulse 0..1; o.r radius; o.col */
export function arrows(g, o = {}) { for (const deg of o.list) { const a = deg * Math.PI / 180, d = (o.t || 0) * 34 * o.dir; g.save(); g.rotate(a); g.translate(o.r + d, 0); if (o.dir < 0) g.scale(-1, 1);
  for (const [w, c] of [[34, INK], [20, o.col]]) { line(g, [[-34, 0], [26, 0]], w, c); line(g, [[4, -26], [34, 0], [4, 26]], w, c); } g.restore(); } }
/** Thought bubble with a tiny Earth. */
export function thought(g, o = {}) { for (const [x, y, r] of [[-150, 225, 22], [-105, 175, 36]]) ell(g, x, y, r, r, '#ffffff', 11);
  g.fillStyle = INK; const B = [[-120, 30, 100], [0, -60, 130], [120, -10, 110], [60, 70, 100], [-50, 80, 95]]; B.forEach(([x, y, r]) => { g.beginPath(); g.arc(x, y, r + 11, 0, 7); g.fill(); }); g.fillStyle = '#ffffff'; B.forEach(([x, y, r]) => { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); });
  g.save(); g.translate(0, 5); ell(g, 0, 0, 108, 108, '#3b8fd0', 0); g.beginPath(); g.arc(0, 0, 108, 0, 7); g.clip(); g.fillStyle = '#6fae52'; const s = ((o.t || 0) % 1) * 360; for (let k = -1; k < 2; k++) for (const [x, y, a, b] of [[-60, -40, 60, 34], [-20, 20, 34, 52], [90, -20, 50, 60], [150, 50, 36, 22]]) { g.beginPath(); g.ellipse(x + s + k * 360, y, a, b, 0.3, 0, 7); g.fill(); } g.restore(); ell(g, 0, 5, 108, 108, null, 11); }

export function bird(g, o = {}) { const w = Math.sin(o.w || 0) * 60; g.beginPath(); g.moveTo(-130, -w); g.quadraticCurveTo(-60, -40 - w * 0.4, 0, 0); g.quadraticCurveTo(60, -40 - w * 0.4, 130, -w); g.lineWidth = 22; g.lineCap = g.lineJoin = 'round'; g.strokeStyle = INK; g.stroke(); }
// ---------- lobon-udhao ----------
/** Salt shaker held in the hand (origin = grip). o.lvl 0..1 salt level */
export function shaker(g, o = {}) { const w = 62, top = -190, bot = 60; g.beginPath(); g.moveTo(-w * 0.8, top); g.lineTo(w * 0.8, top); g.lineTo(w * 1.12, bot); g.lineTo(-w * 1.12, bot); g.closePath(); g.fillStyle = '#d8eef4'; g.fill();
  const l = o.lvl ?? 1, y = bot - 8 - (bot - top - 30) * l; if (l > 0.02) { g.save(); g.clip(); g.fillStyle = '#ffffff'; g.fillRect(-w * 1.2, y, w * 2.4, bot - y); g.fillStyle = '#c4d0e0'; for (let i = 0; i < 40; i++) { const px = -w + ((i * 47) % 124), py = y + 8 + ((i * 71) % Math.max(10, bot - y - 10)); g.fillRect(px, py, 6, 6); } g.beginPath(); g.moveTo(-w * 1.2, y); g.quadraticCurveTo(0, y - 16, w * 1.2, y); g.lineWidth = 6; g.strokeStyle = '#9fb0c8'; g.stroke(); g.restore(); }
  g.beginPath(); g.moveTo(-w * 0.8, top); g.lineTo(w * 0.8, top); g.lineTo(w * 1.12, bot); g.lineTo(-w * 1.12, bot); g.closePath(); g.lineWidth = 13; g.lineJoin = 'round'; g.strokeStyle = INK; g.stroke(); line(g, [[-w * 0.52, top + 30], [-w * 0.72, bot - 30]], 9, 'rgba(255,255,255,.95)');
  rr(g, -w * 0.95, top - 26, w * 1.9, 40, 8, '#aeb8c4', 11); g.beginPath(); g.arc(0, top - 24, w * 0.86, Math.PI, 0); g.closePath(); g.fillStyle = '#c8d0da'; g.fill(); g.lineWidth = 11; g.strokeStyle = INK; g.stroke(); for (const [x, y2] of [[-24, -40], [0, -54], [24, -40], [-10, -36], [12, -34]]) ell(g, x, top + y2 + 4, 4.5, 4.5, INK, 0); }
/** Beating heart. o.b beat 0..1, o.d dead 0..1 */
export function heartP(g, o = {}) { const k = 1 + 0.13 * (o.b || 0), d = o.d || 0, mix = (a, b) => Math.round(a + (b - a) * d); g.save(); g.scale(k, k); if (d < 0.6) { const gr = g.createRadialGradient(0, 0, 30, 0, 0, 230); gr.addColorStop(0, `rgba(255,90,90,${0.55 * (1 - d) * (0.6 + 0.4 * (o.b || 0))})`); gr.addColorStop(1, 'rgba(255,90,90,0)'); g.fillStyle = gr; g.fillRect(-230, -230, 460, 460); }
  g.beginPath(); g.moveTo(0, 110); g.bezierCurveTo(-170, -10, -110, -140, 0, -62); g.bezierCurveTo(110, -140, 170, -10, 0, 110); g.fillStyle = `rgb(${mix(226, 128)},${mix(48, 122)},${mix(62, 140)})`; g.fill(); g.lineWidth = 15; g.lineJoin = 'round'; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.ellipse(-52, -46, 20, 30, 0.6, 0, 7); g.fillStyle = 'rgba(255,255,255,.65)'; g.fill(); if (d > 0.5) line(g, [[10, -58], [-16, -14], [20, 16], [-8, 62]], 12); g.restore(); }
/** Glass of saline in the hand */
export function saline(g) { g.beginPath(); g.moveTo(-66, -190); g.lineTo(66, -190); g.lineTo(50, 24); g.lineTo(-50, 24); g.closePath(); g.fillStyle = '#eef8fc'; g.fill(); g.lineWidth = 14; g.lineJoin = 'round'; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.moveTo(-56, -140); g.lineTo(56, -140); g.lineTo(43, 14); g.lineTo(-43, 14); g.closePath(); g.fillStyle = '#8fd0ee'; g.fill(); line(g, [[-34, -120], [-26, -20]], 9, 'rgba(255,255,255,.9)'); }
/** Magnifier with cells that swell. o.k 0..1 swell */
export function lens(g, o = {}) { const k = o.k || 0; line(g, [[150, 150], [255, 255]], 56); line(g, [[150, 150], [255, 255]], 30, '#c0392b'); ell(g, 0, 0, 205, 205, '#dff6ff', 0); g.save(); g.beginPath(); g.arc(0, 0, 200, 0, 7); g.clip(); g.fillStyle = '#bfe8f6'; g.fillRect(-210, -210, 420, 420);
  for (const [x, y, r] of [[-95, -80, 52], [85, -95, 48], [0, 20, 60], [-120, 85, 46], [118, 70, 50], [10, 150, 44], [-10, -165, 40]]) { const R = r * (1 + 0.62 * k); ell(g, x * (1 + 0.1 * k), y * (1 + 0.1 * k), R, R, '#ffb48a', 10); ell(g, x * (1 + 0.1 * k) - R * 0.1, y * (1 + 0.1 * k), r * 0.36, r * 0.36, '#b8425a', 6); g.beginPath(); g.ellipse(x - R * 0.4, y - R * 0.45, R * 0.2, R * 0.12, -0.6, 0, 7); g.fillStyle = 'rgba(255,255,255,.75)'; g.fill(); } g.restore(); ell(g, 0, 0, 203, 203, null, 34); g.beginPath(); g.arc(0, 0, 203, 0, 7); g.lineWidth = 16; g.strokeStyle = '#f2c14e'; g.stroke(); }
/** Nerves and heart drawn over a character (card space). L = T.LAST, o.g glow 0..1, o.b beat */
export function nerves(g, L, o = {}) { const cx = L.cx, y0 = L.chin + 26, y1 = L.torsoBot, H = y1 - y0, W = 78, a = o.g ?? 1; g.save(); g.globalAlpha = a; const N = [[[cx, y0 - 20], [cx, y0 + 40], [cx, y1 - 10]], [[cx, y0 + 16], [cx - W, y0 + 34], [cx - W - 8, y0 + H * 0.62]], [[cx, y0 + 16], [cx + W, y0 + 34], [cx + W + 8, y0 + H * 0.62]], [[cx, y0 + H * 0.45], [cx - W * 0.7, y0 + H * 0.62], [cx - W * 0.55, y1 - 12]], [[cx, y0 + H * 0.45], [cx + W * 0.7, y0 + H * 0.62], [cx + W * 0.55, y1 - 12]], [[cx, y1 - 14], [cx - 44, y1 + 50], [cx - 44, y1 + 130]], [[cx, y1 - 14], [cx + 44, y1 + 50], [cx + 44, y1 + 130]]];
  const cur = (p) => { g.beginPath(); g.moveTo(...p[0]); g.quadraticCurveTo(...p[1], ...p[2]); }; g.lineCap = 'round'; for (const [w, c] of [[17, 'rgba(255,190,60,.35)'], [8.5, '#ffd45a'], [3, '#fffbe0']]) for (const p of N) { cur(p); g.lineWidth = w; g.strokeStyle = c; g.stroke(); }
  for (const p of N) for (let k = 0; k < 2; k++) { const t = ((o.t || 0) + k / 2) % 1, u = 1 - t, x = u * u * p[0][0] + 2 * u * t * p[1][0] + t * t * p[2][0], y = u * u * p[0][1] + 2 * u * t * p[1][1] + t * t * p[2][1]; g.beginPath(); g.arc(x, y, 8, 0, 7); g.fillStyle = '#ffffff'; g.fill(); } g.restore(); g.save(); g.globalAlpha = a; g.translate(cx + 16, y0 + H * 0.36); g.scale(0.4, 0.4); heartP(g, { b: o.b || 0 }); g.restore(); }
/** "less than" sign badge + one teaspoon label is a normal label */
export function sweat(g) { for (const [x, y, k] of [[-60, 0, 0.8], [50, -30, 0.6]]) { g.save(); g.translate(x, y); g.scale(k, k); tear(g, 1); g.restore(); } }
