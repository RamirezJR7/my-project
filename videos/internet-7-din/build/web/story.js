// "কী হবে যদি বাংলাদেশে ৭ দিন ইন্টারনেট বন্ধ থাকে?" — JR 3D short. Timed to voice.wav (96.34 s, Gemini Charon, no style) + 1.5 s tail.
// Phrase times: work/phrases.json. Visual beats land 0-3 frames before their word.
import { M as E, camFromKeys, idle, blinkAt, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
import { phone, calendar, wallet, envelope, signal, icon, fare, tear, bubble, tick, cross, commentIcon } from './props.js';
export const FPS = 30, TOTAL = 2935, DECK = 0;
export const LANG = 'bn';
export const TEXT = {
  agentSign: 'বিকাশ এজেন্ট', agentSub: 'ক্যাশ ইন · ক্যাশ আউট', flexi: 'ফ্লেক্সিলোড', atmSign: 'এটিএম বুথ', atmOff: 'সেবা বন্ধ', atmOffEn: 'OUT OF SERVICE',
  grocerySign: 'হারুন স্টোর', cashOnly: 'শুধু নগদ টাকা', shopTailor: 'টেইলার্স', shopPharma: 'ফার্মেসি', shopHotel: 'হোটেল ও রেস্তোরাঁ', shopMobile: 'মোবাইল সার্ভিসিং',
  busName: 'জেআর পরিবহন', busDest: 'বগুড়া - ঢাকা', posterGoal: 'স্বপ্ন', posterGoal2: 'ফ্রিল্যান্সার', posterCal: 'রুটিন', posterSafe: 'পিন গোপন', posterPin: 'রাখুন',
  teaSign: 'চা-বিস্কুট', paperHead: 'আজকের খবর ?', posterCode: 'কোড', posterCode2: 'করো', counter: 'টিকিট কাউন্টার', route: 'বগুড়া → ঢাকা', terminal: 'গাবতলী বাস টার্মিনাল',
  name: 'সাকিব', mirpur: 'মিরপুর, ঢাকা', noTx: 'লেনদেন হচ্ছে না', rumor: 'গুজব', deadline: 'সময় শেষ', client: 'বিদেশের ক্লায়েন্ট',
  boardTitle: 'সফটওয়্যার খাতের ক্ষতি', boardSub: '৫ দিনে · সূত্র: বেসিস', crore: 'কোটি টাকা', call: 'কল', sms: 'এসএমএস', net: 'ইন্টারনেট',
  ma: 'মা, বগুড়া', sec: '১ সেকেন্ড', hours: '১২ ঘণ্টা', tenDays: 'প্রায় ১০ দিন', back: 'ইন্টারনেট ফিরল', comment: 'কমেন্টে লিখুন',
  money: 'টাকা', work: 'কাজ', news: 'খবর', ride: 'যাতায়াত',
};
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'hook', set: 'street', a: 0, b: 99, light: 'noon' },
  { id: 'tower', set: 'tower', a: 100, b: 283, light: 'towernight' },
  { id: 'messAM', set: 'mess', a: 284, b: 510, light: 'roomday' },
  { id: 'agent', set: 'street', a: 511, b: 685, light: 'noon' },
  { id: 'atm', set: 'atm', a: 686, b: 814, light: 'atm' },
  { id: 'grocery', set: 'street', a: 815, b: 981, light: 'afternoon' },
  { id: 'road', set: 'road', a: 982, b: 1160, light: 'day' },
  { id: 'tea', set: 'tea', a: 1161, b: 1326, light: 'dusk' },
  { id: 'messPM', set: 'mess', a: 1327, b: 1541, light: 'roomnight' },
  { id: 'office', set: 'office', a: 1542, b: 1764, light: 'office' },
  { id: 'roofDawn', set: 'roof', a: 1765, b: 1919, light: 'dawn' },
  { id: 'yard', set: 'yard', a: 1920, b: 2038, light: 'village' },
  { id: 'busstand', set: 'busstand', a: 2039, b: 2264, light: 'evening' },
  { id: 'highway', set: 'highway', a: 2265, b: 2359, light: 'hwnight' },
  { id: 'terminal', set: 'terminal', a: 2360, b: 2404, light: 'sunrise' },
  { id: 'nightStreet', set: 'street', a: 2405, b: 2570, light: 'streetnight' },
  { id: 'roofEnd', set: 'roof', a: 2571, b: 2934, light: 'roofnight' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const smooth = E.smooth;

// ---------- lights ----------
const base = { vig: 0.2 };
export const LIGHTS = {
  noon: { ...base, az: 120, el: 55, sky: '#d6e4f6', ground: '#8a8270', hemi: 1.3, sun: '#fff4e0', sunI: 2.2, fog: '#d6e2ee', fogNear: 30, fogFar: 160, skyTop: '#3f80d4', skyHor: '#cfe0f2', sat: 1.1, shadowExt: 9 },
  towernight: { ...base, az: -40, el: 40, sky: '#7a90d0', ground: '#1a2030', hemi: 1.0, sun: '#c8d8ff', sunI: 1.2, fog: '#141c3a', fogNear: 40, fogFar: 200, skyTop: '#060a1c', skyHor: '#22306a', sat: 1.0, gain: '#e4ecff', vig: 0.34, shadowExt: 20 },
  roomday: { ...base, az: 70, el: 30, sky: '#fff0d8', ground: '#8a7a62', hemi: 1.35, sun: '#ffe2b0', sunI: 1.6, fog: '#e8e0d0', fogNear: 20, fogFar: 80, skyTop: '#8fc0ec', skyHor: '#ffe8c0', sat: 1.06, gain: '#fff6ea', vig: 0.24, shadowExt: 5 },
  atm: { ...base, noShadow: true, az: 90, el: 75, sky: '#eaf4ff', ground: '#8a96a0', hemi: 1.5, sun: '#ffffff', sunI: 1.1, fog: '#dde8f2', fogNear: 30, fogFar: 100, skyTop: '#5a8fd0', skyHor: '#d8e6f2', sat: 1.04, gain: '#f4faff', vig: 0.26, shadowExt: 4 },
  afternoon: { ...base, az: 230, el: 30, sky: '#d0dcf0', ground: '#8a7a62', hemi: 1.25, sun: '#ffe6c0', sunI: 2.1, fog: '#d6dce6', fogNear: 30, fogFar: 160, skyTop: '#4f88d0', skyHor: '#e8e0d0', sat: 1.08, shadowExt: 9 },
  day: { ...base, az: 140, el: 48, sky: '#c4d6f2', ground: '#8a8262', hemi: 1.2, sun: '#fff1dc', sunI: 2.3, fog: '#cadcf0', fogNear: 40, fogFar: 220, skyTop: '#3f80d4', skyHor: '#c3daf2', sat: 1.1, shadowExt: 10 },
  dusk: { ...base, az: 200, el: 6, sky: '#9a88c0', ground: '#4a3a40', hemi: 1.15, sun: '#ffa060', sunI: 1.9, fog: '#c99088', fogNear: 30, fogFar: 140, skyTop: '#3b3f7a', skyHor: '#ff9e6e', sunDisc: '#ffe0b0', sunSize: 0.004, sat: 1.12, gain: '#ffeee4', vig: 0.28, shadowExt: 7 },
  roomnight: { ...base, az: -30, el: 50, sky: '#ffcf90', ground: '#3a2a20', hemi: 1.0, sun: '#ffd8a0', sunI: 1.5, fog: '#2a1a14', fogNear: 30, fogFar: 120, skyTop: '#0b1026', skyHor: '#1f2c55', sat: 1.05, gain: '#ffeacc', vig: 0.4, shadowExt: 5 },
  office: { ...base, noShadow: true, az: 160, el: 72, sky: '#e8ecf4', ground: '#6a6a72', hemi: 1.25, sun: '#ffe0c0', sunI: 1.2, fog: '#c8ccd6', fogNear: 30, fogFar: 120, skyTop: '#3b3f7a', skyHor: '#ff9e6e', sat: 0.92, gain: '#eef2fa', vig: 0.3, shadowExt: 7 },
  dawn: { ...base, az: 95, el: 8, sky: '#ffd0b8', ground: '#6a5a5a', hemi: 1.2, sun: '#ffb080', sunI: 2.0, fog: '#e8c8c0', fogNear: 40, fogFar: 260, skyTop: '#6a80c8', skyHor: '#ffc09a', sunDisc: '#fff0d0', sunSize: 0.005, sat: 1.1, gain: '#fff2ea', vig: 0.24, shadowExt: 7 },
  village: { ...base, az: 70, el: 28, sky: '#ffe8c8', ground: '#8a6a52', hemi: 1.3, sun: '#ffd8a0', sunI: 2.0, fog: '#f0e2cc', fogNear: 20, fogFar: 120, skyTop: '#8fc0ec', skyHor: '#ffe2b0', sat: 1.08, gain: '#fff6e8', shadowExt: 8 },
  evening: { ...base, az: 235, el: 7, sky: '#a890c0', ground: '#3a3040', hemi: 1.1, sun: '#ffb070', sunI: 1.8, fog: '#7a6a8a', fogNear: 30, fogFar: 160, skyTop: '#2b2f6a', skyHor: '#e8907a', sunDisc: '#ffe0b0', sunSize: 0.004, sat: 1.08, gain: '#ffeede', vig: 0.3, shadowExt: 10 },
  hwnight: { ...base, az: 30, el: 35, sky: '#6f86c8', ground: '#1a2030', hemi: 0.95, sun: '#d8e4ff', sunI: 1.1, fog: '#121a38', fogNear: 30, fogFar: 160, skyTop: '#050918', skyHor: '#1f2c55', sat: 1.0, gain: '#e4ecff', vig: 0.36, shadowExt: 14 },
  sunrise: { ...base, az: 100, el: 10, sky: '#ffd8b8', ground: '#7a6a52', hemi: 1.3, sun: '#ffb880', sunI: 2.1, fog: '#f2d8c4', fogNear: 20, fogFar: 120, skyTop: '#7aa8dc', skyHor: '#ffc89a', sunDisc: '#fff2d0', sunSize: 0.005, sat: 1.1, gain: '#fff4e8', shadowExt: 9 },
  streetnight: { ...base, az: -20, el: 60, sky: '#ffc880', ground: '#2a2030', hemi: 1.05, sun: '#ffd8a0', sunI: 1.2, fog: '#1a1830', fogNear: 20, fogFar: 90, skyTop: '#060a1c', skyHor: '#2a2a5a', sat: 1.05, gain: '#f4ecff', vig: 0.36, shadowExt: 9 },
  roofnight: { ...base, az: 40, el: 40, sky: '#7a90d0', ground: '#1a2030', hemi: 1.05, sun: '#d8e4ff', sunI: 1.2, fog: '#141c3a', fogNear: 40, fogFar: 220, skyTop: '#050918', skyHor: '#26346e', sat: 1.02, gain: '#e8eeff', vig: 0.32, shadowExt: 8 },
};
export const lightFor = (S, f) => ({ ...LIGHTS[S.light] });

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const CAMS = {
  hook: [P([0.55, 1.5, 4.6], [0.55, 1.85, -5], 50, 0), P([0.55, 1.5, 3.9], [0.55, 1.85, -5], 48, 99)],
  tower: [P([10, 9, 18], [0, 19, -6], 50, 100), P([7, 12, 13], [-1, 18, -5], 48, 200), P([5.5, 14, 10.5], [-1.6, 16.5, -2], 46, 283)],
  messAM: [P([0.4, 1.55, 1.9], [-0.6, 1.3, -2.6], 48, 284), P([-0.1, 1.5, 0.6], [-0.75, 1.3, -2.4], 42, 380, { ease: 'easeOut' }), P([0.0, 1.5, 0.4], [-0.6, 1.35, -2.4], 42, 510)],
  agent: [P([1.4, 1.75, 1.8], [-1.3, 1.6, -5.6], 48, 511), P([1.0, 1.7, 0.7], [-1.3, 1.6, -5.6], 45, 620, { ease: 'easeOut' }), P([0.9, 1.7, 0.4], [-1.3, 1.6, -5.6], 44, 685)],
  atm: [P([0.0, 1.6, 2.6], [0.0, 1.3, -2.2], 50, 686), P([0.2, 1.5, 0.5], [0.22, 1.35, -2.2], 44, 765, { ease: 'easeOut' }), P([0.22, 1.48, 0.25], [0.22, 1.36, -2.2], 42, 814)],
  grocery: [P([-0.4, 1.7, 0.6], [0.7, 1.8, -5.2], 48, 815), P([0.1, 1.7, -1.4], [0.75, 1.85, -5.2], 44, 890, { ease: 'easeOut' }), P([0.2, 1.7, -1.8], [0.75, 1.9, -5.2], 42, 981)],
  road: [P([1.85, 1.6, 3.6], [1.85, 1.35, -2.5], 50, 982), P([1.9, 1.6, 2.6], [1.9, 1.4, -2.5], 47, 1160)],
  tea: [P([0.1, 1.55, 2.6], [-0.15, 1.4, -2.5], 48, 1161), P([-0.2, 1.5, 1.6], [-0.3, 1.45, -2.2], 44, 1326)],
  messPM: [P([-0.2, 1.4, -0.2], [0.55, 1.0, -2.5], 44, 1327), P([0.1, 1.3, -1.3], [0.55, 0.98, -2.5], 38, 1430, { ease: 'easeOut' }), P([1.4, 1.75, -1.1], [2.2, 2.2, -2.9], 40, 1470), P([1.6, 1.85, -1.5], [2.2, 2.25, -2.9], 36, 1541)],
  office: [P([0, 1.7, 3.2], [0, 1.9, -3.3], 50, 1542), P([0, 2.0, 0.9], [0, 2.1, -3.3], 44, 1764)],
  roofDawn: [P([0.4, 1.55, 2.4], [0.4, 1.55, -3], 48, 1765), P([0.6, 1.55, 1.2], [0.55, 1.6, -3], 44, 1919)],
  yard: [P([0.5, 1.5, 1.6], [0.3, 1.45, -2.8], 46, 1920), P([0.45, 1.5, 0.5], [0.35, 1.5, -2.8], 40, 2038)],
  busstand: [P([0.2, 1.6, 2.4], [1.2, 1.6, -4.5], 50, 2039), P([0.7, 1.55, 0.9], [1.0, 1.4, -4], 44, 2150, { ease: 'easeOut' }), P([0.8, 1.5, 0.4], [1.0, 1.35, -4], 42, 2264)],
  highway: [P([0, 0, 0], [0, 0, 0], 48, 2265), P([0, 0, 0], [0, 0, 0], 48, 2359)],
  terminal: [P([0.5, 1.6, 1.8], [0.6, 1.45, -3], 46, 2360), P([0.4, 1.5, 0.9], [0.4, 1.5, -3], 42, 2404)],
  nightStreet: [P([0.4, 1.65, 1.6], [0.4, 1.7, -5], 48, 2405), P([0.45, 1.6, 0.3], [0.45, 1.55, -5], 42, 2480, { ease: 'easeOut' }), P([0.45, 1.6, 0.1], [0.45, 1.55, -5], 40, 2570)],
  roofEnd: [P([-0.4, 1.5, 1.6], [-0.5, 1.5, -2.5], 46, 2571), P([0.0, 1.9, 3.8], [0.2, 2.4, -4], 52, 2690), P([0.1, 2.6, 5.0], [0.2, 2.5, -4.5], 54, 2934)],
};
const KICKS = [{ f: 640, a: 0.02 }, { f: 769, a: 0.02 }, { f: 1500, a: 0.02 }, { f: 1690, a: 0.025 }, { f: 2477, a: 0.03 }];
const CUTS = SHOTS.slice(1).map((s) => s.a);
const busZ = (f) => -60 + (f - 2265) * 0.32;
export const camAt = (f) => {
  const S = shotAt(f);
  let c;
  if (S.id === 'highway') { const z = busZ(f), t = ramp(f, 2265, 2359); c = { pos: [lerp(4.2, 2.6, t), lerp(2.4, 1.8, t), z + lerp(10, 7, t)], look: [-1.8, 1.7, z - 1], fov: 48, roll: 0 }; }
  else c = camFromKeys(CAMS[S.id], f, { kicks: KICKS });
  c.flash = 0;
  for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 5) c.flash = Math.max(c.flash, (k === 2405 ? 0.55 : 0.3) * (1 - d / 5)); }
  if (S.id === 'tower') c.shadowAt = [0, 12, -6];
  if (S.id === 'highway') c.shadowAt = [-1.8, 1, busZ(f)];
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f), L = C.look;
  switch (S.id) {
    case 'hook': return { focus: dist(C.pos, [0.95, 1.5, -0.7]), cinf: 7, near: 0.4 };
    case 'messAM': case 'tea': case 'yard': case 'terminal': case 'roofDawn': case 'busstand': return { focus: dist(C.pos, L), cinf: 6 };
    case 'messPM': return { focus: dist(C.pos, L), cinf: 8 };
    case 'atm': return { focus: dist(C.pos, [0.25, 1.38, -1.9]), cinf: 8 };
    case 'nightStreet': return { focus: dist(C.pos, [0.55, 1.5, -1.6]), cinf: 8, near: 0.4 };
  }
  return { focus: 10, cinf: 0 };
};

