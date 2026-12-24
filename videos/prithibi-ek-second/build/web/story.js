// "পৃথিবী যদি এক সেকেন্ডের জন্য ঘোরা বন্ধ করে দেয়?" (prithibi-ek-second): JR 3D short. Timed to voice.wav (72.38 s) + 1.4 s tail.
// Phrase times: work/phrases.json. Visual beats land 0-3 frames before their word.
import { M as E, camFromKeys, idle, blinkAt, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
import { sitDrop } from './toon.js';
import { say, bubble, cup, gauge, streaks, arrows, thought, cross, bird } from './props.js';
export const FPS = 30, TOTAL = 2213, DECK = 0;
export const LANG = 'bn';
export const TEXT = {
  teaSign: 'চাচার চা', teaPrice: 'চা ১০ টাকা', shopA: 'রহিম স্টোর', shopB: 'মায়ের দোয়া হোটেল', shopC: 'ঢাকা টেইলার্স', shopD: 'বই বিতান', shopE: 'আলো ইলেকট্রিক',
  busName: 'JR পরিবহন', busDest: 'মিরপুর - মতিঝিল', busRule: 'হাতল ধরে দাঁড়ান', busSeat: 'মহিলা আসন', obsA: 'মানমন্দির', obsB: 'আজ আকাশ পরিষ্কার', posterSky: 'রাতের', posterSky2: 'আকাশ',
};
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'hook', set: 'fly', a: 0, b: 118, light: 'noon' },
  { id: 'miss', set: 'fly', a: 119, b: 238, light: 'noon' },
  { id: 'why', set: 'fly', a: 239, b: 289, light: 'noon' },
  { id: 'ride', set: 'planet', a: 290, b: 386, light: 'space' },
  { id: 'speed', set: 'globe', a: 387, b: 543, light: 'space' },
  { id: 'roof', set: 'roof', a: 544, b: 654, light: 'morning' },
  { id: 'lane', set: 'lane', a: 655, b: 757, light: 'lanenoon' },
  { id: 'cup', set: 'lane', a: 758, b: 818, light: 'lanenoon' },
  { id: 'slide', set: 'lane', a: 819, b: 885, light: 'lanenoon' },
  { id: 'bus', set: 'bus', a: 886, b: 971, light: 'busday' },
  { id: 'cmp', set: 'cmp', a: 972, b: 1034, light: 'chart' },
  { id: 'east', set: 'lane', a: 1035, b: 1157, light: 'lanenoon' },
  { id: 'wind', set: 'roof', a: 1158, b: 1199, light: 'dusty' },
  { id: 'storm', set: 'village', a: 1200, b: 1322, light: 'storm' },
  { id: 'sea', set: 'sea', a: 1323, b: 1446, light: 'dusk' },
  { id: 'space', set: 'globe', a: 1447, b: 1519, light: 'space' },
  { id: 'grav', set: 'globe', a: 1520, b: 1598, light: 'space' },
  { id: 'again', set: 'globe', a: 1599, b: 1679, light: 'space' },
  { id: 'wreck', set: 'lane', a: 1680, b: 1738, light: 'wreck' },
  { id: 'obs', set: 'obs', a: 1739, b: 1876, light: 'obsnight' },
  { id: 'slow', set: 'obs', a: 1877, b: 2011, light: 'obsnight' },
  { id: 'end', set: 'bus', a: 2012, b: 2212, light: 'busdusk' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const smooth = E.smooth;

// ---------- lights ----------
const base = { sat: 1.1, vig: 0.22, fogNear: 30, fogFar: 160, shadowExt: 9 };
export const LIGHTS = {
  noon: { ...base, az: 120, el: 52, sky: '#d6e4f6', ground: '#9a9484', hemi: 1.35, sun: '#fff4e0', sunI: 2.1, fog: '#cfe2f4', fogNear: 30, fogFar: 170, skyTop: '#2f78d4', skyHor: '#bfe0f8', shadowExt: 26 },
  lanenoon: { ...base, az: 65, el: 55, sky: '#e2ecf8', ground: '#9a8f7a', hemi: 1.35, sun: '#fff0d4', sunI: 2.1, fog: '#d6e2ee', skyTop: '#3f80d4', skyHor: '#cfe0f2', shadowExt: 9 },
  morning: { ...base, az: 60, el: 26, sky: '#ffe8d0', ground: '#8a7a6a', hemi: 1.3, sun: '#ffd8a0', sunI: 2.0, fog: '#f2dcc8', fogNear: 30, fogFar: 190, skyTop: '#6fa8e4', skyHor: '#ffdcb0', gain: '#fff8ee', shadowExt: 8 },
  dusty: { ...base, az: 160, el: 40, sky: '#e8c89a', ground: '#8a6a4a', hemi: 1.2, sun: '#ffd090', sunI: 1.5, fog: '#d8b080', fogNear: 8, fogFar: 70, skyTop: '#b8905a', skyHor: '#e8c490', gain: '#fff0dc', shadowExt: 8 },
  storm: { ...base, az: 60, el: 38, sky: '#e8d0a8', ground: '#7a6a4a', hemi: 1.2, sun: '#ffe0b0', sunI: 1.7, fog: '#d8b888', fogNear: 14, fogFar: 85, skyTop: '#7a8aa0', skyHor: '#e2c08c', gain: '#fff2e0', shadowExt: 14 },
  dusk: { ...base, az: 60, el: 28, sky: '#d0a8c8', ground: '#5a5a6a', hemi: 1.2, sun: '#ffb880', sunI: 1.8, fog: '#d89a8a', fogNear: 50, fogFar: 230, skyTop: '#3b3f8a', skyHor: '#ff9e6e', gain: '#ffeee4', shadowExt: 12 },
  space: { ...base, noShadow: true, az: 55, el: 30, sky: '#b8c8f8', ground: '#3a4478', hemi: 1.15, sun: '#fff4e0', sunI: 2.0, fog: '#101434', fogNear: 200, fogFar: 900, skyTop: '#0a0d2c', skyHor: '#1b1a4c', vig: 0.34 },
  busday: { ...base, noShadow: true, az: 80, el: 40, sky: '#f2f4ea', ground: '#8a8a7a', hemi: 1.4, sun: '#fff4dc', sunI: 1.3, fog: '#cfe0f0', skyTop: '#5a9ae0', skyHor: '#d4e8f8' },
  busdusk: { ...base, noShadow: true, az: 80, el: 30, sky: '#ffd8a8', ground: '#6a5060', hemi: 1.2, sun: '#ffc890', sunI: 1.2, fog: '#d08a80', fogNear: 14, fogFar: 80, skyTop: '#4a4a92', skyHor: '#ff9e6e', gain: '#fff0e2', vig: 0.28 },
  chart: { ...base, noShadow: true, az: 70, el: 45, sky: '#e8ecff', ground: '#5a68a8', hemi: 1.3, sun: '#fff4dc', sunI: 1.6, fog: '#2a3f86', fogNear: 60, fogFar: 200, skyTop: '#2a3f86', skyHor: '#2a3f86' },
  wreck: { ...base, az: 160, el: 24, sky: '#d8b8b0', ground: '#5a4a4a', hemi: 1.05, sun: '#ffc088', sunI: 1.6, fog: '#c89a80', fogNear: 9, fogFar: 60, skyTop: '#7a6a8a', skyHor: '#e8a880', sat: 0.95, vig: 0.32 },
  obsnight: { ...base, noShadow: true, az: 70, el: 50, sky: '#c0ccff', ground: '#4a4a78', hemi: 1.15, sun: '#ffe4b8', sunI: 1.1, fog: '#1a2050', fogNear: 30, fogFar: 120, skyTop: '#0b1040', skyHor: '#33408e', vig: 0.34 },
};
export const lightFor = (S, f) => ({ ...LIGHTS[S.light] });

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const CAMS = {
  hook: [P([0.1, 13.7, 1.7], [0.05, 13.35, -3], 50, 0), P([0.25, 13.5, 1.2], [0.1, 13.4, -3], 50, 118)],
  miss: [P([0.2, 14.2, 3.0], [0.1, 13.3, -3], 50, 119), P([-0.2, 13.8, 2.0], [0.0, 13.35, -3], 50, 238)],
  why: [P([0.4, 13.8, 0.7], [0.32, 13.62, -3], 46, 239), P([0.45, 13.8, 0.2], [0.36, 13.66, -3], 46, 289)],
  ride: [P([-0.7, 1.7, 7.2], [0, 0.55, 0], 50, 290), P([0.5, 1.5, 5.9], [0, 0.65, 0], 50, 386)],
  speed: [P([0, 1.1, 17.5], [0, 0.5, 0], 48, 387), P([0, 1.1, 15.4], [0, 0.7, 0], 48, 543)],
  roof: [P([0.5, 1.8, 4.2], [0.1, 1.25, -2], 48, 544), P([0.0, 1.7, 3.5], [0.05, 1.25, -2], 48, 654)],
  lane: [P([0.7, 1.9, 5.4], [0.3, 1.25, -2], 48, 655), P([0.3, 1.7, 4.0], [0.2, 1.15, -2], 48, 757)],
  cup: [P([0.55, 1.05, 0.35], [0.82, 0.76, -1.2], 44, 758), P([0.72, 1.0, 0.15], [0.9, 0.78, -1.2], 44, 818)],
  slide: [P([0.2, 1.7, 3.6], [0.05, 1.05, -1.5], 48, 819), P([0.5, 1.6, 3.8], [0.45, 1.05, -1.5], 48, 885)],
  bus: [P([-0.2, 1.65, 4.0], [0.1, 1.15, -0.5], 48, 886), P([0.12, 1.6, 3.6], [0.12, 1.15, -0.5], 48, 971)],
  cmp: [P([-0.1, 1.45, 7.6], [-0.1, 1.15, 0], 50, 972), P([0.05, 1.45, 7.3], [0.05, 1.15, 0], 50, 1034)],
  east: [P([0.4, 2.0, 6.0], [0.2, 1.3, -3], 50, 1035), P([0.8, 1.9, 5.2], [0.5, 1.4, -3], 50, 1157)],
  wind: [P([0.2, 1.8, 4.2], [0.1, 1.4, -2], 50, 1158), P([0.4, 1.8, 3.8], [0.3, 1.4, -2], 50, 1199)],
  storm: [P([-0.4, 2.2, 5.5], [0.2, 2.2, -8], 50, 1200), P([0.4, 2.0, 4.6], [0.4, 2.3, -8], 50, 1322)],
  sea: [P([0.2, 1.9, 9.0], [0, 1.6, -10], 52, 1323), P([-0.2, 1.7, 8.2], [0, 3.6, -8], 52, 1446)],
  space: [P([0.6, 0.8, 18.4], [0, 0.1, 0], 48, 1447), P([0, 0.6, 17], [0, 0.2, 0], 48, 1519)],
  grav: [P([0, 0.6, 17.6], [0, 0.2, 0], 48, 1520), P([0, 0.6, 16.6], [0, 0.2, 0], 48, 1598)],
  again: [P([0, 0.4, 13], [0, -0.3, 0], 48, 1599), P([0.3, 0.4, 14.8], [0, -0.3, 0], 48, 1679)],
  wreck: [P([-0.3, 2.0, 4.6], [0.1, 1.1, -2.5], 48, 1680), P([0.2, 1.8, 3.9], [0.1, 1.1, -2.5], 48, 1738)],
  obs: [P([0.5, 1.8, 3.9], [0.05, 1.4, -1.5], 50, 1739), P([0.0, 1.7, 3.0], [0.05, 1.35, -1.5], 50, 1876)],
  slow: [P([0.0, 1.6, 2.7], [0.14, 1.2, -0.6], 46, 1877), P([0.2, 1.58, 2.5], [0.18, 1.24, -0.6], 46, 2011)],
  end: [P([0.3, 1.6, 3.6], [0.05, 1.25, -0.4], 48, 2012), P([0.1, 1.6, 2.8], [0.03, 1.28, -0.4], 48, 2212)],
};
const KICKS = [{ f: 786, a: 0.012 }, { f: 832, a: 0.012 }, { f: 1041, a: 0.03 }, { f: 1396, a: 0.03 }];
const CUTS = SHOTS.slice(1).map((s) => s.a);
export const camAt = (f) => {
  const S = shotAt(f), c = camFromKeys(CAMS[S.id], f, { kicks: KICKS });
  if (S.id === 'hook' || S.id === 'miss') { c.roll = (c.roll || 0) + 3 * Math.sin(f * 0.045); c.look = [c.look[0], c.look[1] + 0.05 * Math.sin(f * 0.09), c.look[2]]; }
  c.flash = 0; for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 4) c.flash = Math.max(c.flash, 0.03 * (1 - d / 4)); }
  return c;
};
export const dofAt = (f) => { const S = shotAt(f), C = camAt(f), at = { why: -3, cup: -1.2, slow: -0.6, end: -0.3, obs: -1.1 }[S.id];
  if (at !== undefined) return { focus: Math.abs(C.pos[2] - at), cinf: 7, near: 0.25 };
  return { focus: 10, cinf: 0 }; };

