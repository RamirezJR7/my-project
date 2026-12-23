// JR "internet-7-din": hand-drawn props (canvas 2D) in the cast's flat plum-ink style. Each draws around the origin.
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
