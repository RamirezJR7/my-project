// "কী হবে যদি ঢাকায় বড় ভূমিকম্প হয়?" — JR 3D short. Timed to audio/voice.wav (127.46 s, 30 fps, 3824 frames).
// Phrase times: work/phrases.json (silence-align). Every visual reaction lands 0-3 frames before its word.
import { M as E, camFromKeys, idle, blinkAt, walk, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
export const FPS = 30, TOTAL = 3824, DECK = 0;
export const LANG = 'bn';
export const TEXT = {
  dhaka: 'ঢাকা', narsingdi: 'নরসিংদী', narayanganj: 'নারায়ণগঞ্জ', plates: ['ভারতীয় প্লেট', 'ইউরেশীয় প্লেট', 'বার্মা প্লেট'], y1897: '১৮৯৭', lift: 'লিফট',
  shake: 'কাঁপুনি', sec: 'সেকেন্ড', mag: 'মাত্রা', centre: 'কেন্দ্র', madhabdi: 'মাধবদী', bd: 'বাংলাদেশ', rajuk: 'রাজউকের গবেষণা', fault: 'মধুপুর ফল্ট · ৬.৯',
  bld: 'ভবন', four: '১০টার মধ্যে ৪টা', code: ['বিল্ডিং', 'কোড'], soft: 'ভরাট নরম জমি', one: '১. বসে পড়ুন', two: '২. টেবিলের নিচে', three: '৩. ধরে থাকুন', three0: '৩টা কাজ',
  glass: 'কাচ থেকে দূরে', liftNo: 'লিফট না', run: 'দৌড় না', open: 'খোলা জায়গা', gas: 'গ্যাস বন্ধ', again: 'আবার একই কাজ',
};
const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'street', set: 'street', a: 0, b: 254, light: 'day' },
  { id: 'map', set: 'map', a: 255, b: 485, light: 'day' },
  { id: 'lane', set: 'lane', a: 486, b: 670, light: 'dayLane' },
  { id: 'roof', set: 'roof', a: 671, b: 870, light: 'overcast' },
  { id: 'plates', set: 'plates', a: 871, b: 1285, light: 'explain' },
  { id: 'y1897', set: 'y1897', a: 1286, b: 1500, light: 'golden' },
  { id: 'skyline', set: 'skyline', a: 1501, b: 1925, light: 'dusk' },
  { id: 'site', set: 'site', a: 1926, b: 2140, light: 'day' },
  { id: 'jelly', set: 'jelly', a: 2141, b: 2310, light: 'kitchen' },
  { id: 'room', set: 'room', a: 2311, b: 2600, light: 'interior' },
  { id: 'drop', set: 'room', a: 2601, b: 2860, light: 'interior' },
  { id: 'office', set: 'office', a: 2861, b: 3090, light: 'office' },
  { id: 'street2', set: 'street2', a: 3091, b: 3240, light: 'day' },
  { id: 'stove', set: 'stove', a: 3241, b: 3330, light: 'kitchen' },
  { id: 'field', set: 'field', a: 3331, b: 3495, light: 'day' },
  { id: 'sunrise', set: 'sunrise', a: 3496, b: 3823, light: 'sunrise' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const smooth = E.smooth;

// ---------- shaking (amplitude 0..1 per frame) ----------
export const shakeAt = (f) => {
  const env = (a, b, peak = 1, att = 8, rel = 20) => f < a || f > b ? 0 : peak * Math.min(1, (f - a) / att) * Math.min(1, (b - f) / rel + 0.0001);
  return Math.max(env(187, 254, 1, 6, 1), env(486, 545, 0.55, 1, 25), env(1362, 1460, 1, 8, 20), env(2437, 2600, 0.8, 8, 2), env(2601, 2860, 0.55, 1, 30), env(2861, 3090, 0.25, 1, 4), env(3413, 3452, 0.6, 4, 14));
};

// ---------- lights ----------
const base = { waterDeep: '#3d6f78', waterShal: '#7a9a6a', glint: '#e8f2e0', vig: 0.2 };
export const LIGHTS = {
  day: { ...base, az: 140, el: 50, sky: '#c4d6f2', ground: '#8a8262', hemi: 1.15, sun: '#fff1dc', sunI: 2.4, fog: '#cadcf0', fogNear: 60, fogFar: 420, skyTop: '#3f80d4', skyHor: '#c3daf2', sat: 1.1, shadowExt: 16 },
  dayLane: { ...base, az: 100, el: 62, sky: '#d0d8e6', ground: '#8a7a62', hemi: 1.25, sun: '#fff0d6', sunI: 2.1, fog: '#d6dce6', fogNear: 25, fogFar: 160, skyTop: '#5f8fd0', skyHor: '#dbe4ef', sat: 1.05, shadowExt: 12 },
  overcast: { ...base, az: 120, el: 55, sky: '#c9ccd2', ground: '#7a776e', hemi: 1.45, sun: '#eef0f2', sunI: 0.9, fog: '#c6cad1', fogNear: 30, fogFar: 260, skyTop: '#8e96a3', skyHor: '#d3d6db', sat: 0.92, shadowExt: 10 },
  explain: { ...base, az: 60, el: 40, sky: '#6f86c8', ground: '#2c2440', hemi: 1.2, sun: '#cfdcff', sunI: 1.8, fog: '#1d2a4a', fogNear: 40, fogFar: 300, skyTop: '#0f1a36', skyHor: '#26365e', sat: 1.12, vig: 0.3, shadowExt: 14 },
  golden: { ...base, az: 20, el: 14, sky: '#a89878', ground: '#6a4c40', hemi: 1.0, sun: '#ffc27e', sunI: 2.6, fog: '#e8c49a', fogNear: 40, fogFar: 300, skyTop: '#8a7a6a', skyHor: '#f4cf9a', sat: 0.82, gain: '#fff0dc', vig: 0.3, shadowExt: 16 },
  dusk: { ...base, az: 200, el: 6, sky: '#8a80b8', ground: '#4a3a40', hemi: 1.05, sun: '#ffa060', sunI: 2.2, fog: '#c99088', fogNear: 80, fogFar: 520, skyTop: '#3b3f7a', skyHor: '#ff9e6e', sunDisc: '#ffe0b0', sunSize: 0.004, sat: 1.1, vig: 0.26, shadowExt: 40 },
  kitchen: { ...base, az: 150, el: 40, sky: '#f4e6cc', ground: '#8a6a52', hemi: 1.35, sun: '#fff2dc', sunI: 1.6, fog: '#f0e4cc', fogNear: 40, fogFar: 200, skyTop: '#9cc4e8', skyHor: '#e8eef2', sat: 1.08, shadowExt: 5 },
  interior: { ...base, az: 160, el: 60, sky: '#ffd9a8', ground: '#6a4a3a', hemi: 1.3, sun: '#ffe2b8', sunI: 1.3, fog: '#3a3046', fogNear: 40, fogFar: 200, skyTop: '#1c2240', skyHor: '#2b3a66', sat: 1.05, gain: '#fff4e6', vig: 0.28, shadowExt: 7 },
  office: { ...base, az: 120, el: 45, sky: '#dfe8f2', ground: '#8a8a8a', hemi: 1.4, sun: '#ffffff', sunI: 1.5, fog: '#d8e2ee', fogNear: 40, fogFar: 260, skyTop: '#5a8fd0', skyHor: '#d8e6f2', sat: 1.04, shadowExt: 12 },
  sunrise: { ...base, az: -90, el: 7, sky: '#f0b8a8', ground: '#6a5a6a', hemi: 1.1, sun: '#ffc890', sunI: 2.3, fog: '#f4c0a0', fogNear: 60, fogFar: 480, skyTop: '#6a8ad0', skyHor: '#ffb88a', sunDisc: '#fff2c8', sunSize: 0.005, sat: 1.1, vig: 0.22, shadowExt: 14 },
};
export const lightFor = (S, f) => {
  const L = { ...LIGHTS[S.light] };
  if (S.id === 'lane' && f >= 575) { const k = smooth(ramp(f, 575, 620)); L.sat = lerp(1.05, 0.72, k); L.vig = lerp(0.2, 0.34, k); }
  if (S.id === 'skyline' && f > 1830) L.shadowExt = 22;
  return L;
};

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const CAMS = {
  street: [P([-4.6, 2.0, -3.3], [-4.6, 2.0, -4.48], 34, 0), P([-4.55, 1.98, -3.45], [-4.6, 2.0, -4.48], 33, 52),
           P([-2.3, 1.7, 3.2], [-5.0, 1.45, -3.6], 42, 150, { path: [[-3.6, 1.95, -1.2]] }), P([-2.6, 1.68, 2.6], [-5.0, 1.45, -3.6], 40, 254)],
  map: [P([0.5, 9.5, 13.5], [-4.2, 3.0, -8.2], 44, 255), P([-0.2, 9.2, 12.6], [-4.4, 3.1, -8.4], 43, 395),
        P([5.4, 5.4, 4.6], [1.8, 1.4, -3.4], 42, 425), P([5.0, 5.0, 4.0], [1.8, 1.4, -3.5], 40, 485)],
  lane: [P([0.3, 1.55, 3.0], [0.9, 4.9, -6.0], 50, 486), P([0.35, 1.55, 2.7], [0.9, 4.6, -6.0], 50, 535),
         P([0.2, 1.7, 2.6], [0.1, 1.3, -7.5], 46, 570), P([0.3, 4.2, 4.4], [0.0, 1.0, -8.0], 44, 670)],
  roof: [P([0.0, 1.65, 2.6], [0.05, 1.05, -4.0], 46, 671), P([0.0, 1.6, 2.0], [0.05, 1.0, -4.0], 44, 760),
         P([0.9, 1.8, 0.6], [0.6, 1.8, -3.0], 40, 800), P([0.85, 1.78, 0.45], [0.6, 1.78, -3.0], 38, 870)],
  plates: [P([0.6, 11, 15.5], [0.6, -1.4, -1.0], 44, 871), P([-2.0, 9, 14.0], [0.4, -1.2, -1.0], 42, 1050),
           P([0.6, 0.6, 9.8], [0.6, -0.9, 3.4], 34, 1135), P([0.6, 0.35, 8.4], [0.6, -0.95, 3.4], 32, 1285, { roll: 2 })],
  y1897: [P([0.6, 1.75, 6.0], [-0.6, 2.4, -8.0], 46, 1286), P([0.4, 1.7, 5.0], [-0.6, 2.4, -8.0], 44, 1360),
          P([0.5, 2.2, 6.6], [-0.4, 3.0, -8.0], 48, 1500)],
  skyline: [P([0, 30, 34], [0, 8, -60], 50, 1501), P([0, 34, 26], [0, 6, -70], 50, 1590),
            P([0, 70, -98], [0, 0, -165], 50, 1660), P([0, 71, -101], [0, 0, -166], 48, 1700),
            P([0, 24, 30], [0, 6, -40], 50, 1760), P([0, 9.5, 31], [0, 5.5, -6], 50, 1850), P([0, 9.2, 29.5], [0, 5.5, -6], 49, 1925)],
  site: [P([7.5, 3.2, 13.5], [-1.0, 3.6, -4.0], 46, 1926), P([6.6, 3.0, 12.2], [-1.0, 3.2, -4.0], 46, 2040),
         P([2.9, 1.85, 5.6], [1.35, 1.75, 2.6], 36, 2070), P([2.8, 1.85, 5.3], [1.2, 2.0, 2.4], 36, 2140)],
  jelly: [P([0.6, 1.55, 2.0], [0.0, 1.22, -0.35], 38, 2141), P([0.5, 1.48, 1.7], [0.0, 1.2, -0.3], 36, 2310)],
  room: [P([0.4, 1.65, 4.3], [-0.6, 1.25, -1.6], 48, 2311), P([0.9, 1.6, 2.6], [1.8, 1.45, -1.6], 40, 2400),
         P([-1.2, 1.55, 2.4], [-3.0, 1.35, -1.0], 42, 2470), P([0.4, 1.6, 3.6], [1.6, 1.2, -2.0], 46, 2530), P([0.5, 1.6, 3.4], [2.3, 1.2, -2.4], 44, 2600)],
  drop: [P([0.35, 1.25, 4.4], [0.35, 0.95, -0.2], 44, 2601), P([0.35, 1.05, 3.8], [0.35, 0.75, 0.0], 42, 2720),
         P([0.35, 0.72, 3.9], [0.35, 0.55, 0.3], 40, 2780), P([0.35, 0.7, 3.7], [0.35, 0.52, 0.3], 39, 2860)],
  office: [P([-2.2, 1.6, 3.8], [-3.0, 1.4, -3.2], 46, 2861), P([-2.2, 1.6, 3.5], [-2.8, 1.3, -2.4], 44, 2935),
           P([6.0, 1.6, 3.4], [6.0, 1.45, -3.4], 42, 2960), P([6.0, 1.6, 3.0], [6.0, 1.45, -3.4], 40, 3000),
           P([10.9, 1.9, 4.4], [13.9, 1.35, 0.0], 46, 3025), P([11.1, 1.85, 4.1], [13.9, 1.3, 0.2], 44, 3090)],
  street2: [P([-1.6, 2.0, 8.5], [-0.6, 1.3, -8.0], 55, 3091), P([-1.8, 2.0, 7.8], [0.6, 1.3, -7.0], 52, 3150), P([-2.4, 2.0, 6.8], [4.5, 1.2, -7.0], 48, 3240)],
  stove: [P([-0.5, 1.55, 1.7], [0.2, 1.05, -0.7], 40, 3241), P([-0.2, 1.4, 1.1], [0.3, 1.02, -0.6], 36, 3330)],
  field: [P([0.5, 1.8, 7.0], [0.3, 1.3, -3.0], 46, 3331), P([0.5, 1.7, 6.2], [0.3, 1.1, -3.0], 44, 3495)],
  sunrise: [P([1.8, 1.5, 3.6], [0.0, 1.35, -2.6], 44, 3496), P([1.6, 1.55, 3.2], [0.0, 1.4, -2.6], 42, 3600),
            P([0.6, 6.5, 1.0], [0.0, 4.5, -40], 50, 3720), P([0.5, 9.0, -2.0], [0.0, 6.5, -60], 50, 3823)],
};
const KICKS = [{ f: 188, a: 0.05 }, { f: 205, a: 0.04 }, { f: 228, a: 0.04 }, { f: 512, a: 0.05 }, { f: 548, a: 0.04 }, { f: 1366, a: 0.05 }, { f: 1400, a: 0.04 },
  { f: 1440, a: 0.05 }, { f: 2440, a: 0.04 }, { f: 2490, a: 0.04 }, { f: 2615, a: 0.04 }, { f: 3414, a: 0.04 }, { f: 1885, a: 0.02 }, { f: 2063, a: 0.02 }];
const CUTS = [255, 486, 671, 871, 1286, 1501, 1926, 2141, 2311, 2601, 2861, 3091, 3241, 3331, 3496];
export const camAt = (f) => {
  const S = shotAt(f), c = camFromKeys(CAMS[S.id], f, { kicks: KICKS });
  const a = shakeAt(f);
  if (a > 0) { c.look = [c.look[0] + 0.05 * a * Math.sin(f * 1.7), c.look[1] + 0.04 * a * Math.sin(f * 2.3 + 1), c.look[2]]; c.pos = [c.pos[0] + 0.02 * a * Math.sin(f * 2.9), c.pos[1] + 0.015 * a * Math.sin(f * 3.1), c.pos[2]]; c.roll = (c.roll || 0) + 1.4 * a * Math.sin(f * 1.9); }
  c.flash = 0; // time jumps (1897 in and out) strong, other place cuts soft
  for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 5) c.flash = Math.max(c.flash, (k === 1286 || k === 1501 ? 0.85 : 0.3) * (1 - d / 5)); }
  if (S.id === 'map') c.shadowAt = [0, 0.6, -2];
  if (S.id === 'skyline') c.shadowAt = f > 1800 ? [0, 0, -6] : [0, 0, -50];
  if (S.id === 'office') c.shadowAt = [c.look[0], 0, -1.5];
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f), L = C.look;
  switch (S.id) {
    case 'street': return f < 70 ? { focus: dist(C.pos, [-4.6, 2.0, -4.48]), cinf: 12 } : { focus: dist(C.pos, [-4.8, 1.5, -2.4]), cinf: lerp(12, 7, smooth(ramp(f, 70, 140))) };
    case 'roof': return { focus: dist(C.pos, [0.6, 1.6, -2.8]), cinf: 9 };
    case 'plates': return f > 1130 ? { focus: dist(C.pos, [0.6, -1.0, 3.4]), cinf: 10 } : { focus: 10, cinf: 0 };
    case 'site': return f > 2060 ? { focus: dist(C.pos, [1.4, 1.75, 2.6]), cinf: 10 } : { focus: 10, cinf: 0 };
    case 'jelly': return { focus: dist(C.pos, [0, 1.1, 0]), cinf: 13 };
    case 'sunrise': return f > 3680 ? { focus: 50, cinf: 0 } : { focus: dist(C.pos, [0, 1.6, -2.5]), cinf: 8 };
    case 'room': case 'drop': case 'stove': return { focus: dist(C.pos, L), cinf: 8 };
    case 'office': return { focus: dist(C.pos, L), cinf: 7 };
  }
  return { focus: 10, cinf: 0 };
};

