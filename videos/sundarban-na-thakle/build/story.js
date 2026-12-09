// "কী হবে যদি সুন্দরবন না থাকে?" — JR 3D short. Timed to voice.wav (115.63 s, user upload) + a 3.2 s outro for the follow card.
// Phrase/word times: work/words.json (pause-based alignment). Every visual reaction lands 0-3 frames before its word.
import { M as E, camFromKeys, idle, blinkAt, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
import { tiger, deer, croc, crab, mudskipper, wave, cyclone, sapling, commentIcon, candle } from './animals.js';
export const FPS = 30, TOTAL = 3564, DECK = 0;
export const LANG = 'bn';
export const TEXT = {
  calMonth: 'নভেম্বর', calYear: '২০০৭', calDay: '১৫', sidr: 'ঘূর্ণিঝড় সিডর', wind: 'ঘণ্টায় ২০০+ কিমি', signal: 'মহাবিপদ সংকেত',
  officeSign: 'আবহাওয়া অফিস', dhaka: 'ঢাকা', sundarban: 'সুন্দরবন', bay: 'বঙ্গোপসাগর', landfall: 'সুন্দরবনের ওপর দিয়ে',
  shelter: 'ঘূর্ণিঝড় আশ্রয়কেন্দ্র', boardTitle: 'সিডরে মৃত্যু', boardSub: 'সরকারি হিসাবে', forestOffice: 'বন অফিস', noCut: 'গাছ কাটা নিষেধ',
  envSci: 'পরিবেশবিদ', bigger: 'আরও অনেক বড় হতো', manyTrees: 'লাখ লাখ গাছ', pneu: 'শ্বাসমূল', roots: 'শিকড়', branches: 'ঘন ডাল', net: 'জালের দেয়াল',
  m100: '১০০ মিটার বন', before: 'বনের আগে', after: 'বনের পরে', twoThirds: 'ঢেউ ২/৩ পর্যন্ত ছোট', labSign: 'ঢেউ গবেষণাগার',
  perKm: 'প্রতি কিমি বনে', surgeDrop: 'পানি নামে ৫-৫০ সেমি', chalk1: 'সুন্দরবন', chalk2: 'ম্যানগ্রোভ বন', area: '≈ ৬,০০০ বর্গকিমি', biggest: 'পৃথিবীর সবচেয়ে বড় ম্যানগ্রোভ বন',
  bdShare: 'বড় অংশ বাংলাদেশে', khulna: 'খুলনা', bagerhat: 'বাগেরহাট', satkhira: 'সাতক্ষীরা', house: 'ঘর', paddy: 'ধানক্ষেত', pond: 'পুকুর', salt: 'লোনা পানি',
  tiger: 'বাঘ: ১২৫টা (২০২৪)', deer: 'হরিণ', croc: 'কুমির', comment: 'কমেন্টে লেখো', aila: 'আইলা · ২০০৯', amphan: 'আম্পান · ২০২০', remal: 'রিমাল · ২০২৪',
  firstHit: 'প্রথম আঘাত: সুন্দরবন', launchName: 'পর্যটক লঞ্চ', afterSidr: 'সিডরের পর', fewYears: 'কয়েক বছর পর', green: 'আবার সবুজ',
};
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'dawn', set: 'dawn', a: 0, b: 151, light: 'dawn' },
  { id: 'village', set: 'village', a: 152, b: 412, light: 'stormNight' },
  { id: 'office', set: 'office', a: 413, b: 526, light: 'office' },
  { id: 'shelter', set: 'shelter', a: 527, b: 683, light: 'greyMorning' },
  { id: 'station', set: 'station', a: 684, b: 915, light: 'day' },
  { id: 'edge', set: 'edge', a: 916, b: 1086, light: 'stormGrey' },
  { id: 'roots', set: 'roots', a: 1087, b: 1326, light: 'lowTide' },
  { id: 'lab', set: 'lab', a: 1327, b: 1558, light: 'lab' },
  { id: 'gauge', set: 'gauge', a: 1559, b: 1724, light: 'dusk' },
  { id: 'class', set: 'class', a: 1725, b: 1993, light: 'classDay' },
  { id: 'nocoast', set: 'nocoast', a: 1994, b: 2375, light: 'golden' },
  { id: 'creek', set: 'creek', a: 2376, b: 2643, light: 'afternoon' },
  { id: 'launch', set: 'launch', a: 2644, b: 2773, light: 'sunny' },
  { id: 'storms', set: 'storms', a: 2774, b: 3005, light: 'stormNight2' },
  { id: 'regrow', set: 'regrow', a: 3006, b: 3233, light: 'morning' },
  { id: 'sunset', set: 'sunset', a: 3234, b: 3563, light: 'sunset' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const smooth = E.smooth;

// ---------- lights ----------
const base = { waterDeep: '#3d6f78', waterShal: '#7aa8a0', glint: '#e8f2e0', vig: 0.2 };
export const LIGHTS = {
  dawn: { ...base, cloud: '#f4dcd0', az: 70, el: 9, sky: '#f2c8b0', ground: '#5a4a40', hemi: 1.15, sun: '#ffc890', sunI: 2.2, fog: '#e8c0a8', fogNear: 40, fogFar: 260, skyTop: '#6a80b8', skyHor: '#ffc8a0', sunDisc: '#fff0c8', sunSize: 0.005, sat: 1.1, waterDeep: '#3a5a7a', waterShal: '#7a90a8', glint: '#ffe0c8', vig: 0.24, shadowExt: 16 },
  stormNight: { ...base, cloud: '#3a4260', az: -40, el: 40, sky: '#6a7a9a', ground: '#2a2a30', hemi: 1.05, sun: '#9fb4d8', sunI: 1.3, fog: '#1d2238', fogNear: 14, fogFar: 70, skyTop: '#0b0f22', skyHor: '#2a3354', sat: 0.95, gain: '#dfe8ff', waterDeep: '#1f2f40', waterShal: '#3f5a6a', glint: '#9fb8d0', vig: 0.4, shadowExt: 10 },
  office: { ...base, cloud: '#3a4260', az: 120, el: 60, sky: '#cfe0ff', ground: '#4a5060', hemi: 1.35, sun: '#eaf2ff', sunI: 1.2, fog: '#1a2440', fogNear: 30, fogFar: 120, skyTop: '#0e1430', skyHor: '#26365e', sat: 1.04, gain: '#eef4ff', vig: 0.3, shadowExt: 6 },
  greyMorning: { ...base, cloud: '#c8ccd2', az: 150, el: 35, sky: '#c8ccd2', ground: '#6a645a', hemi: 1.3, sun: '#f0ece4', sunI: 1.2, fog: '#c4c8cc', fogNear: 20, fogFar: 120, skyTop: '#8a96a6', skyHor: '#d0d4d8', sat: 0.9, vig: 0.28, waterDeep: '#5a6a70', waterShal: '#8a9aa0', shadowExt: 10 },
  day: { ...base, az: 140, el: 52, sky: '#c4d6f2', ground: '#8a8262', hemi: 1.15, sun: '#fff1dc', sunI: 2.4, fog: '#cadcf0', fogNear: 50, fogFar: 300, skyTop: '#3f80d4', skyHor: '#c3daf2', sat: 1.1, waterDeep: '#4a7a7a', waterShal: '#8ab8a8', shadowExt: 12 },
  stormGrey: { ...base, cloud: '#7a8490', az: 200, el: 30, sky: '#9aa4b2', ground: '#4a4a44', hemi: 1.2, sun: '#d8dce4', sunI: 1.1, fog: '#7a8490', fogNear: 30, fogFar: 170, skyTop: '#3a4454', skyHor: '#8a94a2', sat: 0.95, vig: 0.34, waterDeep: '#2f5a70', waterShal: '#6a9ab0', glint: '#d8e4ea', shadowExt: 14 },
  lowTide: { ...base, az: 120, el: 45, sky: '#d0e2f0', ground: '#6a5a48', hemi: 1.2, sun: '#fff0d8', sunI: 2.2, fog: '#b8ccb0', fogNear: 25, fogFar: 130, skyTop: '#4a88d0', skyHor: '#d8e8e0', sat: 1.08, waterDeep: '#5a6a5a', waterShal: '#9aa890', shadowExt: 6 },
  lab: { ...base, az: 120, el: 55, sky: '#eef4fa', ground: '#8a8a8a', hemi: 1.45, sun: '#ffffff', sunI: 1.4, fog: '#d8e2ee', fogNear: 40, fogFar: 200, skyTop: '#5a8fd0', skyHor: '#d8e6f2', sat: 1.04, waterDeep: '#2f7fa8', waterShal: '#7fc8e0', shadowExt: 6 },
  dusk: { ...base, cloud: '#e8c0c8', az: 250, el: 7, sky: '#9a88c0', ground: '#4a3a40', hemi: 1.1, sun: '#ffa060', sunI: 2.1, fog: '#c99088', fogNear: 30, fogFar: 200, skyTop: '#3b3f7a', skyHor: '#ff9e6e', sunDisc: '#ffe0b0', sunSize: 0.004, sat: 1.12, waterDeep: '#4a4a7a', waterShal: '#e89a7a', glint: '#ffe8c8', vig: 0.26, shadowExt: 8 },
  classDay: { ...base, az: 60, el: 40, sky: '#fff0d8', ground: '#7a6a52', hemi: 1.4, sun: '#fff0d8', sunI: 1.7, fog: '#e8e0d0', fogNear: 40, fogFar: 200, skyTop: '#5a8fd0', skyHor: '#e8f0f8', sat: 1.06, shadowExt: 7 },
  golden: { ...base, cloud: '#f0c8a8', az: 230, el: 14, sky: '#e8b088', ground: '#5a4030', hemi: 1.05, sun: '#ffb060', sunI: 2.5, fog: '#d8a080', fogNear: 30, fogFar: 220, skyTop: '#5a5a8a', skyHor: '#ffb880', sunDisc: '#ffe0a0', sunSize: 0.004, sat: 1.12, waterDeep: '#3a5a6a', waterShal: '#c8906a', glint: '#ffe0b0', vig: 0.32, shadowExt: 18 },
  afternoon: { ...base, az: 230, el: 32, sky: '#d0dcf0', ground: '#7a6a52', hemi: 1.2, sun: '#ffe6c0', sunI: 2.3, fog: '#c8d4c0', fogNear: 30, fogFar: 200, skyTop: '#4f88d0', skyHor: '#e8e4d0', sat: 1.1, waterDeep: '#4a6a5a', waterShal: '#8aa888', shadowExt: 10 },
  sunny: { ...base, az: 140, el: 55, sky: '#c4d6f2', ground: '#8a8262', hemi: 1.15, sun: '#fff4e0', sunI: 2.5, fog: '#cadcf0', fogNear: 50, fogFar: 320, skyTop: '#3a7ad8', skyHor: '#c8e0f4', sat: 1.14, waterDeep: '#3a7a8a', waterShal: '#7ab8b8', shadowExt: 10 },
  stormNight2: { ...base, cloud: '#3a4260', az: -40, el: 40, sky: '#6a7a9a', ground: '#2a2a30', hemi: 1.05, sun: '#9fb4d8', sunI: 1.3, fog: '#1d2238', fogNear: 20, fogFar: 110, skyTop: '#0b0f22', skyHor: '#2a3354', sat: 0.95, gain: '#dfe8ff', waterDeep: '#1f2f40', waterShal: '#3f5a6a', glint: '#9fb8d0', vig: 0.4, shadowExt: 16 },
  stormDusk: { ...base, cloud: '#a88a9a', az: 240, el: 8, sky: '#a88a9a', ground: '#4a3a40', hemi: 1.05, sun: '#ff9a60', sunI: 1.9, fog: '#8a6a70', fogNear: 20, fogFar: 140, skyTop: '#3a3060', skyHor: '#e8806a', sunDisc: '#ffd0a0', sunSize: 0.004, sat: 1.05, waterDeep: '#3a3a5a', waterShal: '#a8706a', vig: 0.34, shadowExt: 16 },
  stormRain: { ...base, cloud: '#6a7482', az: 200, el: 30, sky: '#8a94a2', ground: '#3a3a36', hemi: 1.15, sun: '#c8ccd4', sunI: 1.0, fog: '#5a6470', fogNear: 14, fogFar: 90, skyTop: '#2a3240', skyHor: '#6a7482', sat: 0.88, vig: 0.36, waterDeep: '#2a3a4a', waterShal: '#4a6070', shadowExt: 16 },
  morning: { ...base, az: 40, el: 22, sky: '#ffe8c8', ground: '#7a6a52', hemi: 1.3, sun: '#ffd8a0', sunI: 2.2, fog: '#e8dcc0', fogNear: 40, fogFar: 220, skyTop: '#7ab0e8', skyHor: '#ffe2b0', sat: 1.1, gain: '#fff6e8', shadowExt: 14 },
  sunset: { ...base, cloud: '#f0c0a8', az: 260, el: 6, sky: '#e8a888', ground: '#4a3a38', hemi: 1.05, sun: '#ff9a50', sunI: 2.4, fog: '#e0a088', fogNear: 40, fogFar: 260, skyTop: '#4a4a8a', skyHor: '#ff9a60', sunDisc: '#ffe0a0', sunSize: 0.006, sat: 1.14, waterDeep: '#4a4a7a', waterShal: '#c8826a', glint: '#f0b898', vig: 0.28, shadowExt: 10 },
};
export const lightFor = (S, f) => {
  if (S.id === 'storms') { const k = f < 2833 ? 'stormNight2' : f < 2865 ? 'stormDusk' : 'stormRain'; return { ...LIGHTS[k] }; }
  return { ...LIGHTS[S.light] };
};

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const CAMS = {
  dawn: [P([0, 1.4, 2.2], [0.3, 2.2, -16], 46, 0), P([0.1, 2.0, 1.4], [0.5, 1.9, -14], 46, 75), P([0.2, 2.8, 1.0], [0.7, 1.0, -12], 48, 151)],
  village: [P([0.2, 1.6, 4.4], [0, 0.55, -4], 50, 152), P([-2.05, 1.65, -1.3], [-2.34, 1.6, -3.14], 36, 222), P([-2.06, 1.64, -1.4], [-2.34, 1.6, -3.14], 35, 246),
            P([0.6, 1.8, 5.0], [0.6, 0.35, -4], 52, 268, { ease: 'easeOut' }), P([0.6, 1.75, 4.3], [0.6, 0.4, -4], 50, 412)],
  office: [P([0.1, 2.6, 1.3], [0.1, 0.95, -2.3], 50, 413), P([-0.2, 2.25, 0.5], [-0.3, 0.9, -1.7], 44, 526)],
  shelter: [P([0.6, 1.6, 5.2], [0.4, 0.2, -6], 54, 527), P([-1.4, 1.75, 2.0], [-2.4, 1.75, -2.6], 40, 600), P([-1.6, 1.75, 1.2], [-2.4, 1.75, -2.6], 38, 683)],
  station: [P([0.8, 1.7, 4.6], [0, 0.6, -5], 50, 684), P([0.7, 1.65, 3.2], [0.5, 0.85, -2], 46, 800), P([0.8, 1.6, 2.8], [0.6, 0.95, -2], 44, 915)],
  edge: [P([-6.5, 3.2, 7], [1.5, 1.2, -3], 50, 916), P([-4.5, 2.6, 5.5], [1.8, 1.2, -2], 48, 1000), P([-4.0, 2.5, 5.0], [2.2, 1.4, -2], 46, 1086, { roll: 2 })],
  roots: [P([0.1, 0.5, 0.9], [0.0, 0.3, -2.0], 42, 1087), P([0.3, 0.6, 0.6], [0.9, 0.7, -2.4], 40, 1170), P([0.4, 0.9, 0.9], [0.7, 3.0, -2.8], 46, 1205), P([0.2, 3.2, 7.5], [0.2, 2.0, -9], 50, 1270), P([0.2, 3.3, 7.2], [0.2, 2.1, -9], 49, 1326)],
  lab: [P([0, 1.9, 3.2], [0, 1.25, -2.6], 50, 1327), P([0.1, 1.75, 2.3], [0.1, 1.35, -2.8], 46, 1460), P([0.2, 1.8, 2.5], [0.1, 1.5, -3.0], 47, 1558)],
  gauge: [P([1.6, 1.8, 4.4], [-0.9, 1.25, -0.6], 48, 1559), P([1.2, 1.5, 3.4], [-0.7, 1.0, -0.7], 44, 1724)],
  class: [P([0.2, 1.6, 2.6], [0.2, 1.6, -4], 50, 1725), P([0.6, 1.75, -0.6], [0.6, 1.75, -4], 46, 1800), P([0.4, 1.7, 1.0], [0.3, 1.6, -4], 50, 1993)],
  nocoast: [P([0, 5.0, 9], [0, 1.0, -14], 50, 1994), P([0.3, 3.6, 7.0], [0.3, 1.2, -12], 52, 2070), P([0.3, 2.2, 4.6], [0.3, 1.5, -8], 56, 2125), P([0.3, 2.1, 4.0], [0.3, 1.4, -8], 54, 2215), P([0.3, 2.1, 4.0], [0.3, 1.4, -8], 54, 2227),
            P([0.3, 4.4, -4.6], [-0.4, 0.5, 6], 54, 2228), P([0.2, 4.6, -5.0], [-0.4, 0.5, 6], 52, 2375)],
  creek: [P([0.0, 1.7, 4.6], [-2.6, 1.1, -4], 44, 2376), P([0.6, 1.7, 4.4], [-1.2, 1.1, -4.5], 46, 2470), P([1.0, 1.8, 4.6], [2.6, 0.9, -5], 46, 2510), P([0.6, 2.4, 5.6], [0.6, 1.2, -6], 50, 2643)],
  launch: [P([1.8, 2.1, 5.4], [1.8, 1.05, -2.6], 48, 2644), P([1.8, 2.2, 4.6], [1.8, 1.15, -2.6], 44, 2773)],
  storms: [P([0, 2.6, 9], [0, 3.0, -10], 50, 2774), P([0.5, 2.4, 7.5], [0.3, 3.0, -10], 48, 2860), P([0.0, 2.2, 6.4], [0, 2.8, -10], 46, 3005, { roll: -2 })],
  regrow: [P([0, 2.2, 6], [0, 2.0, -10], 48, 3006), P([0.2, 2.8, 5.0], [0, 2.6, -11], 48, 3110), P([0.0, 3.6, 4.2], [0, 3.2, -12], 50, 3233)],
  sunset: [P([0.3, 1.3, 2.8], [0.3, 0.9, -1.6], 46, 3234), P([0.3, 1.2, 2.2], [0.4, 0.8, -1.7], 42, 3300), P([0.3, 1.18, 2.0], [0.4, 0.78, -1.7], 41, 3399), P([0.2, 4.2, 2.6], [0, 2.4, -26], 50, 3400), P([0.2, 4.8, 2.0], [0, 2.4, -26], 48, 3563)],
};
const KICKS = [{ f: 1001, a: 0.03 }, { f: 2120, a: 0.03 }, { f: 2790, a: 0.03 }];
const CUTS = SHOTS.slice(1).map((s) => s.a);
export const camAt = (f) => {
  const S = shotAt(f), c = camFromKeys(CAMS[S.id], f, { kicks: KICKS });
  c.flash = 0;
  for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 5) c.flash = Math.max(c.flash, 0.3 * (1 - d / 5)); }
  { const d = f - 84; if (d >= 0 && d < 8) c.flash = Math.max(c.flash, 0.8 * (1 - d / 8)); }            // the forest vanishes
  for (const k of [2790, 2803]) { const d = f - k; if (d >= 0 && d < 4) c.flash = Math.max(c.flash, 0.55 * (1 - d / 4)); } // lightning
  if (S.id === 'village' && f >= 160 && f < 166) c.flash = Math.max(c.flash, 0.4);
  { const d = f - 3400; if (d >= 0 && d < 5) c.flash = Math.max(c.flash, 0.3 * (1 - d / 5)); }
  { const d = f - 2228; if (d >= 0 && d < 5) c.flash = Math.max(c.flash, 0.3 * (1 - d / 5)); } // cut to the village
  const SA = { dawn: [0, 0, -10], village: [0, 0, -4], office: [0, 0.9, -1.9], shelter: [0, 0, -3], station: [0, 0, -3], edge: [2, 0, -2], roots: [0.6, 0, -2.6], lab: [0, 0.8, -2.4], gauge: [-0.5, 0, -1],
    class: [0, 0, -2.5], nocoast: [0, 0, -3], creek: [0.6, 0, -4.5], launch: [1.8, 0.9, -2.6], storms: [0, 0, -8], regrow: [0, 0, -8], sunset: [0.3, 0, -1.6] };
  c.shadowAt = SA[S.id];
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f), L = C.look;
  switch (S.id) {
    case 'village': return f > 200 && f < 260 ? { focus: dist(C.pos, [-2.34, 1.6, -3.14]), cinf: 10 } : { focus: dist(C.pos, [0.6, 1.6, -2.2]), cinf: 6 };
    case 'office': return { focus: dist(C.pos, [0, 0.9, -1.9]), cinf: 6 };
    case 'shelter': return f > 580 ? { focus: dist(C.pos, [-2.4, 1.75, -2.6]), cinf: 9 } : { focus: 10, cinf: 0 };
    case 'station': return { focus: dist(C.pos, [0.6, 1.6, -1.4]), cinf: 8 };
    case 'roots': return f < 1220 ? { focus: dist(C.pos, L), cinf: 10 } : { focus: 10, cinf: 0 };
    case 'lab': return { focus: dist(C.pos, [0, 1.2, -2.4]), cinf: 7 };
    case 'gauge': return { focus: dist(C.pos, [-0.4, 1.0, -0.8]), cinf: 9 };
    case 'class': return { focus: dist(C.pos, f < 1830 ? [0.6, 1.75, -4.06] : [-0.2, 1.6, -3.2]), cinf: 7 };
    case 'launch': return { focus: dist(C.pos, [1.8, 2.2, -2.4]), cinf: 7 };
    case 'sunset': return f < 3400 ? { focus: dist(C.pos, [0.5, 0.8, -1.5]), cinf: 10 } : { focus: 10, cinf: 0 };
  }
  return { focus: 10, cinf: 0 };
};

