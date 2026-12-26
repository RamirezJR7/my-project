// "পৃথিবীর সব লবণ হঠাৎ উধাও হলে?" (lobon-udhao): JR 3D short. Timed to voice.wav (75.31 s) + 1.2 s tail.
// Phrase times: work/phrases.json. Visual beats land 0-3 frames before their word.
import { M as E, camFromKeys, idle, blinkAt, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
import { sitDrop } from './toon.js';
import { bubble, cross, tick, bird, harican, shaker, heartP, saline, lens, nerves, sweat } from './props.js';
export const FPS = 30, TOTAL = 2296, DECK = 0;
export const LANG = 'bn';
export const TEXT = { salt: 'লবণ', shop: 'মায়ের দোয়া স্টোর', board1: 'শরীরের লবণ', board2: 'ওজনের প্রায় ০.৪%', g200: '২০০ গ্রাম', ors1: 'খাবার', ors2: 'স্যালাইন', cal1: 'শুভ', cal2: 'নববর্ষ', busName: 'JR পরিবহন', busDest: 'কক্সবাজার - ঢাকা' };
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'hook', set: 'dine', a: 0, b: 62, light: 'evening' },
  { id: 'heart', set: 'dine', a: 63, b: 116, light: 'evening' },
  { id: 'curry', set: 'curry', a: 117, b: 225, light: 'day' },
  { id: 'plate', set: 'kitchen', a: 226, b: 302, light: 'noon' },
  { id: 'taste', set: 'kitchen', a: 303, b: 425, light: 'noon' },
  { id: 'shop', set: 'shop', a: 426, b: 528, light: 'shop' },
  { id: 'beach', set: 'beach', a: 529, b: 622, light: 'late' },
  { id: 'beach2', set: 'beach', a: 623, b: 674, light: 'late' },
  { id: 'fish', set: 'under', a: 675, b: 750, light: 'under' },
  { id: 'swell', set: 'under', a: 751, b: 878, light: 'under' },
  { id: 'wall', set: 'wall', a: 879, b: 1050, light: 'city' },
  { id: 'inside', set: 'body', a: 1051, b: 1150, light: 'body' },
  { id: 'grams', set: 'lab', a: 1151, b: 1238, light: 'lab' },
  { id: 'nerve', set: 'body', a: 1239, b: 1349, light: 'body' },
  { id: 'off', set: 'body', a: 1350, b: 1410, light: 'body' },
  { id: 'spoon', set: 'kitchen', a: 1411, b: 1443, light: 'dim' },
  { id: 'faint', set: 'kitchen', a: 1444, b: 1525, light: 'dim' },
  { id: 'field', set: 'field', a: 1526, b: 1607, light: 'morning' },
  { id: 'heap', set: 'field', a: 1608, b: 1690, light: 'morning' },
  { id: 'rain', set: 'rain', a: 1691, b: 1777, light: 'lamp' },
  { id: 'saline', set: 'rain', a: 1778, b: 1845, light: 'lamp' },
  { id: 'globe', set: 'globe', a: 1846, b: 1946, light: 'space' },
  { id: 'bd', set: 'bd', a: 1947, b: 2036, light: 'dawn' },
  { id: 'tsp', set: 'yard', a: 2037, b: 2155, light: 'gold' },
  { id: 'end', set: 'yard', a: 2156, b: 2295, light: 'gold' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const smooth = E.smooth;

// ---------- lights ----------
const base = { sat: 1.1, vig: 0.22, fogNear: 30, fogFar: 160, shadowExt: 6 };
export const LIGHTS = {
  evening: { ...base, az: 60, el: 48, sky: '#ffe2c4', ground: '#6a5a78', hemi: 1.15, sun: '#ffd8a0', sunI: 1.5, fog: '#3a4a6a', skyTop: '#2b2f6e', skyHor: '#ff9a6a', vig: 0.34 },
  day: { ...base, az: 62, el: 52, sky: '#fff4e2', ground: '#a89878', hemi: 1.35, sun: '#fff0d0', sunI: 1.8, fog: '#f2e2c4', skyTop: '#7fc0ee', skyHor: '#dff2f8' },
  noon: { ...base, az: 58, el: 56, sky: '#fff2da', ground: '#a88a68', hemi: 1.5, sun: '#ffe8b8', sunI: 1.9, fog: '#e8c898', skyTop: '#7fc0ee', skyHor: '#dff2f8' },
  dim: { ...base, az: 58, el: 56, sky: '#ccc8e2', ground: '#5a5470', hemi: 1.3, sun: '#d8d0ec', sunI: 1.1, fog: '#5a5470', skyTop: '#5a6a8a', skyHor: '#8a90a8', sat: 0.55, vig: 0.6, gain: '#e4e2f2' },
  shop: { ...base, az: 70, el: 50, sky: '#fff0d8', ground: '#8a7452', hemi: 1.3, sun: '#ffe8c0', sunI: 1.5, fog: '#e6cf9c', skyTop: '#7fc0ee', skyHor: '#dff2f8' },
  late: { ...base, az: 118, el: 30, sky: '#ffe0c0', ground: '#9a8468', hemi: 1.25, sun: '#ffd090', sunI: 2.0, fog: '#ffd2a4', fogNear: 50, fogFar: 260, skyTop: '#5a9ad4', skyHor: '#ffd09a', gain: '#fff6ea', shadowExt: 8 },
  under: { ...base, noShadow: true, az: 80, el: 70, sky: '#bff0ff', ground: '#1f5f8a', hemi: 1.35, sun: '#e8fcff', sunI: 1.5, fog: '#2a8ab4', fogNear: 4, fogFar: 22, skyTop: '#7fdcf0', skyHor: '#2a8ab4', vig: 0.34 },
  city: { ...base, az: 50, el: 42, sky: '#e2ecf8', ground: '#9a9484', hemi: 1.3, sun: '#fff0d4', sunI: 1.9, fog: '#cfe2f4', fogNear: 160, fogFar: 700, skyTop: '#2f78d4', skyHor: '#bfe0f8', shadowExt: 120 },
  body: { ...base, noShadow: true, az: 70, el: 45, sky: '#ffd8e8', ground: '#6a3a78', hemi: 1.2, sun: '#fff0e0', sunI: 1.5, fog: '#4a1c48', fogNear: 12, fogFar: 60, skyTop: '#2a1446', skyHor: '#5a1f4e', vig: 0.42 },
  lab: { ...base, az: 65, el: 55, sky: '#f0f6ff', ground: '#8a9aa0', hemi: 1.35, sun: '#fff6e4', sunI: 1.6, fog: '#cfe3e6', skyTop: '#7fc0ee', skyHor: '#dff2f8' },
  morning: { ...base, az: 55, el: 34, sky: '#fff2dc', ground: '#a08a68', hemi: 1.35, sun: '#ffe4b0', sunI: 2.1, fog: '#f8e4cc', fogNear: 30, fogFar: 170, skyTop: '#5aa4e4', skyHor: '#ffe6c0', shadowExt: 9 },
  lamp: { ...base, noShadow: true, az: 70, el: 40, sky: '#8a94c8', ground: '#4a3a3a', hemi: 0.95, sun: '#ffc890', sunI: 0.7, fog: '#1a2040', fogNear: 14, fogFar: 60, skyTop: '#141c44', skyHor: '#2f4478', vig: 0.42 },
  space: { ...base, noShadow: true, az: 55, el: 30, sky: '#b8c8f8', ground: '#3a4478', hemi: 1.15, sun: '#fff4e0', sunI: 2.0, fog: '#101434', fogNear: 200, fogFar: 900, skyTop: '#0a0d2c', skyHor: '#1b1a4c', vig: 0.34 },
  dawn: { ...base, az: 60, el: 46, sky: '#fff0d8', ground: '#7a9aa0', hemi: 1.35, sun: '#ffe8b8', sunI: 1.9, fog: '#ffdcae', fogNear: 14, fogFar: 70, skyTop: '#5aa0dc', skyHor: '#ffd9a4', shadowExt: 7 },
  gold: { ...base, az: 62, el: 40, sky: '#fff0d4', ground: '#a8885c', hemi: 1.3, sun: '#ffe0a4', sunI: 2.0, fog: '#fbe2bc', fogNear: 26, fogFar: 130, skyTop: '#5aa8e4', skyHor: '#ffe4b8', shadowExt: 8 },
};
export const lightFor = (S, f) => { const L = { ...LIGHTS[S.light] }; if (S.id === 'faint') { const k = ramp(f, 1470, 1525); L.vig = 0.6 + 0.75 * k; L.sat = 0.55 - 0.2 * k; } if (S.id === 'off') { const k = ramp(f, 1356, 1406); L.hemi = 1.2 - 0.55 * k; L.sunI = 1.5 - 0.95 * k; L.vig = 0.42 + 0.5 * k; } return L; };

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const CAMS = {
  hook: [P([0.12, 1.42, 1.25], [0.08, 1.24, -1], 46, 0), P([0.05, 1.42, 1.0], [0.08, 1.26, -1], 46, 62)],
  heart: [P([-0.12, 1.3, 1.35], [0.02, 1.12, -1], 46, 63), P([0.02, 1.3, 1.1], [0.02, 1.13, -1], 46, 116)],
  curry: [P([0.14, 1.5, 0.98], [0.02, 0.9, -0.12], 46, 117), P([-0.06, 1.46, 0.88], [0.0, 0.92, -0.12], 46, 225)],
  plate: [P([0.3, 1.45, 1.95], [0.02, 0.98, -1], 46, 226), P([0.05, 1.4, 1.5], [0.0, 1.0, -1], 46, 302)],
  taste: [P([-0.5, 1.45, 0.42], [-0.5, 0.66, -0.26], 44, 303), P([-0.46, 1.4, 0.4], [-0.46, 0.66, -0.26], 44, 338), P([0.42, 1.38, 0.34], [0.44, 0.66, -0.34], 44, 356), P([0.42, 1.34, 0.3], [0.44, 0.66, -0.34], 44, 378), P([0.34, 1.12, 0.38], [0.34, 0.7, -0.05], 42, 394), P([0.34, 1.05, 0.33], [0.34, 0.7, -0.05], 42, 425)],
  shop: [P([-0.3, 1.6, 2.6], [-0.02, 1.3, -1.5], 50, 426), P([-0.2, 1.6, 2.2], [-0.05, 1.35, -1.6], 50, 470), P([0.15, 1.62, 1.95], [0.22, 1.5, -2.4], 48, 498), P([0.12, 1.62, 1.75], [0.2, 1.52, -2.4], 48, 528)],
  beach: [P([0.4, 1.5, 4.4], [0, 1.2, -1.5], 48, 529), P([0.05, 1.4, 3.5], [0, 1.22, -1.5], 48, 622)],
  beach2: [P([-0.5, 1.15, 2.5], [0.0, 1.4, -1], 46, 623), P([-0.2, 1.25, 2.2], [0.0, 1.42, -1], 46, 674)],
  fish: [P([-0.5, 0.5, 4.3], [0, 0.4, -1], 50, 675), P([0.1, 0.45, 3.6], [0, 0.4, -1], 50, 750)],
  swell: [P([0.2, 0.45, 3.4], [0, 0.32, -0.6], 48, 751), P([0, 0.4, 3.0], [0, 0.32, -0.6], 48, 878)],
  wall: [P([-8, 16, 78], [2, 36, -60], 54, 879), P([-3, 30, 104], [3, 66, -70], 54, 948), P([2, 44, 124], [4, 74, -80], 54, 1018), P([4, 46, 122], [5, 76, -80], 54, 1050)],
  inside: [P([0.2, 1.45, 3.2], [0, 1.02, 0], 46, 1051), P([0.0, 1.3, 2.0], [0, 1.02, 0], 46, 1150)],
  grams: [P([-0.3, 1.6, 1.75], [0, 1.36, -0.6], 48, 1151), P([0.0, 1.5, 1.5], [0, 1.36, -0.6], 48, 1238)],
  nerve: [P([0.6, 3.6, 11.0], [0, 3.05, 0], 48, 1239), P([-0.2, 3.1, 10.0], [0, 2.95, 0], 48, 1349)],
  off: [P([0.2, 1.5, 7.6], [0, 1.75, 0], 48, 1350), P([0, 1.2, 5.6], [0, 1.1, 0], 48, 1410)],
  spoon: [P([0.42, 1.12, 0.95], [0.18, 0.86, -0.4], 44, 1411), P([0.38, 1.08, 0.88], [0.2, 0.84, -0.4], 44, 1443)],
  faint: [P([0.12, 1.32, 1.35], [0.0, 1.05, -1], 46, 1444), P([-0.05, 1.3, 1.1], [0.0, 1.05, -1], 46, 1525)],
  field: [P([-0.6, 1.75, 4.0], [0.05, 1.25, -2], 50, 1526), P([0.1, 1.6, 3.3], [0.05, 1.2, -2], 50, 1607)],
  heap: [P([0.9, 1.0, 1.5], [0.4, 0.9, -1.3], 48, 1608), P([0.45, 0.95, 1.8], [0.28, 0.98, -1.3], 48, 1690)],
  rain: [P([0.35, 1.55, 2.6], [0.05, 1.05, -1], 48, 1691), P([0.05, 1.5, 2.1], [0.05, 1.05, -1], 48, 1777)],
  saline: [P([0.45, 1.3, 1.75], [0.28, 0.98, -0.7], 46, 1778), P([0.35, 1.28, 1.5], [0.28, 0.98, -0.7], 46, 1845)],
  globe: [P([0.4, 0.8, 13.6], [0, 0.35, 0], 48, 1846), P([0, 0.7, 15.6], [0, 0.35, 0], 48, 1946)],
  bd: [P([-1.6, 5.6, 9.6], [0, 1.1, -0.9], 46, 1947), P([0.1, 5.2, 8.8], [0, 1.2, -0.9], 46, 2036)],
  tsp: [P([0.24, 1.6, 0.86], [0.02, 0.92, -0.3], 46, 2037), P([-0.04, 1.52, 0.72], [0.0, 0.94, -0.3], 46, 2155)],
  end: [P([0.35, 1.6, 2.7], [0.0, 1.12, -1], 48, 2156), P([0.0, 1.52, 2.15], [0.0, 1.14, -1], 48, 2295)],
};
const KICKS = [{ f: 1424, a: 0.006 }];
const CUTS = SHOTS.slice(1).map((s) => s.a);
export const camAt = (f) => { const S = shotAt(f), c = camFromKeys(CAMS[S.id], f, { kicks: KICKS });
  if (S.id === 'faint') { c.roll = (c.roll || 0) + 3.5 * Math.sin((f - 1444) * 0.05); c.pos = [c.pos[0] + 0.05 * Math.sin(f * 0.06), c.pos[1], c.pos[2]]; }
  if (S.id === 'fish' || S.id === 'swell') c.roll = (c.roll || 0) + 1.2 * Math.sin(f * 0.04);
  c.flash = 0; for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 4) c.flash = Math.max(c.flash, 0.03 * (1 - d / 4)); } return c; };