// ---------- world state ----------
export const worldAt = (f) => {
  const W = { shake: shakeAt(f), pin: 0, pinSettle: 0, counter: '', fall: 0, chunk: 0, push: 0, spring: 0, crack: false, tilt: 0, fault: 0, four: 0, sand: 0, wobble: 0, drop: 0, gas: 1 };
  if (f < 323) W.counter = `${TEXT.shake}|${bnDigits(Math.round(26 * smooth(ramp(f, 258, 300))))} ${TEXT.sec}`;
  else if (f < 405) W.counter = `${TEXT.mag}|${bnDigits('5.7')}`;
  else W.counter = `${TEXT.centre}|${TEXT.madhabdi}`;
  W.pin = E.easeIn(ramp(f, 400, 414)); W.pinSettle = ramp(f, 414, 426);
  W.fall = clamp((f - 508) / 26); W.chunk = clamp((f - 524) / 24);
  W.push = smooth(ramp(f, 1050, 1115)); W.spring = smooth(ramp(f, 1138, 1250));
  W.crack = f >= 1380; W.tilt = smooth(ramp(f, 1430, 1462));
  W.fault = smooth(ramp(f, 1612, 1640)) * (0.75 + 0.25 * Math.sin(f * 0.25));
  W.four = E.back(ramp(f, 1872, 1892));
  W.sand = smooth(ramp(f, 1926, 2060));
  W.wobble = f >= 2208 ? Math.exp(-(f - 2208) / 60) + 0.15 : 0;
  W.drop = ramp(f, 2478, 2500);
  W.gas = f < 3286 ? 1 : 0;
  return W;
};

