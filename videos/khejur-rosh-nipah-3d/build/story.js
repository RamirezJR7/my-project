// "শীতের খেজুরের রস আর নিপাহ" — JR 3D short. Timed to voice.wav (85.57 s, Gemini Charon) + a 3 s outro for the follow card.
// Phrase times: work/phrases.json (silence-align). Every visual reaction lands 0-3 frames before its word.
import { M as E, camFromKeys, idle, blinkAt, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
import { bat, virus, drop, glass, fruit, thermo, person, commentIcon, steam } from './critters.js';
export const FPS = 30, TOTAL = 2657, DECK = 0;
export const LANG = 'bn';
export const TEXT = {
  stallSign: 'খাঁটি খেজুরের রস', isoSign: 'আইসোলেশন', isoSub: 'মাস্ক পরুন', vaccine: 'নিপাহর টিকা', medicine: 'নিপাহর ওষুধ', none: 'নেই', pharmacy: 'ফার্মেসি', teaSign: 'চা-বিস্কুট',
  calTitle: 'রসের মৌসুম = নিপাহর মৌসুম', months: ['ডিসেম্বর', 'জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে'], season: [0, 1, 2, 3, 4],
  sweet: 'মিষ্টি', cold: 'ঠান্ডা', deadly: 'প্রাণঘাতী?', nipah: 'নিপাহ ভাইরাস', gachhi: 'গাছি', night: 'সারা রাত', bat: 'বাদুড়', nightCam: 'রাতের ক্যামেরা', rec: '● REC  ০২:১৪',
  lick: 'রস চাটছে', pee: 'প্রস্রাবও', carrier: 'প্রাকৃতিক বাহক', raw: 'কাঁচা রস', fever: 'জ্বর', head: 'মাথাব্যথা', brain: 'মস্তিষ্কে প্রদাহ', p2p: 'মানুষ থেকে মানুষে',
  boardTitle: 'নিপাহ: নিশ্চিত রোগী', posterA: 'হাত ধুয়ে নিন', posterB: 'সুস্থ থাকুন', boardSub: '২০০১ থেকে · সূত্র: IEDCR', seven: '১০ জনে প্রায় ৭ জন', comment: 'কমেন্টে বলুন', way: 'উপায়?', boil: 'ফুটিয়ে খান',
  skirt: 'বাঁশের বানা', fewer: 'বাদুড় অনেক কম', noFruit: 'বাদুড়ে খাওয়া ফল', wash: 'ধুয়ে, খোসা ছাড়িয়ে', season2: 'রসের মৌসুম = নিপাহর মৌসুম', sweetOk: 'মিষ্টি কমে না', fear: 'ভয়',
};
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'yard1', set: 'yard', a: 0, b: 262, light: 'fogmorning' },
  { id: 'lab', set: 'lab', a: 263, b: 392, light: 'explain' },
  { id: 'climb', set: 'grove', a: 393, b: 519, light: 'golden' },
  { id: 'potnight', set: 'grove', a: 520, b: 722, light: 'night' },
  { id: 'trap', set: 'grove', a: 723, b: 789, light: 'night' },
  { id: 'ir', set: 'grove', a: 790, b: 924, light: 'ir' },
  { id: 'banyan', set: 'banyan', a: 925, b: 1053, light: 'moon' },
  { id: 'stall', set: 'stall', a: 1054, b: 1180, light: 'morning' },
  { id: 'sick', set: 'sickroom', a: 1181, b: 1296, light: 'lantern' },
  { id: 'ward', set: 'ward', a: 1297, b: 1434, light: 'ward' },
  { id: 'office', set: 'office', a: 1435, b: 1683, light: 'office' },
  { id: 'pharmacy', set: 'pharmacy', a: 1684, b: 1805, light: 'shop' },
  { id: 'tea', set: 'teastall', a: 1806, b: 1927, light: 'evening' },
  { id: 'kitchen', set: 'kitchen', a: 1928, b: 2018, light: 'kitchen' },
  { id: 'cover', set: 'grove', a: 2019, b: 2160, light: 'dusk' },
  { id: 'orchard', set: 'orchard', a: 2161, b: 2315, light: 'day' },
  { id: 'calendar', set: 'stall', a: 2316, b: 2440, light: 'afternoon' },
  { id: 'end', set: 'yard', a: 2441, b: 2656, light: 'sunrise' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const smooth = E.smooth;

// ---------- lights ----------
const base = { waterDeep: '#3d6f78', waterShal: '#7aa8a0', glint: '#e8f2e0', vig: 0.2 };
export const LIGHTS = {
  fogmorning: { ...base, az: 120, el: 14, sky: '#f4e8d8', ground: '#8a7a62', hemi: 1.35, sun: '#ffd8a8', sunI: 1.7, fog: '#e8e2d8', fogNear: 6, fogFar: 40, skyTop: '#b8c8d8', skyHor: '#f0e6d8', sunDisc: '#fff0d0', sunSize: 0.003, sat: 1.0, gain: '#fff8ee', shadowExt: 7 },
  explain: { ...base, az: 60, el: 40, sky: '#8fa2d8', ground: '#2c2440', hemi: 1.3, sun: '#eaf2ff', sunI: 1.4, fog: '#1a2550', fogNear: 30, fogFar: 120, skyTop: '#070d22', skyHor: '#1a2550', sat: 1.08, gain: '#eef4ff', vig: 0.32, shadowExt: 5 },
  golden: { ...base, az: 210, el: 16, sky: '#ffd8a8', ground: '#7a6a42', hemi: 1.15, sun: '#ffb870', sunI: 2.3, fog: '#f0c898', fogNear: 30, fogFar: 200, skyTop: '#6a90c8', skyHor: '#ffcf98', sunDisc: '#fff0c8', sunSize: 0.004, sat: 1.12, gain: '#fff2e0', shadowExt: 6 },
  night: { ...base, az: -40, el: 45, sky: '#7a90d0', ground: '#1a2030', hemi: 0.95, sun: '#c8d8ff', sunI: 1.1, fog: '#101830', fogNear: 20, fogFar: 120, skyTop: '#060a1c', skyHor: '#1a2550', sat: 0.95, gain: '#dfe8ff', vig: 0.36, shadowExt: 5 },
  ir: { ...base, az: -40, el: 45, sky: '#d0d0d0', ground: '#404040', hemi: 1.5, sun: '#ffffff', sunI: 1.3, fog: '#203020', fogNear: 15, fogFar: 80, skyTop: '#0a140a', skyHor: '#203020', sat: 0.0, gain: '#a8ffa0', lift: '#061206', vig: 0.45, shadowExt: 5 },
  moon: { ...base, az: 40, el: 35, sky: '#6f86c8', ground: '#1a2030', hemi: 1.0, sun: '#d8e4ff', sunI: 1.2, fog: '#121a38', fogNear: 25, fogFar: 140, skyTop: '#050918', skyHor: '#1f2c55', sat: 1.0, gain: '#e4ecff', vig: 0.34, shadowExt: 8 },
  morning: { ...base, az: 60, el: 22, sky: '#ffe8c8', ground: '#8a6a52', hemi: 1.3, sun: '#ffd8a0', sunI: 2.1, fog: '#f0e2cc', fogNear: 12, fogFar: 70, skyTop: '#8fc0ec', skyHor: '#ffe2b0', sat: 1.08, gain: '#fff6e8', shadowExt: 7 },
  lantern: { ...base, az: -30, el: 35, sky: '#ffb870', ground: '#4a3020', hemi: 0.95, sun: '#ffb060', sunI: 1.6, fog: '#2a1a14', fogNear: 30, fogFar: 120, skyTop: '#0b1026', skyHor: '#1f2c55', sat: 1.05, gain: '#ffe8cc', vig: 0.42, shadowExt: 5 },
  ward: { ...base, az: 150, el: 60, sky: '#e4f0ff', ground: '#7a8a8a', hemi: 1.45, sun: '#ffffff', sunI: 1.4, fog: '#dde8f2', fogNear: 40, fogFar: 200, skyTop: '#5a8fd0', skyHor: '#d8e6f2', sat: 1.02, shadowExt: 6 },
  office: { ...base, az: 200, el: 20, sky: '#ffd0b0', ground: '#6a5a4a', hemi: 1.2, sun: '#ffb880', sunI: 1.7, fog: '#3a3046', fogNear: 30, fogFar: 120, skyTop: '#3b3f7a', skyHor: '#ff9e6e', sat: 1.06, gain: '#fff0e0', vig: 0.28, shadowExt: 6 },
  shop: { ...base, az: 120, el: 55, sky: '#eef4fa', ground: '#8a8a8a', hemi: 1.45, sun: '#ffffff', sunI: 1.4, fog: '#d8e2ee', fogNear: 40, fogFar: 200, skyTop: '#5a8fd0', skyHor: '#d8e6f2', sat: 1.06, shadowExt: 6 },
  evening: { ...base, az: 230, el: 6, sky: '#a890c0', ground: '#3a3040', hemi: 1.05, sun: '#ffb070', sunI: 1.6, fog: '#6a5a7a', fogNear: 20, fogFar: 120, skyTop: '#2b2f6a', skyHor: '#e8907a', sat: 1.08, gain: '#ffeede', vig: 0.3, shadowExt: 6 },
  kitchen: { ...base, az: 80, el: 30, sky: '#ffe6c0', ground: '#7a5a42', hemi: 1.25, sun: '#ffd090', sunI: 1.9, fog: '#e8d8c0', fogNear: 20, fogFar: 100, skyTop: '#8fc0ec', skyHor: '#ffe2b0', sat: 1.08, gain: '#fff2e2', vig: 0.28, shadowExt: 5 },
  dusk: { ...base, az: 200, el: 6, sky: '#9a88c0', ground: '#4a3a40', hemi: 1.1, sun: '#ffa060', sunI: 2.0, fog: '#c99088', fogNear: 30, fogFar: 160, skyTop: '#3b3f7a', skyHor: '#ff9e6e', sunDisc: '#ffe0b0', sunSize: 0.004, sat: 1.12, vig: 0.26, shadowExt: 6 },
  day: { ...base, az: 140, el: 52, sky: '#c4d6f2', ground: '#8a8262', hemi: 1.15, sun: '#fff1dc', sunI: 2.4, fog: '#cadcf0', fogNear: 40, fogFar: 260, skyTop: '#3f80d4', skyHor: '#c3daf2', sat: 1.1, shadowExt: 7 },
  afternoon: { ...base, az: 230, el: 28, sky: '#d0dcf0', ground: '#8a7a62', hemi: 1.2, sun: '#ffe6c0', sunI: 2.2, fog: '#d6dce6', fogNear: 30, fogFar: 200, skyTop: '#4f88d0', skyHor: '#e8e0d0', sat: 1.08, shadowExt: 6 },
  sunrise: { ...base, az: 100, el: 9, sky: '#ffd8b8', ground: '#7a6a52', hemi: 1.25, sun: '#ffb880', sunI: 2.1, fog: '#f2d8c4', fogNear: 10, fogFar: 70, skyTop: '#7aa8dc', skyHor: '#ffc89a', sunDisc: '#fff2d0', sunSize: 0.005, sat: 1.1, gain: '#fff4e8', shadowExt: 7 },
};
export const lightFor = (S, f) => ({ ...LIGHTS[S.light] });

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const POT = [0, 2.08, -1.65]; // hero pot centre in the grove
const CAMS = {
  yard1: [P([0.9, 1.34, -0.35], [0.86, 1.24, -1.35], 36, 0), P([0.78, 1.4, 0.6], [0.66, 1.3, -1.4], 42, 100), P([0.4, 1.55, 2.6], [0.2, 1.4, -1.6], 46, 180, { ease: 'easeOut' }), P([0.45, 1.5, 1.6], [0.35, 1.45, -1.4], 40, 262)],
  lab: [P([0, 1.7, 2.2], [0.15, 1.35, -1.6], 46, 263), P([0.1, 1.5, 0.6], [0.15, 1.45, -1.6], 40, 392)],
  climb: [P([1.6, 1.4, 3.6], [0, 1.9, -2], 46, 393), P([1.2, 1.8, 2.4], [-0.1, 2.2, -2], 44, 460), P([0.7, 2.5, 0.6], [-0.1, 2.25, -1.9], 42, 519)],
  potnight: [P([0.9, 2.3, 0.4], [0, 2.15, -1.7], 40, 520), P([0.55, 2.25, -0.3], [0, 2.15, -1.7], 38, 640), P([1.2, 2.4, 0.9], [0.4, 2.6, -1.7], 44, 680, { ease: 'easeOut' }), P([0.6, 2.25, -0.2], [0, 2.2, -1.7], 38, 722)],
  trap: [P([0.35, 2.3, -1.35], [1.27, 2.08, -0.59], 46, 723), P([0.55, 2.22, -1.2], [1.27, 2.08, -0.59], 42, 789)],
  ir: [P([0.9, 2.42, -0.45], [0, 2.33, -1.45], 40, 790), P([0.75, 2.42, -0.6], [0, 2.33, -1.45], 38, 924)],
  banyan: [P([0, 1.2, 2.4], [0, 2.4, -2.6], 50, 925), P([0.15, 1.5, 1.2], [0, 2.5, -2.6], 46, 1053)],
  stall: [P([0.3, 1.6, 2.6], [0.2, 1.35, -2.2], 46, 1054), P([0.75, 1.55, 0.8], [0.8, 1.45, -1.4], 40, 1180)],
  sick: [P([0.6, 1.5, 2.2], [0.4, 1.3, -1.8], 46, 1181), P([0.8, 1.6, 1.4], [0.85, 1.55, -1.3], 42, 1296)],
  ward: [P([0.2, 1.6, 2.4], [-0.1, 1.25, -2.2], 48, 1297), P([0.3, 1.55, 1.4], [0, 1.3, -2.0], 44, 1434)],
  office: [P([0, 1.7, 3.0], [-0.4, 2.0, -3], 46, 1435), P([-1.4, 2.05, 0.9], [-1.4, 2.2, -3.1], 44, 1500), P([-1.4, 2.05, 0.8], [-1.4, 2.2, -3.1], 44, 1582), P([1.0, 2.25, 1.0], [1.0, 2.25, -2.9], 44, 1600, { ease: 'easeOut' }), P([1.0, 2.2, 1.3], [1.0, 2.2, -2.9], 46, 1683)],
  pharmacy: [P([0, 1.75, 2.6], [0, 1.95, -3], 46, 1684), P([0.1, 1.85, 1.4], [0, 2.0, -3], 44, 1805)],
  tea: [P([0, 1.5, 2.8], [0, 1.35, -2], 46, 1806), P([-0.15, 1.55, 2.0], [-0.35, 1.45, -1.2], 44, 1927)],
  kitchen: [P([0.3, 1.45, 1.6], [-0.2, 1.0, -1.7], 46, 1928), P([-0.05, 1.45, 1.5], [-0.38, 1.05, -1.6], 44, 2018)],
  cover: [P([1.4, 1.7, 1.6], [0, 2.0, -1.8], 46, 2019), P([0.9, 2.2, 0.5], [0, 2.15, -1.7], 42, 2110), P([1.0, 2.3, 0.7], [0.2, 2.3, -1.7], 44, 2160)],
  orchard: [P([-0.9, 0.55, 0.4], [-1.0, 0.15, -1.3], 40, 2161), P([-0.6, 0.75, 0.6], [-0.8, 0.2, -1.3], 42, 2230), P([1.0, 1.4, 1.6], [0.7, 1.0, -1.6], 46, 2262, { ease: 'easeOut' }), P([0.9, 1.35, 1.2], [0.7, 1.05, -1.6], 44, 2315)],
  calendar: [P([-0.75, 1.6, -0.6], [-0.85, 1.6, -3.23], 42, 2316), P([-0.8, 1.6, -0.85], [-0.85, 1.6, -3.23], 40, 2440)],
  end: [P([0.25, 1.25, 1.0], [0.2, 0.75, -1.3], 42, 2441), P([0.3, 1.5, 2.4], [0.2, 1.2, -1.6], 46, 2540), P([0.3, 2.6, 4.6], [0.2, 1.6, -2.4], 50, 2656)],
};
const KICKS = [{ f: 215, a: 0.03 }, { f: 694, a: 0.02 }, { f: 1247, a: 0.025 }, { f: 1718, a: 0.02 }, { f: 1764, a: 0.02 }, { f: 2551, a: 0.02 }];
const CUTS = SHOTS.slice(1).map((s) => s.a);
export const camAt = (f) => {
  const S = shotAt(f), c = camFromKeys(CAMS[S.id], f, { kicks: KICKS });
  c.flash = 0;
  for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 5) c.flash = Math.max(c.flash, (k === 790 ? 0.6 : 0.3) * (1 - d / 5)); }
  if (['climb', 'potnight', 'trap', 'ir', 'cover'].includes(S.id)) c.shadowAt = [0, 1.5, -1.8];
  if (S.id === 'banyan') c.shadowAt = [0, 2, -3.5];
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f), L = C.look;
  switch (S.id) {
    case 'yard1': return f < 120 ? { focus: dist(C.pos, [0.86, 1.22, -1.3]), cinf: 12 } : { focus: dist(C.pos, [0.3, 1.5, -1.3]), cinf: 8 };
    case 'potnight': return { focus: dist(C.pos, POT), cinf: 10 };
    case 'ir': return { focus: dist(C.pos, [0, 2.4, -1.4]), cinf: 10 };
    case 'trap': return { focus: dist(C.pos, [1.27, 2.05, -0.59]), cinf: 12 };
    case 'calendar': return { focus: dist(C.pos, [-0.85, 1.55, -3.23]), cinf: 9 };
    case 'orchard': return f < 2240 ? { focus: dist(C.pos, [-1.0, 0.15, -1.3]), cinf: 12 } : { focus: dist(C.pos, L), cinf: 7 };
    case 'kitchen': case 'sick': case 'stall': case 'tea': case 'ward': case 'lab': case 'cover': return { focus: dist(C.pos, L), cinf: 7 };
    case 'end': return f < 2520 ? { focus: dist(C.pos, L), cinf: 9 } : { focus: 10, cinf: 0 };
  }
  return { focus: 10, cinf: 0 };
};