// ---------- world state ----------
const lurch = (f, f0) => { const t = (f - f0) / 30; return t < 0 ? 0 : E.easeOut(t / 0.22) * Math.exp(-Math.max(0, t - 0.5) * 1.6) * (1 + 0.12 * Math.sin(t * 9)); };
const travel = (f, a, brake, v = 11, d = 14) => { const t = (f - a) / 30, tb = (brake - a) / 30, D = d / 30; return t < tb ? v * t : v * tb + v * D * (1 - Math.pow(1 - clamp((t - tb) / D), 2)) / 2; };
const waveK = (f) => 0.12 + 0.92 * Math.pow(ramp(f, 1323, 1402), 1.35) + 0.04 * ramp(f, 1402, 1446);
const seaBoat = (f) => { const k = waveK(f), zw = -46 + 38 * k, H = 1.2 + 7.6 * Math.min(1, k * 1.15), zf = zw + 0.1 * H, zb = -17; const c = clamp((zf - zb + 5) / 5); return { p: [0.25 + 0.5 * Math.sin(f * 0.03), 0.02 + 0.08 * Math.sin(f * 0.16) + 0.42 * H * smooth(c), Math.max(zb, zf - 0.2) + 0.9 * c], r: 0.09 * Math.sin(f * 0.13) - 0.42 * smooth(c), c }; };
const spinOf = (f) => { switch (shotAt(f).id) { case 'speed': return lerp(-1.0, 0.35, ramp(f, 387, 543)); case 'space': return 0.1; case 'grav': return 0.1; case 'again': { const t = Math.max(0, f - 1644) / 30; return 0.1 + 0.9 * t * t * Math.min(1, t + 0.3); } } return 0; };
export const worldAt = (f) => {
  const S = shotAt(f), W = { pl: [], glows: [], clouds: ['noon', 'morning', 'lanenoon', 'busday'].includes(S.light) };
  switch (S.id) {
    case 'miss': W.grab = f >= 150 ? lerp(4.6, -4.4, ramp(f, 150, 236)) : undefined; break;
    case 'ride': W.starRot = (f - 290) * 0.012; W.spin = (f - 290) * 0.01; break;
    case 'speed': W.spin = spinOf(f); W.pin = f >= 393 ? E.back(ramp(f, 393, 404)) * 1.5 : 0; break;
    case 'space': case 'grav': W.spin = spinOf(f); break;
    case 'again': W.spin = spinOf(f); break;
    case 'cup': W.slosh = f >= 784 ? (f - 784) / 30 * 0.62 : -1; break;
    case 'slide': W.slosh = 0.75; break;
    case 'bus': W.trav = travel(f, 886, 912); W.lurch = lurch(f, 912); W.slide = 1.1 * E.easeOut(ramp(f, 912, 944)); W.bagX = -0.7; break;
    case 'end': W.trav = 60 + travel(f, 2012, 2036, 8, 26) + (f > 2090 ? 5 * Math.pow((f - 2090) / 30, 2) * (f < 2150 ? 1 : 1) : 0); W.lurch = 0.35 * lurch(f, 2038); W.bagX = 0.55; W.slide = 0; W.glows.push({ p: [-1.2, 2.5, -0.4], s: 1.2, c: '#ffe0a0', o: 0.45 }, { p: [0.3, 2.5, -0.4], s: 1.2, c: '#ffe0a0', o: 0.45 }); break;
    case 'cmp': W.barA = 0.12 * E.easeOut(ramp(f, 974, 982)); W.barB = 6 * Math.pow(ramp(f, 984, 1014), 1.6); break;
    case 'east': W.flying = true; break;
    case 'wind': W.wind = 1; break;
    case 'sea': { const b = seaBoat(f); W.k = waveK(f); W.boat = b.p; W.boatRoll = b.r; break; }
    case 'wreck': W.wreck = true; break;
    case 'obs': case 'slow': W.spin = (f - 1739) * (S.id === 'slow' ? 0.003 : 0.008); W.pl.push({ p: [0.55, 2.0, 0.6], c: '#ffd8a0', i: 2.2, d: 6 }); W.glows.push({ p: [1.6, 3.6, -3.3], s: 2.6, c: '#8fa8ff', o: 0.25 }); break;
  }
  return W;
};