// ---------- actors ----------
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: blinkAt(f, seed), bob: q(id.bob, 3), tilt: q(id.tilt, 1), headTilt: q(id.headTilt, 1), ...o };
  if (opts.jit) opts.tilt = q(opts.tilt + 3 * Math.sin(f * 1.9 + seed), 1);
  delete opts.jit;
  const s = (CAST[who].scale || 1) * (extra.s || 1);
  return { key: who + JSON.stringify(opts), draw: (p) => T.romanFront(p, CAST[who].O, opts), x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [], sh = shakeAt(f) > 0.15;
  const tint = S.light === 'golden' ? '#ffe8cc' : S.light === 'dusk' ? '#ffe2d0' : S.light === 'interior' ? '#fff0dc' : S.light === 'sunrise' ? '#ffe6d6' : '#ffffff';
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, { tint, ...extra }, f, seed));
  switch (S.id) {
    case 'street': {
      const scared = f >= 190;
      add('chacha', { expr: scared ? 'shock' : 'smile', L: scared ? 'cheek' : 'belly', R: scared ? 'cheek' : 'hang', jit: scared }, [-5.75, 0, -4.1], 11);
      add('baba', { expr: scared ? 'shock' : 'smile', L: scared ? 'cheek' : 'hang', R: f < 120 ? 'belly' : scared ? 'cheek' : 'hang', look: -0.4, jit: scared, facing: -1 }, [-3.75, 0, -2.3], 3);
      const w = walk(f, 0, 0.9);
      add('shirin', { expr: scared ? 'nervous' : 'neutral', step: scared ? 0 : q(w.phase, 2), facing: -1, L: scared ? 'cheek' : 'hang', jit: scared }, [-2.0, 0, -9 + Math.min(w.dist, 5.5)], 21);
      break; }
    case 'lane': {
      const ok = f < 505, back = smooth(ramp(f, 508, 522)), w = walk(f, 486, 0.8);
      add('shirin', { expr: ok ? 'neutral' : f < 575 ? 'shock' : 'pained', step: ok ? q(w.phase, 2) : 0, L: ok ? 'hang' : 'cheek', R: f < 575 && !ok ? 'cheek' : 'hang', look: ok ? 0 : 0.3 }, [-0.7, 0, -8.6 + Math.min(w.dist, 0.25) - back * 0.9], 21);
      add('mistri', { expr: ok ? 'neutral' : f < 575 ? 'shock' : 'pained', L: f < 575 && !ok ? 'up' : 'hang', R: f < 575 && !ok ? 'cheek' : 'hang', look: -0.3 }, [0.7, 0, -12.5 - back * 0.6], 27);
      add('chacha', { expr: f < 575 ? 'nervous' : 'pained', L: 'hang', R: f >= 575 ? 'cheek' : 'hang' }, [-1.2, 0, -15], 11);
      break; }
    case 'roof': {
      add('baba', { expr: f < 760 ? 'nervous' : 'stern', L: f > 680 && f < 760 ? 'point' : 'hang', R: 'hang', look: 0.4 }, [-0.7, 0, -3.25], 3);
      add('jamal', { expr: f < 730 ? 'neutral' : f < 798 ? 'nervous' : 'shock', L: f >= 798 ? 'temple' : 'hang', R: 'hang', swirl: q((f * 0.3) % 6.28, 1), look: -0.4 }, [0.75, 0, -2.75], 31);
      break; }
    case 'y1897': {
      const sc = f >= 1364;
      add('old1', { expr: sc ? 'shock' : 'neutral', L: sc ? 'cheek' : 'hang', R: sc ? 'cheek' : 'hang', jit: sh }, [-1.4, 0, -3.0], 41);
      add('old2', { expr: sc ? 'shock' : 'smile', L: sc ? 'cheek' : 'hang', R: sc ? 'up' : 'hang', jit: sh }, [-0.15, 0, -5.0], 42);
      break; }
    case 'site': add('mistri', { expr: f < 2062 ? 'neutral' : 'shock', L: f < 2062 ? 'hang' : 'reach', lift: 0.3, R: 'hang', look: -0.4 }, [2.6, 0, 3.6], 27); break;
    case 'jelly': {
      const poke = f >= 2196 && f < 2216;
      add('ma', { expr: f < 2205 ? 'neutral' : 'shock', L: poke ? 'reach' : 'hang', R: f >= 2216 ? 'cheek' : 'hang', look: 0.3 }, [-0.15, 0, -1.05], 51);
      break; }
    case 'room': {
      const no = f >= 2403 && f < 2440, running = f >= 2530, w = walk(f, 2530, 1.6), d = Math.min(w.dist, 1.1);
      add('ma', { expr: f < 2437 ? 'neutral' : 'nervous', L: 'hang', R: 'hang' }, [-1.6, 0, -2.45], 51);
      add('meye', { expr: f < 2480 ? 'smile' : 'shock', L: f >= 2484 ? 'up' : 'wave', R: 'hang', wv: q(Math.sin(f * 0.3), 1) }, [-2.85, 0, -0.9], 61);
      add('baba', { expr: f < 2403 ? 'nervous' : no ? 'stern' : running ? 'shock' : 'stern', headTilt: no ? q(9 * Math.sin((f - 2403) * 0.6), 1) : 0, L: 'hang', R: no ? 'thumb' : 'hang', step: running ? q(w.phase, 2) : 0, facing: running ? 1 : 0 }, [1.7 + (running ? d : 0), 0, -1.5 - (running ? d * 0.9 : 0)], 3);
      break; }
    case 'drop': {
      const s1 = smooth(ramp(f, 2693, 2705)), s2 = smooth(ramp(f, 2725, 2742)), mv = smooth(ramp(f, 2742, 2768)), hold = f >= 2791;
      const sink = 0.75 * s1 + 0.72 * s2, z = lerp(-0.62, 0.35, mv);
      const o = () => ({ expr: f < 2693 ? 'nervous' : 'stern', L: hold ? 'reach' : 'hang', R: hold ? 'reach' : 'hang', jit: sh });
      add('baba', o(), [-0.25, -sink, z], 3); add('meye', { ...o(), expr: f < 2693 ? 'shock' : 'nervous' }, [0.38, -sink * 0.62, z + 0.05], 61); add('ma', o(), [0.95, -sink, z], 51);
      break; }
    case 'office': {
      const away = smooth(ramp(f, 2872, 2930));
      add('shirin', { expr: f < 2872 ? 'nervous' : 'stern', step: away > 0 && away < 1 ? q((f * 0.05) % 1, 2) : 0 }, [-2.2 + away * 0.4, 0, -2.95 + away * 2.3], 21);
      if (f >= 3000) { const k = ramp(f, 3005, 3060), st = Math.min(9, Math.floor((1 - k) * 9)); add('jamal', { expr: f < 3030 ? 'grin' : 'shock', step: f < 3030 ? q((f * 0.12) % 1, 2) : 0 }, [14.0, 0.2 + st * 0.2, 1.6 - st * 0.32], 31); }
      add('baba', { expr: 'neutral', L: 'hang', R: 'hang' }, [4.6, 0, -2.4], 3);
      break; }
    case 'street2': {
      const w = walk(f, 3091, 1.15), t = Math.min(w.dist, 11), dir = [0.62, -0.78];
      add('ma', { expr: 'stern', step: q(w.phase, 2), facing: 1 }, [-2.6 + dir[0] * t, 0, 2.0 + dir[1] * t], 51);
      add('meye', { expr: 'nervous', step: q((w.phase + 0.5) % 1, 2), facing: 1 }, [-2.0 + dir[0] * t, 0, 2.35 + dir[1] * t], 61);
      break; }
    case 'stove': add('ma', { expr: f < 3290 ? 'stern' : 'relief', L: f > 3262 && f < 3300 ? 'reach' : 'hang', R: 'hang', look: -0.3 }, [1.05, 0, 0.25], 51); break;
    case 'field': {
      const arrive = smooth(ramp(f, 3331, 3395)), crouch = smooth(ramp(f, 3438, 3452)) * 0.75;
      const ppl = [['baba', -1.1, -2.2, 3], ['ma', 0.0, -2.6, 51], ['meye', 0.85, -2.0, 61], ['jamal', 2.0, -3.4, 31], ['shirin', -2.3, -3.5, 21], ['chacha', 3.1, -4.6, 11], ['mistri', -3.4, -5.0, 27]];
      ppl.forEach(([who, x, z, seed], i) => add(who, { expr: f < 3413 ? 'relief' : 'stern', step: arrive < 1 ? q((f * 0.045 + i * 0.3) % 1, 2) : 0, L: f > 3445 ? 'cheek' : 'hang', R: f > 3445 ? 'cheek' : 'hang', jit: sh }, [x, -crouch * (who === 'meye' ? 0.6 : 1), z - (1 - arrive) * 5], seed));
      break; }
    case 'sunrise': {
      add('baba', { expr: f > 3690 ? 'smile' : 'neutral', L: 'hang', R: f > 3770 ? 'thumb' : 'hang', look: 0.3 }, [-0.85, 0, -2.4], 3);
      add('ma', { expr: 'smile', L: 'hang', R: 'hang' }, [0.05, 0, -2.85], 51);
      add('meye', { expr: f > 3700 ? 'smile' : 'neutral', L: f > 3740 ? 'wave' : 'hang', R: 'hang', wv: q(Math.sin(f * 0.3), 1) }, [0.85, 0, -2.25], 61);
      break; }
  }
  return out;
};