// ---------- world state ----------
export const worldAt = (f) => ({
  count: Math.round(348 * smooth(ramp(f, 1500, 1560))),
  potOn: !(f >= 393 && f < 468),
  skirt: f >= 2019 && f <= 2160,
  trap: f >= 723 && f <= 924,
  led: Math.floor(f / 15) % 2 === 0,
  bowls: f >= 2441,
  climbY: f < 393 ? 0 : 0.75 * smooth(ramp(f, 400, 450)) * (1 - smooth(ramp(f, 500, 519))),
  night: ['potnight', 'trap', 'ir'].includes(shotAt(f).id),
  pump: Math.sin(f * 0.35),
});

// ---------- actors ----------
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: blinkAt(f, seed), bob: q(id.bob, 3), tilt: q(id.tilt, 1), headTilt: q(id.headTilt, 1), ...o };
  const s = (CAST[who].scale || 1) * (extra.s || 1);
  return { key: who + JSON.stringify(opts), draw: (p) => T.romanFront(p, CAST[who].O, opts), x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
const shake = (f, f0, f1, amp = 9) => (f >= f0 && f < f1 ? q(amp * Math.sin((f - f0) * 0.6), 1) : 0);
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  const tint = { night: '#c8d4f0', ir: '#ffffff', moon: '#c8d4f0', lantern: '#ffe0bc', dusk: '#ffe2d0', evening: '#ffe6dc', golden: '#ffe8d0', office: '#fff0e0', fogmorning: '#fff6ee', sunrise: '#fff0e2', kitchen: '#fff2e2' }[S.light] || '#ffffff';
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, { tint, ...extra }, f, seed));
  const W = worldAt(f);
  switch (S.id) {
    case 'yard1': {
      add('karim', { expr: f < 214 ? 'smile' : f < 245 ? 'shock' : 'nervous', L: 'hang', R: 'reach', lift: 0, look: f < 214 ? 0.2 : 0 }, [0.3, 0, -1.35], 21);
      add('seller', { expr: 'smile', L: 'hang', R: 'hip', look: -0.3 }, [1.95, 0, -1.7], 23, { s: 0.98 });
      break; }
    case 'climb': {
      const y = W.climbY, up = f >= 400 && f < 500;
      add('gachhi', { expr: f < 470 ? 'stern' : 'smile', L: up ? 'up' : 'hang', R: up ? 'up' : f >= 500 ? 'thumb' : 'hang', look: 0.2 }, [-0.42, y, -1.85], 31, { blob: y < 0.05 });
      break; }
    case 'cover': {
      add('gachhi', { expr: f < 2110 ? 'smile' : 'grin', L: 'hang', R: f >= 2068 && f < 2120 ? 'point' : f >= 2120 ? 'thumb' : 'hang', look: 0.3 }, [-1.0, 0, -1.1], 31);
      break; }
    case 'stall': {
      const sip = f >= 1100 && f < 1150;
      add('seller', { expr: 'smile', L: 'hang', R: f < 1090 ? 'reach' : 'hang', lift: 0.1 }, [-0.25, 0, -3.12], 23);
      add('rafi', { expr: sip ? 'relief_open' : 'smile', L: 'hang', R: sip ? 'cheek' : 'reach', lift: 0, look: -0.3 }, [0.8, 0, -1.4], 41);
      add('karim', { expr: 'smile', L: 'hang', R: 'reach', lift: 0, look: 0.3 }, [-1.25, 0, -1.6], 21);
      break; }
    case 'sick': {
      add('rafi', { expr: f < 1246 ? 'pained' : 'nervous', L: f >= 1205 ? 'temple' : 'belly', R: f >= 1246 ? 'temple' : 'hang', swirl: q((f * 0.3) % 6.28, 1), headTilt: q(4 * Math.sin(f * 0.15), 1) }, [1.05, 0, -1.3], 41);
      break; }
    case 'ward': {
      add('amena', { expr: f < 1383 ? 'smile' : 'nervous', L: 'hang', R: 'reach', lift: 0.05, look: -0.4 }, [0.45, 0, -1.75], 51);
      add('nurse', { expr: 'stern', L: 'hang', R: f >= 1360 ? 'point' : 'hang', look: -0.3 }, [1.35, 0, -1.15], 53);
      break; }
    case 'office': {
      add('doctor', { expr: 'neutral', L: 'hang', R: f >= 1445 && f < 1500 ? 'point' : 'hang', look: 0.3 }, [-2.6, 0, -0.9], 61);
      break; }
    case 'pharmacy': {
      add('pharma', { expr: f < 1717 ? 'neutral' : 'nervous', L: f >= 1763 ? 'up' : 'hang', R: f >= 1763 ? 'up' : 'hip', headTilt: shake(f, 1720, 1760) }, [0.1, 0, -1.95], 71);
      break; }
    case 'tea': {
      add('babul', { expr: 'smile', L: 'hang', R: 'hip' }, [0.2, 0, -3.42], 81, { s: 0.98 });
      add('tania', { expr: f < 1880 ? 'smile' : 'grin', L: 'hang', R: f >= 1880 ? 'point' : 'cheek', look: 0 }, [-0.5, 0, -0.8], 83);
      add('karim', { expr: 'neutral', L: 'temple', R: 'hang', swirl: q((f * 0.2) % 6.28, 1), look: -0.3 }, [1.35, 0, -1.4], 21);
      break; }
    case 'kitchen': {
      add('amena', { expr: f < 1969 ? 'neutral' : 'smile', L: 'hang', R: 'reach', lift: 0.2 + 0.08 * Math.sin(f * 0.25), look: 0.4 }, [-0.85, 0, -1.55], 51);
      break; }
    case 'orchard': {
      add('mim', { expr: f < 2250 ? 'neutral' : 'smile', L: 'reach', R: 'reach', lift: 0.15, look: 0.3 }, [0.2, 0, -1.7], 91);
      break; }
    case 'calendar': {
      add('seller', { expr: 'smile', L: 'hang', R: f >= 2330 ? 'point' : 'hang', facing: -1, look: -0.4 }, [0.55, 0, -3.05], 23);
      break; }
    case 'end': {
      add('karim', { expr: 'laugh', L: 'hang', R: 'reach', lift: 0 }, [-1.0, 0, -1.9], 21);
      add('mim', { expr: 'laugh', L: 'wave', R: 'hang', wv: q(Math.sin(f * 0.3), 1) }, [0.2, 0, -2.25], 91);
      add('amena', { expr: 'smile', L: 'hang', R: 'thumb' }, [1.35, 0, -1.8], 51);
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
const tick = (k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k); g.lineCap = g.lineJoin = 'round';
  for (const [w, c] of [[90, '#241726'], [60, '#2f9a5a']]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(-170, 10); g.lineTo(-50, 140); g.lineTo(190, -150); g.stroke(); } g.restore(); };
const bubble = (txt, k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  g.fillStyle = '#241726'; g.beginPath(); g.arc(0, 0, 150, 0, 7); g.fill(); g.beginPath(); g.moveTo(-40, 120); g.lineTo(-90, 230); g.lineTo(30, 130); g.fill();
  g.fillStyle = '#ffffff'; g.beginPath(); g.arc(0, 0, 132, 0, 7); g.fill();
  g.fillStyle = '#241726'; g.font = '800 200px BnSans'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 18); g.restore(); };
