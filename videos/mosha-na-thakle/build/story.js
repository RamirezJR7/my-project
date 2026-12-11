// "কী হবে যদি পৃথিবীর সব মশা হারিয়ে যায়?" — JR 3D short. Timed to voice.wav (80.53 s) + a 3 s outro for the follow card.
// Phrase/word times: work/words.json (silence-align). Every visual reaction lands 0-3 frames before its word.
import { M as E, camFromKeys, idle, blinkAt, walk, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
import { mosq, bird, fish, larva, nymph, dragonfly, orchid } from './bugs.js';
export const FPS = 30, TOTAL = 2506, DECK = 0;
export const LANG = 'bn';
export const TEXT = {
  posterWater: ['জমা পানি', 'ফেলে দিন'], december: 'ডিসেম্বর', clinic: 'স্বাস্থ্যকেন্দ্র', diseases: ['ডেঙ্গু', 'ম্যালেরিয়া', 'চিকুনগুনিয়া'], diseaseSub: 'মশাবাহিত রোগ',
  pharmacy: 'ফার্মেসি', museumTitle: 'মশার প্রজাতি', journal: 'নেচার · ২০১০', journalHead: 'মশা ছাড়া পৃথিবী?', species: ['এডিস', 'অ্যানোফিলিস', 'কিউলেক্স', 'অন্যান্য'], labSign: 'মশা গবেষণাগার',
  wardTitle: 'ডেঙ্গুতে মৃত্যু · ২০২৬', wardSub: '৩০ নভেম্বর পর্যন্ত', zero: 'মশা: ০', malaria: 'ম্যালেরিয়ায় মৃত্যু · ২০২৪', noNet: 'মশারি লাগবে না', noCoil: 'কয়েল লাগবে না',
  species3700: '৩,৭০০+ প্রজাতি', notAll: 'সবাই কামড়ায় না', female: 'মেয়ে মশা', male: 'ছেলে মশা: ফুলের রস', larva: 'লার্ভা', fishL: 'মাছ', nymphL: 'ফড়িংয়ের বাচ্চা',
  cloud: 'মশার মেঘ', oneSci: 'এক বিজ্ঞানীর হিসাব', half: 'পাখি অর্ধেকের বেশি কম?', otherSci: 'অন্য বিজ্ঞানী', otherBug: 'অন্য পোকা', orchidL: 'অর্কিড', pollen: 'পরাগ',
  nature: 'প্রকৃতি সামলে নেবে', allQ: 'সব মশা মারা?', fewSp: 'শুধু রোগ ছড়ানো প্রজাতি', water: 'জমা পানি = মশার বাসা',
};
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'ward', set: 'ward', a: 0, b: 175, light: 'ward' },
  { id: 'bedroom', set: 'bedroom', a: 176, b: 358, light: 'morning' },
  { id: 'clinic', set: 'clinic', a: 359, b: 508, light: 'day' },
  { id: 'globe', set: 'globe', a: 509, b: 680, light: 'explain' },
  { id: 'village', set: 'village', a: 681, b: 778, light: 'lantern' },
  { id: 'museum', set: 'museum', a: 779, b: 972, light: 'museum' },
  { id: 'garden', set: 'garden', a: 973, b: 1148, light: 'dusk' },
  { id: 'pond', set: 'pond', a: 1149, b: 1280, light: 'day' },
  { id: 'tundra', set: 'tundra', a: 1281, b: 1592, light: 'arctic' },
  { id: 'tundra2', set: 'tundra2', a: 1593, b: 1712, light: 'arcticEve' },
  { id: 'orchid', set: 'orchid', a: 1713, b: 1815, light: 'forest' },
  { id: 'library', set: 'library', a: 1816, b: 2085, light: 'lamp' },
  { id: 'lab', set: 'lab', a: 2086, b: 2236, light: 'lab' },
  { id: 'balcony', set: 'balcony', a: 2237, b: 2505, light: 'afternoon' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const smooth = E.smooth;

// ---------- lights ----------
const base = { waterDeep: '#3d6f78', waterShal: '#7aa8a0', glint: '#e8f2e0', vig: 0.2 };
export const LIGHTS = {
  ward: { ...base, az: 160, el: 70, sky: '#d6ecff', ground: '#5a6a6a', hemi: 1.35, sun: '#eaf6ff', sunI: 1.2, fog: '#1d2440', fogNear: 30, fogFar: 120, skyTop: '#0e1430', skyHor: '#26365e', sat: 1.0, gain: '#eef6ff', vig: 0.3, shadowExt: 6 },
  morning: { ...base, az: 30, el: 25, sky: '#ffe8c8', ground: '#8a6a52', hemi: 1.3, sun: '#ffd8a0', sunI: 2.0, fog: '#f4e0c0', fogNear: 30, fogFar: 160, skyTop: '#8fc0ec', skyHor: '#ffe2b0', sat: 1.08, gain: '#fff6e8', shadowExt: 6 },
  day: { ...base, az: 140, el: 52, sky: '#c4d6f2', ground: '#8a8262', hemi: 1.15, sun: '#fff1dc', sunI: 2.4, fog: '#cadcf0', fogNear: 50, fogFar: 300, skyTop: '#3f80d4', skyHor: '#c3daf2', sat: 1.1, shadowExt: 12 },
  explain: { ...base, az: 60, el: 30, sky: '#6f86c8', ground: '#2c2440', hemi: 1.25, sun: '#fff0dc', sunI: 2.0, fog: '#0f1a36', fogNear: 120, fogFar: 300, skyTop: '#070d22', skyHor: '#1a2550', sat: 1.12, vig: 0.32, shadowExt: 8 },
  lantern: { ...base, az: -30, el: 35, sky: '#ffb870', ground: '#4a3020', hemi: 0.95, sun: '#ffb060', sunI: 1.6, fog: '#2a1a14', fogNear: 30, fogFar: 120, skyTop: '#0b1026', skyHor: '#1f2c55', sat: 1.05, gain: '#ffe8cc', vig: 0.4, shadowExt: 5 },
  museum: { ...base, az: 120, el: 65, sky: '#fff4e0', ground: '#6a5a4a', hemi: 1.4, sun: '#fff6e8', sunI: 1.5, fog: '#d8e2ee', fogNear: 40, fogFar: 200, skyTop: '#5a8fd0', skyHor: '#d8e6f2', sat: 1.04, shadowExt: 7 },
  dusk: { ...base, az: 200, el: 8, sky: '#9a88c0', ground: '#4a3a40', hemi: 1.1, sun: '#ffa060', sunI: 2.1, fog: '#c99088', fogNear: 30, fogFar: 160, skyTop: '#3b3f7a', skyHor: '#ff9e6e', sunDisc: '#ffe0b0', sunSize: 0.004, sat: 1.12, vig: 0.26, shadowExt: 6 },
  arctic: { ...base, az: 150, el: 35, sky: '#d0e2f8', ground: '#7a8a62', hemi: 1.2, sun: '#fffaf0', sunI: 2.4, fog: '#d6e4f2', fogNear: 60, fogFar: 520, skyTop: '#4a8ad8', skyHor: '#e2eef8', sat: 1.05, waterDeep: '#3a6a8a', waterShal: '#8ab8d0', shadowExt: 10 },
  arcticEve: { ...base, az: 230, el: 9, sky: '#c8a8b8', ground: '#5a4a40', hemi: 1.0, sun: '#ffb880', sunI: 2.2, fog: '#e8b8a0', fogNear: 60, fogFar: 520, skyTop: '#5a6aa8', skyHor: '#ffc8a0', sunDisc: '#fff0c8', sunSize: 0.005, sat: 1.05, waterDeep: '#5a5a8a', waterShal: '#e8a888', glint: '#fff0d8', vig: 0.26, shadowExt: 8 },
  forest: { ...base, az: 230, el: 14, sky: '#8aa0b8', ground: '#2a3a2a', hemi: 1.05, sun: '#ffc890', sunI: 1.8, fog: '#4a5a6a', fogNear: 8, fogFar: 60, skyTop: '#2b3a66', skyHor: '#c89a8a', sat: 1.05, waterDeep: '#2a3a3a', waterShal: '#4a6a5a', vig: 0.34, shadowExt: 4 },
  lamp: { ...base, az: -40, el: 40, sky: '#ffd9a8', ground: '#5a3a2a', hemi: 1.15, sun: '#ffd8a0', sunI: 1.5, fog: '#3a3046', fogNear: 30, fogFar: 120, skyTop: '#1c2240', skyHor: '#2b3a66', sat: 1.06, gain: '#fff0dc', vig: 0.32, shadowExt: 5 },
  lab: { ...base, az: 120, el: 55, sky: '#eef4fa', ground: '#8a8a8a', hemi: 1.45, sun: '#ffffff', sunI: 1.4, fog: '#d8e2ee', fogNear: 40, fogFar: 200, skyTop: '#5a8fd0', skyHor: '#d8e6f2', sat: 1.04, shadowExt: 6 },
  afternoon: { ...base, az: 230, el: 30, sky: '#d0dcf0', ground: '#8a7a62', hemi: 1.2, sun: '#ffe6c0', sunI: 2.3, fog: '#d6dce6', fogNear: 40, fogFar: 260, skyTop: '#4f88d0', skyHor: '#e8e0d0', sat: 1.08, shadowExt: 5 },
};
export const lightFor = (S, f) => ({ ...LIGHTS[S.light] });

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const CAMS = {
  ward: [P([0, 1.6, 3.8], [0, 1.7, -3], 46, 0), P([0, 1.55, 3.0], [0, 1.8, -3], 44, 110), P([0, 1.65, 3.1], [0, 2.25, -4], 42, 150), P([0, 1.66, 3.0], [0, 2.27, -4], 41, 175)],
  bedroom: [P([0.2, 1.45, 3.0], [0.0, 1.3, -2.5], 46, 176), P([0.15, 1.4, 2.1], [0.2, 1.3, -2], 42, 290), P([0.3, 1.55, 1.3], [0.45, 1.7, -1.4], 38, 330), P([0.3, 1.56, 1.2], [0.45, 1.72, -1.4], 37, 358)],
  clinic: [P([-0.6, 2.1, 5.8], [-0.6, 2.6, -5.5], 48, 359), P([-0.6, 2.4, 4.4], [-0.6, 2.85, -5.5], 46, 455), P([-0.5, 1.9, 5.6], [-0.5, 2.1, -5.5], 50, 508, { ease: 'easeOut' })],
  globe: [P([0, 2.0, 6.0], [0, 2.0, -4], 46, 509), P([0.4, 2.1, 5.0], [0, 2.1, -4], 44, 600), P([0.5, 2.2, 4.6], [0, 2.3, -4], 43, 680, { roll: 2 })],
  village: [P([0.1, 1.35, 2.8], [-0.2, 1.0, -2], 46, 681), P([0.15, 1.3, 2.4], [-0.2, 0.95, -2], 44, 728), P([0.55, 0.95, 1.2], [0.75, 0.15, -1.1], 40, 760), P([0.55, 0.92, 1.1], [0.75, 0.12, -1.1], 39, 778)],
  museum: [P([0, 1.7, 3.8], [0, 2.2, -4], 46, 779), P([0, 1.95, 2.8], [0, 2.3, -4], 44, 900), P([0.2, 1.55, 2.9], [0.2, 1.4, -2], 44, 972)],
  garden: [P([-0.3, 1.22, 1.5], [-0.35, 1.12, -0.9], 38, 973), P([-0.25, 1.2, 1.3], [-0.35, 1.12, -0.9], 37, 1078), P([0.72, 1.17, 0.95], [0.75, 1.05, -0.75], 34, 1102, { path: [[0.2, 1.25, 1.2]] }), P([0.74, 1.16, 0.85], [0.75, 1.05, -0.75], 33, 1148)],
  pond: [P([0, 1.1, 3.6], [0, 0.45, -3], 46, 1149), P([0.3, 0.8, 2.6], [0.2, 0.55, -3], 42, 1280)],
  tundra: [P([0, 1.6, 4.0], [0, 1.4, -4], 48, 1281), P([0.2, 1.5, 3.1], [0.1, 1.3, -4], 44, 1440), P([0.5, 2.1, 4.6], [0.8, 0.9, -4], 48, 1592)],
  tundra2: [P([0.6, 1.5, 2.9], [0.3, 1.2, -3], 44, 1593), P([0.3, 1.4, 2.2], [0.4, 1.15, -3], 40, 1712)],
  orchid: [P([0.15, 0.55, 1.1], [0.1, 0.4, -1.0], 40, 1713), P([0.05, 0.45, 0.75], [0.1, 0.38, -1.0], 36, 1815)],
  library: [P([0, 1.6, 3.2], [0, 1.3, -2], 46, 1816), P([0.05, 2.15, 0.6], [0.05, 0.83, -0.9], 50, 1876), P([0.05, 2.12, 0.55], [0.05, 0.83, -0.92], 49, 1925),
            P([0.6, 1.5, 2.3], [0.35, 1.25, -1.6], 44, 1975), P([0.72, 1.25, 0.55], [0.68, 1.0, -1.25], 36, 2025), P([0.72, 1.24, 0.5], [0.68, 1.0, -1.25], 35, 2085)],
  lab: [P([0, 1.6, 3.4], [0, 1.4, -2.8], 46, 2086), P([0, 1.55, 3.0], [0, 1.4, -2.8], 44, 2150), P([-0.6, 1.5, 2.2], [-1.2, 1.25, -2.8], 42, 2190), P([-0.6, 1.5, 2.1], [-1.2, 1.25, -2.8], 41, 2236)],
  balcony: [P([0, 1.4, 1.75], [0, 1.25, -2.2], 46, 2237), P([0.1, 1.35, 1.6], [-0.2, 1.2, -2.2], 45, 2290), P([0.45, 1.15, 1.2], [1.2, 0.45, -0.9], 42, 2330),
            P([0.85, 0.46, 0.16], [0.85, 0.06, -0.36], 34, 2392), P([0.85, 0.45, 0.14], [0.85, 0.06, -0.36], 33, 2505)],
};
const KICKS = [{ f: 141, a: 0.03 }, { f: 409, a: 0.025 }, { f: 418, a: 0.025 }, { f: 436, a: 0.025 }, { f: 1213, a: 0.02 }, { f: 2114, a: 0.03 }, { f: 2394, a: 0.03 }];
const CUTS = SHOTS.slice(1).map((s) => s.a);
export const camAt = (f) => {
  const S = shotAt(f), c = camFromKeys(CAMS[S.id], f, { kicks: KICKS });
  c.flash = 0; // soft flash on every place cut; stronger on the jump into space
  for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 5) c.flash = Math.max(c.flash, (k === 509 ? 0.7 : 0.3) * (1 - d / 5)); }
  if (S.id === 'globe') c.shadowAt = [0, 1.5, -4];
  if (S.id === 'clinic') c.shadowAt = [-0.6, 0, -4.5];
  if (S.id === 'tundra' || S.id === 'tundra2') c.shadowAt = [0.4, 0, -3];
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f), L = C.look;
  switch (S.id) {
    case 'ward': return { focus: dist(C.pos, f < 125 ? [0, 1.5, -1.2] : [0, 2.5, -4.08]), cinf: 8 };
    case 'bedroom': return { focus: dist(C.pos, [0.45, 1.6, -1.4]), cinf: 9 };
    case 'garden': return { focus: dist(C.pos, f < 1090 ? [-0.35, 1.12, -0.9] : [0.75, 1.05, -0.75]), cinf: 12 };
    case 'orchid': return { focus: dist(C.pos, [0.15, 0.4, -0.35]), cinf: 12 };
    case 'library': return f > 1860 && f < 1960 ? { focus: dist(C.pos, [0.05, 0.83, -0.95]), cinf: 9 } : f >= 2010 ? { focus: dist(C.pos, [0.68, 1.0, -1.25]), cinf: 10 } : { focus: dist(C.pos, L), cinf: 7 };
    case 'village': case 'museum': case 'lab': case 'tundra2': return { focus: dist(C.pos, L), cinf: 7 };
    case 'balcony': return f > 2340 ? { focus: dist(C.pos, [0.85, 0.12, -0.35]), cinf: 11 } : { focus: dist(C.pos, L), cinf: 7 };
  }
  return { focus: 10, cinf: 0 };
};