// ---------- labels and effects (2D cards) ----------
const FX = (key, draw, pos, s, extra = {}) => ({ key, draw, x: pos[0], y: pos[1], z: pos[2], s, blob: false, shadow: false, order: 6, ...extra });
const label = (txt, bg = '#fbf5e6', fg = '#241726', k = 1) => (p) => {
  const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  let size = 92; g.font = `800 ${size}px BnSans`; while (g.measureText(txt).width > 500 && size > 30) { size -= 4; g.font = `800 ${size}px BnSans`; }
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
const paper = (lines) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.fillStyle = '#241726'; g.fillRect(-150, -200, 300, 400); g.fillStyle = '#fbf7ea'; g.fillRect(-140, -190, 280, 380);
  g.fillStyle = '#241726'; g.font = '800 64px BnSans'; g.textAlign = 'center'; g.fillText(lines[0], 0, -100); g.fillText(lines[1], 0, -30); g.fillStyle = '#9a9384'; for (let i = 0; i < 5; i++) g.fillRect(-100, 30 + i * 30, 200 - (i % 2) * 50, 10); g.restore(); };
const arrow = (txt, k) => (p) => { const g = p.g; g.save(); g.translate(300, 640); g.scale(k, k); g.fillStyle = '#241726'; g.beginPath(); g.moveTo(-200, -40); g.lineTo(80, -40); g.lineTo(80, -100); g.lineTo(220, 0); g.lineTo(80, 100); g.lineTo(80, 40); g.lineTo(-200, 40); g.closePath(); g.fill();
  g.fillStyle = '#4fc36b'; g.beginPath(); g.moveTo(-188, -28); g.lineTo(92, -28); g.lineTo(92, -74); g.lineTo(200, 0); g.lineTo(92, 74); g.lineTo(92, 28); g.lineTo(-188, 28); g.closePath(); g.fill(); g.restore();
  g.save(); g.translate(0, -230); label(txt, '#fbf5e6', '#241726', 0.85 * k)(p); g.restore(); };

