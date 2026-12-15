// "শীতে ঢাকার বাতাস কেন বিষ হয়ে যায়?" — JR 3D short. Timed to voice.wav (120.33 s) + 100 f follow-card outro, 30 fps, 3710 frames.
// Phrase/word times: work/phrases.json, work/words.json (pause-based alignment). Visual reactions land 0-3 frames before their word.
import { M as E, camFromKeys, idle, blinkAt, walk, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
import { drawLungs } from './sets.js';
export const FPS = 30, TOTAL = 3710, DECK = 0;
export const LANG = 'bn';
export const TEXT = {
  fog: 'কুয়াশা?', smoke: 'ধোঁয়া?', comment: 'কমেন্টে এক শব্দে', first: 'বিশ্বে ১ নম্বর দূষিত', danger: 'ঝুঁকিপূর্ণ',
  pm: 'পিএম ২.৫', hair: 'চুল', thin: '৩০ গুণ সরু', lungs: 'ফুসফুস', blood: 'রক্তে', cold: 'ঠান্ডা, ভারী বাতাস', warm: 'গরম বাতাসের স্তর', stuck: 'আটকে থাকে',
  monsoon: 'বর্ষা: বৃষ্টি ধুয়ে দেয়', winter: 'শীত: বৃষ্টি নেই', kiln: 'ইটভাটা', dust: 'নির্মাণের ধুলো', exhaust: 'কালো ধোঁয়া',
  nw: 'উত্তর-পশ্চিমের বাতাস', border: 'সীমান্ত', dhaka: 'ঢাকা', whatif: 'কী হবে যদি...?', mask: 'N95 / KN95', walkNo: 'ভোরে হাঁটা বাদ', winClose: 'জানালা বন্ধ',
  noBurn: 'পোড়াবেন না',
};
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'window', set: 'bedroom', a: 0, b: 226, light: 'smogAM' },
  { id: 'street', set: 'street', a: 227, b: 478, light: 'smogStreet' },
  { id: 'scale', set: 'scale', a: 479, b: 640, light: 'explain' },
  { id: 'micro', set: 'micro', a: 641, b: 850, light: 'explain' },
  { id: 'clinic', set: 'clinic', a: 851, b: 1050, light: 'clinic' },
  { id: 'ask', set: 'roof', a: 1051, b: 1150, light: 'nightSmog' },
  { id: 'inversion', set: 'inversion', a: 1151, b: 1610, light: 'explain' },
  { id: 'rain', set: 'street2', a: 1611, b: 1722, light: 'rainy' },
  { id: 'kiln', set: 'kiln', a: 1723, b: 1810, light: 'kilnDay' },
  { id: 'site', set: 'site', a: 1811, b: 1868, light: 'dusty' },
  { id: 'traffic', set: 'traffic', a: 1869, b: 1950, light: 'smogStreet' },
  { id: 'wind', set: 'wind', a: 1951, b: 2120, light: 'windDay' },
  { id: 'skyline', set: 'skyline', a: 2121, b: 2230, light: 'duskSmog' },
  { id: 'years', set: 'classroom', a: 2231, b: 2530, light: 'office' },
  { id: 'hourglass', set: 'room', a: 2531, b: 2700, light: 'interior' },
  { id: 'gate', set: 'gate', a: 2701, b: 2930, light: 'gateAM' },
  { id: 'park', set: 'field', a: 2931, b: 3068, light: 'parkAM' },
  { id: 'window2', set: 'bedroom', a: 3069, b: 3128, light: 'smogAM' },
  { id: 'phone', set: 'kitchen', a: 3129, b: 3225, light: 'kitchen' },
  { id: 'burn', set: 'lane', a: 3226, b: 3360, light: 'laneDay' },
  { id: 'river', set: 'river', a: 3361, b: 3472, light: 'riverDawn' },
  { id: 'final', set: 'sunrise', a: 3473, b: 3709, light: 'finalSmog' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const smooth = E.smooth;
export const shakeAt = () => 0;

// ---------- lights ----------
const base = { waterDeep: '#3d6f78', waterShal: '#7a9a6a', glint: '#e8f2e0', vig: 0.22 };
const smog = { ...base, az: 120, el: 18, sky: '#d2cbbb', ground: '#7a7060', hemi: 1.3, sun: '#f6e6c8', sunI: 1.3, fog: '#bdb4a2', fogNear: 5, fogFar: 32, skyTop: '#aaa697', skyHor: '#cfc6b2', sat: 0.86, vig: 0.26, shadowExt: 8 };
export const LIGHTS = {
  smogAM: smog,
  smogStreet: { ...smog, fogNear: 9, fogFar: 70, shadowExt: 16 },
  parkAM: { ...smog, fogNear: 8, fogFar: 60, shadowExt: 10 },
  gateAM: { ...smog, az: 140, el: 45, hemi: 1.4, sunI: 1.1, fogNear: 9, fogFar: 60, shadowExt: 7, sat: 0.95 },
  explain: { ...base, az: 60, el: 40, sky: '#6f86c8', ground: '#2c2440', hemi: 1.2, sun: '#cfdcff', sunI: 1.8, fog: '#1d2a4a', fogNear: 40, fogFar: 300, skyTop: '#0f1a36', skyHor: '#26365e', sat: 1.12, vig: 0.3, shadowExt: 14 },
  clinic: { ...base, az: 120, el: 45, sky: '#e6eef2', ground: '#8a8a8a', hemi: 1.4, sun: '#ffffff', sunI: 1.4, fog: '#d8e2ee', fogNear: 40, fogFar: 260, skyTop: '#5a8fd0', skyHor: '#d8e6f2', sat: 1.04, shadowExt: 7 },
  nightSmog: { ...base, az: 200, el: 35, sky: '#5c5c74', ground: '#2a2630', hemi: 0.95, sun: '#b8c0e0', sunI: 0.75, fog: '#3e3c48', fogNear: 10, fogFar: 110, skyTop: '#16162a', skyHor: '#4a4652', sat: 0.9, vig: 0.34, shadowExt: 10 },
  rainy: { ...base, az: 130, el: 40, sky: '#a9b8c8', ground: '#5a6a6a', hemi: 1.35, sun: '#dfe6ee', sunI: 0.7, fog: '#a8b4c0', fogNear: 20, fogFar: 200, skyTop: '#6a7a8e', skyHor: '#b8c4d0', sat: 0.95, shadowExt: 12 },
  dryHaze: { ...base, az: 140, el: 35, sky: '#dccca8', ground: '#8a7a5a', hemi: 1.2, sun: '#ffe8c0', sunI: 2.0, fog: '#cbb894', fogNear: 10, fogFar: 90, skyTop: '#b9ae94', skyHor: '#d9c9a6', sat: 0.9, shadowExt: 12 },
  kilnDay: { ...base, az: 160, el: 30, sky: '#d4c4a4', ground: '#8a7a5a', hemi: 1.2, sun: '#ffe2b8', sunI: 2.0, fog: '#c9b48e', fogNear: 25, fogFar: 170, skyTop: '#a99c84', skyHor: '#d8c49c', sat: 0.92, shadowExt: 20 },
  dusty: { ...base, az: 140, el: 40, sky: '#d8ccb0', ground: '#8a7a5a', hemi: 1.2, sun: '#fff0d6', sunI: 2.0, fog: '#cdbf9e', fogNear: 20, fogFar: 130, skyTop: '#aaa38e', skyHor: '#d8cba8', sat: 0.92, shadowExt: 16 },
  windDay: { ...base, az: 200, el: 38, sky: '#d0c8b0', ground: '#6a6a4a', hemi: 1.15, sun: '#fff0d0', sunI: 2.0, fog: '#cfc2a2', fogNear: 50, fogFar: 230, skyTop: '#a9a48e', skyHor: '#d8cba8', sat: 1.0, shadowExt: 45 },
  duskSmog: { ...base, az: 200, el: 6, sky: '#8a80a0', ground: '#4a3a40', hemi: 1.05, sun: '#ffa060', sunI: 2.0, fog: '#a08478', fogNear: 60, fogFar: 520, skyTop: '#4b4a6a', skyHor: '#d49a7e', sunDisc: '#ffe0b0', sunSize: 0.004, sat: 0.95, vig: 0.28, shadowExt: 40 },
  office: { ...base, az: 120, el: 45, sky: '#e4e8ec', ground: '#8a8a8a', hemi: 1.4, sun: '#ffffff', sunI: 1.4, fog: '#cfcabe', fogNear: 9, fogFar: 60, skyTop: '#9aa0a6', skyHor: '#d8d4ca', sat: 1.0, shadowExt: 9 },
  interior: { ...base, az: 160, el: 60, sky: '#ffd9a8', ground: '#6a4a3a', hemi: 1.3, sun: '#ffe2b8', sunI: 1.3, fog: '#3a3046', fogNear: 40, fogFar: 200, skyTop: '#1c2240', skyHor: '#2b3a66', sat: 1.05, gain: '#fff4e6', vig: 0.28, shadowExt: 7 },
  kitchen: { ...base, az: 150, el: 40, sky: '#f4e6cc', ground: '#8a6a52', hemi: 1.35, sun: '#fff2dc', sunI: 1.5, fog: '#f0e4cc', fogNear: 40, fogFar: 200, skyTop: '#9cc4e8', skyHor: '#e8eef2', sat: 1.06, shadowExt: 5 },
  laneDay: { ...base, az: 100, el: 62, sky: '#d6d4cc', ground: '#8a7a62', hemi: 1.25, sun: '#fff0d6', sunI: 1.8, fog: '#cfc8b8', fogNear: 12, fogFar: 80, skyTop: '#9a9a96', skyHor: '#d6d0c2', sat: 0.95, shadowExt: 12 },
  riverDawn: { ...base, az: -90, el: 3, sky: '#f0c8b0', ground: '#6a5a6a', hemi: 1.1, sun: '#ffc890', sunI: 1.6, fog: '#ecdccc', fogNear: 2, fogFar: 22, skyTop: '#9ab0d8', skyHor: '#ffd0a8', sunDisc: '#fff2c8', sunSize: 0.006, sat: 1.0, vig: 0.22, shadowExt: 20, waterDeep: '#4a6f88', waterShal: '#9ab8c8', glint: '#fff0d8' },
  finalSmog: { ...base, az: 230, el: 8, sky: '#aa9c92', ground: '#4a3a40', hemi: 1.05, sun: '#ffb080', sunI: 1.5, fog: '#8e8278', fogNear: 12, fogFar: 140, skyTop: '#5e5a62', skyHor: '#b49a88', sunDisc: '#ffd0a0', sunSize: 0.003, sat: 0.85, vig: 0.3, shadowExt: 10 },
};
export const lightFor = (S, f) => {
  if (S.id === 'rain' && f >= 1676) return { ...LIGHTS.dryHaze };
  const L = { ...LIGHTS[S.light] };
  if (S.id === 'skyline') { const k = smooth(ramp(f, 2150, 2215)); L.fogNear = lerp(60, 8, k); L.fogFar = lerp(520, 95, k); L.sat = lerp(0.95, 0.8, k); }
  if (S.id === 'river') { const k = smooth(ramp(f, 3405, 3470)); L.fogNear = lerp(2, 60, k); L.fogFar = lerp(22, 420, k); L.el = lerp(3, 9, k); L.sunI = lerp(1.2, 2.4, k); L.sat = lerp(0.9, 1.12, k); }
  if (S.id === 'final') { const k = smooth(ramp(f, 3500, 3600)); L.fogNear = lerp(12, 5, k); L.fogFar = lerp(140, 70, k); }
  return L;
};

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const CAMS = {
  window: [P([0.55, 1.75, 0.9], [-0.35, 1.65, -2.5], 42, 0), P([0.65, 1.72, 1.3], [-0.1, 1.6, -2.7], 44, 80),
           P([0.9, 1.7, 1.7], [0.0, 1.6, -3.0], 46, 150), P([0.7, 1.72, 0.9], [0.15, 1.7, -6.0], 44, 226)],
  street: [P([1.4, 3.7, -3.6], [3.2, 4.0, -8.5], 40, 227), P([1.25, 3.6, -3.1], [3.15, 3.95, -8.5], 41, 365),
           P([-0.6, 2.6, 6.2], [0.6, 2.4, -12], 50, 405), P([-0.7, 2.5, 5.4], [0.6, 2.3, -12], 48, 478)],
  scale: [P([-4.0, 2.2, 8.5], [-2.5, 1.3, 0], 46, 479), P([1.0, 2.8, 8.8], [2.4, 2.1, 0], 44, 560), P([2.4, 3.2, 8.0], [3.4, 2.7, 0], 44, 640)],
  micro: [P([0.0, 1.62, 2.7], [0.0, 1.55, -0.4], 40, 641), P([0.2, 1.6, 2.2], [0.05, 1.55, -0.4], 38, 760), P([0.35, 1.55, 1.7], [0.05, 1.5, -0.4], 36, 850)],
  clinic: [P([0.2, 1.6, 3.2], [0.35, 1.6, -2.8], 48, 851), P([0.45, 1.65, 1.6], [0.55, 1.65, -2.8], 44, 945), P([0.6, 1.75, 0.5], [0.6, 1.75, -2.8], 40, 1050)],
  ask: [P([0.45, 1.75, 2.5], [0.2, 1.55, -4.0], 44, 1051), P([0.35, 1.7, 1.3], [0.2, 1.6, -4.0], 40, 1150)],
  inversion: [P([0, 4.2, 12.5], [0, 1.3, 0], 44, 1151), P([2.2, 4.4, 12.0], [0, 1.8, 0], 44, 1300), P([0, 6.0, 13.5], [0, 2.8, 0], 46, 1381),
              P([-1.4, 3.4, 10.5], [0, 1.9, 0], 42, 1448), P([-0.8, 3.4, 11.0], [0, 2.2, 0], 42, 1610)],
  rain: [P([-0.2, 1.8, 7.2], [-0.6, 1.4, -4], 46, 1611), P([0.0, 1.8, 6.6], [-0.6, 1.4, -4], 45, 1675), P([-0.6, 1.8, 6.6], [-0.9, 1.4, -4], 46, 1676), P([-0.5, 1.8, 6.0], [-0.9, 1.4, -4], 44, 1722)],
  kiln: [P([5.0, 1.9, 11], [0.5, 9.5, -16], 52, 1723), P([4.6, 2.0, 10.4], [0.2, 10.5, -16], 52, 1810)],
  site: [P([7.0, 3.0, 12.8], [-1.0, 3.4, -4.0], 46, 1811), P([6.5, 3.0, 12.0], [-1.0, 3.3, -4.0], 45, 1868)],
  traffic: [P([-6.2, 1.45, 11.5], [-2.4, 1.6, 2.0], 46, 1869), P([-5.6, 1.5, 10.4], [-2.4, 1.7, 0.5], 46, 1950)],
  wind: [P([6, 31, 40], [-3, 0, -9], 48, 1951), P([4, 25, 31], [-2, 0, -7], 48, 2120)],
  skyline: [P([0, 26, 30], [0, 8, -60], 50, 2121), P([0, 22, 21], [0, 6, -60], 48, 2230)],
  years: [P([-0.2, 1.85, 5.6], [-0.3, 1.8, -3.0], 48, 2231), P([-0.5, 1.9, 4.4], [-0.55, 1.85, -3.0], 46, 2380), P([-0.6, 1.95, 3.6], [-0.65, 1.95, -3.0], 44, 2530)],
  hourglass: [P([0.95, 1.45, 2.5], [0.3, 1.25, 0.4], 40, 2531), P([0.9, 1.5, 2.9], [0.4, 1.4, -0.4], 42, 2585), P([0.7, 1.65, 3.9], [0.4, 1.6, -1.8], 46, 2700)],
  gate: [P([0.45, 1.65, 2.9], [0.25, 1.45, -2.6], 44, 2701), P([0.3, 1.72, 1.6], [0.15, 1.65, -2.2], 42, 2790), P([0.3, 1.75, 1.3], [0.1, 1.7, -2.0], 40, 2930)],
  park: [P([0.7, 1.6, 4.6], [0.2, 1.35, -4], 46, 2931), P([0.6, 1.6, 3.6], [0.2, 1.35, -4], 44, 3068)],
  window2: [P([0.6, 1.7, 1.6], [-0.55, 1.6, -3.0], 46, 3069), P([0.55, 1.7, 1.4], [-0.55, 1.6, -3.0], 45, 3128)],
  phone: [P([0.12, 1.5, 1.35], [0.0, 1.22, 0.1], 40, 3129), P([0.15, 1.5, 1.2], [0.0, 1.22, 0.1], 39, 3180), P([0.4, 1.65, 2.5], [0.0, 1.25, -0.4], 44, 3225)],
  burn: [P([0.4, 1.5, -1.4], [-0.35, 1.0, -6.5], 44, 3226), P([0.35, 1.5, -2.2], [-0.35, 1.05, -6.5], 42, 3360)],
  river: [P([0, 2.2, 6.0], [0, 1.6, -40], 48, 3361), P([0, 2.6, 3.0], [0, 2.4, -40], 48, 3472)],
  final: [P([0.8, 1.55, 2.2], [0.25, 1.5, -2.6], 42, 3473), P([0.5, 1.6, 1.1], [0.3, 1.45, -2.4], 40, 3560), P([0.48, 1.6, 0.95], [0.3, 1.45, -2.4], 40, 3606),
          P([0.4, 4.5, 1.2], [0.0, 4.0, -40], 50, 3660), P([0.3, 7.0, -1.0], [0.0, 6.0, -60], 50, 3709)],
};
const KICKS = [{ f: 352, a: 0.02 }, { f: 488, a: 0.03 }, { f: 1402, a: 0.04 }, { f: 3037, a: 0.02 }, { f: 3292, a: 0.03 }];
const CUTS = SHOTS.slice(1).map((s) => s.a).concat([1676]);
export const camAt = (f) => {
  const S = shotAt(f), c = camFromKeys(CAMS[S.id], f, { kicks: KICKS });
  c.flash = 0; for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 5) c.flash = Math.max(c.flash, (k === 1676 ? 0.8 : 0.28) * (1 - d / 5)); }
  if (S.id === 'wind') c.shadowAt = [0, 0, 0];
  if (S.id === 'skyline') c.shadowAt = [0, 0, -50];
  if (S.id === 'kiln') c.shadowAt = [0, 0, -8];
  if (S.id === 'river') c.shadowAt = [0, 0, -14];
  if (S.id === 'final' && f > 3600) c.shadowAt = [0, 0, -2];
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f);
  switch (S.id) {
    case 'window': return f < 140 ? { focus: dist(C.pos, [-0.55, 1.8, -2.2]), cinf: 9 } : { focus: dist(C.pos, [-0.55, 1.8, -2.2]), cinf: 5 };
    case 'micro': return { focus: dist(C.pos, [0, 1.55, 0.3]), cinf: 10 };
    case 'clinic': return { focus: dist(C.pos, [0.6, 1.75, -2.8]), cinf: 6 };
    case 'ask': return { focus: dist(C.pos, [0.2, 1.8, -2.6]), cinf: 9 };
    case 'hourglass': return f < 2585 ? { focus: dist(C.pos, [0.3, 1.3, 0.4]), cinf: 11 } : { focus: dist(C.pos, [0.3, 1.3, 0.4]), cinf: 6 };
    case 'gate': return { focus: dist(C.pos, [0.1, 1.8, -1.6]), cinf: 8 };
    case 'window2': return { focus: dist(C.pos, [-0.1, 1.65, -2.9]), cinf: 6 };
    case 'phone': return { focus: dist(C.pos, [0, 1.24, 0.12]), cinf: f < 3190 ? 12 : 8 };
    case 'burn': return { focus: dist(C.pos, [-0.2, 1.0, -6.4]), cinf: 7 };
    case 'final': return f < 3620 ? { focus: dist(C.pos, [0.2, 1.6, -2.4]), cinf: 8 } : { focus: 60, cinf: 0 };
    case 'park': return { focus: dist(C.pos, joggerAt(f)), cinf: 6 };
  }
  return { focus: 10, cinf: 0 };
};