const art = (fn, o, k = 1, flip = false) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(flip ? -k : k, k); fn(g, o); g.restore(); };
const tens = (lost) => (p) => { const g = p.g; g.save(); g.translate(300, 500);
  g.fillStyle = '#241726'; g.beginPath(); g.roundRect(-290, -170, 580, 340, 34); g.fill(); g.fillStyle = '#fbf5e6'; g.beginPath(); g.roundRect(-278, -158, 556, 316, 28); g.fill();
  for (let i = 0; i < 10; i++) { g.save(); g.translate(-220 + (i % 5) * 110, -70 + Math.floor(i / 5) * 150); g.scale(0.42, 0.42); person(g, { lost: i < lost }); g.restore(); }
  g.restore(); };

export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  const L = (key, txt, pos, s, f0, bg, fg, f1 = 1e9) => { if (f >= f1 || f < f0) return; const k = pop(f, f0); if (k > 0.02) out.push(FX(key + k, label(txt, bg, fg, k), pos, s)); };
  const flyBat = (key, pos, s, o = {}) => { const t = q((f * 0.12) % 1, 1); out.push(FX(key + t + JSON.stringify(o), art(bat, { t, ...o }, 0.9, o.flip), pos, s, { order: 7 })); };
  switch (S.id) {
    case 'yard1': {
      out.push(FX('gl', art(glass, { fill: 0.82 }, 0.9), [0.87, 1.06, -1.25], 0.28, { order: 7 }));
      L('sw', TEXT.sweet, [0.1, 1.95, -1.6], 0.42, 122, '#2f9a5a', '#ffffff', 212);
      L('cd', TEXT.cold, [0.8, 1.7, -1.6], 0.42, 148, '#3d7bd9', '#ffffff', 212);
      L('dl', TEXT.deadly, [0.35, 1.7, -1.6], 0.62, 215, '#c0392b', '#ffffff', 252);
      break; }
    case 'lab': {
      out.push(FX('bg', art(glass, { fill: 0.85 }, 1.1), [0.15, 0.55, -1.62], 1.0, { order: 5 }));
      if (f >= 300) [[0.05, 1.4], [0.25, 1.52], [0.12, 1.76], [0.28, 1.36], [0.02, 1.62]].forEach(([x, y], i) => { const k = pop(f, 300 + i * 6), sp = q((f * 0.02 + i) % 6.28, 1);
        if (k > 0.02) out.push(FX('v' + i + k + sp, art(virus, { r: 70, spin: sp, face: i === 1 }, k), [x + 0.02 * Math.sin(f * 0.05 + i), y - 0.37 + 0.02 * Math.cos(f * 0.07 + i), -1.5], 0.35, { order: 7 })); });
      L('np', TEXT.nipah, [0.15, 2.05, -1.55], 0.55, 338, '#c0392b', '#ffffff');
      break; }
    case 'climb':
      L('gc', TEXT.gachhi, [-1.17, 1.7 + worldAt(f).climbY, -1.75], 0.38, 410, '#f2c14e', '#241726', 505);
      break;
    case 'potnight': {
      if (f < 694) { const k = ((f - 520) % 22) / 22; out.push(FX('dp' + q(k, 2), art(drop, '#f3e6c4', 1), [0.0, 2.33 - k * 0.12, -1.5], 0.1, { order: 7 })); }
      L('nt', TEXT.night, [-0.35, 2.55, -1.75], 0.28, 530, '#1f2c55', '#ffffff', 620);
      if (f >= 630) { const k = smooth(ramp(f, 630, 694)), x = lerp(2.4, 0.0, k), y = lerp(3.6, 2.45, k), z = lerp(-2.6, -1.5, k);
        flyBat('bt', [x, y - 0.43, z], 0.4, { fold: f >= 694 ? 0.8 : 0 }); }
      L('bl', TEXT.bat, [0.42, 2.38, -1.6], 0.2, 696, '#c0392b', '#ffffff');
      break; }
    case 'trap':
      L('nc', TEXT.nightCam, [1.18, 2.08, -0.7], 0.13, 735, '#fbf5e6', '#241726');
      break;
    case 'ir': {
      const lick = f >= 830 && f < 884 ? q(Math.abs(Math.sin((f - 830) * 0.25)), 1) : 0;
      out.push(FX('bi' + lick, art(bat, { fold: 0.85, lick }, 0.9), [0.03, 1.86, -1.42], 0.5, { order: 7 }));
      if (f >= 888 && f < 924) { const k = ((f - 888) % 12) / 12; out.push(FX('pe' + q(k, 2), art(drop, '#e8d84a', 1), [0.03, 2.22 - k * 0.1, -1.38], 0.05, { order: 8 })); }
      L('rec', TEXT.rec, [0.0, 1.8, -1.25], 0.12, 790, '#241726', '#ff4a3a');
      L('lk', TEXT.lick, [0.1, 2.47, -1.33], 0.13, 831, '#fbf5e6', '#241726', 886);
      L('pp', TEXT.pee, [0.1, 2.47, -1.33], 0.13, 887, '#f2c14e', '#241726');
      break; }
    case 'banyan': {
      for (let i = 0; i < 5; i++) { const x = -0.8 + i * 0.4, sw = q(0.06 * Math.sin(f * 0.05 + i), 2); out.push(FX('hb' + i + sw + (i === 2 && f >= 1022 ? 'h' : ''), art(bat, { hang: true, fold: 0.9, happy: i === 2 && f >= 1022 }, 0.9), [x, 2.18 + (i % 2) * 0.04, -2.62], 0.5, { roll: sw, order: 5 })); }
      if (f >= 960) for (let i = 0; i < 6; i++) { const k = pop(f, 960 + i * 5), sp = q((f * 0.03 + i) % 6.28, 1); if (k > 0.02) out.push(FX('vb' + i + k + sp, art(virus, { r: 60, spin: sp }, k), [-0.9 + i * 0.36, 2.05 + 0.08 * Math.sin(f * 0.06 + i), -2.3], 0.14, { order: 7 })); }
      L('cr', TEXT.carrier, [0.0, 2.96, -2.3], 0.6, 1018, '#c0392b', '#ffffff');
      if (f > 940 && f < 1050) flyBat('fb', [lerp(3, -3, ramp(f, 940, 1050)), 4.2 + 0.2 * Math.sin(f * 0.1), -5], 0.35, { flip: true });
      break; }
    case 'stall': {
      const sip = f >= 1100 && f < 1150;
      out.push(FX('gr' + (sip ? 's' : ''), art(glass, { fill: sip ? 0.4 : 0.8 }, 0.9), [sip ? 1.0 : 1.35, sip ? 1.16 : 1.35, -1.2], 0.22, { order: 7 }));
      out.push(FX('gk', art(glass, { fill: 0.8 }, 0.9), [-0.7, 1.32, -1.5], 0.22, { order: 7 }));
      L('rw', TEXT.raw, [0.85, 1.75, -1.5], 0.65, 1081, '#fbf5e6', '#241726');
      if (f >= 1120) { const k = pop(f, 1120), sp = q((f * 0.05) % 6.28, 1); out.push(FX('vs' + k + sp, art(virus, { r: 60, spin: sp }, k), [1.05, 1.55, -1.25], 0.12, { order: 8 })); }
      break; }
    case 'sick':
      out.push(FX('th', art(thermo, 1, 0.8), [0.6, 1.05, -1.25], 0.25, { roll: 0.3, order: 7 }));
      L('fv', TEXT.fever, [0.45, 1.85, -1.2], 0.38, 1183, '#c0392b', '#ffffff');
      L('hd', TEXT.head, [0.45, 1.5, -1.2], 0.38, 1206, '#e8823a', '#ffffff');
      L('br', TEXT.brain, [0.85, 1.75, -1.0], 0.5, 1246, '#241726', '#ffffff');
      break;
    case 'ward': {
      if (f >= 1335) for (let i = 0; i < 4; i++) { const k = clamp((f - 1335 - i * 10) / 60), x = lerp(-0.6, 0.45, k), y = lerp(0.95, 1.95, k) + 0.1 * Math.sin(k * 6 + i), z = lerp(-2.8, -1.7, k);
        if (k > 0 && k < 1) { const sp = q((f * 0.05 + i) % 6.28, 1); out.push(FX('vw' + i + sp, art(virus, { r: 60, spin: sp }), [x, y - 0.1, z], 0.09, { order: 8 })); } }
      L('pw', TEXT.p2p, [0.4, 1.9, -1.9], 0.52, 1383, '#c0392b', '#ffffff');
      break; }
    case 'office': {
      if (f >= 1590) { const lost = Math.round(7 * smooth(ramp(f, 1606, 1650))), k = pop(f, 1590); out.push(FX('tn' + lost + k, (p) => { p.g.translate(300, 500); p.g.scale(k, k); p.g.translate(-300, -500); tens(lost)(p); }, [1.0, 1.53, -2.85], 0.95, { order: 7 })); }
      L('sv', TEXT.seven, [1.0, 2.3, -2.8], 0.7, 1604, '#c0392b', '#ffffff');
      break; }
    case 'pharmacy':
      [1717, 1763].forEach((a, i) => { if (f >= a) out.push(FX('xp' + i + pop(f, a), cross(pop(f, a) * 0.6), [i ? 0.5 : -0.5, 2.02, -2.9], 0.4, { order: 7 })); });
      break;
    case 'tea': {
      if (f >= 1812 && f < 1880) out.push(FX('qt' + pop(f, 1812), bubble('?', pop(f, 1812)), [-0.2, 1.8, -0.75], 0.3, { order: 7 }));
      if (f >= 1880) { const k = pop(f, 1880); out.push(FX('cm' + k, art(commentIcon, {}, k), [0.12, 1.5, -0.6], 0.36, { order: 7 })); }
      L('cb', TEXT.comment, [0.05, 1.15, -0.6], 0.4, 1884, '#3d7bd9', '#ffffff');
      break; }
    case 'kitchen': {
      const t = q((f / 40) % 1, 2); out.push(FX('st' + t, art(steam, t, 0.9), [0.1, 0.45, -1.6], 0.45, { order: 7 }));
      L('wy', TEXT.way, [0.05, 1.5, -1.3], 0.4, 1940, '#fbf5e6', '#241726', 1968);
      L('bo', TEXT.boil, [-0.15, 1.2, -1.3], 0.5, 1969, '#2f9a5a', '#ffffff');
      if (f >= 1980) out.push(FX('tk' + pop(f, 1980), tick(pop(f, 1980) * 0.7), [0.35, 0.75, -1.3], 0.25, { order: 7 }));
      break; }
    case 'cover': {
      L('sk', TEXT.skirt, [0.4, 2.3, -1.4], 0.26, 2070, '#f2c14e', '#241726');
      if (f >= 2100) { const k = smooth(ramp(f, 2100, 2128)), back = smooth(ramp(f, 2130, 2158)), x = lerp(2.2, 0.35, k) + back * 2.4, y = lerp(3.4, 2.35, k) + back * 1.4;
        flyBat('bc', [x, y - 0.32, -1.5], 0.2, { flip: back > 0 }); }
      L('fw', TEXT.fewer, [0.35, 2.5, -1.4], 0.4, 2128, '#2f9a5a', '#ffffff');
      break; }
    case 'orchard': {
      out.push(FX('f1', art(fruit, { kind: 'mango', bitten: true }, 0.8), [-1.08, -0.08, -1.3], 0.34, { order: 7, roll: 0.1 }));
      out.push(FX('f2', art(fruit, { kind: 'guava', bitten: true }, 0.8), [-0.72, -0.09, -1.45], 0.3, { order: 7, roll: -0.15 }));
      if (f >= 2172) out.push(FX('xf' + pop(f, 2172), cross(pop(f, 2172) * 0.6), [-0.9, -0.12, -1.2], 0.36, { order: 8 }));
      L('nf', TEXT.noFruit, [-0.95, 0.12, -1.3], 0.3, 2166, '#c0392b', '#ffffff', 2240);
      if (f >= 2240) { out.push(FX('fm' + (f >= 2270), art(fruit, { kind: 'mango', peeled: f >= 2270 }, 0.8), [0.62, 0.78, -1.62], 0.14, { order: 8 })); const tt = q((f / 8) % 1, 1); out.push(FX('ws' + tt, (p) => { p.g.translate(150, 600); T.fxSplash(p, tt); }, [1.3, 0.55, -1.85], 0.2)); }
      L('wh', TEXT.wash, [0.6, 1.5, -1.6], 0.42, 2244, '#2f9a5a', '#ffffff');
      break; }
    case 'calendar':
      break;
    case 'end': {
      const t = q((f / 40) % 1, 2); out.push(FX('se' + t, art(steam, t, 0.9), [0.2, 0.0, -1.3], 0.4, { order: 7 }));
      L('sk2', TEXT.sweetOk, [0.2, 1.4, -1.6], 0.55, 2495, '#2f9a5a', '#ffffff');
      if (f >= 2550) { const shrink = 1 - smooth(ramp(f, 2566, 2590)), k = pop(f, 2550) * shrink; if (k > 0.02) { out.push(FX('fe' + q(k, 2), label(TEXT.fear, '#241726', '#ffffff', k), [0.2, 1.25, -1.55], 0.55)); } }
      break; }
  }
  return out;
};