export const dofAt = (f) => { const S = shotAt(f), C = camAt(f); const at = { hook: -0.95, heart: -0.95, curry: 0, plate: -1.0, taste: -0.25, beach2: -1, grams: -0.35, spoon: -0.12, heap: -1.0, saline: -0.7, tsp: -0.2, end: -1 }[S.id];
  if (S.id === 'faint') return { focus: 0.55, cinf: 4 + 16 * smooth(ramp(f, 1444, 1500)), near: 0.2 };
  if (S.id === 'shop') return { focus: lerp(3.4, 4.2, ramp(f, 480, 500)), cinf: 4, near: 0.5 };
  if (at !== undefined) return { focus: Math.hypot(C.pos[2] - at, (C.pos[1] - (S.id === 'taste' || S.id === 'curry' || S.id === 'tsp' ? 0.75 : C.look[1]))), cinf: S.id === 'taste' ? 4 : 7, near: 0.25 };
  return { focus: 10, cinf: 0 }; };

// ---------- world state ----------
const beatK = (f, per) => { const u = (f % per) / per; return Math.max(0, Math.exp(-u * 9) * Math.sin(Math.min(1, u * 14) * Math.PI / 2)) + 0.55 * Math.max(0, Math.exp(-Math.max(0, u - 0.22) * 14)) * (u > 0.22 ? 1 : 0); };
const offBeat = (f) => (f < 1376 ? beatK(f - 1350, 26) : f < 1400 ? 0.4 * beatK(f - 1376, 40) : 0);
export const worldAt = (f) => { const S = shotAt(f), W = { pl: [], glows: [], clouds: ['late', 'morning', 'gold', 'city', 'dawn'].includes(S.light) };
  switch (S.id) {
    case 'hook': case 'heart': W.src = [0.43, 1.62, -0.86]; W.pl.push({ p: [0.12, 2.2, -0.9], c: '#ffd8a0', i: 1.6, d: 5 }); W.glows.push({ p: [0.12, 2.27, -1.3], s: 0.9, c: '#ffe0a0', o: 0.6 }); break;
    case 'curry': W.st = E.smooth(ramp(f, 176, 200)); break;
    case 'spoon': W.dim = true; W.fall = (f - 1417) / 30; break;
    case 'faint': W.dim = true; W.fall = 9; break;
    case 'swell': W.swell = E.smooth(ramp(f, 764, 862)); W.drops = f >= 757; break;
    case 'wall': W.rise = 0.02 + 0.98 * E.smooth(ramp(f, 952, 1016)); W.dust = clamp((f - 952) / 10) * (1 - ramp(f, 1022, 1048)); break;
    case 'inside': W.fig = true; break;
    case 'grams': { const t = (f - 1160) / 30; W.tilt = t < 0 ? 0.24 : 0.24 * Math.exp(-t * 1.6) * Math.cos(t * 5.2); break; }
    case 'nerve': W.beat = beatK(f - 1239, 26); break;
    case 'off': W.off = 1355; W.beat = offBeat(f); W.dead = ramp(f, 1372, 1406); break;
    case 'rain': case 'saline': { W.sal = S.id === 'saline'; const fl = 1 + 0.1 * Math.sin(f * 0.7) + 0.06 * Math.sin(f * 1.9); W.pl.push({ p: [0.12, 1.75, -0.6], c: '#ffb860', i: 4.2 * fl, d: 7 }, { p: [0.4, 1.2, 1.2], c: '#ffc888', i: 1.2, d: 5 }); W.glows.push({ p: [0.12, 1.68, -1.55], s: 1.3 * fl, c: '#ffb050', o: 0.3 }); break; }
    case 'globe': W.spin = lerp(0.12, -0.32, ramp(f, 1846, 1946)); break;
    case 'bd': W.pop = E.back(ramp(f, 1950, 1966)); break;
    case 'tsp': W.heap = f < 2094 ? E.back(ramp(f, 2040, 2052)) : 1 - ramp(f, 2094, 2101); W.sp = f >= 2099 ? E.back(ramp(f, 2099, 2110)) : 0; break;
    case 'end': W.sp = 1; W.heap = 0; break;
  } return W; };