// ---------- world state ----------
export const worldAt = (f) => {
  const W = { aqi: null, pin: 0, xDots: 0, xBlood: 0, cold: 0, warm: 0, lid: 0, smoke: 0, rain: false, bus: 0, years: 0, ybar: 0, sand: 0, cal: 0, mask: false, shut: 0, needle: 0, fire: false, burn: 0, fall: 0, chunk: 0, four: 0, fault: 0, sandSite: 1, drop: 0 };
  W.aqi = f < 300 ? null : Math.round(386 * smooth(ramp(f, 300, 352)) + 0);
  W.pin = E.easeIn(ramp(f, 478, 490)); W.pinSettle = ramp(f, 490, 502);
  W.xDots = smooth(ramp(f, 875, 945)); W.xBlood = smooth(ramp(f, 972, 1002));
  W.cold = smooth(ramp(f, 1161, 1185)); W.warm = smooth(ramp(f, 1295, 1318)); W.lid = smooth(ramp(f, 1381, 1418)); W.smoke = smooth(ramp(f, 1170, 1200)) * (0.6 + 0.4 * smooth(ramp(f, 1448, 1560)));
  W.rain = f < 1676; W.bus = f - 1869;
  W.ybar = smooth(ramp(f, 2364, 2450)); W.years = f >= 2451;
  W.sand = smooth(ramp(f, 2531, 2700)); W.cal = f < 2590 ? 0 : Math.min(4, Math.floor((f - 2590) / 22) + 1);
  W.shut = f < 3069 ? 0 : smooth(ramp(f, 3082, 3102));
  W.needle = smooth(ramp(f, 3150, 3190));
  W.fire = f >= 3250 && f < 3300; W.burn = f < 3250 ? 0 : f < 3300 ? smooth(ramp(f, 3250, 3270)) : 1 - smooth(ramp(f, 3300, 3330));
  return W;
};
export const joggerAt = (f) => { const t = clamp((f - 2931) / 60); return [0.25, 0, -9 + 6.2 * E.easeOut(t)]; };

