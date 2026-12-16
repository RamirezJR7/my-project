// "১৬ ডিসেম্বর ১৯৭১: রেসকোর্সের সেই বিকেল" — JR 3D short. voice.wav 84.58 s + 100 f follow-card outro, 30 fps, 2637 frames.
import { M as E, camFromKeys, idle, blinkAt, walk, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
export const FPS = 30, TOTAL = 2637, DECK = 0;
export const LANG = 'bn';
export const TEXT = {
  comment: 'হ্যাঁ, নাকি না?', nine: 'নয় মাস', village: 'গ্রামে গ্রামে', river: 'নদীতে', jungle: 'জঙ্গলে', joint: 'যৌথ বাহিনী', dhaka: 'ঢাকা', dec13: '১৩ ডিসেম্বর',
  table: 'সাধারণ একটা টেবিল', crowd: 'হাজার হাজার মানুষ', doc: 'আত্মসমর্পণের দলিল', victory: 'বিজয়!', udyan: 'সোহরাওয়ার্দী উদ্যান', soudho: 'জাতীয় স্মৃতিসৌধ, সাভার', nineM: 'নয় মাস',
};
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'calendar', set: 'room', a: 0, b: 136, light: 'warm71' },
  { id: 'course', set: 'racecourse', a: 137, b: 450, light: 'golden' },
  { id: 'village', set: 'village', a: 451, b: 575, light: 'dusk' },
  { id: 'river', set: 'river', a: 576, b: 622, light: 'riverDusk' },
  { id: 'forest', set: 'forest', a: 623, b: 712, light: 'night' },
  { id: 'camp', set: 'camp', a: 713, b: 950, light: 'dawn' },
  { id: 'map', set: 'wind', a: 951, b: 1160, light: 'mapDay' },
  { id: 'tableSet', set: 'racecourse', a: 1161, b: 1262, light: 'golden' },
  { id: 'crowd', set: 'racecourse', a: 1263, b: 1326, light: 'golden' },
  { id: 'sign', set: 'racecourse', a: 1327, b: 1460, light: 'golden' },
  { id: 'count', set: 'racecourse', a: 1461, b: 1595, light: 'goldenLate' },
  { id: 'celebrate', set: 'lane', a: 1596, b: 1785, light: 'dusk71' },
  { id: 'udyan', set: 'field', a: 1786, b: 1880, light: 'today' },
  { id: 'salute', set: 'salute', a: 1881, b: 2075, light: 'sunrise' },
  { id: 'soudho', set: 'soudho', a: 2076, b: 2180, light: 'morning' },
  { id: 'pen', set: 'racecourse', a: 2181, b: 2345, light: 'golden' },
  { id: 'outro', set: 'racecourse', a: 2346, b: 2636, light: 'goldenLate' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f < s.b + 1) || SHOTS[SHOTS.length - 1]; // < b+1: remapped (fractional) frames between b and the next a stay in their shot
const smooth = E.smooth;
export const shakeAt = () => 0;