// ---------- actors ----------
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: blinkAt(f, seed), bob: q(id.bob, 3), ...o, tilt: q(id.tilt + (o.tilt || 0), 1), headTilt: q(id.headTilt + (o.headTilt || 0), 1) };
  const s = (CAST[who].scale || 1) * (extra.s || 1), { hold } = extra;
  return { key: who + JSON.stringify([opts, hold]), draw: (p) => { T.romanFront(p, CAST[who].O, opts);
    if (hold) { const [hx, hy] = T.LAST.arms[hold.side ?? 1], g = p.g; g.save(); g.translate(hx, hy + 8); g.rotate(hold.rot || 0); g.scale(hold.k, hold.k); cup(g); g.restore(); p.ell(hx, hy, 11, 11, CAST[who].O.skin, 3.5); } },
    x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
const RAD = Math.PI / 180;
/** card centre (about 1.05 m above the feet) at c, rolled by deg (negative = head to the east/right) */
const flyer = (c, deg, s = 1) => { const r = deg * RAD; return { pos: [c[0] + Math.sin(r) * 1.05 * s, c[1] - Math.cos(r) * 1.05 * s, c[2]], roll: r }; };
/** idle pose until f0, then thrown to the east */
const thrown = (f, f0, p0, v, spin, s = 1, gr = 0.7) => { const t = Math.max(0, (f - f0) / 30), e = t * Math.min(1, t * 4); const c = [p0[0] + v[0] * e, p0[1] + 1.05 * s + v[1] * e - gr * t * t, p0[2] + (v[2] || 0) * e]; return flyer(c, -spin * Math.min(1.6, e), s); };
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [], w = q(f * 0.5, 1);
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, extra, f, seed));
  const seat = (seed, y = 0) => y - sitDrop(seed) + 0.03;
  switch (S.id) {
    case 'hook': { const F = flyer([-0.12 + 0.06 * Math.sin(f * 0.07), 13.45 + 0.09 * Math.sin(f * 0.09), -3], -46 + 4 * Math.sin(f * 0.06)); add('rafi', { expr: 'shock', L: 'wave', R: 'reach', wv: w, headTilt: -14, step: q((f * 0.03) % 1, 2) || 0.01 }, F.pos, 3, { roll: F.roll, blob: false, shadow: false }); break; }
    case 'miss': { const g = clamp((f - 168) / 24) * (1 - clamp((f - 200) / 14)); const F = flyer([-0.15, 13.4 + 0.08 * Math.sin(f * 0.09), -3], -52 + 5 * Math.sin(f * 0.07) - 6 * g); add('rafi', { expr: f < 172 ? 'nervous' : f < 200 ? 'shock' : 'pained', L: 'wave', R: 'reach', lift: q(0.25 * g, 2), wv: w, headTilt: -14, step: q((f * 0.03) % 1, 2) || 0.01 }, F.pos, 3, { roll: F.roll, blob: false, shadow: false }); break; }
    case 'why': { const F = flyer([0.0, 13.3 + 0.04 * Math.sin(f * 0.09), -3], -28); add('rafi', { expr: f < 262 ? 'nervous' : 'shock', L: 'wave', R: 'temple', wv: w, headTilt: -10 }, F.pos, 3, { roll: F.roll, blob: false, shadow: false }); break; }
    case 'ride': add('rafi', { expr: f < 333 ? 'nervous' : 'shock', L: 'wave', R: 'wave', wv: w, tilt: q(5 * Math.sin(f * 0.12), 1) }, [0, -0.02, 0.35], 3, { blob: false }); break;
    case 'roof': add('ma', { expr: f < 600 ? 'smile' : 'smile_closed', L: 'hang', R: f >= 563 ? 'reach' : 'hang' }, [0.05, 0, -1.0], 9); break;
    case 'lane': case 'slide': case 'east': {
      const fl = S.id === 'east', sl = S.id === 'slide';
      if (!fl) { const p = [-0.28, seat(3), -1.35];
        if (sl && f >= 832) { const F = thrown(f, 832, [-0.28, 0.02, -1.0], [1.75, 0.55, 0.1], 58); add('rafi', { expr: 'shock', L: 'up', R: 'reach', wv: w }, F.pos, 3, { roll: F.roll, blob: false }); }
        else add('rafi', { expr: sl ? 'shock' : f < 700 ? 'neutral' : 'smile', sit: true, L: sl ? 'up' : 'belly', R: sl ? 'up' : f >= 700 ? 'hold' : 'hang', tilt: sl ? 10 : 0 }, p, 3, { hold: !sl && f >= 700 ? { k: 0.3 } : undefined }); }
      const who = [['chacha', [0.75, 0, -3.35], 4, 1062], ['puller', [-1.4, 0, -4.0], 5, 1068], ['chhatri', fl ? [-3.1, 0.3, -2.4] : [1.75, 0, -4.6], 6, 1088]];
      for (const [k, p, seed, f0] of who) { if (fl && f >= f0) { const F = thrown(f, f0, p, [k === 'chacha' ? 1.0 : k === 'puller' ? 1.55 : 1.9, k === 'puller' ? 1.0 : 0.75, k === 'puller' ? 1.4 : k === 'chacha' ? 1.2 : 0.1], 45, 1, 0.2); add(k, { expr: 'shock', L: 'up', R: 'wave', wv: w }, F.pos, seed, { roll: F.roll, blob: false }); }
        else add(k, fl || (sl && f > 826) ? { expr: 'shock', L: 'up', R: 'up', tilt: 8 } : k === 'chacha' ? { expr: 'grin', L: 'belly', R: 'hang' } : k === 'puller' ? { expr: 'smile', L: 'hip', R: 'hang' } : { expr: 'smile', L: 'hang', R: 'belly' }, p, seed); }
      if (fl) { const F = thrown(f, 1035, [-1.6, 0.5, -0.9], [1.25, 0.6, 0], 50, 1, 0.2); add('rafi', { expr: 'shock', L: 'wave', R: 'reach', wv: w }, F.pos, 3, { roll: F.roll, blob: false }); }
      break; }
    case 'bus': case 'end': { const ev = S.id === 'end', k = (ev ? 0.35 : 1) * lurch(f, ev ? 2038 : 912), ex = (a, b) => (k > 0.2 && !ev ? b : a), sway = 1.6 * Math.sin(f * 0.21);
      if (ev) { add('chacha', { expr: 'smile', sit: true, L: 'belly', R: 'belly', tilt: q(26 * k, 1) }, [-0.92, seat(4, 0.02), -0.62], 4); add('chhatri', { expr: 'smile', sit: true, L: 'belly', R: 'hang', tilt: q(26 * k, 1) }, [0.98, seat(6, 0.02), -0.62], 6);
        const th = f >= 2069; add('rafi', { expr: f < 2038 ? 'neutral' : f < 2069 ? 'nervous' : f < 2100 ? 'smile' : 'grin', R: 'up', L: 'hang', look: th && f < 2110 ? 0.5 : 0, tilt: q(sway * 0.6, 1) }, [0.02, 0, -0.12], 3, { roll: -20 * k * RAD }); }
      else { add('murubbi', { expr: ex('neutral', 'shock'), sit: true, L: ex('belly', 'up'), R: ex('belly', 'reach'), tilt: q(30 * k + sway, 1) }, [0.86 + 0.12 * k, seat(8, 0.02), -0.62], 8); add('office', { expr: ex('neutral', 'pained'), sit: true, L: ex('belly', 'up'), R: ex('belly', 'reach'), tilt: q(30 * k + sway, 1) }, [0.08 + 0.12 * k, seat(7, 0.02), -0.62], 7);
        add('chhatri', { expr: ex('smile', 'shock'), L: 'up', R: ex('hang', 'reach'), tilt: q(8 * k + sway, 1) }, [-0.7, 0, -0.1], 6, { roll: -30 * k * RAD }); }
      break; }
    case 'wind': { const F = thrown(f, 1172, [0.1, 0, -1.0], [3.2, 1.6, 0.2], 70, 0.95); if (f < 1172) add('ma', { expr: 'shock', L: 'up', R: 'up', tilt: 10 }, [0.1, 0, -1.0], 9); else add('ma', { expr: 'shock', L: 'up', R: 'reach', wv: w }, F.pos, 9, { roll: F.roll, blob: false }); break; }
    case 'sea': { const b = seaBoat(f), r = b.r; add('jele', { expr: b.c < 0.2 ? 'nervous' : 'shock', L: b.c < 0.2 ? 'hang' : 'up', R: b.c < 0.2 ? 'point' : 'up' }, [b.p[0] - 0.75 * Math.cos(r) - 0.25 * Math.sin(r), b.p[1] + 0.12 - 0.75 * Math.sin(r), b.p[2] - 0.05], 10, { roll: r * 0.7, blob: false }); break; }
    case 'cmp': add('rafi', { expr: f < 990 ? 'neutral' : 'shock', L: f < 990 ? 'hang' : 'up', R: f < 990 ? 'belly' : 'up' }, [0.45, -3.0, 1.0], 3, { s: 1.5, blob: false }); break;
    case 'space': add('rafi', { expr: f < 1490 ? 'nervous' : 'relief', L: 'reach', R: 'reach' }, [0, 2.8, 0.7], 3, { s: 0.95, blob: false }); break;
    case 'grav': add('rafi', { expr: 'smile', L: 'hang', R: f >= 1560 ? 'thumb' : 'hang' }, [0, 2.78 - 0.03 * Math.abs(Math.sin(f * 0.12)), 0.9], 3, { s: 0.95, blob: false }); break;
    case 'wreck': add('chacha', { expr: 'pained', L: 'temple', R: 'temple' }, [0.95, 0, -1.75], 4, { tint: '#f4e2d8' }); add('chhatri', { expr: 'nervous', L: 'hang', R: 'cheek' }, [-0.9, 0, -2.1], 6, { tint: '#f4e2d8' }); break;
    case 'obs': { const no = f >= 1779 && f < 1870; add('scientist', { expr: f < 1779 ? 'smile' : no ? 'neutral' : 'smile', L: 'hip', R: f < 1779 ? 'wave' : f >= 1838 ? 'hold' : 'belly', wv: q(f * 0.35, 1), headTilt: no ? q(7 * Math.sin((f - 1779) * 0.22) * clamp((f - 1835) / 10), 1) : 0 }, [-0.35, 0, -1.15], 11); break; }
    case 'slow': add('scientist', { expr: 'smile', L: 'hang', R: f >= 1890 ? 'point' : 'belly', look: 0.5 }, [-0.42, 0, -1.15], 11); break;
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
const art = (fn, o, k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k); fn(g, o); g.restore(); };
const RED = ['#c0392b', '#ffffff'], YEL = ['#f2c14e', '#241726'], CRM = ['#fbf5e6', '#241726'];
export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  const at = (p, s) => [p[0], p[1] - 1.07 * s, p[2]]; // pos = centre of the drawing
  const L = (key, t, pos, s, f0, [bg, fg] = CRM, f1 = 1e9) => { if (f >= f1 || f < f0) return; const k = pop(f, f0); if (k > 0.02) out.push(FX(key + t + k, label(t, bg, fg, k), at(pos, s), s, { order: 8 })); };
  const A = (key, fn, o, pos, s, f0 = -1, f1 = 1e9, extra = {}) => { if (f < f0 || f >= f1) return; const k = f0 < 0 ? 1 : pop(f, f0); if (k > 0.02) out.push(FX(key + k + JSON.stringify(o), art(fn, o, k), at(pos, s), s, { order: 7, ...extra })); };
  switch (S.id) {
    case 'hook': case 'miss': case 'why': A('st', streaks, { t: q((f * 0.045) % 100, 3), n: 13 }, [0, 13.4, -4.6], 3.0, -1, 1e9, { order: 1 }); if (S.id === 'miss') L('no', 'কেউ ধাক্কা দেয়নি', [0.05, 15.05, -2.8], 1.1, 119, CRM, 166); if (S.id === 'miss') L('ho', 'ধরা গেল না!', [0.05, 14.75, -2.8], 1.0, 206, RED); if (S.id === 'why') A('q', bubble, { txt: '?', col: '#c0392b' }, [0.78, 14.62, -2.7], 0.52, 256); break;
    case 'ride': A('st', streaks, { t: q((f * 0.05) % 100, 3), n: 12, col: 'rgba(190,220,255,.8)' }, [0, 1.2, -0.8], 2.6, -1, 1e9, { order: 1 }); break;
    case 'speed': { const v = 1500 * smooth(ramp(f, 445, 496)); if (f >= 440) A('gz', gauge, { v: Math.round(v / 10) * 10, txt: bnDigits(Math.round(v / 10) * 10), unit: 'কিমি / ঘণ্টা' }, [0, 4.75, 1], 2.3, 440); { const s = spinOf(f); L('dh', 'ঢাকা', [Math.sin(s) * 3.5 + 0.1, 2.75 - 0.96 * Math.cos(s), 3.9], 1.7, 398, YEL, 443); } break; }
    case 'roof': for (let i = 0; i < 4; i++) A('bd' + i, bird, { w: q(f * 0.35 + i * 1.7, 1) }, [-1.9 + i * 0.5 + (f - 544) * 0.022, 3.15 + (i % 2) * 0.3 + 0.05 * Math.sin(f * 0.1 + i), -4], 0.42, -1, 1e9, { order: 1 }); L('ok', 'সব শান্ত', [0.05, 2.75, -1.2], 1.0, 606, YEL); break;
    case 'bus': L('br', 'ব্রেক!', [0.05, 1.98, 1.7], 0.5, 913, RED, 972); break;
    case 'cmp': L('b1', 'বাস: ৬০ কিমি', [0.78, 2.5, 0.8], 1.15, 974, YEL); L('b2', 'মাটি: ১৫০০ কিমি', [0.45, 1.65, 0.8], 1.6, 982, RED); L('b3', 'প্রায় ২৫ গুণ!', [0.1, 3.2, 0.8], 1.6, 990, CRM); break;
    case 'east': L('es', 'পূর্ব →', [0.6, 3.6, -1.6], 1.9, 1114, RED); break;
    case 'space': A('ar', arrows, { dir: 1, r: 222, t: q(0.5 + 0.5 * Math.sin(f * 0.25), 1), list: [-40, -140, 40, 140], col: '#e2452f' }, [0, 0, 3.2], 6.2, 1464, 1e9); if (f >= 1497) for (const s of [-1, 1]) for (const u of [-1, 1]) A('x' + s + u, cross, 1, [s * 2.45, u * 2.05, 3.6], 1.0, 1497); break;
    case 'grav': A('ai', arrows, { dir: -1, r: 232, t: q(0.5 + 0.5 * Math.sin(f * 0.22), 1), list: [-42, -138, 42, 138, 0, 180], col: '#FFD166' }, [0, 0, 3.2], 6.2, 1522); L('ov', 'অভিকর্ষ', [0, -0.2, 3.4], 2.6, 1535, YEL); break;
    case 'again': L('s1', '১ সেকেন্ড পর', [0, 4.0, 1], 3.0, 1610, CRM); break;
    case 'wreck': L('la', 'দেরি হয়ে গেছে', [0.05, 2.75, -1.4], 1.15, 1701, RED); break;
    case 'obs': L('fe', 'ভয় নেই', [0.1, 2.55, -0.8], 1.05, 1748, YEL, 1779); L('no', 'থামার কারণ নেই', [0.1, 2.55, -0.8], 1.2, 1836, YEL); break;
    case 'slow': L('m1', '১০০ বছরে দিন বাড়ে', [0.25, 2.09, -0.4], 0.66, 1897, CRM); L('m2', 'প্রায় ২ মিলিসেকেন্ড', [0.25, 1.91, -0.4], 0.66, 1933, YEL); break;
    case 'end': A('th', thought, { t: q((f - 2070) * 0.01, 2) }, [0.42, 2.2, 0.3], 0.5, 2076, 2121); break;
  }
  return out;
};