// ---------- actors ----------
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: blinkAt(f, seed), bob: q(id.bob, 3), tilt: q(id.tilt, 1), headTilt: q(id.headTilt, 1), ...o };
  if (opts.cough) { const c = Math.max(0, Math.sin((f - opts.cough) * 0.5)) * (f > opts.cough ? 1 : 0); opts.tilt = q(opts.tilt + 6 * c, 1); opts.headTilt = q(opts.headTilt + 5 * c, 1); }
  delete opts.cough;
  const s = (CAST[who].scale || 1) * (extra.s || 1);
  return { key: who + JSON.stringify(opts), draw: (p) => T.romanFront(p, CAST[who].O, opts), x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  const tint = S.light === 'interior' ? '#fff0dc' : S.light === 'nightSmog' ? '#c8c8dc' : S.light === 'duskSmog' || S.light === 'finalSmog' ? '#f0dcd0' : S.light.startsWith('smog') || S.light === 'parkAM' ? '#f2ece0' : S.light === 'riverDawn' ? '#ffe6d6' : '#ffffff';
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, { tint, ...extra }, f, seed));
  switch (S.id) {
    case 'window': add('rafi', { expr: f < 95 ? 'neutral' : f < 150 ? 'nervous' : 'stern', L: 'hang', R: f >= 95 && f < 200 ? 'point' : 'hang', facing: 1, look: 0.3 }, [-0.55, 0, -2.2], 3); break;
    case 'street': {
      add('chacha', { expr: 'nervous', L: f > 420 ? 'cheek' : 'belly', R: 'hang', cough: f > 420 ? 420 : 0 }, [-5.75, 0, -4.1], 11);
      const w = walk(f, 227, 0.8); add('teacher', { expr: 'neutral', step: q(w.phase, 2), mask: true, facing: 0 }, [-1.6, 0, -11 + Math.min(w.dist * 0.9, 7)], 21);
      add('rafi', { expr: f < 420 ? 'nervous' : 'shock', L: 'hang', R: f > 395 ? 'point' : 'hang' }, [1.4, 0, -5.4], 3);
      break; }
    case 'scale': add('rafi', { expr: f < 535 ? 'nervous' : 'shock', L: f > 540 ? 'cheek' : 'hang', R: f > 540 ? 'cheek' : 'hang' }, [4.2, 0, 1.6], 3); break;
    case 'clinic': {
      add('doctor', { expr: f < 960 ? 'neutral' : 'stern', L: 'hang', R: f > 868 ? 'point' : 'hang' }, [-0.6, 0, -2.0], 31);
      add('rafi', { expr: f < 971 ? 'nervous' : 'shock', L: f > 975 ? 'cheek' : 'hang', R: 'hang' }, [2.05, 0, -1.7], 3);
      break; }
    case 'ask': add('rafi', { expr: 'nervous', L: 'hang', R: f > 1085 ? 'temple' : 'hang', swirl: q((f * 0.3) % 6.28, 1), cough: 1060 }, [0.2, 0, -2.6], 3); break;
    case 'rain': {
      if (f < 1676) add('meye', { expr: 'smile', L: 'up', R: 'up' }, [-0.9, 0, 2.6], 61);
      else add('meye', { expr: 'nervous', L: 'cheek', R: 'hang', cough: 1700 }, [-0.9, 0, 2.6], 61);
      break; }
    case 'kiln': add('mistri', { expr: 'nervous', L: 'lift', R: 'lift', cough: 1770 }, [1.4, 0, -0.5], 27); break;
    case 'site': add('mistri', { expr: 'pained', L: 'cheek', R: 'hang', cough: 1830 }, [2.6, 0, 3.6], 27); break;
    case 'traffic': add('rafi', { expr: 'pained', L: 'cheek', R: 'hang', cough: 1906 }, [-4.6, 0, 7.0], 3); break;
    case 'years': {
      add('teacher', { expr: f < 2451 ? 'neutral' : 'smile', L: f > 2240 ? 'point' : 'hang', R: 'hang', facing: -1 }, [1.25, 0, -1.6], 21);
      add('meye', { expr: f < 2451 ? 'neutral' : 'shock', L: 'hang', R: f > 2460 ? 'up' : 'hang' }, [-1.9, 0, 0.4], 61);
      break; }
    case 'gate': {
      const on = f >= 2832, hands = f >= 2808 && f < 2836;
      add('rafi', { expr: f < 2798 ? 'nervous' : on ? 'stern' : 'neutral', L: hands ? 'cheek' : 'hang', R: hands ? 'cheek' : f > 2880 ? 'thumb' : 'hang', mask: on }, [0.1, 0, -1.6], 3);
      break; }
    case 'park': {
      const p = joggerAt(f), moving = f < 2990;
      add('jogger', { expr: f < 2995 ? 'smile' : f < 3037 ? 'nervous' : 'stern', step: moving ? q((f * 0.09) % 1, 2) : 0, L: f > 3040 ? 'thumb' : 'hang', R: 'hang', cough: f > 2995 ? 2995 : 0 }, p, 51);
      add('dadu', { expr: 'nervous', L: 'cheek', R: 'hang' }, [-2.0, 0, -7.5], 41, { s: 0.95 });
      break; }
    case 'window2': add('rafi', { expr: 'stern', L: 'hang', R: f > 3075 && f < 3105 ? 'reach' : 'hang', lift: 0.1, mask: true }, [-0.65, 0, -2.0], 3); break;
    case 'phone': if (f > 3175) add('ma', { expr: 'neutral', L: 'hang', R: 'hang' }, [-0.55, 0, -1.1], 71); break;
    case 'burn': add('dadu', { expr: f < 3292 ? 'neutral' : f < 3310 ? 'shock' : 'stern', L: f > 3240 && f < 3292 ? 'reach' : 'hang', lift: 0, R: f > 3315 ? 'thumb' : 'hang' }, [0.2, 0, -5.9], 41); break;
    case 'river': add('chacha', { expr: f > 3430 ? 'smile' : 'neutral', L: 'hang', R: 'hang' }, [-3.0, 0.45, -14.2], 11, { blob: false }); break;
    case 'final': add('rafi', { expr: f < 3480 ? 'neutral' : 'pained', L: f > 3490 ? 'cheek' : 'hang', R: f > 3550 ? 'belly' : 'hang', cough: 3492 }, [0.2, 0, -2.4], 3); break;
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
const commentIcon = (txt, k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  g.fillStyle = '#241726'; g.beginPath(); g.roundRect(-260, -120, 520, 200, 40); g.fill(); g.beginPath(); g.moveTo(-150, 70); g.lineTo(-200, 170); g.lineTo(-80, 70); g.fill();
  g.fillStyle = '#ffd166'; g.beginPath(); g.roundRect(-246, -106, 492, 172, 30); g.fill();
  let s = 78; g.font = `800 ${s}px BnSans`; while (g.measureText(txt).width > 440) { s -= 4; g.font = `800 ${s}px BnSans`; }
  g.fillStyle = '#241726'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, -12); g.restore(); };