// ---------- world state ----------
export const worldAt = (f) => ({
  count: Math.round(533 * smooth(ramp(f, 132, 168))),
  dots: f >= 522,
  globeRot: -4.57 + f * 0.0045,
  poster: [409, 418, 436].map((a) => ({ x: f >= a, fall: E.easeIn(ramp(f, 466 + (a - 409) * 0.4, 490 + (a - 409) * 0.4)) })),
  netDown: smooth(ramp(f, 698, 728)),
  coilOff: f >= 740,
});

// ---------- actors ----------
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: blinkAt(f, seed), bob: q(id.bob, 3), tilt: q(id.tilt, 1), headTilt: q(id.headTilt, 1), ...o };
  const s = (CAST[who].scale || 1) * (extra.s || 1);
  return { key: who + JSON.stringify(opts), draw: (p) => T.romanFront(p, CAST[who].O, opts), x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  const tint = { ward: '#e8f2ff', lantern: '#ffe0bc', dusk: '#ffe2d0', arcticEve: '#ffe6d6', forest: '#e6e2e8', lamp: '#fff0dc', morning: '#fff4e6' }[S.light] || '#ffffff';
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, { tint, ...extra }, f, seed));
  switch (S.id) {
    case 'ward': {
      add('nurse', { expr: f < 140 ? 'neutral' : 'pained', L: 'hang', R: f > 60 && f < 130 ? 'point' : 'hang', look: 0.3 }, [-0.55, 0, -1.2], 11);
      add('doctor', { expr: f < 120 ? 'stern' : 'pained', L: f > 140 ? 'temple' : 'hang', R: 'hip', look: -0.3 }, [0.62, 0, -1.0], 13);
      break; }
    case 'bedroom': {
      const st = f >= 222 && f < 266, look = f >= 270 ? q(0.5 * Math.sin((f - 270) * 0.09), 2) : 0;
      add('rashed', { expr: f < 228 ? 'snore' : f < 266 ? 'relief_open' : f < 328 ? 'neutral' : 'shock', L: st ? 'up' : f >= 330 ? 'cheek' : 'hang', R: st ? 'up' : f >= 300 && f < 330 ? 'temple' : 'hang', look, swirl: q((f * 0.3) % 6.28, 1) }, [0.45, 0, -1.4], 3);
      break; }
    case 'clinic': {
      const yay = f >= 475;
      add('doctor', { expr: yay ? 'laugh' : 'smile', L: yay ? 'up' : 'hang', R: yay ? 'thumb' : 'hang', look: 0.3 }, [-1.75, 0, -3.3], 13);
      add('nurse', { expr: yay ? 'laugh' : 'smile', L: yay ? 'wave' : 'hang', R: 'hang', wv: q(Math.sin(f * 0.3), 1) }, [0.95, 0, -3.1], 11);
      break; }
    case 'village': {
      const lift = f >= 690 && f < 732;
      add('salma', { expr: f < 735 ? 'smile' : 'laugh', L: lift ? 'up' : 'hang', R: lift ? 'up' : f >= 740 ? 'thumb' : 'hang', look: -0.3 }, [0.45, 0, -1.25], 51);
      add('bachchu', { expr: f < 700 ? 'neutral' : 'grin', L: f >= 745 ? 'wave' : 'hang', R: 'hang', wv: q(Math.sin(f * 0.3), 1) }, [-0.8, 0, -1.0], 61);
      break; }
    case 'museum': {
      add('hasan', { expr: f < 850 ? 'neutral' : 'grin', L: 'hang', R: f >= 812 && f < 910 ? 'point' : 'hang', facing: -1, look: -0.3 }, [-0.7, 0, -1.75], 31);
      add('nadia', { expr: f < 914 ? 'smile' : 'stern', L: 'hang', R: f >= 916 ? 'thumb' : 'hang', headTilt: f >= 916 && f < 960 ? q(9 * Math.sin((f - 916) * 0.5), 1) : 0, look: 0.3 }, [0.78, 0, -1.3], 41);
      break; }
    case 'tundra': {
      add('arctic1', { expr: f < 1396 ? 'neutral' : f < 1520 ? 'stern' : 'nervous', L: 'hang', R: f >= 1396 && f < 1500 ? 'point' : f >= 1520 ? 'temple' : 'hang', swirl: q((f * 0.3) % 6.28, 1), look: 0.4 }, [-0.75, 0, -1.8], 71);
      break; }
    case 'tundra2': {
      add('arctic2', { expr: f < 1650 ? 'neutral' : 'smile', L: 'cheek', R: f < 1650 ? 'cheek' : 'thumb', look: 0.4 }, [-0.1, 0, -1.6], 81);
      break; }
    case 'library': {
      add('nadia', { expr: f < 1835 ? 'neutral' : f < 1940 ? 'nervous' : 'smile', L: 'hang', R: f >= 1940 && f < 2010 ? 'point' : 'hang', look: -0.2 }, [0.35, 0, -1.95], 41);
      break; }
    case 'lab': {
      const no = f >= 2112 && f < 2150;
      add('hasan', { expr: no ? 'stern' : 'neutral', headTilt: no ? q(10 * Math.sin((f - 2112) * 0.6), 1) : 0, L: 'hang', R: f >= 2165 ? 'point' : 'hang', facing: -1, look: -0.3 }, [-0.55, 0, -1.65], 31);
      add('nadia', { expr: f < 2165 ? 'neutral' : 'smile', L: 'hang', R: f >= 2190 ? 'thumb' : 'hang' }, [1.05, 0, -1.55], 41);
      break; }
    case 'balcony': {
      add('tuba', { expr: f < 2300 ? 'smile' : 'neutral', L: 'hang', R: f < 2300 ? 'reach' : 'hang', lift: 0.25, look: f >= 2300 ? -0.4 : 0.2 }, [-0.3, 0, -1.25], 61);
      break; }
  }
  return out;
};