// ---------- lights ----------
const base = { waterDeep: '#3d6f78', waterShal: '#7a9a6a', glint: '#e8f2e0', vig: 0.22 };
export const LIGHTS = {
  warm71: { ...base, az: 160, el: 30, sky: '#ffd9a8', ground: '#6a4a3a', hemi: 1.3, sun: '#ffd8a0', sunI: 1.4, fog: '#3a3046', fogNear: 40, fogFar: 200, skyTop: '#c88a50', skyHor: '#f0c890', sat: 0.85, gain: '#fff0d8', vig: 0.32, shadowExt: 7 },
  golden: { ...base, az: 230, el: 18, sky: '#e8c89a', ground: '#6a5a3a', hemi: 1.15, sun: '#ffc88a', sunI: 2.4, fog: '#e8cfa6', fogNear: 50, fogFar: 300, skyTop: '#7aa0d0', skyHor: '#f4d3a2', sunDisc: '#fff2c8', sunSize: 0.004, sat: 0.92, gain: '#fff4e2', vig: 0.26, shadowExt: 18 },
  goldenLate: { ...base, az: 240, el: 8, sky: '#d8a88a', ground: '#5a4a3a', hemi: 1.05, sun: '#ffa868', sunI: 2.2, fog: '#e0b490', fogNear: 50, fogFar: 300, skyTop: '#5a70b0', skyHor: '#f8b888', sunDisc: '#ffe0b0', sunSize: 0.005, sat: 0.95, vig: 0.28, shadowExt: 20 },
  dusk: { ...base, az: 250, el: 5, sky: '#b090a8', ground: '#4a3a40', hemi: 1.0, sun: '#ff9a60', sunI: 1.8, fog: '#c49088', fogNear: 30, fogFar: 200, skyTop: '#3b3f7a', skyHor: '#ff9e6e', sunDisc: '#ffe0b0', sunSize: 0.005, sat: 1.0, vig: 0.3, shadowExt: 20 },
  riverDusk: { ...base, az: 250, el: 4, sky: '#b090a8', ground: '#4a3a40', hemi: 1.0, sun: '#ff9a60', sunI: 1.8, fog: '#c49088', fogNear: 40, fogFar: 300, skyTop: '#3b3f7a', skyHor: '#ff9e6e', sunDisc: '#ffe0b0', sunSize: 0.006, sat: 1.0, vig: 0.3, shadowExt: 20, waterDeep: '#3a4a6a', waterShal: '#9a7a8a', glint: '#ffd8b0' },
  night: { ...base, az: 40, el: 40, sky: '#4a5a8a', ground: '#1a1a2a', hemi: 0.9, sun: '#b8c8f0', sunI: 1.1, fog: '#182038', fogNear: 10, fogFar: 60, skyTop: '#0a1028', skyHor: '#1c2a50', sat: 0.9, vig: 0.36, shadowExt: 12 },
  dawn: { ...base, az: -60, el: 8, sky: '#e0b8b0', ground: '#5a5060', hemi: 1.1, sun: '#ffc8a0', sunI: 1.8, fog: '#e8c8c0', fogNear: 40, fogFar: 260, skyTop: '#7a90c8', skyHor: '#ffc8a8', sunDisc: '#fff0d0', sunSize: 0.004, sat: 0.98, vig: 0.24, shadowExt: 14 },
  mapDay: { ...base, az: 200, el: 38, sky: '#d0c8b0', ground: '#6a6a4a', hemi: 1.15, sun: '#fff0d0', sunI: 2.0, fog: '#d8d0b8', fogNear: 60, fogFar: 260, skyTop: '#8aa8d0', skyHor: '#e0d8c0', sat: 1.0, shadowExt: 45 },
  dusk71: { ...base, az: 100, el: 20, sky: '#e0a888', ground: '#5a4a3a', hemi: 1.15, sun: '#ffb070', sunI: 1.8, fog: '#d8a888', fogNear: 20, fogFar: 120, skyTop: '#5a6aa8', skyHor: '#f8b090', sat: 0.98, vig: 0.26, shadowExt: 12 },
  today: { ...base, az: 140, el: 50, sky: '#c4d6f2', ground: '#8a8262', hemi: 1.15, sun: '#fff1dc', sunI: 2.3, fog: '#cadcf0', fogNear: 60, fogFar: 420, skyTop: '#3f80d4', skyHor: '#c3daf2', sat: 1.1, shadowExt: 18 },
  sunrise: { ...base, az: -90, el: 6, sky: '#f0b8a8', ground: '#6a5a6a', hemi: 1.1, sun: '#ffc890', sunI: 2.2, fog: '#f4c0a0', fogNear: 50, fogFar: 300, skyTop: '#6a8ad0', skyHor: '#ffb88a', sunDisc: '#fff2c8', sunSize: 0.005, sat: 1.08, vig: 0.22, shadowExt: 16 },
  morning: { ...base, az: -60, el: 22, sky: '#d8e0ec', ground: '#7a7a6a', hemi: 1.2, sun: '#fff0d8', sunI: 2.2, fog: '#dfe6ee', fogNear: 60, fogFar: 320, skyTop: '#5a8ad0', skyHor: '#dce8f2', sat: 1.05, shadowExt: 24 },
};
export const lightFor = (S, f) => ({ ...LIGHTS[S.light] });

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const CAMS = {
  calendar: [P([0.95, 1.75, 0.4], [1.0, 1.85, -3.3], 42, 0), P([0.95, 1.8, -0.2], [1.0, 1.9, -3.3], 40, 136)],
  course: [P([0, 18, 26], [0, 1, -6], 46, 137), P([0, 9, 15], [0, 1, -3], 46, 250), P([1.2, 1.55, 4.8], [0.4, 0.7, -0.5], 44, 300), P([1.1, 1.55, 4.4], [0.4, 0.7, -0.5], 43, 450)],
  village: [P([0.8, 1.6, 4.5], [0.4, 1.0, -6], 46, 451), P([0.6, 1.65, 3.8], [0.4, 1.05, -6], 45, 575)],
  river: [P([-1.0, 1.9, -6.5], [-3.0, 0.9, -14], 44, 576), P([-1.2, 1.9, -7.2], [-3.0, 0.9, -14], 43, 622)],
  forest: [P([0.4, 1.4, 3.2], [0.2, 0.9, -4], 46, 623), P([0.3, 1.4, 2.6], [0.2, 0.9, -4], 44, 712)],
  camp: [P([0.3, 1.6, 5.0], [0.3, 1.0, -2.0], 44, 713), P([0.25, 1.55, 4.4], [0.3, 0.95, -2.0], 42, 880), P([0.5, 2.4, 6.5], [0.3, 1.5, -4.0], 48, 950)],
  map: [P([6, 31, 40], [-1, 0, -4], 48, 951), P([5, 26, 33], [2, 0, 2], 48, 1160)],
  tableSet: [P([2.2, 1.6, 3.4], [0, 0.85, 0], 42, 1161), P([1.8, 1.5, 2.9], [0, 0.8, 0], 40, 1262)],
  crowd: [P([0, 3.5, 9.5], [0, 1.2, -1], 46, 1263), P([0, 7.5, 13.5], [0, 1.0, -3], 48, 1326)],
  sign: [P([0.2, 1.5, 1.0], [0.06, 0.7, 0.05], 40, 1327), P([0.18, 1.42, 0.85], [0.06, 0.7, 0.05], 38, 1460)],
  count: [P([-2.6, 2.0, 1.5], [-5.2, 1.8, -6.6], 42, 1461), P([-2.9, 2.0, 0.6], [-5.3, 1.85, -6.7], 40, 1595)],
  celebrate: [P([0.3, 1.5, 0.5], [0.0, 0.7, -8.0], 50, 1596), P([0.2, 1.55, -0.6], [0.0, 0.75, -8.0], 48, 1785)],
  udyan: [P([0.5, 1.7, 6.0], [0, 6, -30], 50, 1786), P([0.3, 2.0, 3.0], [0, 9, -30], 50, 1880)],
  salute: [P([5.5, 1.8, 4.5], [-0.5, 1.2, -6], 46, 1881), P([3.5, 1.7, 3.0], [-1.0, 1.2, -6], 44, 2075)],
  soudho: [P([0, 1.7, 7.5], [0, 4.5, -12], 50, 2076), P([0, 1.6, 4.0], [0, 3.5, -12], 50, 2180)],
  pen: [P([0.6, 1.3, 1.1], [0.05, 0.7, 0.05], 40, 2181), P([0.4, 1.2, 0.8], [0.05, 0.7, 0.05], 38, 2345)],
  outro: [P([0.4, 1.2, 0.8], [0.05, 0.7, 0.05], 38, 2346), P([0, 6, 9], [0, 1.0, -3], 48, 2470), P([0, 14, 20], [0, 1.5, -6], 50, 2636)],
};
const CUTS = SHOTS.slice(1).map((s) => s.a);
export const camAt = (f) => {
  const S = shotAt(f), c = camFromKeys(CAMS[S.id], f, { kicks: [] });
  c.flash = 0; for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 5) c.flash = Math.max(c.flash, (k === 137 || k === 1786 ? 0.8 : 0.28) * (1 - d / 5)); }
  if (S.id === 'map') c.shadowAt = [0, 0, 0];
  if (S.id === 'course' || S.id === 'crowd' || S.id === 'outro') c.shadowAt = [0, 0, -2];
  if (S.id === 'udyan') c.shadowAt = [0, 0, -15];
  if (S.id === 'soudho') c.shadowAt = [0, 0, -9];
  if (S.id === 'river') c.shadowAt = [-3, 0, -14];
  return c;
};
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f);
  switch (S.id) {
    case 'calendar': return { focus: dist(C.pos, f < 80 ? [1.0, 2.0, -3.35] : [-0.3, 1.0, 0.35]), cinf: 9 };
    case 'sign': case 'pen': return { focus: dist(C.pos, [0.08, 0.82, 0.05]), cinf: 12 };
    case 'tableSet': return { focus: dist(C.pos, [0, 0.9, 0]), cinf: 8 };
    case 'outro': return f < 2400 ? { focus: dist(C.pos, [0.08, 0.82, 0.05]), cinf: 10 } : { focus: 20, cinf: 0 };
    case 'camp': return { focus: dist(C.pos, [0.3, 1.4, -1.2]), cinf: 7 };
    case 'count': return { focus: dist(C.pos, [-5.4, 2.6, -7]), cinf: 6 };
  }
  return { focus: 10, cinf: 0 };
};