export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  const L = (key, txt, pos, s, f0, bg, fg) => { const k = pop(f, f0); if (k > 0.02) out.push(FX(key + k, label(txt, bg, fg, k), pos, s)); };
  switch (S.id) {
    case 'street': if (f >= 196) { const t = q(((f - 196) / 30) % 1, 2); out.push(FX('dustS' + t, (p) => T.fxDust(p, t, '#e8dcc4'), [-6.3, 1.0, -2.9], 0.7)); } break;
    case 'map': if (f >= 414) { const k = pop(f, 414); out.push(FX('mad' + k, label(TEXT.madhabdi, '#c0392b', '#ffffff', k), [3.9, 0.9, -2.6], 1.6)); } break;
    case 'lane':
      if (f >= 534 && f < 590) { const k = q(ramp(f, 534, 600), 2); out.push(FX('dustL' + k, (p) => T.fxDust(p, k, '#e6d6bc'), [0.9, 0, -5.6], 3.2, { tint: '#f2e4cc' })); }
      if (f >= 548 && f < 600) { const k = q(ramp(f, 548, 610), 2); out.push(FX('dustC' + k, (p) => T.fxDust(p, k, '#e6d6bc'), [-1.7, 0, -9.5], 2.6, { tint: '#f2e4cc' })); }
      break;
    case 'roof': if (f >= 798) out.push(FX('q' + pop(f, 798), bubble('?', pop(f, 798)), [0.72, 1.78, -2.35], 0.6, { order: 7 })); break;
    case 'plates':
      L('bd', TEXT.bd, [0.6, 0.7, 1.9], 2.4, 873);
      if (f >= 1140) { const t = q(((f - 1140) / 28) % 1, 2); out.push(FX('crk' + t, (p) => { p.g.translate(150, 400); T.fxCreak(p, t); }, [1.9, -1.2, 3.8], 0.9)); }
      break;
    case 'y1897': if (f >= 1370) { const k = q(ramp(f, 1370, 1470), 2); out.push(FX('dust97' + k, (p) => T.fxDust(p, k, '#e8c9a0'), [-4.2, 0, -6.5], 4.5, { tint: '#ffe0b8' })); } break;
    case 'skyline': {
      L('rajuk', TEXT.rajuk, [0, 20, 8], 7, 1558);
      L('fault', TEXT.fault, [0, 2, -165], 22, 1612, '#c0392b', '#ffffff');
      if (f >= 1718) { const n = Math.round(865000 * smooth(ramp(f, 1720, 1800))); const s_ = bnDigits(n.toLocaleString('en-IN')) + ' ' + TEXT.bld, k = pop(f, 1718);
        out.push(FX('cnt' + s_ + k, label(s_, '#fbf5e6', '#c0392b', k), f < 1760 ? [0, 22, -40] : [0, 15.5, 2], f < 1760 ? 14 : 8)); }
      L('four', TEXT.four, [0, 4.5, -5.0], 6.0, 1857, '#c0392b', '#ffffff');
      break; }
    case 'site':
      L('soft', TEXT.soft, [-1.5, 6.5, -4.0], 4.5, 1940);
      if (f < 2062) out.push(FX('code', paper(TEXT.code), [1.4, 1.2, 2.64], 0.6, { order: 5 }));
      else { const t = (f - 2062) / 30; out.push(FX('code', paper(TEXT.code), [1.4 - t * 1.3, 1.2 + t * 0.9 - t * t * 0.3, 2.64 + t * 0.5], 0.6, { roll: q(t * 2.2, 2), order: 5 })); }
      if (f >= 2066) out.push(FX('x' + pop(f, 2066), cross(pop(f, 2066) * 0.8), [1.45, 1.55, 2.85], 0.4, { order: 7 }));
      break;
    case 'jelly': if (f >= 2212) { const t = q(((f - 2212) / 24) % 1, 2); out.push(FX('wob' + t, (p) => { p.g.translate(150, 420); T.fxCreak(p, t); }, [0.42, 0.95, 0.15], 0.35)); } break;
    case 'room':
      if (f >= 2486) { const t = q(ramp(f, 2486, 2500), 2); out.push(FX('puffR' + t, (p) => { p.g.translate(150, 700); T.fxPuff(p, t); }, [-3.0, 0.0, -0.75], 0.7)); }
      if (f >= 2548) out.push(FX('xr' + pop(f, 2548), cross(pop(f, 2548) * 0.7), [2.55, 1.95, -2.0], 0.5, { order: 7 }));
      if (f >= 2492 && f < 2530) out.push(FX('xh' + pop(f, 2492), cross(pop(f, 2492) * 0.55), [-2.85, 1.45, -0.55], 0.55, { order: 7 }));
      break;
    case 'drop': {
      const [key, txt, f0] = f >= 2791 ? ['t3', TEXT.three, 2791] : f >= 2725 ? ['t2', TEXT.two, 2725] : f >= 2693 ? ['t1', TEXT.one, 2693] : ['t0', TEXT.three0, 2655];
      L(key, txt, f >= 2742 ? [0.35, 0.22, 1.25] : [0.35, 0.5, 0.95], f >= 2742 ? 0.7 : 0.78, f0);
      break; }
    case 'office':
      if (f >= 2869 && f < 2960) { out.push(FX('xg' + pop(f, 2869), cross(pop(f, 2869) * 0.7), [-3.75, 1.2, -3.2], 0.8, { order: 7 })); L('glass', TEXT.glass, [-2.9, 1.65, -1.2], 1.0, 2872); }
      if (f >= 2955 && f < 3020) { out.push(FX('xl' + pop(f, 2955), cross(pop(f, 2955) * 0.8), [6.0, 0.6, -3.1], 1.0, { order: 7 })); L('liftNo', TEXT.liftNo, [6.0, 1.55, -3.0], 0.85, 2957); }
      if (f >= 3030) { out.push(FX('xs' + pop(f, 3030), cross(pop(f, 3030) * 0.7), [13.55, 0.55, 0.9], 0.7, { order: 7 })); L('run', TEXT.run, [13.6, 1.5, 0.9], 0.85, 3032); }
      break;
    case 'street2': if (f >= 3102) { const k = pop(f, 3102); if (k > 0.02) out.push(FX('open' + k, arrow(TEXT.open, k), [7.5, 1.6, -8.5], 2.6)); } break;
    case 'stove': L('gas', TEXT.gas, [0.25, 0.92, -0.42], 0.36, 3288); break;
    case 'field': L('again', TEXT.again, [0.3, 2.15, -1.6], 1.3, 3440); break;
  }
  return out;
};
