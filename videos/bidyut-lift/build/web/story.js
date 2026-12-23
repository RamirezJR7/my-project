// "পুরো দেশে বিদ্যুৎ চলে গেলে কী হবে?" (bidyut-lift): JR 3D short. Timed to voice.wav (74.02 s, one take) + 1.4 s tail.
// Phrase times: work/phrases.json. Visual beats land 0-3 frames before their word.
import { M as E, camFromKeys, idle, blinkAt, q, clamp, lerp, ramp } from './motion.js';
import { CAST } from './cast.js';
import { phoneB, harican, finger, clockP, updown, say, tear } from './props.js';
export const FPS = 30, TOTAL = 2262, DECK = 0;
export const LANG = 'bn';
export const TEXT = {
  alarm: 'অ্যালার্ম', liftRule: ['আটকে গেলে', 'অ্যালার্ম চাপুন', 'অপেক্ষা করুন'], capacity: '৬ জন · ৪৫০ কেজি', notice: 'নোটিশ', notice2: 'ধূমপান নিষেধ', noPull: 'টানবেন না', lift: 'লিফট', guard: 'নিরাপত্তা', board1: 'নোটিশ', board2: 'লিফট চেক: শনিবার',
  floor: ' তলা', photo: 'মা ও রাফি', save: 'পানি বাঁচান', ward: 'ওয়ার্ড ৩', stair: 'সিঁড়ি', noDoor: 'দরজা টানবেন না', noWater: 'পানি নেই', noSignal: 'নেটওয়ার্ক নেই', twoYears: '২ বছর সিঁড়ি ভাঙেননি',
};
export const bnDigits = (n) => String(n).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d]);