// ---------- labels and effects (2D cards) ----------
const FX = (key, draw, pos, s, extra = {}) => ({ key, draw, x: pos[0], y: pos[1], z: pos[2], s, blob: false, shadow: false, order: 6, ...extra });
const label = (txt, bg = '#fbf5e6', fg = '#241726', k = 1) => (p) => {
  const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  let size = 92; g.font = `800 ${size}px BnSans`; while (g.measureText(txt).width > 480 && size > 30) { size -= 4; g.font = `800 ${size}px BnSans`; }
  const w = Math.min(570, g.measureText(txt).width + 60), h = size * 1.45;
  g.fillStyle = '#241726'; g.beginPath(); g.roundRect(-w / 2 - 7, -h / 2 - 7, w + 14, h + 14, 26); g.fill();
  g.fillStyle = bg; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 20); g.fill();
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, size * 0.08); g.restore();
};
const pop = (f, f0) => q(E.back(ramp(f, f0, f0 + 9)), 2);
const cross = (k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k); g.lineCap = 'round';
  for (const [w, c] of [[90, '#241726'], [62, '#e23b30']]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(-170, -170); g.lineTo(170, 170); g.moveTo(170, -170); g.lineTo(-170, 170); g.stroke(); } g.restore(); };
const bubble = (txt, k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  g.fillStyle = '#241726'; g.beginPath(); g.arc(0, 0, 150, 0, 7); g.fill(); g.beginPath(); g.moveTo(-40, 120); g.lineTo(-90, 230); g.lineTo(30, 130); g.fill();
  g.fillStyle = '#ffffff'; g.beginPath(); g.arc(0, 0, 132, 0, 7); g.fill();
  g.fillStyle = '#241726'; g.font = '800 200px BnSans'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 18); g.restore(); };