// ---------- world state ----------
const LON = (lo) => (lo - 87.6) / (93.0 - 87.6) - 0.5, LAT = (la) => (26.9 - la) / (26.9 - 20.3) - 0.5;
export const worldAt = (f) => {
  const cy = smooth(ramp(f, 418, 494));
  return {
    vanish: E.easeIn(ramp(f, 80, 100)),
    cyc: { x: lerp(LON(90.3), LON(89.5), cy) * 2.4, z: lerp(LAT(20.55), LAT(21.95), cy) * 2.0 - 1.9, rot: -f * 0.12, s: 0.55 + 0.1 * Math.sin(f * 0.1) },
    count: Math.round(3400 * smooth(ramp(f, 537, 590))),
    barB: lerp(1.4, 0.47, E.easeOut(ramp(f, 1467, 1505))),
    gaugeY: lerp(0.62, 0.3, smooth(ramp(f, 1600, 1690))),
    mapHi: f >= 1750,
    ncVanish: E.easeIn(ramp(f, 2032, 2056)),
    crest: ramp(f, 2072, 2150), flood: smooth(ramp(f, 2280, 2345)),
    creekVanish: E.easeIn(ramp(f, 2559, 2600)),
    launchBob: Math.sin(f * 0.07) * 0.05,
    stormBend: f >= 2774 ? 0.2 + 0.09 * Math.sin(f * 0.37) + 0.05 * Math.sin(f * 0.91) : 0,
    regrow: smooth(ramp(f, 3115, 3195)),
  };
};