// ---------- world state ----------
export const worldAt = (f) => {
  const S = shotAt(f);
  return {
    count: Math.round(500 * smooth(ramp(f, 1600, 1690))),
    laptop: f < 1440 ? 'upload' : 'fail', upk: q(clamp((f - 1340) / 90) * 0.42, 2),
    clock: f < 1490 ? [11, 59] : [12, 0],
    night: ['messPM', 'nightStreet', 'roofEnd', 'tower', 'highway'].includes(S.id),
    towerOn: f < 165 ? Math.floor(f / 12) % 2 === 0 : false,
    wire: smooth(ramp(f, 2615, 2700)), led: Math.floor(f / 15) % 2 === 0,
    atmBlink: Math.floor(f / 18) % 2 === 0,
    sway: Math.sin(f * 0.08),
    busZ: busZ(f),
  };
};

// ---------- actors ----------
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: blinkAt(f, seed), bob: q(id.bob, 3), tilt: q(id.tilt, 1), headTilt: q(id.headTilt, 1), ...o };
  const s = (CAST[who].scale || 1) * (extra.s || 1);
  return { key: who + JSON.stringify(opts), draw: (p) => T.romanFront(p, CAST[who].O, opts), x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
const shake = (f, f0, f1, amp = 9) => (f >= f0 && f < f1 ? q(amp * Math.sin((f - f0) * 0.6), 1) : 0);
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  const tint = { towernight: '#c8d4f0', roomnight: '#ffe0bc', dusk: '#ffe2d0', evening: '#ffe6dc', hwnight: '#c8d4f0', streetnight: '#ffe8d0', roofnight: '#c8d4f0', dawn: '#ffeee4', office: '#f4f6ff', sunrise: '#fff0e2' }[S.light] || '#ffffff';
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, { tint, ...extra }, f, seed));
  switch (S.id) {
    case 'hook': {
      add('rumi', { expr: 'pained', L: 'hang', R: 'hip' }, [-1.75, 0, -4.6], 81, { s: 0.98 });
      add('tuhin', { expr: 'nervous', L: 'hang', R: 'reach', lift: 0.25 }, [-1.25, 0, -3.7], 82);
      add('nupur', { expr: 'pained', L: 'hang', R: 'hang' }, [-0.7, 0, -2.8], 83);
      add('agent', { expr: 'nervous', L: 'up', R: 'up' }, [-1.6, 0, -6.15], 84);
      add('grocer', { expr: 'stern', L: 'hang', R: 'point', look: 0.3 }, [0.95, 0, -6.15], 85);
      add('sakib', { expr: 'shock', L: 'hang', R: 'reach', lift: 0.2, look: -0.4 }, [1.45, 0, 0.5], 11);
      break; }
    case 'messAM': {
      const ph = f >= 390;
      add('sakib', { expr: ph ? 'smile' : f >= 340 ? 'nervous' : 'neutral', L: 'reach', R: ph ? 'reach' : 'hang', lift: 0.2, look: -0.2 }, [-0.75, 0, -1.7], 11);
      break; }
    case 'agent': {
      add('agent', { expr: f < 635 ? 'neutral' : 'nervous', L: f >= 640 ? 'up' : 'hang', R: f >= 640 ? 'up' : 'reach', lift: 0.2, headTilt: shake(f, 640, 680) }, [-1.6, 0, -6.15], 84);
      add('rumi', { expr: f < 640 ? 'neutral' : 'pained', L: 'hang', R: 'reach', lift: 0.3 }, [-1.5, 0, -5.0], 81);
      add('tuhin', { expr: f < 640 ? 'neutral' : 'shock', L: 'hang', R: 'hip' }, [-1.35, 0, -4.1], 82);
      add('nupur', { expr: 'pained', L: 'hang', R: 'hang' }, [-1.2, 0, -3.2], 83);
      add('sakib', { expr: f < 640 ? 'neutral' : 'nervous', L: 'hang', R: 'reach', lift: 0.3, look: -0.3 }, [-0.95, 0, -2.3], 11);
      break; }
    case 'atm': {
      add('guard', { expr: 'stern', L: 'hang', R: f >= 775 ? 'point' : 'hip', look: 0.4 }, [-0.6, 0, -1.3], 91);
      add('sakib', { expr: f < 770 ? 'neutral' : 'shock', L: 'hang', R: f < 770 ? 'reach' : 'temple', lift: 0.35, look: -0.3 }, [0.85, 0, -1.2], 11);
      break; }
    case 'grocery': {
      add('grocer', { expr: f < 885 ? 'neutral' : 'stern', L: 'hang', R: f >= 885 ? 'point' : 'hip', look: -0.2, lift: 0.4 }, [0.95, 0, -6.15], 85);
      add('sakib', { expr: f < 900 ? 'smile' : 'pained', L: 'hang', R: f < 900 ? 'reach' : 'hang', lift: 0.2, look: 0.4 }, [0.0, 0, -4.0], 11);
      break; }
    case 'road': {
      add('puller', { expr: f < 1095 ? 'smile' : 'grin', L: 'hang', R: f >= 1095 ? 'point' : 'hip', look: 0.3 }, [1.15, 0, -1.0], 93);
      add('sakib', { expr: f < 1060 ? 'pained' : 'stern', L: 'hang', R: f < 1060 ? 'reach' : 'point', lift: 0.3, look: -0.3 }, [2.55, 0, -0.9], 11);
      break; }
    case 'tea': {
      add('teaman', { expr: f < 1230 ? 'neutral' : 'grin', L: 'hang', R: f >= 1230 ? 'point' : 'reach', look: 0.3, lift: 0.1 }, [0.35, 0, -3.3], 94, { s: 0.98 });
      add('tuhin', { expr: f < 1240 ? 'shock' : 'nervous', L: 'hang', R: 'cheek' }, [-1.6, 0, -1.6], 82);
      add('nupur', { expr: 'nervous', L: 'hang', R: 'temple', swirl: q((f * 0.2) % 6.28, 1) }, [1.35, 0, -1.9], 83);
      add('sakib', { expr: 'pained', L: 'hang', R: 'reach', lift: 0.15, look: 0.2 }, [-0.55, 0, -1.0], 11);
      break; }
    case 'messPM': {
      add('sakib', { expr: f < 1440 ? 'nervous' : 'pained', L: f >= 1440 ? 'temple' : 'hang', R: f >= 1440 ? 'temple' : 'reach', lift: 0.1, look: -0.4 }, [1.5, 0, -1.95], 11);
      break; }
    case 'roofDawn': {
      add('sakib', { expr: f < 1878 ? 'smile' : 'pained', L: 'hang', R: 'cheek', look: 0 }, [0.55, 0, -1.6], 11);
      break; }
    case 'yard': {
      add('ma', { expr: 'pained', L: 'hang', R: 'cheek', headTilt: q(3 * Math.sin(f * 0.13), 1) }, [0.35, 0, -2.2], 71);
      break; }
    case 'busstand': {
      const give = f >= 2180;
      add('ma', { expr: f < 2150 ? 'nervous' : 'smile', L: 'hang', R: 'reach', lift: give ? 0.35 : 0.15, look: 0.4 }, [0.15, 0, -2.9], 71);
      add('super', { expr: f < 2180 ? 'neutral' : 'smile', L: give ? 'reach' : 'hang', R: f >= 2215 ? 'thumb' : 'hip', lift: 0.3, look: -0.4 }, [1.45, 0, -3.25], 95);
      break; }
    case 'terminal': {
      add('super', { expr: 'smile', L: 'hang', R: 'thumb', look: -0.3 }, [1.3, 0, -2.4], 95);
      add('sakib', { expr: f < 2372 ? 'neutral' : 'laugh', L: 'reach', R: 'reach', lift: 0.3, look: 0.2 }, [0.15, 0, -1.7], 11);
      break; }
    case 'nightStreet': {
      add('nupur', { expr: f < 2440 ? 'neutral' : 'laugh', L: 'hang', R: 'reach', lift: 0.3 }, [-1.3, 0, -3.6], 83);
      add('tuhin', { expr: f < 2440 ? 'neutral' : 'grin', L: 'reach', R: 'reach', lift: 0.3 }, [2.1, 0, -3.8], 82);
      add('grocer', { expr: f < 2440 ? 'neutral' : 'smile', L: 'hang', R: 'hip' }, [0.95, 0, -6.15], 85);
      add('sakib', { expr: f < 2440 ? 'neutral' : f < 2477 ? 'grin' : 'shock', L: 'hang', R: 'reach', lift: 0.35, look: -0.1 }, [0.75, 0, -1.9], 11);
      break; }
    case 'roofEnd': {
      add('sakib', { expr: f < 2609 ? 'neutral' : f < 2763 ? 'smile' : 'grin', L: 'hang', R: f >= 2763 ? 'point' : 'hang', look: f >= 2763 ? 0 : -0.3 }, [-0.6, 0, -1.2], 11);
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
const art = (fn, o, k = 1, flip = false) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(flip ? -k : k, k); fn(g, o); g.restore(); };

export const fxAt = (f, T) => {
  const S = shotAt(f), out = [], W = worldAt(f);
  const L = (key, txt, pos, s, f0, bg, fg, f1 = 1e9) => { if (f >= f1 || f < f0) return; const k = pop(f, f0); if (k > 0.02) out.push(FX(key + k, label(txt, bg, fg, k), pos, s)); };
  const A = (key, fn, o, pos, s, f0 = -1, f1 = 1e9, extra = {}) => { if (f < f0 || f >= f1) return; const k = f0 < 0 ? 1 : pop(f, f0); if (k > 0.02) out.push(FX(key + k + JSON.stringify(o), art(fn, o, k), pos, s, { order: 7, ...extra })); };
  switch (S.id) {
    case 'hook':
      A('ph', phone, { state: 'noint' }, [1.0, 0.62, 1.55], 0.6, -1, 1e9, { roll: 0.05 });
      break;
    case 'tower': {
      if (f < 165) A('sg', signal, { t: q((f / 30) % 1, 2) }, [0, 22.4, -6], 4.0);
      else A('sx', signal, { off: true }, [0, 22.4, -6], 4.0, 165);
      if (f >= 190) { const d = 18 + Math.min(10, Math.floor(Math.max(0, f - 196) / 6)); A('cl', calendar, { day: d, label: f >= 252 ? TEXT.tenDays : '' }, [-0.6, 12.2, 2.5], 3.4, 190); }
      break; }
    case 'messAM': {
      L('nm', TEXT.name, [-0.75, 2.25, -1.6], 0.42, 288, '#f2c14e', '#241726', 395);
      L('mr', TEXT.mirpur, [-0.75, 1.95, -1.6], 0.42, 300, '#fbf5e6', '#241726', 395);
      if (f >= 330 && f < 400) A('wl', wallet, { lift: q(20 * smooth(ramp(f, 335, 355)), 0) }, [-0.45, 1.02, -1.35], 0.32, 330);
      if (f >= 395) A('pm', phone, { state: 'msg' }, [-0.45, 0.95, -1.3], 0.34, 395);
      break; }
    case 'agent':
      if (f >= 600) A('pf', phone, { state: 'fail' }, [-0.45, 1.0, -1.7], 0.26, 600);
      L('ntx', TEXT.noTx, [-1.2, 1.95, -4.4], 0.8, 638, '#c0392b', '#ffffff');
      break;
    case 'atm':
      if (f >= 772) A('ex', bubble, { txt: '!' }, [0.75, 1.8, -1.1], 0.28, 772);
      break;
    case 'grocery':
      if (f < 900) A('wn', wallet, {}, [0.25, 1.0, -3.7], 0.26);
      break;
    case 'road': {
      if (f < 1072) { A('ap', phone, { state: 'app', t: q((f / 20) % 1, 2) }, [2.3, 0.95, -0.5], 0.3); if (f >= 1040) A('ax', cross, 0.6, [2.3, 1.2, -0.45], 0.25, 1040); }
      if (f >= 1092) A('fp', fare, { txt: '১৫০ ৳', bg: '#fbf5e6' }, [1.15, 1.75, -0.9], 0.36, 1092);
      if (f >= 1118) A('fs', fare, { txt: '৮০ ৳?', bg: '#f2c14e', left: true }, [2.5, 1.7, -0.7], 0.36, 1118);
      break; }
    case 'tea': {
      [[1166, '?', [-1.6, 2.05, -1.5]], [1196, '!', [1.35, 2.1, -1.8]], [1236, '?', [0.4, 2.35, -3.0]], [1262, '!', [-0.55, 2.05, -0.9]], [1286, '?', [1.0, 2.5, -2.4]]].forEach(([a, t, p], i) => A('rb' + i, bubble, { txt: t, col: t === '!' ? '#c0392b' : '#241726' }, p, 0.3, a));
      L('rm', TEXT.rumor, [0.3, 2.75, -2.8], 0.5, 1255, '#c0392b', '#ffffff');
      break; }
    case 'messPM':
      L('cl', TEXT.client, [0.0, 1.6, -2.3], 0.42, 1372, '#3d7bd9', '#ffffff', 1468);
      L('dl', TEXT.deadline, [1.9, 1.55, -2.7], 0.42, 1500, '#c0392b', '#ffffff');
      break;
    case 'roofDawn': {
      A('cp', phone, { state: 'call' }, [0.98, 1.12, -1.45], 0.2, 1772, 1e9, { roll: 0.15 });
      const rows = [['কল যায়', 1801, true], ['এসএমএস যায়', 1845, true], ['ইন্টারনেট নেই', 1878, false]];
      rows.forEach(([t, a, ok], i) => { L('rl' + i, t, [0.12, 1.7 - i * 0.4, -2.4], 0.42, a, ok ? '#2f9a5a' : '#c0392b', '#ffffff'); });
      break; }
    case 'yard': {
      A('mp', phone, { state: 'call' }, [0.75, 1.15, -2.0], 0.22, -1, 1e9, { roll: 0.15 });
      for (let i = 0; i < 2; i++) { const k = (((f - 1925 + i * 22) % 44) + 44) % 44 / 44; if (f >= 1925) A('tr' + i + q(k, 2), tear, 0.8, [0.2 + i * 0.28, 1.7 - k * 0.35, -2.05], 0.08); }
      L('ma', TEXT.ma, [-0.25, 1.75, -2.1], 0.42, 1924, '#f2c14e', '#241726', 2000);
      break; }
    case 'busstand': {
      const k = smooth(ramp(f, 2180, 2214)), x = lerp(0.5, 1.15, k), y = lerp(1.05, 1.12, k);
      if (f >= 2130) A('ev', envelope, { cash: f < 2160 }, [x, y, lerp(-2.65, -2.95, k)], 0.22, 2130);
      break; }
    case 'highway': {
      L('s1', TEXT.sec, [-0.4, 2.3, W.busZ - 1.0], 2.0, 2268, '#fbf5e6', '#241726', 2333);
      if (f >= 2300) A('sc', cross, 0.5, [-0.4, 2.5, W.busZ - 0.9], 1.0, 2300, 2333);
      L('s2', TEXT.hours, [-0.9, 2.2, W.busZ - 1.0], 2.3, 2335, '#c0392b', '#ffffff');
      break; }
    case 'terminal':
      A('et', envelope, {}, [0.4, 1.05, -1.45], 0.22);
      L('h12', TEXT.hours, [0.7, 2.35, -2.0], 0.45, 2372, '#c0392b', '#ffffff');
      break;
    case 'nightStreet': {
      const n = f < 2440 ? 0 : Math.max(1, Math.round(500 * smooth(ramp(f, 2442, 2545))));
      A('pn', phone, { state: f < 2440 ? 'noint' : 'notif', n }, [0.55, 0.92, -1.45], 0.32);
      if (f >= 2477) for (let i = 0; i < 8; i++) { const t = q(((f - 2477) / 40 + i / 8) % 1, 2), a = i * 0.8, r = 0.2 + t * 0.9;
        out.push(FX('nb' + i + t, art((g) => { g.globalAlpha = Math.sin(t * Math.PI); g.fillStyle = ['#e23b30', '#3d7bd9', '#2f9a5a', '#f2c14e'][i % 4]; g.beginPath(); g.arc(0, 0, 120, 0, 7); g.fill(); g.lineWidth = 16; g.strokeStyle = '#241726'; g.stroke(); g.fillStyle = '#fff'; g.font = '800 120px BnSans'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('১', 0, 8); g.globalAlpha = 1; }, 0), [0.55 + Math.cos(a) * r, 1.45 + Math.sin(a) * r * 0.8, -1.4], 0.12, { order: 8 })); }
      break; }
    case 'roofEnd': {
      const kinds = [['bank', TEXT.money, 2615], ['laptop', TEXT.work, 2635], ['news', TEXT.news, 2655], ['bus', TEXT.ride, 2675]];
      const pts = [[-3.2, 2.2, -2.6], [-1.2, 3.1, -4.2], [1.0, 2.5, -3.4], [3.0, 3.3, -4.8]];
      kinds.forEach(([k, t, a], i) => A('ic' + i, icon, { kind: k, label: t, bg: '#fbf5e6' }, [pts[i][0], pts[i][1] - 1.35, pts[i][2]], 1.25, a));
      if (f >= 2835) A('cm', commentIcon, {}, [0.4, 1.7, -1.4], 0.3, 2835);
      break; }
  }
  return out;
};