// ---------- world state ----------
export const worldAt = (f) => {
  const W = { sig: 0, pen: 0, count: 0, salute: 0, cal: 0, tableIn: 1, fall: 0, chunk: 0, fire: false, burn: 0 };
  W.sig = f < 1327 ? 0 : f < 2181 ? smooth(ramp(f, 1418, 1440)) : 1;
  W.pen = f >= 1327 && f < 1460 ? smooth(ramp(f, 1340, 1418)) : 0;
  W.count = Math.round(93000 * smooth(ramp(f, 1470, 1530)));
  W.salute = f < 1960 ? 0 : Math.min(31, Math.floor((f - 1960) / 3.4) + 1);
  W.tableIn = f >= 1161 && f < 1263 ? smooth(ramp(f, 1168, 1225)) : 1;
  return W;
};

// ---------- actors ----------
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: blinkAt(f, seed), bob: q(id.bob, 3), tilt: q(id.tilt, 1), headTilt: q(id.headTilt, 1), ...o };
  if (opts.cheer) { opts.L = opts.R = 'up'; opts.bob = q(opts.bob + 0.02 * Math.abs(Math.sin(f * 0.25 + seed)), 3); } delete opts.cheer;
  const s = (CAST[who].scale || 1) * (extra.s || 1);
  return { key: who + JSON.stringify(opts), draw: (p) => T.romanFront(p, CAST[who].O, opts), x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
const CROWD = ['man71', 'woman71', 'boy71', 'man71', 'woman71', 'mukti2', 'man71', 'mukti1'];
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  const tint = S.light === 'night' ? '#b8c0e0' : S.light === 'warm71' ? '#fff0d8' : S.light.startsWith('golden') ? '#fff0dc' : S.light.startsWith('dusk') || S.light === 'riverDusk' ? '#ffe2d0' : '#ffffff';
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, { tint, ...extra }, f, seed));
  const crowdRing = (n, R0, R1, cheer = false, front = true) => { for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * (front ? 1.0 : 2) + (front ? Math.PI * 0.0 : 0) - (front ? Math.PI : 0), r = R0 + ((i * 37) % 11) / 10 * (R1 - R0);
      const x = Math.cos(a) * r, z = Math.sin(a) * r * 0.8 - 1.5; if (!front && z > 1.0) continue; add(CROWD[i % CROWD.length], { expr: cheer ? 'smile' : (i % 3 ? 'neutral' : 'smile'), cheer: cheer && i % 2 === 0, L: 'hang', R: i % 5 === 0 ? 'wave' : 'hang', wv: q(Math.sin(f * 0.3 + i), 1) }, [x, 0, z], 100 + i); } };
  switch (S.id) {
    case 'course': {
      crowdRing(16, 4.2, 6.5);
      add('boy71', { expr: f < 257 ? 'neutral' : 'shock', L: f > 257 ? 'temple' : 'hang', R: 'hang', swirl: q((f * 0.3) % 6.28, 1) }, [0.9, 0, 0.95], 7);
      break; }
    case 'village': { for (let i = 0; i < 3; i++) { const w = walk(f, 451, 0.6); add(['mukti1', 'mukti3', 'mukti2'][i], { expr: 'stern', step: q((w.phase + i * 0.3) % 1, 2), facing: 1 }, [-1.2 + i * 1.1, 0, -4.2 - i * 0.9 + Math.min(w.dist * 0.4, 1.5)], 11 + i); } break; }
    case 'river': add('mukti1', { expr: 'stern', L: 'hang', R: 'hang' }, [-3.0, 0.45, -14.2], 11, { blob: false }); break;
    case 'forest': add('mukti2', { expr: 'stern', L: 'hang', R: 'point' }, [0.6, 0, -2.6], 12); add('mukti1', { expr: 'stern', L: 'hang', R: 'hang' }, [-0.7, 0, -3.6], 11); break;
    case 'camp': {
      const meet = smooth(ramp(f, 760, 840));
      add('mukti2', { expr: f < 856 ? 'neutral' : 'smile', L: 'hang', R: meet > 0.9 ? 'reach' : 'hang', lift: 0, facing: 1 }, [-0.55 + 0.15 * meet, 0, -1.2], 12);
      add('ally', { expr: f < 856 ? 'neutral' : 'smile', L: meet > 0.9 ? 'reach' : 'hang', R: 'hang', lift: 0, facing: -1 }, [1.25 - 0.15 * meet, 0, -1.25], 21);
      add('mukti1', { expr: 'smile', L: 'hang', R: 'hang' }, [-2.2, 0, -3.2], 11, { s: 0.95 });
      break; }
    case 'tableSet': {
      add('officerA', { expr: 'neutral', L: 'hang', R: 'hang' }, [-1.9, 0, -1.6], 31, { s: 0.95 }); add('ally', { expr: 'neutral', L: 'hang', R: 'hang' }, [1.9, 0, -1.7], 21, { s: 0.95 });
      crowdRing(10, 5.0, 7.0); break; }
    case 'crowd': crowdRing(30, 3.2, 8.5, false, false); add('officerA', { expr: 'neutral' }, [-0.6, 0, -1.1], 31); add('ally', { expr: 'neutral' }, [0.6, 0, -1.1], 21); break;
    case 'count': [[-8.5, -9.5], [-6.8, -10.2], [-3.8, -9.8], [-2.6, -10.6]].forEach(([x, z], i) => add(CROWD[i], { expr: 'neutral' }, [x, 0, z], 130 + i)); break;
    case 'celebrate': for (let i = 0; i < 7; i++) add(CROWD[(i + 2) % CROWD.length], { expr: 'smile', cheer: f > 1668 || i % 2 === 0, L: 'hang', R: 'wave', wv: q(Math.sin(f * 0.35 + i), 1) }, [0.35 + (i % 2 ? 1 : -1) * (0.45 + (i % 3) * 0.2), 0, -3.5 - i * 1.4], 120 + i); break;
    case 'udyan': add('rafi', { expr: 'smile', L: 'hang', R: 'hang' }, [-1.6, 0, -1.5], 3); add('meye', { expr: 'smile', L: 'wave', R: 'hang', wv: q(Math.sin(f * 0.3), 1) }, [-0.9, 0, -1.1], 61); add('ma', { expr: 'smile' }, [1.4, 0, -2.5], 71); break;
    case 'salute': ST_guards(f, add); break;
    case 'soudho': { const w = walk(f, 2076, 0.5); add('ma', { expr: 'neutral', L: 'reach', lift: 0, R: 'hang', step: q(w.phase, 2) }, [-2.0, 0, -2.2 - Math.min(w.dist * 0.5, 1.6)], 71); add('meye', { expr: 'neutral', L: 'hang', R: 'reach', lift: 0, step: q((w.phase + 0.5) % 1, 2) }, [-1.35, 0, -2.0 - Math.min(w.dist * 0.5, 1.6)], 61); add('rafi', { expr: 'neutral' }, [1.5, 0, -3.0], 3); break; }
    case 'outro': if (f > 2400) crowdRing(16, 4.2, 8.0, true, true); break;
  }
  return out;
};
const ST_guards = (f, add) => { for (let i = 0; i < 4; i++) add('guard', { expr: 'stern', L: 'hang', R: 'hang' }, [-4.5 + i * 3 + 0.9, 0, -5.2], 40 + i); };