// ---------- actors ----------
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: blinkAt(f, seed), bob: q(id.bob, 3), tilt: q(id.tilt, 1), headTilt: q(id.headTilt, 1), ...o };
  if (o.headTilt === undefined) opts.headTilt = q(id.headTilt, 1);
  const s = (CAST[who].scale || 1) * (extra.s || 1);
  return { key: who + JSON.stringify(opts), draw: (p) => T.romanFront(p, CAST[who].O, opts), x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  const lk = S.id === 'storms' ? 'stormNight2' : S.light;
  const tint = { stormNight: '#c8d4f0', stormNight2: '#c8d4f0', office: '#e8f0ff', greyMorning: '#eceae6', dawn: '#ffe8dc', dusk: '#ffe2d0', golden: '#ffe0c8', sunset: '#ffd8c0', morning: '#fff4e6' }[lk] || '#ffffff';
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, { tint, ...extra }, f, seed));
  switch (S.id) {
    case 'village': {
      const fear = f >= 254;
      add('karim', { expr: fear ? 'shock' : 'nervous', L: 'hang', R: f >= 330 ? 'up' : 'hang', look: -0.4 }, [1.2, 0, -2.0], 3);
      add('rahima', { expr: fear ? 'pained' : 'nervous', L: 'cheek', R: 'hang', look: 0.3 }, [0.15, 0, -2.6], 5);
      add('rafi', { expr: fear ? 'shock' : 'nervous', L: 'hang', R: 'hang', look: 0.2 }, [2.05, 0, -2.5], 7);
      break; }
    case 'office': {
      add('sumon', { expr: f < 470 ? 'stern' : 'shock', L: 'hang', R: f >= 425 ? 'point' : 'hang', look: -0.4 }, [0.75, 0, -3.45], 9);
      break; }
    case 'shelter': {
      add('rahima', { expr: 'pained', L: 'cheek', R: 'hang', look: -0.2 }, [0.55, 0, -1.25], 5);
      add('karim', { expr: 'pained', L: 'hang', R: 'hang', look: -0.3 }, [1.75, 0, -1.05], 3);
      add('rafi', { expr: 'nervous', L: 'hang', R: 'hang', look: -0.3 }, [2.75, 0, -1.3], 7);
      break; }
    case 'station': {
      const pt = f >= 737 && f < 870;
      add('sharmin', { expr: f < 800 ? 'neutral' : f < 880 ? 'stern' : 'smile', L: 'hip', R: pt ? 'point' : f >= 884 ? 'cheek' : 'hang', look: pt ? 0.5 : 0 }, [0.6, 0, -1.45], 11);
      add('karim', { expr: 'neutral', L: 'hang', R: 'hang', look: -0.4 }, [3.2, 0.5, -3.6], 3, { ground: 0.5, blob: false, s: 0.95 });
      break; }
    case 'gauge': {
      add('karim', { expr: f < 1640 ? 'neutral' : 'grin', L: 'hang', R: f >= 1649 ? 'point' : 'hang', look: 0.5 }, [-1.95, 0.75, 1.4], 3, { ground: 0.75 });
      break; }
    case 'lab': {
      add('rakib', { expr: f < 1490 ? 'neutral' : 'grin', L: 'hang', R: f >= 1366 && f < 1500 ? 'point' : f >= 1500 ? 'thumb' : 'hang', look: -0.5 }, [1.3, 0, -1.1], 13);
      break; }
    case 'class': {
      add('mita', { expr: f < 1880 ? 'smile' : 'grin', L: 'hang', R: f >= 1745 ? 'point' : 'hang', look: 0.5 }, [-0.65, 0.35, -3.3], 15, { ground: 0.35 });
      break; }
    case 'launch': {
      const b = q(worldAt(f).launchBob + 0.88, 3);
      add('dad', { expr: 'grin', L: f >= 2646 ? 'wave' : 'hang', R: 'hang', wv: q(Math.sin(f * 0.35), 1) }, [1.0, b, -2.5], 21, { ground: b, blob: false });
      add('mom', { expr: 'smile', L: 'hang', R: f >= 2666 ? 'point' : 'hang', look: 0.3 }, [1.9, b, -2.5], 23, { ground: b, blob: false });
      add('rafi', { expr: 'laugh', L: 'wave', R: 'up', wv: q(Math.sin(f * 0.4), 1) }, [2.7, b, -2.3], 7, { ground: b, blob: false });
      break; }
    case 'sunset': {
      const plant = f < 3300;
      add('nusrat', { expr: f < 3300 ? 'smile' : f < 3420 ? 'neutral' : 'stern', L: 'hang', R: plant ? 'reach' : 'hang', lift: plant ? q(-0.7 + 0.1 * Math.sin(f * 0.15), 2) : 0, look: f >= 3300 ? 0 : 0.4 }, [0.45, 0, -1.45], 25);
      add('karim', { expr: f < 3330 ? 'smile' : 'neutral', L: 'hip', R: f >= 3304 && f < 3380 ? 'point' : 'hang', look: 0.4 }, [-0.1, 0, -1.7], 3);
      break; }
  }
  return out;
};