// ---------- actors ----------
const HOLD = { shaker, saline };
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: o.expr === 'shock' ? 0 : blinkAt(f, seed), bob: q(id.bob, 3), ...o, tilt: q(id.tilt + (o.tilt || 0), 1), headTilt: q(id.headTilt + (o.headTilt || 0), 1) };
  const s = (CAST[who].scale || 1) * (extra.s || 1), { hold, nv } = extra;
  return { key: who + JSON.stringify([opts, hold, nv]), draw: (p) => { T.romanFront(p, CAST[who].O, opts); const g = p.g;
    if (nv) nerves(g, T.LAST, nv);
    if (hold) { const [hx, hy] = T.LAST.arms[hold.side ?? 1]; g.save(); g.translate(hx, hy + 8); g.rotate(hold.rot || 0); g.scale(hold.k, hold.k); HOLD[hold.fn](g, hold); g.restore(); p.ell(hx, hy, 11, 11, CAST[who].O.skin, 3.5); } },
    x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [], w = q(f * 0.4, 1);
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, extra, f, seed));
  const seat = (seed, y = 0) => y - sitDrop(seed) + 0.03;
  switch (S.id) {
    case 'hook': add('tithi', { expr: f < 40 ? 'shock' : 'nervous', L: 'cheek', R: 'hold', lift: 0.55, tilt: q(1.5 * Math.sin(f * 0.13), 1) }, [0, 0, -0.95], 3, { hold: { fn: 'shaker', k: 0.42, lvl: q(1 - 0.92 * ramp(f, 4, 62), 2), rot: 0.08 }, blob: false }); break;
    case 'heart': add('tithi', { expr: f < 88 ? 'nervous' : 'pained', L: 'belly', R: 'hold', lift: 0.2, tilt: q(2 * Math.sin(f * 0.1), 1) }, [0, 0, -0.95], 3, { hold: { fn: 'shaker', k: 0.42, lvl: 0, rot: 0.2 }, blob: false }); break;
    case 'curry': add('tithi', { expr: f < 170 ? 'smile' : f < 190 ? 'lick' : 'stubborn', L: 'hang', R: f < 190 ? 'hang' : 'cheek', headTilt: f > 190 ? 6 : 0 }, [-0.02, -0.56, -1.35], 3, { blob: false }); break;
    case 'plate': add('tithi', { expr: f < 256 ? 'smile' : f < 272 ? 'neutral' : 'shock', sit: true, L: 'belly', R: f < 274 ? 'hold' : 'cheek', lift: f < 274 ? q(0.45 * smooth(ramp(f, 236, 254)), 2) : 0 }, [0, seat(3), -1.05], 3, { blob: false }); add('nani', { expr: f < 276 ? 'smile_closed' : 'nervous', L: 'hang', R: 'belly' }, [-0.86, 0, -2.0], 9, {}); break;
    case 'taste': break;
    case 'shop': add('dokandar', { expr: f < 474 ? 'nervous' : 'shock', L: f < 474 ? 'belly' : 'temple', R: f < 474 ? 'hang' : 'up', tilt: f > 474 ? q(2 * Math.sin(f * 0.12), 1) : 0 }, [0.92, 0, -2.0], 4, { blob: false }); { const x = lerp(-1.7, -0.56, E.easeOut(ramp(f, 426, 446))) - 0.5 * smooth(ramp(f, 482, 502)); add('nani', { expr: f < 478 ? 'nervous' : 'shock', L: f < 478 ? 'hang' : 'cheek', R: f < 450 ? 'hang' : 'up', step: f < 446 ? q((f * 0.07) % 1, 2) || 0.01 : 0 }, [x, 0.03 * Math.abs(Math.sin(f * 0.45)) * (f < 446 ? 1 : 0), -0.75], 9, { s: 0.92 }); } break;
    case 'beach': add('porjotok', { expr: f < 560 ? 'smile' : f < 590 ? 'lick' : 'shock', L: 'hang', R: f < 552 ? 'hang' : 'cheek' }, [0, 0, -0.9], 5, {}); break;
    case 'beach2': add('porjotok', { expr: f < 640 ? 'shock' : 'grin', L: f < 640 ? 'hang' : 'up', R: f < 640 ? 'cheek' : 'thumb' }, [0, 0, -1.0], 5, {}); break;
    case 'inside': add('tithi', { expr: f < 1090 ? 'smile' : 'nervous', L: 'hang', R: 'hang' }, [0, 0, 0], 3, { blob: false, shadow: false, nv: { g: q(ramp(f, 1062, 1086), 2), t: q((f * 0.022) % 1, 2), b: q(beatK(f - 1051, 26), 1) } }); break;
    case 'grams': add('tithi', { expr: f < 1190 ? 'nervous' : 'shock', L: 'hang', R: f < 1190 ? 'belly' : 'cheek', look: 0.2 }, [0, 0.26, -1.35], 3, { blob: false }); break;
    case 'spoon': add('tithi', { expr: 'dazed', sit: true, L: 'hang', R: 'hold', lift: 0.1, tilt: -4 }, [0, seat(3), -1.05], 3, { blob: false, tint: '#d8d4e4' }); break;
    case 'faint': { const k = smooth(ramp(f, 1470, 1520)); add('tithi', { expr: f < 1476 ? 'dazed' : 'pained', sit: true, L: f < 1470 ? 'hang' : 'belly', R: f < 1470 ? 'temple' : 'hang', headTilt: q(10 * k, 1), tilt: q(5 * k + 1.5 * Math.sin(f * 0.07), 1) }, [0, seat(3) - 0.04 * k, -1.05], 3, { blob: false, tint: '#d8d4e4' }); break; }
    case 'field': add('chashi', { expr: f < 1552 ? 'smile' : 'grin', L: f < 1545 ? 'hip' : 'hip', R: f < 1552 ? 'wave' : 'thumb', wv: w }, [0.02, 0, -1.6], 5, {}); break;
    case 'heap': add('chashi', { expr: f < 1650 ? 'smile' : 'grin', L: 'hip', R: 'point', look: 0.3 }, [-0.12, 0, -1.75], 5, {}); break;
    case 'rain': add('nani', { expr: 'nervous', sit: true, L: 'hang', R: 'belly', headTilt: 6 }, [-0.42, seat(9, 0.12), -1.0], 9, { blob: false, tint: '#ffe6cc' }); add('chhoto', { expr: 'nervous', sit: true, L: 'hang', R: 'belly', headTilt: -10 }, [0.42, 0.2, -0.92], 21, { roll: 0.24 + 0.015 * Math.sin(f * 0.09), blob: false, tint: '#ffe6cc' }); break;
    case 'saline': add('nani', { expr: f < 1812 ? 'smile_closed' : 'smile', sit: true, L: 'hang', R: 'hold', lift: 0.15, headTilt: 5 }, [-0.22, seat(9, 0.12), -1.0], 9, { blob: false, tint: '#ffe6cc', hold: { fn: 'saline', k: 0.36, rot: q(0.16 + 0.14 * smooth(ramp(f, 1786, 1800)), 2) } }); add('chhoto', { expr: f < 1800 ? 'relief' : f < 1824 ? 'relief_open' : 'smile', sit: true, L: 'belly', R: 'hang', headTilt: q(-6 * (1 - ramp(f, 1805, 1830)), 1) }, [0.56, 0.24, -0.85], 21, { s: 0.92, roll: 0.1 * (1 - ramp(f, 1805, 1835)), blob: false, tint: '#ffe6cc' }); break;
    case 'tsp': add('tithi', { expr: f < 2094 ? 'nervous' : 'smile', L: f < 2094 ? 'up' : 'hip', R: f < 2094 ? 'up' : 'thumb' }, [0.0, -0.5, -1.5], 3, { blob: false }); break;
    case 'end': add('nani', { expr: f < 2214 ? 'smile' : 'smile_closed', L: 'hang', R: f < 2214 ? 'belly' : 'wave', wv: w }, [-0.52, 0, -1.25], 9, {}); add('tithi', { expr: f < 2160 ? 'smile' : f < 2210 ? 'smile' : 'grin', L: 'hang', R: f < 2210 ? 'point' : 'wave', wv: w }, [0.42, 0, -1.15], 3, {}); break;
  } return out; };