// ---------- labels and effects ----------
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
const bubble = (txt, k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  g.fillStyle = '#241726'; g.beginPath(); g.arc(0, 0, 150, 0, 7); g.fill(); g.beginPath(); g.moveTo(-40, 120); g.lineTo(-90, 230); g.lineTo(30, 130); g.fill();
  g.fillStyle = '#ffffff'; g.beginPath(); g.arc(0, 0, 132, 0, 7); g.fill(); g.fillStyle = '#241726'; g.font = '800 200px BnSans'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 18); g.restore(); };
const commentIcon = (txt, k = 1) => (p) => { const g = p.g; g.save(); g.translate(300, 500); g.scale(k, k);
  g.fillStyle = '#241726'; g.beginPath(); g.roundRect(-260, -120, 520, 200, 40); g.fill(); g.beginPath(); g.moveTo(-150, 70); g.lineTo(-200, 170); g.lineTo(-80, 70); g.fill();
  g.fillStyle = '#ffd166'; g.beginPath(); g.roundRect(-246, -106, 492, 172, 30); g.fill();
  let s = 82; g.font = `800 ${s}px BnSans`; while (g.measureText(txt).width > 440) { s -= 4; g.font = `800 ${s}px BnSans`; }
  g.fillStyle = '#241726'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, -12); g.restore(); };