// ---------- labels and effects (2D cards) ----------
const FX = (key, draw, pos, s, extra = {}) => ({ key, draw, x: pos[0], y: pos[1], z: pos[2], s, blob: false, shadow: false, order: 6, ...extra });
const FXc = (key, draw, pos, s, extra = {}) => FX(key, draw, [pos[0], pos[1] - 1.07 * s, pos[2]], s, extra); // pos = visual centre
const label = (txt, bg = '#fbf5e6', fg = '#241726', k = 1) => (p) => {
  const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  let size = 92; g.font = `800 ${size}px BnSans`; while (g.measureText(txt).width > 480 && size > 30) { size -= 4; g.font = `800 ${size}px BnSans`; }
  const w = Math.min(570, g.measureText(txt).width + 60), h = size * 1.45;
  g.fillStyle = '#241726'; g.beginPath(); g.roundRect(-w / 2 - 7, -h / 2 - 7, w + 14, h + 14, 26); g.fill();
  g.fillStyle = bg; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 20); g.fill();
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, size * 0.08); g.restore();
};
const pop = (f, f0) => q(E.back(ramp(f, f0, f0 + 9)), 2);
const bubble = (txt, k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  g.fillStyle = '#241726'; g.beginPath(); g.arc(0, 0, 150, 0, 7); g.fill(); g.beginPath(); g.moveTo(-40, 120); g.lineTo(-90, 230); g.lineTo(30, 130); g.fill();
  g.fillStyle = '#ffffff'; g.beginPath(); g.arc(0, 0, 132, 0, 7); g.fill();
  g.fillStyle = '#241726'; g.font = '800 200px BnSans'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 18); g.restore(); };