// ---------- labels and effects (2D cards) ----------
const FX = (key, draw, pos, s, extra = {}) => ({ key, draw, x: pos[0], y: pos[1], z: pos[2], s, blob: false, shadow: false, order: 6, ...extra });
const label = (txt, bg = '#fbf5e6', fg = '#241726', k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k); let size = 92; g.font = `800 ${size}px BnSans`; while (g.measureText(txt).width > 480 && size > 30) { size -= 4; g.font = `800 ${size}px BnSans`; }
  const w = Math.min(570, g.measureText(txt).width + 60), h = size * 1.45; g.fillStyle = '#241726'; g.beginPath(); g.roundRect(-w / 2 - 7, -h / 2 - 7, w + 14, h + 14, 26); g.fill(); g.fillStyle = bg; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 20); g.fill(); g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, size * 0.08); g.restore(); };
const pop = (f, f0) => q(E.back(ramp(f, f0, f0 + 9)), 2);
const art = (fn, o, k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k); fn(g, o); g.restore(); };
const RED = ['#c0392b', '#ffffff'], YEL = ['#f2c14e', '#241726'], CRM = ['#fbf5e6', '#241726'], GRN = ['#2f8f5a', '#ffffff'];
const cross3 = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], nrm = (a) => { const l = Math.hypot(...a); return a.map((v) => v / l); };
/** screen placement: centre at pixel (px,py), k = pixels per card unit */
const onScreen = (f, px, py, k) => { const c = camAt(f), D = dofAt(f), d = D.cinf ? D.focus : 3, t = Math.tan(c.fov * Math.PI / 360), F = nrm(c.look.map((v, i) => v - c.pos[i])), r0 = nrm(cross3(F, [0, 1, 0])), u0 = cross3(r0, F), a = (c.roll || 0) * Math.PI / 180; const R = r0.map((v, i) => v * Math.cos(a) + u0[i] * Math.sin(a)), U = u0.map((v, i) => v * Math.cos(a) - r0[i] * Math.sin(a)); const s = k * 2 * d * t / (1920 * 0.00225), x = (px / 540 - 1) * t * 0.5625 * d, y = (1 - py / 960) * t * d - 1.06875 * s; return { pos: c.pos.map((v, i) => v + F[i] * d + R[i] * x + U[i] * y), s }; };
export const fxAt = (f, T) => { const S = shotAt(f), out = [];
  const SL = (key, t, px, py, f0, [bg, fg] = CRM, f1 = 1e9, fpx = 118) => { if (f >= f1 || f < f0) return; const k = pop(f, f0); if (k > 0.02) { const o = onScreen(f, px, py, fpx / 92); out.push(FX(key + t + k, label(t, bg, fg, k), o.pos, o.s, { order: 30, hud: true })); } };
  const SA = (key, fn, a, px, py, kk, f0 = -1, f1 = 1e9) => { if (f < f0 || f >= f1) return; const k = f0 < 0 ? 1 : pop(f, f0); if (k > 0.02) { const o = onScreen(f, px, py, kk); out.push(FX(key + k + JSON.stringify(a), art(fn, a, k), o.pos, o.s, { order: 29, hud: true })); } };
  const at = (p, s) => [p[0], p[1] - 1.07 * s, p[2]];
  const L = (key, t, pos, s, f0, [bg, fg] = CRM, f1 = 1e9) => { if (f >= f1 || f < f0) return; const k = pop(f, f0); if (k > 0.02) out.push(FX(key + t + k, label(t, bg, fg, k), at(pos, s), s, { order: 8 })); };
  const A = (key, fn, o, pos, s, f0 = -1, f1 = 1e9, extra = {}) => { if (f < f0 || f >= f1) return; const k = f0 < 0 ? 1 : pop(f, f0); if (k > 0.02) out.push(FX(key + k + JSON.stringify(o), art(fn, o, k), at(pos, s), s, { order: 7, ...extra })); };
  const birds = (n, x, y, z, s, a0) => { for (let i = 0; i < n; i++) A('bd' + i, bird, { w: q(f * 0.35 + i * 1.7, 1) }, [x + i * 0.62 * s * 2 + (f - a0) * 0.012 * s * 2, y + (i % 2) * 0.5 * s + 0.04 * Math.sin(f * 0.1 + i), z], s, -1, 1e9, { order: 1 }); };
  switch (S.id) {
    case 'heart': { const d = q(ramp(f, 92, 104), 1); A('hr', heartP, { b: q(f < 94 ? beatK(f - 63, 15) : 0, 1), d }, [0.02, 1.06, -0.72], 0.62, 66); break; }
    case 'curry': SL('pn', 'পানসে!', 540, 620, 191, YEL); break;
    case 'plate': SA('ex', bubble, { txt: '?', col: '#c0392b' }, 800, 440, 0.6, 272); break;
    case 'taste': SL('d', 'ডাল: স্বাদ নেই', 530, 400, 318, RED, 344); SL('b', 'ভর্তা: স্বাদ নেই', 530, 400, 354, RED, 382); SL('s', 'লবণ: খালি!', 530, 400, 401, YEL); break;
    case 'shop': SL('no', 'লবণ নেই!', 520, 380, 504, RED); break;
    case 'beach': birds(4, -1.6, 3.6, -6, 0.5, 529); SL('nn', 'নোনা নেই!', 540, 420, 597, YEL); break;
    case 'beach2': birds(3, -1.4, 3.3, -6, 0.5, 623); break;
    case 'fish': SL('mr', 'মৃত্যুফাঁদ', 540, 390, 726, RED); break;
    case 'swell': SL('pa', 'পানি ঢুকছে', 540, 390, 798, CRM, 825); SA('ln', lens, { k: q(smooth(ramp(f, 838, 866)), 2) }, 660, 520, 1.0, 826); break;
    case 'wall': SL('ft', 'প্রায় ৫০ তলা!', 520, 400, 1006, RED); break;
    case 'grams': SL('gm', 'প্রায় ২০০ গ্রাম', 540, 370, 1213, YEL); break;
    case 'nerve': SL('na', 'সোডিয়াম', 540, 370, 1264, YEL, 1294); SL('sg', 'স্নায়ুর সংকেত', 540, 370, 1296, CRM, 1350); break;
    case 'off': SL('nz', 'সংকেত নেই', 540, 390, 1388, RED); break;
    case 'field': birds(4, -1.9, 3.2, -6, 0.48, 1526); SL('vn', 'ভয় নেই', 540, 420, 1532, GRN); break;
    case 'heap': birds(3, -0.6, 2.6, -6, 0.42, 1608); break;
    case 'rain': case 'saline': A('hc', harican, { t: q((f * 0.11) % 1, 1) }, [0.12 + 0.012 * Math.sin(f * 0.05), S.id === 'rain' ? 1.78 : 1.66, -1.6], 0.72, -1, 1e9, { roll: 0.05 * Math.sin(f * 0.05) }); if (S.id === 'saline') SL('ks', 'খাবার স্যালাইন', 530, 370, 1810, GRN); break;
    case 'globe': SL('pk', 'আনুমানিক', 540, 325, 1889, CRM, 1e9, 84); SL('p5', '৫ কোটি প্রাণ', 540, 490, 1906, YEL); break;
    case 'bd': SL('bb', 'বাংলাদেশ', 540, 380, 1998, GRN); break;
    case 'tsp': if (f < 2096) SA('cr', cross, 0.9, 540, 1330, 0.9, 2074, 2095); SL('bp', 'বেশি = বিপদ', 530, 660, 2060, RED, 2095); SL('tc', '১ চা চামচের কম', 530, 660, 2110, GRN); break;
  } return out; };