const ring = (k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k); for (const [w, c] of [[44, '#241726'], [26, '#e23b30']]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.arc(0, 0, 230, 0, 7); g.stroke(); g.beginPath(); g.arc(0, 0, 120, 0, 7); g.stroke(); } g.restore(); };
const bug = (fn, o, k = 1, flip = false) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(flip ? -k : k, k); fn(g, o); g.restore(); };
const swarm = (n, seed, t, col = '#241726', r0 = 220, size = 7) => (p) => { const g = p.g; g.save(); g.translate(300, 500); let s = seed;
  const rnd = () => ((s = (s * 16807) % 2147483647) / 2147483647); for (let i = 0; i < n; i++) { const a = rnd() * 6.28, d = Math.sqrt(rnd()) * r0, w = rnd() * 6.28; const x = Math.cos(a) * d + 18 * Math.sin(t * 6.28 * 2 + w), y = Math.sin(a) * d * 0.7 + 14 * Math.cos(t * 6.28 * 3 + w);
    g.fillStyle = col; g.beginPath(); g.ellipse(x, y, size, size * 0.6, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,255,255,.6)'; g.lineWidth = 2; g.beginPath(); g.moveTo(x - size, y - size); g.lineTo(x + size, y - size * 1.6); g.stroke(); } g.restore(); };
const inset = (t, f) => (p) => { const g = p.g; g.save(); g.translate(300, 500);
  g.fillStyle = '#241726'; g.beginPath(); g.arc(0, 0, 268, 0, 7); g.fill(); g.save(); g.beginPath(); g.arc(0, 0, 250, 0, 7); g.clip();
  const gr = g.createLinearGradient(0, -250, 0, 250); gr.addColorStop(0, '#8fd0d8'); gr.addColorStop(1, '#2f6f8f'); g.fillStyle = gr; g.fillRect(-260, -260, 520, 520);
  g.fillStyle = 'rgba(255,255,255,.5)'; g.fillRect(-260, -170, 520, 6);
  for (let i = 0; i < 4; i++) { g.save(); g.translate(-150 + i * 95, -100 + (i % 2) * 14); g.scale(0.55, 0.55); larva(g, { t: (t * 2 + i * 0.3) % 1 }); g.restore(); }
  if (f >= 1210) { const k = ramp(f, 1210, 1250); g.save(); g.translate(lerp(330, -60, k), 120); g.scale(-0.55, 0.55); fish(g, { col: '#c9a03a' }); g.restore(); }
  if (f >= 1228) { g.save(); g.translate(130, 200); g.scale(0.45, 0.45); nymph(g, { t }); g.restore(); }
  g.restore(); g.restore(); };
const drop2egg = (k) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  g.fillStyle = '#241726'; g.beginPath(); g.roundRect(-270, -110, 540, 220, 40); g.fill(); g.fillStyle = '#fbf5e6'; g.beginPath(); g.roundRect(-258, -98, 516, 196, 32); g.fill();
  g.fillStyle = '#c0392b'; g.beginPath(); g.moveTo(-170, -70); g.bezierCurveTo(-120, -10, -110, 60, -170, 66); g.bezierCurveTo(-230, 60, -220, -10, -170, -70); g.fill(); g.lineWidth = 8; g.strokeStyle = '#241726'; g.stroke();
  g.lineWidth = 16; g.beginPath(); g.moveTo(-80, 0); g.lineTo(40, 0); g.stroke(); g.fillStyle = '#241726'; g.beginPath(); g.moveTo(40, -30); g.lineTo(80, 0); g.lineTo(40, 30); g.fill();
  for (let i = 0; i < 4; i++) { g.fillStyle = '#f4efe2'; g.beginPath(); g.ellipse(130 + (i % 2) * 50, -30 + Math.floor(i / 2) * 60, 24, 32, 0.3, 0, 7); g.fill(); g.lineWidth = 6; g.stroke(); }
  g.restore(); };

export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  const L = (key, txt, pos, s, f0, bg, fg, f1 = 1e9) => { if (f >= f1) return; const k = pop(f, f0); if (k > 0.02) out.push(FX(key + k, label(txt, bg, fg, k), pos, s)); };
  const buzz = (key, pos, s, o = {}, f0 = 0, amp = 0.12) => { const t = q((f * 0.5) % 1, 1), ph = f * 0.07 + f0;
    out.push(FX(key + t + JSON.stringify(o), bug(mosq, { t, ...o }, 1, o.flip), [pos[0] + amp * Math.sin(ph), pos[1] + amp * 0.6 * Math.sin(ph * 1.7), pos[2] + amp * 0.4 * Math.cos(ph * 1.3)], s, { order: 7 })); };
  switch (S.id) {
    case 'ward': buzz('mw', [0.25, 1.75, -0.2], 0.18, {}, 0, 0.25); break;
    case 'bedroom':
      if (f >= 300) L('zero', TEXT.zero, [-0.25, 2.0, -1.9], 0.5, 300, '#fbf5e6', '#c0392b');
      if (f >= 328) out.push(FX('q' + pop(f, 328), bubble('?', pop(f, 328)), [0.78, 1.66, -1.2], 0.26, { order: 7 }));
      break;
    case 'clinic': [409, 418, 436].forEach((a, i) => { if (f >= a && f < 470) out.push(FX('xp' + i + pop(f, a), cross(pop(f, a) * 0.85), [[-2.3, -1.15, 1.25][i], 2.08, -5.2], 0.7, { order: 7 })); });
      if (f >= 484) { const t = q(ramp(f, 484, 508), 2); out.push(FX('pf' + t, (p) => { p.g.translate(150, 700); T.fxPuff(p, t); }, [-0.6, 0.6, -4.8], 2.2)); }
      break;
    case 'globe':
      L('mal', TEXT.malaria, [0, 3.0, -2.2], 1.3, 524);
      if (f >= 612) { const n = bnDigits(Math.round(610000 * smooth(ramp(f, 612, 655))).toLocaleString('en-IN')), k = pop(f, 612); out.push(FX('cnt' + n + k, label(n, '#c0392b', '#ffffff', k), [0, -0.6, -1.6], 1.6)); }
      break;
    case 'village':
      L('nonet', TEXT.noNet, [-0.6, 1.95, -1.6], 0.62, 700, undefined, undefined, 735);
      if (f < 742) { const t = q(((f - 681) / 40) % 1, 2); out.push(FX('smk' + t, (p) => { p.g.translate(150, 760); p.g.globalAlpha = 0.7; T.fxPuff(p, t); }, [0.75, 0.0, -1.1], 0.25)); }
      if (f >= 740) { out.push(FX('xc' + pop(f, 740), cross(pop(f, 740) * 0.7), [0.75, -0.05, -1.05], 0.22, { order: 7 })); L('nocoil', TEXT.noCoil, [0.75, 0.25, -1.05], 0.25, 744); }
      break;
    case 'museum':
      L('sp', TEXT.species3700, [0, 2.05, -3.2], 1.0, 856, '#c0392b', '#ffffff', 914);
      if (f >= 916) L('notall', TEXT.notAll, [0.2, 2.0, -2.6], 0.9, 916);
      buzz('mm', [1.4, 0.95, -1.6], 0.14, {}, 2, 0.05);
      break;
    case 'garden': {
      buzz('fem', [-0.35, 0.82, -0.9], 0.32, { blood: q(ramp(f, 1055, 1075), 1) }, 0, 0.05);
      L('fl', TEXT.female, [-0.35, 1.38, -0.95], 0.22, 998, '#c0392b', '#ffffff', 1088);
      if (f >= 1030 && f < 1088) { const k = pop(f, 1030); out.push(FX('egg' + k, drop2egg(k), [-0.35, 0.5, -0.85], 0.2, { order: 7 })); }
      if (f >= 1085) { const t = q((f * 0.15) % 1, 1); out.push(FX('male' + t, bug(mosq, { t, male: true, stripes: false, body: '#5a4a3a' }, 0.9), [0.75, 0.93, -0.7], 0.15, { order: 7 })); }
      L('ml', TEXT.male, [0.75, 1.22, -0.75], 0.17, 1100, '#2f8f6a', '#ffffff');
      break; }
    case 'pond': {
      const t = q((f / 24) % 1, 2);
      if (f >= 1170) { const k = q(E.back(ramp(f, 1170, 1182)), 2); out.push(FX('ins' + t + (f >= 1210 ? q(ramp(f, 1210, 1250), 2) : '') + (f >= 1228 ? 'n' : '') + k, (p) => { p.g.translate(300, 500); p.g.scale(k, k); p.g.translate(-300, -500); inset(t, f)(p); }, [-0.05, 0.2, -1.6], 0.95, { order: 7 })); }
      L('lv', TEXT.larva, [-0.05, 1.95, -1.55], 0.4, 1192);
      if (f >= 1212 && f < 1250) { const k = ramp(f, 1212, 1246); out.push(FX('jf' + q(k, 2), bug(fish, { col: '#c9a03a' }, 1, true), [1.0 - k * 0.9, 0.05 + Math.sin(k * Math.PI) * 0.8, -2.4], 0.35, { roll: q(-1.2 + k * 2.4, 2) })); }
      if (f >= 1240 && f < 1262) { const t2 = q(ramp(f, 1240, 1262), 2); out.push(FX('spl' + t2, (p) => { p.g.translate(150, 600); T.fxSplash(p, t2); }, [0.15, 0.0, -2.4], 0.4)); }
      if (f >= 1229) { const t3 = q((f * 0.5) % 1, 1); out.push(FX('dfly' + t3, bug(dragonfly, { t: t3 }), [0.9 + 0.1 * Math.sin(f * 0.05), 1.05 + 0.05 * Math.sin(f * 0.13), -1.6], 0.25, { order: 7 })); }
      break; }
    case 'tundra': {
      const t = q((f / 20) % 1, 2);
      out.push(FX('sw' + t, swarm(160, 7, t), [1.0, 0.9, -3.6], 1.1 + 0.4 * smooth(ramp(f, 1345, 1372)), { order: 5 }));
      L('cl', TEXT.cloud, [1.0, 3.5, -3.6], 0.9, 1364, undefined, undefined, 1400);
      L('one', TEXT.oneSci, [-0.75, 2.45, -1.7], 0.55, 1404, '#fbf5e6', '#241726', 1515);
      L('half', TEXT.half, [0.4, 1.9, -2.6], 0.95, 1520, '#c0392b', '#ffffff');
      const gone = smooth(ramp(f, 1525, 1575));
      [[0.4, -2.6], [1.1, -3.0], [1.8, -2.4], [0.0, -3.4], [2.4, -3.3], [0.8, -4.2], [1.6, -4.6], [-0.4, -4.4], [2.8, -4.4], [0.3, -5.2]].forEach(([x, z], i) => {
        const leave = i % 2 === 1, up = leave ? gone : 0, tt = q((f * 0.2 + i * 0.3) % 1, 1), peck = leave || f % 60 < 40 ? 0 : q(Math.abs(Math.sin((f + i * 9) * 0.25)), 1);
        if (leave && gone > 0.98) return;
        out.push(FX('b' + i + (up > 0 ? 'f' + tt : 'p' + peck), bug(bird, { fly: up > 0, t: tt, col: i % 3 ? '#8a6a4a' : '#6a5a4a', peck }, 0.85, i % 2 === 0), [x + up * 3 * (i % 4 - 1.5), up * 4, z - up * 4], 0.45, { alpha: 1 - up * 0.6, order: 4 })); });
      break; }
    case 'tundra2': {
      const t = q((f / 18) % 1, 2);
      out.push(FX('mid' + t, swarm(90, 21, t, '#5a5a2a', 160, 4), [0.85, 0.55, -2.6], 0.6, { order: 5 }));
      L('osci', TEXT.otherSci, [-0.1, 2.4, -1.5], 0.5, 1600, '#fbf5e6', '#241726', 1650);
      L('ob', TEXT.otherBug, [0.8, 1.5, -2.6], 0.5, 1665, '#2f8f6a', '#ffffff');
      [[0.55, -2.2], [1.05, -2.7], [1.35, -2.1]].forEach(([x, z], i) => { const peck = q(Math.abs(Math.sin((f + i * 11) * 0.22)), 1); out.push(FX('tb' + i + peck, bug(bird, { peck, col: '#7a5a3a' }, 0.85, true), [x, 0, z], 0.45, { order: 4 })); });
      break; }
    case 'orchid': {
      out.push(FX('orc', bug(orchid, {}, 1), [0.15, -0.12, -0.4], 0.28, { order: 4 }));
      const land = smooth(ramp(f, 1730, 1760)), t = q(f >= 1760 ? 0.25 : (f * 0.5) % 1, 1);
      out.push(FX('om' + t + (f >= 1779 ? 'p' : ''), bug(mosq, { t, male: false, pollen: f >= 1779, body: '#4a3a30', stripes: false }, 0.8), [lerp(-0.4, 0.21, land), lerp(0.75, 0.33, land), -0.38], 0.12, { order: 7 }));
      L('or', TEXT.orchidL, [-0.02, 0.42, -0.5], 0.13, 1757);
      L('pl', TEXT.pollen, [0.42, 0.36, -0.45], 0.1, 1781, '#f2c14e', '#241726');
      const tf = q((f / 30) % 1, 2); out.push(FX('ffl' + tf, swarm(14, 3, tf, '#f6f08a', 260, 9), [0.2, 0.7, -2.2], 0.9, { order: 3 }));
      break; }
    case 'library': {
      if (f >= 1826 && f < 1870) out.push(FX('ql' + pop(f, 1826), bubble('?', pop(f, 1826)), [0.7, 1.55, -1.8], 0.26, { order: 7 }));
      L('nat', TEXT.nature, [0.3, 2.35, -1.9], 0.75, 1972, '#2f8f6a', '#ffffff');
      if (f >= 2000) { const t = q((f / 16) % 1, 2), k = smooth(ramp(f, 2022, 2050));
        if (k < 0.99) out.push(FX('jm' + q((f * 0.5) % 1, 1), bug(mosq, { t: q((f * 0.5) % 1, 1) }), [0.68, 1.02, -1.22], 0.04, { order: 7, alpha: 1 - k }));
        if (k > 0.01) out.push(FX('jmid' + t, swarm(26, 9, t, '#5a5a2a', 150, 9), [0.68, 0.85, -1.22], 0.16 * k + 0.01, { order: 7 })); }
      L('ob2', TEXT.otherBug, [0.68, 1.32, -1.2], 0.12, 2052, '#2f8f6a', '#ffffff');
      break; }
    case 'lab': {
      if (f >= 2114 && f < 2160) { L('all', TEXT.allQ, [0, 1.75, -2.4], 0.8, 2114); out.push(FX('xa' + pop(f, 2122), cross(pop(f, 2122) * 0.9), [0, 1.0, -2.3], 0.75, { order: 7 })); }
      if (f >= 2170) [0, 1].forEach((i) => { const k = pop(f, 2170 + i * 8); if (k > 0.02) out.push(FX('rg' + i + k, ring(k * 0.9), [-1.8 + i * 1.2, 0.55, -2.4], 0.42, { order: 7 })); });
      L('few', TEXT.fewSp, [-1.2, 1.35, -2.4], 0.75, 2188, '#c0392b', '#ffffff');
      [0, 1, 2, 3].forEach((i) => buzz('cg' + i, [-1.8 + i * 1.2, 1.3, -2.85], 0.06, { stripes: i === 0 }, i * 2, 0.08));
      break; }
    case 'balcony': {
      if (f < 2300) { const tt = q((f / 10) % 1, 1); out.push(FX('drip' + tt, (p) => { p.g.translate(150, 600); T.fxSplash(p, tt); }, [-0.2, 0.9, -1.85], 0.15)); }
      if (f >= 2312 && f < 2350) out.push(FX('qb' + pop(f, 2312), bubble('?', pop(f, 2312)), [-0.35, 1.6, -1.1], 0.24, { order: 7 }));
      L('wt', TEXT.water, [0.85, 0.13, -0.3], 0.07, 2396, '#c0392b', '#ffffff');
      buzz('mb', [0.6, 0.55, -0.5], 0.06, {}, 1, 0.08);
      break; }
  }
  return out;
};