const flagCard = (k = 1, wv = 0) => (p) => { const g = p.g; g.save(); g.translate(300, 560); g.scale(k, k); g.fillStyle = '#5a3b2a'; g.fillRect(-150, -300, 12, 560);
  g.beginPath(); for (let i = 0; i <= 20; i++) { const x = -138 + i * 14, y = -300 + Math.sin(i * 0.5 + wv) * 10; i ? g.lineTo(x, y) : g.moveTo(x, y); } for (let i = 20; i >= 0; i--) { const x = -138 + i * 14, y = -130 + Math.sin(i * 0.5 + wv) * 10; g.lineTo(x, y); } g.closePath();
  g.fillStyle = '#006a4e'; g.fill(); g.lineWidth = 8; g.strokeStyle = '#241726'; g.stroke(); const cy = -215 + Math.sin(9 * 0.5 + wv) * 10; g.fillStyle = '#f42a41'; g.beginPath(); g.arc(-15, cy, 50, 0, 7); g.fill(); g.fillStyle = '#f2c14e'; g.beginPath(); g.ellipse(-15, cy, 20, 32, 0.3, 0, 7); g.fill(); g.restore(); };

export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  const L = (key, txt, pos, s, f0, bg, fg, f1 = 1e9) => { if (f >= f1) return; const k = pop(f, f0); if (k > 0.02) out.push(FX(key + k, label(txt, bg, fg, k), pos, s)); };
  switch (S.id) {
    case 'course':
      if (f >= 299) { const k = pop(f, 299); out.push(FX('cm' + k, commentIcon(TEXT.comment, k), [0.3, 1.2, 0.2], 0.62, { order: 7 })); }
      break;
    case 'village': L('nine', TEXT.nine, [0.3, 1.55, -1.5], 0.9, 470, '#c0392b', '#ffffff'); break;
    case 'camp': L('joint', TEXT.joint, [0.35, 1.45, -0.6], 0.75, 889, '#5a6b3c', '#ffffff'); break;
    case 'map': L('dhaka', TEXT.dhaka, [8, 4.5, 10], 4.5, 1086, '#c0392b', '#ffffff'); L('d13', TEXT.dec13, [-4, 1.5, -6], 6, 986); break;
    case 'tableSet': L('tbl', TEXT.table, [0.45, 0.95, 0.6], 0.5, 1226); break;
    case 'crowd': L('crowd', TEXT.crowd, [0, 2.6, 1.0], 1.8, 1280); break;
    case 'celebrate': for (let i = 0; i < 6; i++) { const z = -3 - i * 1.4, x = (i % 2 ? -1 : 1) * 0.9; out.push(FX('fl' + i + q(Math.sin(f * 0.2 + i), 1), flagCard(1, q(f * 0.25 + i, 1)), [x, 0.9, z], 0.7, { order: 5 })); }
      L('vic', TEXT.victory, [0.3, 1.75, -3.0], 0.9, 1668, '#006a4e', '#ffffff'); break;
    case 'udyan': L('ud', TEXT.udyan, [0, 2.6, -1.0], 0.75, 1836, '#fbf5e6'); break;
    case 'soudho': L('sd', TEXT.soudho, [0, 2.6, -1.0], 1.2, 2103, '#fbf5e6'); break;
    case 'outro': L('nm', TEXT.nineM, [0, 2.6, 1.0], 2.0, 2437, '#c0392b', '#ffffff'); break;
  }
  return out;
};