const art = (fn, o, k = 1, flip = false, dy = 0) => (p) => { const g = p.g; g.save(); g.translate(300, 500 + dy); g.scale(flip ? -k : k, k); fn(g, o); g.restore(); };
const rain = (t, n = 140, seed = 5, col = 'rgba(220,235,255,.75)') => (p) => { const g = p.g; let s = seed; const rnd = () => ((s = (s * 16807) % 2147483647) / 2147483647);
  g.strokeStyle = col; g.lineWidth = 3; g.lineCap = 'round'; for (let i = 0; i < n; i++) { const x = rnd() * 700 - 50, y0 = rnd() * 1000, y = (y0 + t * 1000) % 1000; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 18, y + 48); g.stroke(); } };
const ringFx = (k = 1, c = '#f2c14e') => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k); for (const [w, cc] of [[34, '#241726'], [18, c]]) { g.strokeStyle = cc; g.lineWidth = w; g.beginPath(); g.arc(0, 0, 220, 0, 7); g.stroke(); } g.restore(); };

export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  const Lb = (key, txt, pos, s0, f0, bg, fg, f1 = 1e9) => { if (f >= f1 || f < f0) return; const k = pop(f, f0), s = s0 * 1.5; if (k > 0.02) out.push(FXc(key + k, label(txt, bg, fg, k), pos, s)); };
  const rainAt = (pos, s, speed = 0.09, n = 140, col) => { const t = q((f * speed) % 1, 2); out.push(FX('rain' + t + n, rain(t, n, 5, col), pos, s, { order: 9 })); };
  switch (S.id) {
    case 'dawn': {
      const v = worldAt(f).vanish;
      out.push(FX('deer' + (v > 0.5 ? 'L' : 'G'), art(deer, { head: v > 0.5 ? 0 : 0.8 }, 0.9, false, 286), [0.9, 0.05, -7.2], 1.3, { order: 4, blob: true, ground: 0.05, shadow: true }));
      if (f >= 98) out.push(FXc('qd' + pop(f, 98), bubble('?', pop(f, 98)), [1.9, 2.6, -7.2], 0.7, { order: 7 }));
      break; }
    case 'village': {
      rainAt([0.4, 1.9, 1.2], 1.9, 0.11, 160);
      Lb('wind', TEXT.wind, [0.6, 3.0, -3.2], 0.8, 268, '#fbf5e6', '#241726');
      Lb('sidr', TEXT.sidr, [0.6, 4.0, -3.4], 0.9, 355, '#c0392b', '#ffffff');
      break; }
    case 'office': {
      Lb('land', TEXT.landfall, [-0.3, 1.25, -1.05], 0.38, 451, '#2f6a3a', '#ffffff');
      break; }
    case 'shelter': {
      [0.6, 1.1, 1.6, 2.1, 2.6].forEach((x, i) => { const t = q(((f + i * 7) / 9) % 1, 1); out.push(FX('cd' + i + t, art(candle, { t }, 1, false, 403), [x, 0.5, -2.0], 0.16, { order: 5 })); });
      Lb('terr', TEXT.boardSub, [-2.4, 2.62, -2.5], 0.32, 600, '#fbf5e6', '#241726');
      break; }
    case 'station': {
      Lb('env', TEXT.envSci, [0.6, 2.4, -1.4], 0.3, 693, '#2f6a3a', '#ffffff', 800);
      Lb('big', TEXT.bigger, [0.3, 3.1, -2.4], 0.7, 804, '#c0392b', '#ffffff', 884);
      if (f >= 884) out.push(FXc('qk' + pop(f, 884), bubble('?', pop(f, 884)), [1.25, 2.35, -1.3], 0.38, { order: 7 }));
      break; }
    case 'edge': {
      rainAt([-0.5, 2.2, 4.5], 2.4, 0.12, 120);
      const go = ramp(f, 918, 1001), hit = ramp(f, 1001, 1040), t = q((f / 14) % 1, 2);
      if (f < 1050) { const x = lerp(-11, 0.4, smooth(go)) + hit * 1.6, h = q(lerp(1, 0.28, E.easeOut(hit)), 2); out.push(FX('wv' + t + h, art(wave, { t, h }, 0.8, false, 315), [x, -0.1, -0.6], 2.6, { order: 5, alpha: 1 - ramp(f, 1030, 1050) })); }
      if (f >= 1001 && f < 1030) { const tt = q(ramp(f, 1001, 1030), 2); out.push(FX('spl' + tt, (p) => { p.g.translate(150, 650); T.fxSplash(p, tt); }, [1.6, 0, -0.4], 2.4)); }
      Lb('trees', TEXT.manyTrees, [2.4, 3.4, -2.2], 0.8, 1028, '#2f6a3a', '#ffffff');
      break; }
    case 'roots': {
      [[-0.35, -0.55, 0], [0.75, -1.0, 0.4], [-1.1, -1.6, 0.7]].forEach(([x, z, ph], i) => { const t = q(((f / 24) + ph) % 1, 1); out.push(FX('cr' + i + t, art(crab, { t }, 0.9, i === 1, 425), [x, 0.0, z], 0.16, { order: 5 })); });
      out.push(FX('ms', art(mudskipper, {}, 1, false, 429), [0.25, -0.02, -1.25], 0.16, { order: 5 }));
      Lb('pn', TEXT.pneu, [-0.3, 0.72, -1.8], 0.2, 1128, '#fbf5e6', '#241726', 1229);
      Lb('rt', TEXT.roots, [1.45, 1.25, -2.3], 0.24, 1174, '#fbf5e6', '#241726', 1229);
      Lb('br', TEXT.branches, [1.3, 3.3, -2.6], 0.34, 1194, '#fbf5e6', '#241726', 1229);
      Lb('net', TEXT.net, [0.2, 4.4, -3.5], 1.0, 1270, '#2f6a3a', '#ffffff');
      break; }
    case 'lab': {
      const t = q((f / 12) % 1, 2), ph = ((f - 1340) / 120) % 1, x = lerp(-1.8, 1.8, ph), h = x < -0.35 ? 1 : x < 0.35 ? lerp(1, 0.33, (x + 0.35) / 0.7) : 0.33;
      if (f >= 1340) out.push(FX('tw' + t + q(h, 2) + q(x, 2), art(wave, { t, h }, 0.8, false, 315), [x, 0.86, -2.35], 0.18, { order: 5 }));
      Lb('bf', TEXT.before, [-0.9, 2.6, -3.35], 0.32, 1434, '#c0392b', '#ffffff');
      Lb('af', TEXT.after, [0.9, 2.6, -3.35], 0.32, 1440, '#3fa060', '#ffffff');
      Lb('tt', TEXT.twoThirds, [0.0, 2.95, -2.9], 0.45, 1496, '#2f6a3a', '#ffffff');
      break; }
    case 'gauge': {
      Lb('pk', TEXT.perKm, [-1.3, 2.25, -0.9], 0.4, 1579, '#2f6a3a', '#ffffff');
      Lb('sd', TEXT.surgeDrop, [-1.3, 1.75, -0.9], 0.45, 1649, '#c0392b', '#ffffff');
      break; }
    case 'class': {
      Lb('ar', TEXT.area, [1.75, 2.45, -3.6], 0.42, 1786, '#c0392b', '#ffffff');
      Lb('bg', TEXT.biggest, [0.4, 3.0, -3.6], 0.7, 1882, '#2f6a3a', '#ffffff');
      Lb('sh', TEXT.bdShare, [0.6, 0.6, -3.5], 0.5, 1948, '#fbf5e6', '#241726');
      break; }
    case 'nocoast': {
      const W = worldAt(f);
      if (f >= 2072 && f < 2160) { const t = q((f / 12) % 1, 2); out.push(FX('fw' + t, art(wave, { t, h: 1 }, 0.8, false, 315), [-3.5 + W.crest * 2, 0.0, lerp(-16, -5.0, W.crest)], 4.5, { order: 5, alpha: 1 - ramp(f, 2140, 2160) })); }
      Lb('kh', TEXT.khulna, [-1.25, 2.45, -1.6], 0.36, 2131, '#c0392b', '#ffffff', 2228);
      Lb('bg', TEXT.bagerhat, [0.3, 2.45, -2.1], 0.36, 2149, '#c0392b', '#ffffff', 2228);
      Lb('st', TEXT.satkhira, [1.85, 2.45, -1.6], 0.36, 2183, '#c0392b', '#ffffff', 2228);
      Lb('hs', TEXT.house, [-0.6, 3.7, 8.6], 0.7, 2230, '#fbf5e6', '#241726');
      Lb('pd', TEXT.paddy, [-1.7, 1.0, 3.6], 0.55, 2251, '#fbf5e6', '#241726');
      Lb('pn', TEXT.pond, [1.7, 1.0, 3.2], 0.55, 2274, '#fbf5e6', '#241726');
      Lb('sl', TEXT.salt, [0.0, 2.3, 1.4], 0.75, 2303, '#2f6f8f', '#ffffff');
      break; }
    case 'creek': {
      const tt = q((f / 20) % 1, 2), v = worldAt(f).creekVanish;
      out.push(FX('tg' + (f >= 2425 && f < 2520 ? 'w' + tt : 's') + (f >= 2440 && f < 2470 ? 'm' : ''), art(tiger, { walking: f >= 2425 && f < 2520, t: tt, mouth: f >= 2440 && f < 2470 ? 0.8 : 0 }, 0.82, false, 336), [-2.6 + 0.4 * ramp(f, 2425, 2520), 0.02, -4.2], 1.45, { order: 4, blob: true, ground: 0.02, shadow: true }));
      out.push(FX('dr1' + (f >= 2496 ? 'u' : 'g'), art(deer, { head: f >= 2496 ? 0 : 0.8 }, 0.85, true, 296), [3.95, 0.02, -3.9], 1.1, { order: 4, blob: true, ground: 0.02, shadow: true }));
      out.push(FX('dr2', art(deer, { head: 0.6, male: false }, 0.75, true, 317), [5.4, 0.02, -7.0], 0.95, { order: 4, blob: true, ground: 0.02, shadow: true }));
      out.push(FX('cr' + q((f / 40) % 1, 1) + (f >= 2521 && f < 2545 ? 'j' : ''), art(croc, { t: q((f / 40) % 1, 1), jaw: f >= 2521 && f < 2545 ? 0.8 : 0 }, 0.8, false, 424), [1.9, -0.1, -2.6], 1.0, { order: 3 }));
      Lb('tl', TEXT.tiger, [-2.3, 2.2, -4.2], 0.5, 2425, '#e8862e', '#241726');
      Lb('dl', TEXT.deer, [3.95, 2.3, -3.9], 0.36, 2496);
      Lb('cl', TEXT.croc, [1.9, 0.95, -2.6], 0.36, 2521);
      if (v > 0) [[-1.7, 2.75, -4.2], [4.4, 2.75, -3.9], [2.5, 1.35, -2.6]].forEach((pp, i) => { const k = pop(f, 2560 + i * 6); if (k > 0.02) out.push(FXc('q' + i + k, bubble('?', k), pp, 0.6, { order: 7 })); });
      break; }
    case 'launch': {
      if (f >= 2709) { const k = pop(f, 2709); out.push(FXc('ci' + k, art(commentIcon, {}, k), [3.0, 3.5, -2.3], 0.5, { order: 7 })); }
      Lb('cm', TEXT.comment, [1.6, 3.5, -2.3], 0.6, 2709, '#2f8f6a', '#ffffff');
      break; }
    case 'storms': {
      rainAt([0, 2.6, 5.0], 2.4, f < 2833 ? 0.12 : 0.1, f < 2865 ? 110 : 170);
      [[2810, 2833, TEXT.aila], [2834, 2865, TEXT.amphan], [2866, 2915, TEXT.remal]].forEach(([a, b], i) => { if (f >= a && f < b + 30) { const k = pop(f, a); const cr = q(-f * 0.1, 1); out.push(FXc('cy' + i + cr + k, art(cyclone, { rot: cr }, 0.9 * k), [-3 + (f - a) * 0.04, 6.0, -12], 3.0, { order: 3, alpha: 0.85 })); } });
      Lb('a1', TEXT.aila, [0, 4.0, -3], 0.85, 2810, '#2f4a7a', '#ffffff', 2834);
      Lb('a2', TEXT.amphan, [0, 4.0, -3], 0.85, 2834, '#a8503a', '#ffffff', 2866);
      Lb('a3', TEXT.remal, [0, 4.0, -3], 0.85, 2866, '#4a5a6a', '#ffffff', 2915);
      Lb('fh', TEXT.firstHit, [0, 4.0, -3], 0.95, 2915, '#2f6a3a', '#ffffff');
      break; }
    case 'regrow': {
      Lb('as', TEXT.afterSidr, [0, 4.2, -4], 0.8, 3008, '#fbf5e6', '#241726', 3113);
      Lb('fy', TEXT.fewYears, [0, 4.2, -4], 0.8, 3122, '#fbf5e6', '#241726', 3166);
      Lb('gr', TEXT.green, [0, 4.4, -4], 1.0, 3166, '#2f6a3a', '#ffffff');
      [[-1.6, -2.2], [1.2, -2.6], [2.6, -1.8], [-2.8, -1.4], [0.2, -1.6]].forEach(([x, z], i) => { const k = q(E.back(ramp(f, 3125 + i * 8, 3160 + i * 8)), 2); if (k > 0.02) out.push(FX('sp' + i + k, art(sapling, { k, sway: q(Math.sin(f * 0.05 + i), 1) }, 1, false, 475), [x, 0, z], 1.4, { order: 4 })); });
      break; }
    case 'sunset': {
      const k = q(E.back(ramp(f, 3262, 3296)), 2);
      if (k > 0.02) out.push(FX('sap' + k + q(Math.sin(f * 0.05), 1), art(sapling, { k, sway: q(Math.sin(f * 0.05), 1) }, 1, false, 475), [0.85, -0.02, -1.95], 1.0, { order: 5 }));
      break; }
  }
  return out;
};