export const SHOTS = [
  { id: 'hook', set: 'lift', a: 0, b: 158, light: 'dark' },
  { id: 'cut', set: 'cut', a: 159, b: 360, light: 'cutnight' },
  { id: 'panel', set: 'panel', a: 361, b: 397, light: 'dark' },
  { id: 'lobby', set: 'lobby', a: 398, b: 431, light: 'lobby' },
  { id: 'call', set: 'lift', a: 432, b: 509, light: 'dark' },
  { id: 'maCall', set: 'cut', a: 510, b: 600, light: 'cutnight' },
  { id: 'cutoff', set: 'lift', a: 601, b: 655, light: 'dark' },
  { id: 'city', set: 'city', a: 656, b: 766, light: 'city' },
  { id: 'lamps', set: 'city', a: 767, b: 822, light: 'city' },
  { id: 'tap', set: 'tap', a: 823, b: 863, light: 'kitchen' },
  { id: 'towers', set: 'towers', a: 864, b: 911, light: 'dusk' },
  { id: 'map', set: 'map', a: 912, b: 1111, light: 'map' },
  { id: 'die', set: 'lift', a: 1112, b: 1168, light: 'dark' },
  { id: 'door', set: 'door', a: 1169, b: 1311, light: 'dark' },
  { id: 'shaft', set: 'cut', a: 1312, b: 1415, light: 'cutnight' },
  { id: 'wait', set: 'lift', a: 1416, b: 1500, light: 'darker' },
  { id: 'light', set: 'door', a: 1501, b: 1643, light: 'darker' },
  { id: 'voice', set: 'door', a: 1644, b: 1726, light: 'darker' },
  { id: 'stairA', set: 'stairs', a: 1727, b: 1787, light: 'stairs' },
  { id: 'stairB', set: 'stairs', a: 1788, b: 1864, light: 'stairs' },
  { id: 'relight', set: 'city', a: 1865, b: 1911, light: 'city' },
  { id: 'hug', set: 'landing', a: 1912, b: 1986, light: 'home' },
  { id: 'lantern', set: 'city', a: 1987, b: 2124, light: 'city' },
  { id: 'end', set: 'landing', a: 2125, b: 2261, light: 'home' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const smooth = E.smooth;

// ---------- lights ----------
const night = { noShadow: true, vig: 0.42, az: 60, el: 55, fogNear: 60, fogFar: 260, fog: '#141c3a', skyTop: '#050918', skyHor: '#22306a', sat: 1.06, shadowExt: 6 };
export const LIGHTS = {
  dark: { ...night, sky: '#5a74c8', ground: '#141a30', hemi: 0.62, sun: '#8fa8ff', sunI: 0.35, gain: '#eaf0ff', vig: 0.55 },
  darker: { ...night, sky: '#5068b8', ground: '#10152a', hemi: 0.5, sun: '#8fa8ff', sunI: 0.28, gain: '#eaf0ff', vig: 0.55 },
  cutnight: { ...night, sky: '#8298e0', ground: '#2a3050', hemi: 0.85, sun: '#a8bcff', sunI: 0.75, az: 80, el: 35, vig: 0.4 },
  lobby: { ...night, noShadow: false, sky: '#7088d0', ground: '#1c2340', hemi: 0.75, sun: '#b8c8ff', sunI: 0.9, az: 60, el: 40 },
  city: { ...night, sky: '#7a90d8', ground: '#1a2040', hemi: 0.9, sun: '#c0ccff', sunI: 0.7, fogNear: 80, fogFar: 330, fog: '#1a2550', skyHor: '#33448a', vig: 0.34 },
  kitchen: { ...night, noShadow: false, sky: '#8aa0e0', ground: '#2a3050', hemi: 0.95, sun: '#c8d4ff', sunI: 1.2, az: 40, el: 50, shadowExt: 3 },
  dusk: { ...night, sky: '#a898d8', ground: '#2a2a48', hemi: 1.0, sun: '#ffb088', sunI: 1.0, az: 200, el: 12, fog: '#5a4a7a', fogNear: 40, fogFar: 170, skyTop: '#141a44', skyHor: '#8a5a9a', vig: 0.34 },
  map: { ...night, sky: '#a8b8f0', ground: '#2a3050', hemi: 1.1, sun: '#fff0d8', sunI: 1.3, az: 60, el: 50, vig: 0.36 },
  stairs: { ...night, sky: '#6078c0', ground: '#181e36', hemi: 0.62, sun: '#90a4f0', sunI: 0.4, vig: 0.46 },
  home: { ...night, noShadow: false, sky: '#fff0d4', ground: '#8a7058', hemi: 1.2, sun: '#ffe4b8', sunI: 1.4, az: 70, el: 48, gain: '#fff6ea', vig: 0.26, shadowExt: 5 },
};
export const lightFor = (S, f) => ({ ...LIGHTS[S.light] });

// ---------- the mother's walk down the stairs: t in half flights (10 = 3rd floor) ----------
const stairPos = (t) => { const k = Math.floor(t), u = t - k, y0 = 15 - k * 1.5, dir = k % 2 === 0 ? 1 : -1, w = clamp((u - 0.12) / 0.76); return { x: dir * (-2.45 + 4.9 * (u < 0.12 ? u / 0.12 * 0.09 : u > 0.88 ? 0.91 + (u - 0.88) / 0.12 * 0.09 : 0.09 + w * 0.82)), y: y0 - 1.5 * w, z: k % 2 === 0 ? -0.35 : -1.15, dir }; };
const stairT = (f) => f < 1788 ? 0.1 + 0.52 * ramp(f, 1727, 1787) : 0.62 + 9.28 * E.smooth(ramp(f, 1786, 1864));

// ---------- cameras ----------
const P = (pos, look, fov, f, x = {}) => ({ f, pos, look, fov, ...x });
const CAMS = {
  hook: [P([0.06, 1.5, 1.6], [0.04, 1.4, -0.7], 50, 0), P([0.04, 1.5, 1.2], [0.04, 1.42, -0.7], 50, 158)],
  cut: [P([-1.5, 8.6, 8.2], [-2.0, 8.3, -1.7], 48, 159), P([-1.7, 8.7, 5.9], [-2.15, 8.55, -1.7], 48, 206), P([1.7, 22.8, 8.0], [1.7, 22.5, -2], 50, 238), P([1.9, 22.4, 3.0], [1.95, 22.35, -2], 46, 360)],
  panel: [P([0.25, 1.35, 2.3], [0.05, 1.42, 0], 48, 361), P([0.12, 1.2, 1.7], [0.03, 1.3, 0], 46, 397)],
  lobby: [P([0.2, 1.7, 3.2], [0.1, 1.6, -3.2], 52, 398), P([0.1, 1.65, 2.3], [0.05, 1.6, -3.2], 52, 431)],
  call: [P([-0.2, 1.48, 1.5], [0.03, 1.42, -0.7], 50, 432), P([0.12, 1.48, 1.15], [0.04, 1.44, -0.7], 50, 509)],
  maCall: [P([1.4, 22.5, 1.7], [1.75, 22.4, -2], 46, 510), P([1.55, 22.5, 1.2], [1.8, 22.45, -2], 44, 600)],
  cutoff: [P([0.2, 1.48, 1.45], [0.06, 1.42, -0.7], 50, 601), P([0.1, 1.48, 1.0], [0.07, 1.44, -0.7], 50, 655)],
  city: [P([2, 30, 34], [0, 4, -50], 52, 656), P([-2, 38, 44], [0, 2, -52], 52, 766)],
  lamps: [P([2.5, 11, 24], [0, 4, -30], 52, 767), P([1.0, 7.5, 16], [0, 4.5, -36], 52, 822)],
  tap: [P([0.15, 1.85, 2.3], [0.0, 1.42, -0.2], 48, 823), P([0.08, 1.75, 1.9], [0.0, 1.42, -0.2], 48, 863)],
  towers: [P([0.5, 19, 21], [0.3, 17, -25], 52, 864), P([-0.4, 21, 17], [0.3, 17.5, -25], 52, 911)],
  map: [P([0, 0.0, 12.2], [0.1, 0.15, 0], 50, 912), P([0, -1.1, 11.2], [0.1, 0.15, 0], 50, 1111)],
  die: [P([-0.1, 1.5, 1.5], [0.04, 1.42, -0.7], 50, 1112), P([0.0, 1.5, 1.1], [0.04, 1.44, -0.7], 50, 1168)],
  door: [P([0.0, 1.5, 1.6], [0.2, 1.35, -1.4], 50, 1169), P([0.05, 1.48, 1.2], [0.24, 1.38, -1.4], 50, 1262), P([0.2, 1.5, 0.9], [0.3, 1.45, -1.4], 50, 1311)],
  shaft: [P([-1.6, 8.7, 6.4], [-2.2, 8.4, -1.7], 48, 1312), P([-1.8, 8.6, 5.6], [-2.25, 8.35, -1.7], 48, 1415)],
  wait: [P([0.35, 1.9, 1.5], [0.0, 1.35, -0.9], 52, 1416), P([0.2, 1.8, 1.25], [0.0, 1.35, -0.9], 52, 1500)],
  light: [P([0.0, 1.5, 1.6], [0.16, 1.36, -1.4], 50, 1501), P([0.05, 1.5, 1.25], [0.18, 1.4, -1.4], 50, 1643)],
  voice: [P([0.15, 1.55, 1.6], [0.17, 1.55, -1.4], 50, 1644), P([0.15, 1.55, 1.25], [0.17, 1.55, -1.4], 50, 1726)],
  relight: [P([-10, 24, 30], [2, 5, -40], 52, 1865), P([-6, 32, 40], [2, 4, -44], 52, 1911)],
  hug: [P([0.15, 1.6, 1.9], [0.1, 1.5, -1.6], 50, 1912), P([0.08, 1.55, 1.2], [0.05, 1.48, -1.6], 48, 1986)],
  lantern: [P([6, 34, 42], [0, -4, -30], 52, 1987), P([2, 17, 13], [0, 3.4, -22], 48, 2124)],
  end: [P([0.05, 1.55, 2.3], [0.06, 1.42, -1.6], 48, 2125), P([0.02, 1.55, 2.0], [0.03, 1.45, -1.6], 48, 2261)],
};
const KICKS = [{ f: 377, a: 0.012 }, { f: 1326, a: 0.05 }, { f: 1190, a: 0.01 }, { f: 1206, a: 0.01 }];
const CUTS = SHOTS.slice(1).map((s) => s.a);
export const camAt = (f) => {
  const S = shotAt(f); let c;
  if (S.id === 'stairA') { const p = stairPos(stairT(f)), t = ramp(f, 1727, 1787); c = { pos: [lerp(p.x + 0.7, p.x * 0.8 + 0.4, t), p.y + 1.35, lerp(3.0, 2.5, t)], look: [p.x + 0.12, p.y + 1.3, -0.5], fov: 46, roll: 0 }; }
  else if (S.id === 'stairB') { const p = stairPos(stairT(f)), t = E.easeOut(ramp(f, 1788, 1806)); c = { pos: [p.x * 0.6, p.y + 1.6, lerp(4.0, 7.6, t)], look: [p.x * 0.6, p.y + 1.1, -0.7], fov: 50, roll: 0 }; }
  else c = camFromKeys(CAMS[S.id], f, { kicks: KICKS });
  c.flash = 0; for (const k of CUTS) { const d = f - k; if (d >= 0 && d < 4 && k !== 1112) c.flash = Math.max(c.flash, 0.03 * (1 - d / 4)); }
  if (f >= 1870 && f < 1878) c.flash = Math.max(c.flash, 0.35 * (1 - (f - 1870) / 8));
  return c;
};

// ---------- lens ----------
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => { const S = shotAt(f), C = camAt(f);
  if (['hook', 'call', 'cutoff', 'die', 'hug', 'end', 'voice'].includes(S.id)) return { focus: Math.abs(C.pos[2] - (S.set === 'landing' ? -1.4 : -0.7)), cinf: 6, near: 0.3 };
  return { focus: 10, cinf: 0 }; };

// ---------- world state ----------
const cityWave = (f, id) => (id === 'city' ? 1 - 1.12 * ramp(f, 668, 758) : 0);
const carY = (f) => { const b = 7.05; if (shotAt(f).id !== 'shaft') return b; const d = f - 1326; return d < 0 ? b : b - 0.55 * E.spring(d / 30, 2.2, 4); };
const phoneGlow = (p, k = 1) => ({ pl: { p, c: '#9fc4ff', i: 1.5 * k, d: 4 }, g: { p, s: 1.1, c: '#6f9cff', o: 0.32 * k } });
const RH = [0.28, 1.5, -0.62]; // phone in Rafi's hand (hold pose), hook
const maHand = (x, y, z, s = 0.92) => [x + 0.32 * s, y + 1.0 * s, z + 0.12];
const flick = (f) => 1 + 0.06 * Math.sin(f * 0.9) + 0.04 * Math.sin(f * 2.3);
const TW = [[-2.6, -3, 21], [4.2, -9, 22], [-7, -16, 24], [1.2, -22, 25], [9.5, -24, 25], [-12, -32, 26], [-3.5, -38, 27], [6.5, -42, 27], [15, -46, 27], [-17, -52, 27], [0, -58, 28], [11, -64, 28]].map(([x, z, y]) => [x, y + 0.3, z]);
export const worldAt = (f) => {
  const S = shotAt(f), W = { carY: carY(f), press: f >= 377, gap: 0, gold: 0, mapK: 0, pl: [], glows: [], cityOn: () => false, twOn: () => true };
  const addL = (p, c, i, d, gs, go, gz) => { W.pl.push({ p, c, i, d }); if (gs) W.glows.push({ p: gz === undefined ? p : [p[0], p[1], gz], s: gs, c, o: go }); };
  switch (S.id) {
    case 'hook': case 'call': addL([0.3, 1.45, -0.35], '#a8c8ff', 1.7, 4, 1.7, 0.4, -0.95); break;
    case 'cutoff': addL([0.35, 1.45, -0.35], '#ffb0a8', 1.5, 4, 1.7, 0.38, -0.95); break;
    case 'die': { const k = f < 1134 ? (Math.floor(f / 3) % 2 ? 1 : 0.45) * (f < 1122 ? 1 : 0.7) : 0; if (k) addL([0.3, 1.45, -0.35], '#a8c8ff', 1.6 * k, 4, 1.7, 0.4 * k, -0.95); break; }
    case 'cut': case 'maCall': case 'shaft':
      addL([-1.95, carY(f) + 1.45, -1.0], S.id === 'shaft' ? '#ff9a88' : '#a8c8ff', S.id === 'shaft' ? 2.4 : 2.2, 6, 2.2, 0.3, -2.3); addL([2.0, 21.9, -2.6], '#ffc878', 1.5, 6, 0.9, 0.35);
      if (S.id === 'maCall') addL([2.05, 22.5, -1.6], '#b8f0c8', 1.0, 3, 0.8, 0.3, -2.1); break;
    case 'panel': addL([0.5, 1.3, 0.9], '#b8ccff', 1.6, 5); if (f >= 377) addL([0, 1.0, 0.3], '#ff6a5a', 1.6, 3, 1.1, 0.3 + 0.2 * Math.sin(f * 0.8)); break;
    case 'lobby': { const k = Math.floor(f / 5) % 2 ? 1 : 0.35; addL([-1.15, 2.3, -2.9], '#ff5a4a', 2.2 * k, 6, 1.3, 0.5 * k); break; }
    case 'city': W.cityOn = (k) => { const w = cityWave(f, 'city'); return k < w; }; break;
    case 'relight': { const w = 1.15 * E.easeOut(ramp(f, 1870, 1903)); W.cityOn = (k) => 1 - k < w; break; }
    case 'lantern': { const p = [0, 11.5, -16.5]; addL(p, '#ffc45a', 26, 60, 9 * flick(f), 0.6); W.glows.push({ p, s: 26 * flick(f), c: '#ff9a30', o: 0.36 }); break; }
    case 'towers': for (let i = 0; i < 12; i++) { const t = TW[i]; if (f < 874 + i * 2.8 && Math.floor(f / 6 + i) % 2 === 0 || f < 868) W.glows.push({ p: t, s: 2.4 + i * 0.12, c: '#ff4a3a', o: 0.8 }); } W.twOn = (i) => f < 874 + i * 2.8 && (Math.floor(f / 6 + i) % 2 === 0 || f < 868); break;
    case 'map': W.mapK = 1.05 * smooth(ramp(f, 975, 1062)); break;
    case 'door': { const pull = smooth(ramp(f, 1182, 1212)) * (1 - smooth(ramp(f, 1284, 1300))); W.gap = 0.10 * pull + 0.008 * Math.sin(f * 1.7) * pull; addL([0.4, 1.2, 0.3], '#90a8f0', 0.8, 4); break; }
    case 'light': case 'voice': { W.gap = 0.07; W.gold = smooth(ramp(f, 1520, 1580)) * flick(f) * 0.95; addL([0, 1.4, -1.5], '#ffb850', 3.0 * W.gold, 6, 1.6, 0.6 * W.gold); W.glows.push({ p: [0, 1.3, -1.55], s: 3.4, c: '#ff9a30', o: 0.3 * W.gold }); break; }
    case 'stairA': case 'stairB': { const p = stairPos(stairT(f)), h = [p.x + 0.38, p.y + 0.86, p.z + 0.06]; addL(h, '#ffb850', 3.4 * flick(f), 8, S.id === 'stairB' ? 2.4 : 1.1, S.id === 'stairB' ? 0.6 : 0.45); W.glows.push({ p: h, s: 4.2, c: '#ff8a20', o: S.id === 'stairB' ? 0.25 : 0.12 });
      if (S.id === 'stairB') for (let k = 1; k < stairT(f); k++) { const s = stairPos(k + 0.001); W.glows.push({ p: [s.x, s.y + 0.8, -0.6], s: 1.6, c: '#ffae40', o: 0.28 * clamp(1 - (stairT(f) - k) / 4) }); } break; }
    case 'hug': case 'end': W.glows.push({ p: [-0.78, 0.98, -1.1], s: 1.5 * flick(f), c: '#ffb040', o: 0.5 }); W.pl.push({ p: [-0.78, 1.0, -0.9], c: '#ffb850', i: 1.4, d: 4 }); W.glows.push({ p: [0.3, 2.75, -1.55], s: 1.4, c: '#fff0c0', o: 0.5 }); break;
    case 'wait': addL([0.6, 2.2, 0.6], '#8098e8', 0.7, 5); break;
  }
  if (S.id === 'city' || S.id === 'lamps' || S.id === 'relight') { const n = 32; for (let i = 0; i < n; i++) { const z = 16 - Math.floor(i / 2) * 9, s = i % 2 ? 1 : -1, r = Math.floor(i / 2);
    const on = S.id === 'city' ? true : S.id === 'lamps' ? f < 818 - r * 0 - (15 - r) * 2.7 - 2 : f > 1872 + r * 1.6; if (on) W.glows.push({ p: [s * 6.1, 5.45, z], s: 3.4, c: '#ffc060', o: 0.85 }); } }
  return W;
};

// ---------- actors ----------
/** Darkness on a card: a soft light pool at (x, y) in card units, dark blue outside it. */
const shadeCard = (p, s) => { const g = p.g; g.save(); g.setTransform(2, 0, 0, 2, 0, 0); g.globalCompositeOperation = 'source-atop'; const gr = g.createRadialGradient(s.x, s.y, s.r0, s.x, s.y, s.r1); gr.addColorStop(0, `rgba(${s.lit || '255,255,255'},${s.k || 0})`); gr.addColorStop(0.12, 'rgba(8,12,40,0)'); gr.addColorStop(1, `rgba(8,12,40,${s.a})`); g.fillStyle = gr; g.fillRect(0, 0, 600, 1000); g.restore(); };
const C = (T, who, o, pos, extra, f, seed) => {
  const id = idle(f, seed), opts = { seed, blink: blinkAt(f, seed), bob: q(id.bob, 3), tilt: q(id.tilt, 1), headTilt: q(id.headTilt, 1), ...o };
  const s = (CAST[who].scale || 1) * (extra.s || 1), { hold, shade } = extra;
  return { key: who + JSON.stringify([opts, hold, shade]), draw: (p) => { T.romanFront(p, CAST[who].O, opts); if (shade) shadeCard(p, shade);
    if (hold) { const [hx, hy] = T.LAST.arms[hold.side ?? 1], g = p.g; g.save(); g.translate(hx + (hold.dx || 0), hy + (hold.dy || 0)); g.rotate(hold.rot || 0); g.scale(hold.k, hold.k); (hold.kind === 'lamp' ? harican : phoneB)(g, hold.o || {}); g.restore();
      p.ell(hx, hy, 11, 11, CAST[who].O.skin, 3.5); } }, x: pos[0], y: pos[1] ?? 0, z: pos[2], ...extra, s };
};
const shake = (f, f0, f1, amp = 9) => (f >= f0 && f < f1 ? q(amp * Math.sin((f - f0) * 0.6), 1) : 0);
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [], lit = { x: 380, y: 330, r0: 60, r1: 560, a: 0.72 };
  const add = (who, o, pos, seed, extra = {}) => out.push(C(T, who, o, pos, extra, f, seed));
  const ph = (st, k = 0.3, t = 0) => ({ kind: 'phone', k, dy: -k * 235, o: { st, t } });
  const lamp = (k = 0.62) => ({ kind: 'lamp', k, o: { t: q((f % 20) / 20, 1) } });
  switch (S.id) {
    case 'hook': add('rafi', { expr: f < 70 ? 'shock' : 'nervous', L: 'hang', R: 'hold', lift: 0.46, look: 0.35 }, [-0.17, 0, -0.7], 11, { shade: lit, hold: ph('batt', 0.37, Math.floor(f / 10) % 2) }); break;
    case 'cut': case 'maCall': case 'shaft':
      add('rafi', { expr: S.id === 'shaft' ? 'shock' : 'nervous', L: S.id === 'shaft' ? 'up' : 'hang', R: S.id === 'shaft' ? 'up' : 'hold', lift: 0.4 }, [-2.3, carY(f) + 0.08, -1.7], 11, { s: 0.9, tint: '#c8d4ff', blob: false, hold: S.id === 'shaft' ? undefined : ph('batt', 0.3) });
      if (S.id === 'maCall') add('ma', { expr: f < 545 ? 'relief_open' : f < 585 ? 'nervous' : 'shock', L: 'hang', R: 'cheek' }, [1.75, 21, -1.9], 71, { tint: '#f0e0d8', blob: false, shade: { x: 360, y: 330, r0: 80, r1: 620, a: 0.6 }, hold: { kind: 'phone', k: 0.2, dy: 0, rot: 0.2, o: { st: 'dead' } } });
      else if (S.id === 'cut') add('ma', { expr: f < 292 ? 'nervous' : 'pained', L: f >= 292 ? 'belly' : 'hang', R: 'hang', tilt: f >= 292 ? 4 : 0 }, [1.75, 21, -1.9], 71, { tint: '#e4d8e0', blob: false, shade: { x: 380, y: 420, r0: 80, r1: 620, a: 0.55 } });
      break;
    case 'call': add('rafi', { expr: 'nervous', L: 'hang', R: 'hold', lift: 0.46, look: 0.3 }, [-0.17, 0, -0.7], 11, { shade: lit, hold: ph('calling', 0.34, q((f % 24) / 24, 1)) }); break;
    case 'cutoff': add('rafi', { expr: f < 612 ? 'nervous' : 'shock', L: f >= 625 ? 'temple' : 'hang', R: 'hold', lift: 0.46, look: 0.3 }, [-0.14, 0, -0.7], 11, { shade: lit, hold: ph(f < 608 ? 'calling' : 'cut', 0.36) }); break;
    case 'die': { const on = f < 1134; add('rafi', { expr: on ? 'nervous' : 'shock', L: 'hang', R: 'hold', lift: 0.46, look: 0.3 }, [-0.17, 0, -0.7], 11, { shade: on ? lit : { x: 300, y: 300, r0: 20, r1: 520, a: 0.86 }, hold: ph(on ? 'batt' : 'dead', 0.35, Math.floor(f / 3) % 2) }); break; }
    case 'door': { const pull = f >= 1180 && f < 1284, realise = f >= 1270; const jit = pull && !realise ? 0.012 * Math.sin(f * 1.7) : 0;
      add('rafi', { expr: realise ? 'shock' : pull ? 'pained' : 'nervous', L: pull ? 'pull' : realise ? 'up' : 'hang', R: realise ? 'up' : 'hang', tilt: pull && !realise ? q(6 + 2 * Math.sin(f * 0.5), 1) : 0 }, [0.36 + jit, 0, -1.02], 11, { shade: { x: 260, y: 330, r0: 80, r1: 620, a: 0.6 } }); break; }
    case 'wait': add('rafi', { expr: 'nervous', L: 'cross', R: 'cross', headTilt: q(5 * Math.sin(f * 0.05), 1) }, [-0.05, 0, -1.0], 11, { shade: { x: 300, y: 300, r0: 60, r1: 640, a: 0.66 } }); break;
    case 'light': { const k = smooth(ramp(f, 1520, 1580)); add('rafi', { expr: f < 1535 ? 'nervous' : 'shock', L: f >= 1560 ? 'pull' : 'hang', R: 'hang', look: -0.4 }, [0.4, 0, -0.95], 11, { shade: { x: 130, y: 380, r0: 60, r1: 640, a: q(0.7 - 0.25 * k, 2), lit: '255,190,90', k: q(0.45 * k, 2) } }); break; }
    case 'voice': add('rafi', { expr: f < 1664 ? 'shock' : f < 1701 ? 'relief_open' : 'grin', L: 'hang', R: f >= 1690 ? 'belly' : 'hang', look: -0.4 }, [0.42, 0, -0.75], 11, { shade: { x: 110, y: 380, r0: 60, r1: 680, a: 0.42, lit: '255,190,90', k: 0.45 } }); break;
    case 'stairA': case 'stairB': { const t = stairT(f), p = stairPos(t), step = Math.abs(Math.sin(t * Math.PI * 8)); add('ma', { expr: S.id === 'stairA' ? (f < 1760 ? 'pained' : 'nervous') : 'smile', L: S.id === 'stairA' ? 'hip' : 'hang', R: 'hold', lift: 0.1, tilt: q(3 * Math.sin(t * Math.PI * 8), 1) }, [p.x, p.y + 0.035 * step, p.z + 0.12], 71, { blob: false, tint: '#fff0da', hold: lamp(), shade: { x: 400, y: 560, r0: 120, r1: 720, a: 0.5, lit: '255,200,110', k: 0.25 } }); break; }
    case 'hug': { const k = E.easeOut(ramp(f, 1914, 1940)); add('rafi', { expr: f < 1930 ? 'relief_open' : 'smile_closed', L: 'pull', R: 'belly', tilt: q(-7 * k, 1), headTilt: q(-7 * k, 1) }, [lerp(0.75, 0.3, k), 0, -1.5], 11);
      add('ma', { expr: f < 1926 ? 'smile' : 'smile_closed', R: 'pull', L: 'hold', lift: 0, tilt: q(5 * k, 1), headTilt: q(6 * k, 1) }, [lerp(-0.38, -0.22, k), 0, -1.35], 71, { hold: { ...lamp(0.55), side: 0 } }); break; }
    case 'end': add('rafi', { expr: 'smile', L: 'hang', R: 'hold', lift: 0.4, headTilt: -3 }, [0.33, 0, -1.55], 11, { hold: ph('callma', 0.36, q((f % 24) / 24, 1)) });
      add('ma', { expr: 'smile', L: 'hold', R: 'hang', lift: 0, headTilt: 4 }, [-0.3, 0, -1.4], 71, { hold: { ...lamp(0.55), side: 0 } }); break;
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
export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  // pos = centre of the drawing; card origin is at its bottom (1.07 * s below the centre)
  const at = (p, s) => [p[0], p[1] - 1.07 * s, p[2]];
  const L = (key, t, pos, s, f0, bg, fg, f1 = 1e9) => { if (f >= f1 || f < f0) return; const k = pop(f, f0); if (k > 0.02) out.push(FX(key + k, label(t, bg, fg, k), at(pos, s), s)); };
  const A = (key, fn, o, pos, s, f0 = -1, f1 = 1e9, extra = {}) => { if (f < f0 || f >= f1) return; const k = f0 < 0 ? 1 : pop(f, f0); if (k > 0.02) out.push(FX(key + k + JSON.stringify(o), art(fn, o, k), at(pos, s), s, { order: 7, ...extra })); };
  switch (S.id) {
    case 'cut': L('b4', 'চার্জ ৪%', [-2.2, 10.1, -0.6], 1.15, 164, '#c0392b', '#ffffff', 222); L('m8', 'মা, ৮ তলা', [1.75, 23.45, -0.6], 1.0, 240, '#f2c14e', '#241726', 288); L('ty', TEXT.twoYears, [1.9, 23.3, -1.5], 1.05, 312, '#fbf5e6', '#241726'); break;
    case 'panel': { const d = f < 377 ? lerp(0.32, 0.03, smooth(ramp(f, 363, 376))) : 0.03 + 0.05 * smooth(ramp(f, 383, 395)); A('fg', finger, {}, [0.02 + d * 0.5, 0.97 - d * 0.6, 0.25 + d], 0.62); break; }
    case 'maCall': if (f >= 547) A('sy', say, { lines: ['বাবা, তুই', 'কোথায়?'] }, [1.55, 23.1, -1.6], 0.44, 547, 601); break;
    case 'tap': { const d = f - 826; if (d >= 0 && d < 12) A('dr' + d, tear, 0.9, [0, 1.27 - 0.0028 * d * d, -0.1], 0.1); if (f >= 840) { const e = Math.min(1, (f - 840) / 20); A('d2', tear, q(0.3 + 0.5 * e, 1), [0, 1.27 - 0.03 * e, -0.1], 0.08); } L('nw', TEXT.noWater, [0.0, 2.02, 0.1], 0.5, 830, '#c0392b', '#ffffff'); break; }
    case 'map': L('dt', '৪ অক্টোবর ২০২২', [1.1, 3.05, 0.6], 2.2, 971, '#fbf5e6', '#241726'); L('n1', '১৩ কোটি মানুষ', [1.1, 2.15, 0.7], 2.5, 1022, '#c0392b', '#ffffff', 1056); L('n2', 'প্রায় ৭ ঘণ্টা', [1.1, 2.15, 0.7], 2.5, 1056, '#f2c14e', '#241726'); break;
    case 'lantern': A('hl', harican, { t: q((f % 20) / 20, 1) }, [0, 10.6, -16], 8.5); break;
    case 'towers': L('ns', TEXT.noSignal, [0.0, 25, 0], 5.2, 873, '#c0392b', '#ffffff'); break;
    case 'shaft': if (f >= 1322) A('ud', updown, {}, [-1.35, 8.75, 0.3], 0.5, 1322); L('nd', TEXT.noDoor, [-2.1, 10.15, -0.6], 1.2, 1352, '#c0392b', '#ffffff'); break;
    case 'wait': A('ck', clockP, { a: q((f - 1416) / 26, 2) }, [0.42, 2.02, -0.9], 0.3); break;
    case 'voice': if (f >= 1660) A('vy', say, { flip: true, lines: f < 1678 ? ['রাফি!'] : f < 1699 ? ['ভয় পাস না'] : ['আমি এসেছি'] }, [0.06, 2.13, -0.9], 0.46, f < 1678 ? 1660 : f < 1699 ? 1678 : 1699); break;
    case 'hug': if (f > 1936) for (let i = 0; i < 2; i++) { const k = (((f - 1936 + i * 20) % 40) / 40); A('tr' + i + q(k, 2), tear, 0.7, [0.24 + i * 0.16, 1.44 - k * 0.2, -1.1], 0.05); } break;
  }
  return out;
};