const paperPage = (txt) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.fillStyle = '#241726'; g.fillRect(-150, -190, 300, 380); g.fillStyle = '#fbf7ea'; g.fillRect(-140, -180, 280, 360);
  g.fillStyle = '#c0392b'; g.fillRect(-140, -180, 280, 70); g.fillStyle = '#241726'; g.font = '800 96px BnSans'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 30); g.restore(); };
const lungsIcon = (dots, k) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k); g.fillStyle = '#241726'; g.beginPath(); g.arc(0, 0, 230, 0, 7); g.fill(); g.fillStyle = '#fbf5e6'; g.beginPath(); g.arc(0, 0, 216, 0, 7); g.fill();
  g.translate(-170, -170); drawLungs(g, 340, 340, dots, 0, false); g.restore(); };

export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  const L = (key, txt, pos, s, f0, bg, fg, f1 = 1e9) => { if (f >= f1) return; const k = pop(f, f0); if (k > 0.02) out.push(FX(key + k, label(txt, bg, fg, k), pos, s)); };
  const smokeCard = (key, pos, s, f0, period = 30, col = '#9a948c') => { if (f >= f0) { const t = q(((f - f0) / period) % 1, 2); out.push(FX(key + t, (p) => T.fxDust(p, t, col), pos, s, { order: 5 })); } };
  switch (S.id) {
    case 'window':
      L('fog', TEXT.fog, [0.3, 2.2, -2.75], 0.55, 95, '#fbf5e6', '#241726', 205);
      L('smoke', TEXT.smoke, [0.3, 1.62, -2.75], 0.55, 122, '#4a4650', '#ffffff', 205);
      if (f >= 151 && f < 205) { const k = pop(f, 151); out.push(FX('cmt' + k, commentIcon(TEXT.comment, k), [-0.35, 1.9, -2.2], 0.62, { order: 7 })); }
      break;
    case 'street': L('first', TEXT.first, [0.6, 5.4, -12], 3.2, 405, '#7b1e2e', '#ffffff'); break;
    case 'scale': L('danger', TEXT.danger, [2.2, 2.9, 0.8], 1.0, 576, '#7b1e2e', '#ffffff'); break;
    case 'micro': L('pm', TEXT.pm, [0.08, 1.55, 0.5], 0.36, 694, '#fbf5e6', '#241726', 750); L('hair', TEXT.hair, [0.08, 1.55, 0.5], 0.36, 750, '#c98a5a', '#241726', 790); L('thin', TEXT.thin, [0.08, 1.45, 0.5], 0.36, 790, '#ffd166'); break;
    case 'clinic': L('lungs', TEXT.lungs, [0.6, 2.1, -2.55], 0.55, 903, '#fbf5e6', '#241726', 962); L('blood', TEXT.blood, [0.6, 1.95, -2.6], 0.45, 985, '#e23b30', '#ffffff'); break;
    case 'ask': if (f >= 1080) out.push(FX('q' + pop(f, 1080), bubble('?', pop(f, 1080)), [0.6, 1.75, -2.3], 0.55, { order: 7 })); break;
    case 'inversion':
      L('cold', TEXT.cold, [0, 2.45, 4.6], 1.4, 1228, '#6fb4ff', '#241726', 1330);
      L('warm', TEXT.warm, [0, 2.45, 4.6], 1.4, 1332, '#ff9a4a', '#241726', 1440);
      L('stuck', TEXT.stuck, [0, 2.4, 4.6], 0.9, 1581, '#e23b30', '#ffffff');
      break;
    case 'rain': L('mon', TEXT.monsoon, [1.4, 3.1, 0.8], 1.0, 1621, '#2f6fb5', '#ffffff', 1676); L('win', TEXT.winter, [1.4, 3.1, 0.8], 1.0, 1686, '#e08a2e', '#ffffff');
      break;
    case 'kiln': L('kiln', TEXT.kiln, [1.5, 6.0, -9], 3.0, 1788, '#7b1e2e', '#ffffff'); break;
    case 'site': L('dust', TEXT.dust, [0.6, 4.0, 1.5], 2.4, 1825, '#e08a2e', '#ffffff'); smokeCard('ds1', [-2.0, 0, -3.5], 3.0, 1811, 36, '#d8c8a2'); smokeCard('ds2', [0.8, 0, -1.0], 1.8, 1825, 30, '#d8c8a2'); break;
    case 'traffic': L('ex', TEXT.exhaust, [-4.5, 1.6, 6.0], 0.8, 1905, '#241726', '#ffffff'); break;
    case 'wind': L('nw', TEXT.nw, [-8, 5, -20], 9, 1958); L('border', TEXT.border, [-5.5, 3.0, 4], 4.5, 2001, '#ffffff'); L('dhaka', TEXT.dhaka, [5.5, 5.0, 10], 4.5, 1965, '#c0392b', '#ffffff'); break;
    case 'skyline': L('wi', TEXT.whatif, [0, 15, -14], 6.5, 2164, '#241726', '#ffd166'); break;
    case 'hourglass':
      for (let i = 0; i < 4; i++) { const f0 = 2600 + i * 22; if (f >= f0) { const t = (f - f0) / 40; if (t < 1.4) out.push(FX('pg' + i + q(t, 2), paperPage(bnDigits(2026 + i)), [1.0 - t * 1.6, 2.0 + Math.sin(t * 3) * 0.3 - t * 0.2, -3.2 + t * 2.0], 0.32, { roll: q(t * 2.5 * (i % 2 ? 1 : -1), 2), order: 5 })); } }
      break;
    case 'gate':
      if (f >= 2726 && f < 2790) out.push(FX('q2' + pop(f, 2726), bubble('?', pop(f, 2726)), [0.75, 2.4, -1.3], 0.55, { order: 7 }));
      L('mask', TEXT.mask, [0.2, 1.6, -1.4], 0.5, 2838, '#2f8f83', '#ffffff');
      break;
    case 'park': { const p = joggerAt(f); if (f >= 3036) out.push(FX('xp' + pop(f, 3036), cross(pop(f, 3036) * 0.6), [p[0] + 0.75, 1.0, p[2] + 0.3], 0.5, { order: 7 })); L('walk', TEXT.walkNo, [p[0], 2.6, p[2] + 0.3], 0.62, 3010, '#e23b30', '#ffffff'); break; }
    case 'window2': L('wc', TEXT.winClose, [0.2, 1.94, -2.5], 0.5, 3093, '#2f8f83', '#ffffff'); break;
    case 'burn':
      if (W_burn(f) > 0.02) smokeCard('bs', [-0.6, 0.3, -6.3], 0.9 * W_burn(f), 3252, 26, '#8a847c');
      if (f >= 3292) out.push(FX('xb' + pop(f, 3292), cross(pop(f, 3292) * 0.6), [-0.6, 0.9, -6.1], 0.55, { order: 7 }));
      L('nb', TEXT.noBurn, [-0.5, 1.2, -6.0], 0.6, 3294, '#e23b30', '#ffffff');
      break;
    case 'final': if (f >= 3552) { const k = pop(f, 3552), d = q(smooth(ramp(f, 3560, 3600)), 2); out.push(FX('lg' + k + d, lungsIcon(d, k), [0.5, 1.6, -2.05], 0.42, { order: 7 })); } break;
  }
  return out;
};
const W_burn = (f) => f < 3250 ? 0 : f < 3300 ? smooth(ramp(f, 3250, 3270)) : 1 - smooth(ramp(f, 3300, 3330));
