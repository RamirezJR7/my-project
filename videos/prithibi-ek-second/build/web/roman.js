FACE.snore = { eye: ["dash", "dash"], brow: [0, -1], mouth: "o" };
FACE.stubborn = { eye: ["lid", "lid"], brow: [4, -3], mouth: "frown" };
FACE.squint = { eye: ["slit", "slit"], brow: [3, -2], mouth: "dash" };

export const LAST = {};
// ---------------- Roman-era cast (our own designs), built on the Pen / blob / face helpers above ----------------
const STEEL = "#aeb6bf", BRASS = "#d9a845", LEATHER = "#7a4a2a";
export const OUTFITS = {
  legion: { tunic: "#b8322f", cape: "#8f2228", skin: SKIN, helmet: true, armor: true, spear: true, shield: true },
  old: { tunic: "#9c4a3c", cape: "#6e3330", skin: "#f3d6bb", helmet: "old", armor: true, spear: true, shield: false, beard: "#f4f1ea", brows: "#f4f1ea" },
  toga: { tunic: "#f1ead8", skin: "#f5c9a0", toga: "#6b3c8f", hair: "#3b2a20", stout: true },
  civA: { tunic: "#4f7fb8", skin: "#f5c9a0", hair: "#5a3b2a" },
  civB: { tunic: "#d9a441", skin: SKIN, hair: "#2b211c", dress: "#c25a7a" },
  civC: { tunic: "#5d8a3a", skin: "#c99067", hair: "#1e1714", stout: true },
  workA: { tunic: "#8a5d3b", skin: "#f5c9a0", cap: "#c2733a", apron: "#d8c9a6" },
  workB: { tunic: "#3f6a6f", skin: "#ecd0b6", cap: "#5b4a8a", moustache: "#4a3020" },
};

/** galea: iron bowl, brass brow band, cheek guards, transverse red crest */
const galea = (p, H, cx, hc, light, thick, ow, old, u) => {
  const crest = old ? "#8d4b3f" : "#d2372f", bowl = old ? "#8f8a7e" : STEEL;
  // crest (behind the bowl top)
  const cy0 = hc - H.b * 0.98;
  const cr = ellPts(cx, cy0, 0.66 * 2 * H.a, 0.42 * 2 * H.b, 180, 360, 0, 40);
  cr.push([cx + 0.66 * 2 * H.a * 0.98, cy0 + 4 * u], [cx - 0.66 * 2 * H.a * 0.98, cy0 + 4 * u]);
  const crP = [...ellPts(cx, cy0 + 2 * u, 0.62 * 2 * H.a, 0.36 * 2 * H.b, 180, 360, 0, 40)];
  p.shadedFill(crP, crest, mul(crest, [0.7, 0.62, 0.7]), light, 0.62 * 2 * H.a, 0.3);
  p.clip(crP, () => { for (let i = -9; i <= 9; i++) p.stroke([[cx + i * 7.4 * u, cy0], [cx + i * 9.4 * u, cy0 - 0.62 * H.b * Math.cos(i / 11)]], 1.4 * u, mul(crest, [0.62, 0.55, 0.62])); });
  if (old) p.clip(crP, () => { for (let i = 0; i < 6; i++) p.ell(cx + (i - 3) * 22 * u, cy0 - 18 * u - (i % 2) * 10 * u, 9 * u, 5 * u, "#6f6a5e", 0); });
  p.inkRing(crP, ow * 0.85, thick);
  p.poly(rrect(cx - 10 * u, cy0 - 6 * u, cx + 10 * u, cy0 + 6 * u, 3 * u), BRASS, 2 * u);
  // bowl: upper head cap
  const bandY = hc - H.b * 0.42;
  const bp = ellPts(cx, bandY, H.a * 1.05, H.b * 0.66, 180, 360, 0, 48);
  p.shadedFill(bp, bowl, mul(bowl, [0.62, 0.64, 0.72]), light, H.a, 0.4);
  p.clip(bp, () => {
    p.stroke(ellPts(cx - 20 * u, bandY - 0.3 * H.b, 0.25 * H.a, 0.18 * H.b, 200, 300, 0, 16), 4 * u, "#ffffff55");
    if (old) for (let i = 0; i < 9; i++) p.ell(cx + Math.sin(i * 2.3) * 0.8 * H.a, bandY - (0.08 + 0.5 * ((i * 0.37) % 1)) * H.b, (3 + (i % 3) * 2) * u, (2 + (i % 2)) * u, "#8a4b22", 0);
  });
  p.inkRing(bp, ow * 0.9, thick);
  p.band([[cx - H.a * 1.04, bandY], [cx + H.a * 1.04, bandY]], old ? "#a88a4a" : BRASS, 7 * u, 1.8 * u, "round");
  for (const s of [-1, 1]) p.dot(cx + s * 0.55 * H.a, bandY, 2.2 * u, "#fff3c4");
};
const cheeks = (p, H, cx, hc, light, ow, old, u) => {
  const bowl = old ? "#8f8a7e" : STEEL;
  for (const s of [-1, 1]) {
    const x0 = cx + s * 0.78 * H.a, x1 = cx + s * 1.07 * H.a, y0 = hc - H.b * 0.42, y1 = hc + H.b * 0.48;
    const pts = [[x0, y0], [x1, y0], [x1 - s * 0.04 * H.a, y1 - 0.1 * H.b], [x0 + s * 0.06 * H.a, y1], [x0 - s * 0.05 * H.a, (y0 + y1) / 2]];
    p.shadedFill(pts, bowl, mul(bowl, [0.62, 0.64, 0.72]), light, 0.2 * H.a, 0.3);
    p.poly(pts, null, ow * 0.8);
    p.dot((x0 + x1) / 2, (y0 + y1) / 2 - 0.05 * H.b, 2.2 * u, BRASS);
  }
};
const cobweb = (p, cx, cy, r, u) => {
  const g = p.g; g.save(); g.globalAlpha = 0.8;
  for (let i = 0; i < 7; i++) { const a = -Math.PI * (0.05 + 0.9 * i / 6); p.stroke([[cx, cy], [cx + Math.cos(a) * r, cy + Math.sin(a) * r]], 1.1 * u, "#f2f2f2"); }
  for (let k = 1; k <= 4; k++) { const rr = r * k / 4.3, pts = []; for (let i = 0; i < 7; i++) { const a = -Math.PI * (0.05 + 0.9 * i / 6); pts.push([cx + Math.cos(a) * rr, cy + Math.sin(a) * rr]); } p.stroke(pts, 1 * u, "#f2f2f2"); }
  g.restore();
};

/** modern suit front: shirt V, collar, tie (or open blouse), lapels, seam, buttons, pocket. Drawn inside the torso clip. */
const suitDetails = (p, O, tcx, T, chin, torsoBot, HH, u) => {
  const top = chin - 0.06 * HH, vb = chin + (O.coat ? 0.5 : 0.44) * HH, shirt = O.shirt || "#f7f6f0", jd = mul(O.tunic, [0.74, 0.74, 0.8]);
  p.poly([[tcx - 0.46 * T.a, top - 0.02 * HH], [tcx + 0.46 * T.a, top - 0.02 * HH], [tcx, vb]], shirt, 1.5 * u);
  for (const s of [-1, 1]) p.poly([[tcx, top + 0.1 * HH], [tcx + s * 0.3 * T.a, top], [tcx + s * 0.2 * T.a, top + 0.17 * HH]], shirt, 1.4 * u);
  if (O.tie) {
    p.poly([[tcx - 5 * u, top + 0.09 * HH], [tcx + 5 * u, top + 0.09 * HH], [tcx + 3 * u, top + 0.16 * HH], [tcx - 3 * u, top + 0.16 * HH]], O.tie, 1.2 * u);
    p.poly([[tcx - 3 * u, top + 0.16 * HH], [tcx + 3 * u, top + 0.16 * HH], [tcx + 6.5 * u, vb - 0.05 * HH], [tcx, vb + 0.04 * HH], [tcx - 6.5 * u, vb - 0.05 * HH]], O.tie, 1.2 * u);
  } else p.ell(tcx, top + 0.2 * HH, 4 * u, 4 * u, O.pin || "#f2b233", 1.2 * u);
  for (const s of [-1, 1]) p.poly([[tcx + s * 0.5 * T.a, top - 0.04 * HH], [tcx + s * 0.66 * T.a, top + 0.12 * HH], [tcx + s * 0.4 * T.a, top + 0.2 * HH], [tcx + s * 0.03 * T.a, vb]], jd, 1.4 * u);
  p.stroke([[tcx, vb], [tcx, torsoBot + 0.1 * HH]], 1.8 * u);
  for (let i = 0; i < 2; i++) p.ell(tcx + 5 * u, vb + (0.12 + i * 0.17) * HH, 2.6 * u, 2.6 * u, mul(O.tunic, [0.5, 0.5, 0.55]), 1 * u);
  p.stroke([[tcx - 0.72 * T.a, vb + 0.2 * HH], [tcx - 0.34 * T.a, vb + 0.22 * HH]], 1.6 * u);
  if (O.coat) { p.stroke([[tcx + 0.34 * T.a, vb - 0.12 * HH], [tcx + 0.72 * T.a, vb - 0.14 * HH]], 1.6 * u); p.stroke([[tcx + 0.5 * T.a, vb - 0.22 * HH], [tcx + 0.5 * T.a, vb - 0.12 * HH]], 2.6 * u, "#3f6fb5"); }
};


/** simple hand-drawn team marks for the AI "players" (not official artwork) */
const teamLogo = (p, kind, x, y, r, u) => {
  p.ell(x, y, r, r, kind === "claude" ? "#fbf1e3" : "#ffffff", 1.6 * u);
  if (typeof kind === "function") return kind(p, x, y, r, u);           // custom mark: (p, x, y, r, u) => {...}
  if (!["claude", "grok", "gemini", "gpt"].includes(kind)) {             // any other team: 1-3 letters
    const g = p.g, [px, py] = p.P(x, y), t = String(kind).slice(0, 3).toUpperCase(); g.save(); g.fillStyle = "#1b1d1c"; g.textAlign = "center"; g.textBaseline = "middle";
    g.font = `800 ${Math.round(r * (t.length > 2 ? 0.62 : t.length > 1 ? 0.8 : 1.1))}px BnSans, sans-serif`; g.fillText(t, px, py + r * 0.04); g.restore(); return;
  }
  if (kind === "claude") { // orange radiating burst
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2 + 0.12 * Math.sin(i * 2.7), L = r * (0.6 + 0.16 * ((i * 7) % 3) / 2);
      p.stroke([[x + Math.cos(a) * r * 0.08, y + Math.sin(a) * r * 0.08], [x + Math.cos(a) * L, y + Math.sin(a) * L]], r * 0.16, "#d97757"); }
  } else if (kind === "grok") { // ring with a slash through it
    p.stroke(ellPts(x, y, r * 0.5, r * 0.5, 75, 345, 0, 28), r * 0.14, "#15151a");
    p.stroke([[x - r * 0.66, y + r * 0.66], [x + r * 0.7, y - r * 0.7]], r * 0.14, "#15151a");
  } else if (kind === "gemini") { // four-point sparkle, blue -> purple
    const pts = [], R = r * 0.74;
    for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 - Math.PI / 2, b = a + Math.PI / 2;
      for (let k = 0; k < 8; k++) { const t = k / 8, ca = Math.cos(a) * (1 - t) ** 2 + Math.cos(b) * t * t, sa = Math.sin(a) * (1 - t) ** 2 + Math.sin(b) * t * t;
        pts.push([x + ca * R, y + sa * R]); } }
    const [ax, ay] = p.P(x - R, y - R), [bx, by] = p.P(x + R, y + R), gr = p.g.createLinearGradient(ax, ay, bx, by);
    gr.addColorStop(0, "#3d7bf2"); gr.addColorStop(0.55, "#7a63e8"); gr.addColorStop(1, "#c55fd0"); p.poly(pts, gr, 0);
  } else if (kind === "gpt") { // knot of six loops
    for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3, ox = x + Math.cos(a) * r * 0.3, oy = y + Math.sin(a) * r * 0.3;
      p.stroke(ellPts(ox, oy, r * 0.42, r * 0.2, 0, 360, a * 180 / Math.PI + 90, 24), r * 0.1, "#1b1d1c"); }
  }
};
/** sports jersey front: V neck with trim, darker side panels, hem stripe, team badge on the chest */
const jerseyDetails = (p, O, tcx, T, chin, torsoBot, HH, u, skin) => {
  const top = chin - 0.06 * HH, dk = mul(O.tunic, [0.74, 0.74, 0.8]), trim = O.trim || "#ffffff";
  for (const s of [-1, 1]) {
    p.poly([[tcx + s * 0.74 * T.a, top - 0.2 * HH], [tcx + s * 1.7 * T.a, top - 0.2 * HH], [tcx + s * 1.7 * T.a, torsoBot + 0.2 * HH], [tcx + s * 0.84 * T.a, torsoBot + 0.2 * HH], [tcx + s * 0.66 * T.a, chin + 0.4 * HH]], dk, 0);
    p.stroke([[tcx + s * 0.74 * T.a, top - 0.2 * HH], [tcx + s * 0.66 * T.a, chin + 0.4 * HH], [tcx + s * 0.84 * T.a, torsoBot + 0.2 * HH]], 2.6 * u, trim);
  }
  p.stroke([[tcx - 1.7 * T.a, torsoBot - 0.07 * HH], [tcx + 1.7 * T.a, torsoBot - 0.07 * HH]], 2.6 * u, trim);
  const vb = top + 0.16 * HH, V = [[tcx - 0.36 * T.a, top - 0.06 * HH], [tcx, vb], [tcx + 0.36 * T.a, top - 0.06 * HH]];
  p.poly([[tcx - 0.36 * T.a, top - 0.1 * HH], [tcx + 0.36 * T.a, top - 0.1 * HH], [tcx, vb]], skin, 0);
  p.stroke(V, 6.6 * u, INK); p.stroke(V, 4.2 * u, trim);
  if (O.logo) teamLogo(p, O.logo, tcx, chin + 0.42 * HH, 0.5 * T.a, u);
};
/** head radius (in ellipse units) at an angle, read off the real head outline so hair always covers it */
const headR = (hp, cx, hc, H) => { const A = hp.map(([x, y]) => [Math.atan2((y - hc) / H.b, (x - cx) / H.a), Math.hypot((x - cx) / H.a, (y - hc) / H.b)]);
  return (deg) => { const a = Math.atan2(Math.sin(rad(deg)), Math.cos(rad(deg))); let best = A[0], bd = 9;
    for (const q of A) { const d = Math.abs(Math.atan2(Math.sin(q[0] - a), Math.cos(q[0] - a))); if (d < bd) { bd = d; best = q; } } return best[1]; }; };
/** top-hair styles: r(t) = outline radius over the crown (t 0 = left temple .. 1 = right), f(s) = hairline height in head units (s -1 left .. 1 right) */
const HSTYLE = {
  spiky: { n: 22, r: (t, i) => (t > 0.1 && t < 0.9 && i % 2 ? 1.32 : 1.06), f: (s, j) => -0.3 + (j % 2 ? 0.16 : 0) },
  quiff: { n: 30, r: (t) => 1.06 + 0.34 * Math.exp(-(((t - 0.4) / 0.13) ** 2)), f: (s) => -0.5 + 0.14 * s * s },
  curly: { n: 54, r: (t) => 1.14 + 0.08 * Math.abs(Math.sin(t * Math.PI * 9)), f: (s) => -0.3 + 0.12 * Math.abs(Math.sin((s + 1) * Math.PI * 2.5)) },
  topi: { n: 30, r: () => 1.07, f: (s) => -0.42 + 0.05 * s * s, band: true },
  buzz: { n: 24, r: () => 1.03, f: (s) => -0.56 + 0.14 * s * s, light: 0.1, dots: true },
  sidepart: { n: 30, r: (t) => 1.07 + 0.06 * Math.sin(t * Math.PI), f: (s) => (s < -0.4 ? -0.3 : -0.55 + 0.3 * (s + 0.4) / 1.4), part: -0.4 },
  side: { n: 30, r: () => 1.07, f: (s) => -0.62 + 0.64 * ((s + 1) / 2) ** 1.6, sweep: true },
  straight: { n: 30, r: () => 1.08, f: (s) => -0.2 + 0.04 * s * s },
  centre: { n: 30, r: () => 1.07, f: (s) => -0.68 + 0.62 * Math.abs(s) ** 0.8, part: 0 },
};
const topHair = (p, O, style, hp, cx, hc, H, light, ow, u, skin) => {
  const S = HSTYLE[style], R = headR(hp, cx, hc, H), pts = [], col = S.light ? mix(O.hair, skin, S.light) : O.hair;
  for (let i = 0; i <= S.n; i++) { const t = i / S.n, d = 168 + t * 204, k = S.r(t, i) * R(d); pts.push([cx + Math.cos(rad(d)) * H.a * k, hc + Math.sin(rad(d)) * H.b * k]); }
  for (let j = 0; j <= 16; j++) { const q = 1 - 2 * j / 16; pts.push([cx + q * 0.97 * H.a, hc + S.f(q, j) * H.b]); }
  p.shadedFill(pts, col, mul(col, SH_FELT), light, H.a, 0.35); p.poly(pts, null, ow);
  if (S.part !== undefined) p.stroke([[cx + S.part * 0.9 * H.a, hc + (S.f(S.part, 0) - 0.04) * H.b], [cx + S.part * 0.45 * H.a, hc - 0.98 * H.b]], 1.4 * u);
  if (S.sweep) p.stroke(curve([cx - 0.55 * H.a, hc - 0.9 * H.b], [cx + 0.05 * H.a, hc - 0.62 * H.b], [cx + 0.6 * H.a, hc - 0.18 * H.b]), 1.3 * u);
  if (style === "curly") for (let k = 0; k < 7; k++) p.stroke(ellPts(cx + (k - 3) * 0.25 * H.a, hc - (0.66 + 0.2 * (k % 2)) * H.b, 5 * u, 4 * u, 200, 470, 0, 10), 1.2 * u);
  if (style === "quiff") p.stroke(ellPts(cx - 0.2 * H.a, hc - 1.04 * H.b, 0.26 * H.a, 0.14 * H.b, 190, 330, 0, 10), 1.3 * u);
  if (S.band) p.stroke([[cx - 0.97 * H.a, hc - 0.55 * H.b], [cx, hc - 0.6 * H.b], [cx + 0.97 * H.a, hc - 0.55 * H.b]], 1.6 * u, mul(col, [0.75, 0.74, 0.72]));
  if (S.dots) p.clip(pts, () => { for (let k = 0; k < 26; k++) { const a = rad(200 + (k * 53) % 140), rr = 0.35 + 0.55 * ((k * 0.37) % 1); p.ell(cx + Math.cos(a) * rr * H.a, hc - 0.2 * H.b + Math.sin(a) * rr * 0.85 * H.b, 1.1 * u, 1.1 * u, mul(col, [0.6, 0.6, 0.6]), 0); } });
  if (style === "spiky") for (let k = -2; k <= 2; k++) p.stroke([[cx + k * 0.3 * H.a, hc - 0.55 * H.b], [cx + k * 0.36 * H.a, hc - 0.85 * H.b]], 1.2 * u);
};
const FEM_FRONT = { long: "side", pony: "side", bun: "centre", bob: "straight", braids: "centre", curlyLong: "curly" };
/** hair behind the head and body (drawn before the body): long, curly long, bob, ponytail, bun */
const backHair = (p, O, cx, hc, H, HH, light, thick, ow, seed, u) => {
  const st = O.hairStyle, sh = (pts) => { p.shadedFill(pts, O.hair, mul(O.hair, SH_FELT), light, H.a, 0.35); p.inkRing(pts, ow, thick); };
  if (st === "pony") {
    sh(blobPts(cx + 1.02 * H.a, hc + 0.25 * H.b, { a: 0.32 * H.a, b: 0.95 * H.b, nTop: 2.0, nBot: 1.5, egg: 0.35, asym: 0, rot: rad(-14), noise: 0.02, seed: seed + 6 }));
    p.ell(cx + 0.86 * H.a, hc - 0.62 * H.b, 7 * u, 7 * u, O.trim || "#ff6f91", 1.8 * u);
  } else if (st === "bun") {
    const b = ellPts(cx + 0.05 * H.a, hc - 1.1 * H.b, 0.42 * H.a, 0.36 * H.b, 0, 360, 0, 28); sh(b);
    p.stroke(ellPts(cx + 0.05 * H.a, hc - 1.12 * H.b, 0.22 * H.a, 0.16 * H.b, 160, 420, 0, 14), 1.3 * u);
  } else if (st === "bob") {
    sh(blobPts(cx, hc + 0.12 * H.b, { a: 1.2 * H.a, b: 1.12 * H.b, nTop: 2.2, nBot: 3.6, egg: -0.05, asym: 0, rot: 0, noise: 0.01, seed: seed + 5 }));
  } else if (st === "curlyLong") {
    const pts = []; for (let i = 0; i < 72; i++) { const a = i / 72 * Math.PI * 2, k = 1 + 0.06 * Math.abs(Math.sin(a * 7));
      pts.push([cx + Math.cos(a) * 1.3 * H.a * k, hc + 0.66 * H.b + Math.sin(a) * 1.72 * H.b * k]); } sh(pts);
    for (let k = 0; k < 6; k++) { const s = k % 2 ? 1 : -1; p.stroke(ellPts(cx + s * 1.05 * H.a, hc + (0.6 + k * 0.28) * H.b, 5 * u, 4 * u, 200, 470, 0, 10), 1.2 * u); }
  } else if (st === "long") {
    sh(blobPts(cx, hc + 0.72 * H.b, { a: 1.22 * H.a, b: 1.72 * H.b, nTop: 2.2, nBot: 3.4, egg: -0.12, asym: 0, rot: 0, noise: 0.012, seed: seed + 5 }));
    for (const s of [-1, 1]) for (const k of [0.9, 1.08]) p.stroke([[cx + s * k * H.a, hc + 0.5 * H.b], [cx + s * (k + 0.05) * H.a, hc + 2.2 * H.b]], 1.3 * u);
  }
};
/** two braids hanging over the shoulders (drawn just before the head) */
const braids = (p, O, cx, hc, H, light, ow, u) => {
  for (const s of [-1, 1]) {
    for (let k = 0; k < 6; k++) { const t = k / 5, e = ellPts(cx + s * (0.92 + 0.06 * t) * H.a, hc + (0.3 + 1.85 * t) * H.b, 0.21 * H.a, 0.21 * H.b, 0, 360, 0, 16);
      p.shadedFill(e, O.hair, mul(O.hair, SH_FELT), light, H.a, 0.35); p.poly(e, null, ow * 0.7); }
    const x = cx + s * 0.98 * H.a, y = hc + 2.4 * H.b;
    p.poly([[x - 5 * u, y - 2 * u], [x + 5 * u, y - 2 * u], [x + 7 * u, y + 9 * u], [x - 7 * u, y + 9 * u]], O.hair, ow * 0.6);
    p.ell(x, y - 3 * u, 6 * u, 3.5 * u, O.trim || "#ff6f91", 1.4 * u);
  }
};

/** front-facing Roman-era character. opts: expr, blink, look, facing, seed, L/R arm poses, tilt, headTilt, bob, nohelmet, light */
export const romanFront = (p, key, opts = {}) => {
  const O0 = typeof key === "string" ? OUTFITS[key] : key, O = O0.jersey && !O0.suit ? { ...O0, suit: true } : O0;
  const { expr = "neutral", blink = 0, look = 0, facing = 0, seed = 3, L = "hang", R = O.spear ? "spear" : "hang", tilt = 0, headTilt = 0,
    bob = 0, nohelmet = false, light = rad(-120), web = false, step = 0 } = opts;
  const lid = lidOf(blink), skin = O.skin ?? SKIN;
  const H = headBlob(seed, 118, facing), W = 2 * H.a, HH = 2 * H.b, u = W / 100;
  const torsoL = O.stout ? 1.12 : 1.08, legsL = 1.38, sole = 975;
  const torsoBot = sole - legsL * HH - bob * HH, chin = torsoBot - torsoL * HH, hc = chin - H.b, hipY = torsoBot - 0.12 * HH;
  const thick = thickAngle(light), ow = 5 * u, cx = 300;
  const legCol = O.pants || (O.suit ? mix(O.tunic, INK, 0.42) : mix(O.tunic, INK, 0.62)), armCol = (O.jersey || O.short) ? skin : O.suit ? mix(O.tunic, INK, 0.14) : mix(O.tunic, INK, 0.5);
  const helmet = !!O.helmet && !nohelmet, old = O.helmet === "old";
  p.rot = null;
  // ---- cape behind everything ----
  if (O.cape) {
    const cp = [[cx - 0.48 * W, chin + 0.08 * HH], [cx + 0.48 * W, chin + 0.08 * HH], [cx + 0.62 * W, sole - 0.55 * HH], [cx + 0.2 * W, sole - 0.45 * HH], [cx - 0.2 * W, sole - 0.5 * HH], [cx - 0.62 * W, sole - 0.55 * HH]];
    p.gradFill(cp, O.cape, mul(O.cape, [0.6, 0.6, 0.7]), light); p.inkRing(cp, ow * 0.8, thick);
  }
  // ---- legs ----
  const dress = !!O.dress;
  for (const side of [-1, 1]) {
    const up = Math.max(0, Math.sin(Math.PI * 2 * (step + (side > 0 ? 0.5 : 0)))) * 30 * (step ? 1 : 0);
    const sit = !!opts.sit, hx = cx + side * 16 * u, fx = cx + side * (sit ? 27 : 22) * u, fy = sit ? torsoBot + 190 : sole - 4 * u - up;
    if (sit) p.stroke([[hx, torsoBot - 6 * u], [cx + side * 30 * u, torsoBot + 26 * u], [fx, fy]], 5.8 * u, legCol); else
    p.stroke(curve([hx, hipY], [(hx + fx) / 2 + side * 2 * u, (hipY + fy) / 2], [fx, fy]), 5.8 * u, legCol);
    if (O.jersey) p.stroke(curve([hx + side * 1.9 * u, hipY + 6 * u], [(hx + fx) / 2 + side * 3.9 * u, (hipY + fy) / 2], [fx + side * 1.9 * u, fy - 7 * u]), 1.5 * u, O.trim || "#ffffff");
    const sandal = O.suit ? (O.shoe || "#1d1a1e") : O.helmet ? LEATHER : "#5a3b2a";
    p.stroke([[fx - side * 3 * u, fy], [fx + side * 13 * u, fy + 0.5 * u]], 7.5 * u + 3, INK);
    p.stroke([[fx - side * 3 * u, fy], [fx + side * 13 * u, fy + 0.5 * u]], 7.5 * u, sandal);
    if (O.helmet) for (let k = 1; k <= 3; k++) p.stroke([[fx - 4 * u, fy - k * 0.07 * HH], [fx + 4 * u, fy - k * 0.07 * HH - 2 * u]], 2 * u, LEATHER);
  }

  const T0a = (0.4 * W) / 1.06 * (O.stout ? 1.12 : 1) * (O.female ? 0.93 : 1);
  // ---- Bangladeshi lower garments (JR cast): lungi / dhoti wrap, kameez / kurta flap ----
  if (O.lungi) {
    const top = torsoBot - 0.22 * HH, bot = opts.sit ? torsoBot + 170 : sole - (O.dhoti ? 0.3 : 0.12) * HH;
    const lp = [[cx - 0.98 * T0a, top], [cx + 0.98 * T0a, top], [cx + 1.02 * T0a, bot], [cx - 1.02 * T0a, bot]];
    p.gradFill(lp, O.lungi, mul(O.lungi, SH_CLOTH), light);
    if (O.check) p.clip(lp, () => { for (let k = -4; k <= 4; k++) p.stroke([[cx + k * 0.24 * T0a, top], [cx + k * 0.24 * T0a, bot]], 2.2 * u, O.check);
      for (let y = top + 0.12 * HH; y < bot; y += 0.2 * HH) p.stroke([[cx - 1.1 * T0a, y], [cx + 1.1 * T0a, y]], 2.2 * u, O.check); });
    p.stroke([[cx + 0.1 * T0a, top + 0.02 * HH], [cx + 0.25 * T0a, bot]], 1.8 * u);
    p.inkRing(lp, ow * 0.8, thick);
  }
  if (O.sari) { // sari skirt: straight drape with front pleats and a border at the hem
    const top = torsoBot - 0.26 * HH, bot = sole - 0.1 * HH;
    const sp = [[cx - 0.98 * T0a, top], [cx + 0.98 * T0a, top], [cx + 1.28 * T0a, bot], [cx - 1.28 * T0a, bot]];
    p.gradFill(sp, O.sari, mul(O.sari, SH_CLOTH), light);
    p.clip(sp, () => { p.band([[cx - 1.4 * T0a, bot - 0.07 * HH], [cx + 1.4 * T0a, bot - 0.07 * HH]], O.border || "#f2c14e", 0.09 * HH, 0);
      for (let k = 0; k < 4; k++) p.stroke([[cx + (0.05 + k * 0.09) * T0a, top + 0.1 * HH], [cx + (0.08 + k * 0.13) * T0a, bot]], 1.6 * u, mul(O.sari, [0.7, 0.7, 0.75])); });
    p.inkRing(sp, ow * 0.8, thick);
  }
  // ---- upper body ----
  p.rot = tilt ? [rad(tilt), cx, hipY] : null;
  const T = { a: (0.4 * W) / 1.06 * (O.stout ? 1.12 : 1) * (O.female ? 0.93 : 1), b: 0.5 * (torsoBot - (chin - 0.25 * HH)), nTop: 2.2, nBot: 2.6, egg: O.stout ? 0.17 : 0.12, asym: 0.04 * facing, rot: 0, noise: 0.006, seed: seed + 7 };
  const tcx = cx + 3 * u * facing, tcy = torsoBot - T.b, tp = blobPts(tcx, tcy, T);
  const S = (side) => [tcx + side * 0.85 * T.a, chin + 0.12 * HH];
  const arm = (side, pose) => {
    const s = S(side), X = (k) => tcx + side * (T.a * 1.1 + k * u);
    switch (pose) {
      case "spear": return { pts: [s, [X(6), s[1] + 0.42 * HH], [X(10), s[1] + 0.2 * HH]], front: false };
      case "point": return { pts: [s, [X(28), s[1] - 0.02 * HH], [X(62), s[1] - 0.1 * HH]], front: false, finger: true };
      case "up": return { pts: [s, [X(14), s[1] - 0.3 * HH], [X(22), s[1] - 0.75 * HH]], front: false };
      case "wave": return { pts: [s, [X(16), s[1] - 0.2 * HH], [X(30 + 10 * Math.sin(opts.wv || 0)), s[1] - 0.62 * HH]], front: false };
      case "hip": return { pts: [s, [X(22), s[1] + 0.3 * HH], [tcx + side * T.a * 0.95, torsoBot - 0.3 * HH]], front: false };
      case "belly": return { pts: [s, [X(8), s[1] + 0.45 * HH], [tcx + side * 0.25 * T.a, torsoBot - 0.35 * HH]], front: true };
      case "temple": return { pts: [s, [X(26), s[1] + 0.05 * HH], [cx + side * (H.a + 16 * u), hc - 0.1 * HH]], front: false, swirl: true };
      case "lift": return { pts: [s, [X(20), s[1] - 0.25 * HH], [X(4), s[1] - 0.82 * HH]], front: false };
      case "shield": return { pts: [s, [X(4), s[1] + 0.4 * HH], [tcx + side * 0.6 * T.a, torsoBot - 0.1 * HH]], front: true };
      case "cross": return { pts: [s, [X(2), s[1] + 0.38 * HH], [tcx - side * 0.45 * T.a, s[1] + 0.32 * HH]], front: true };
      case "reach": { const lf = (opts.lift || 0) * 0.62 * HH; return { pts: [s, [X(42), s[1] - 0.12 * HH - lf * 0.6], [X(82), s[1] - 0.5 * HH - lf]], front: false }; }
      case "hold": { const lf = (opts.lift || 0) * HH; return { pts: [s, [X(26), s[1] + 0.34 * HH - lf * 0.4], [X(40), s[1] + 0.05 * HH - lf]], front: true }; }
      case "pull": return { pts: [s, [X(26), s[1] + 0.12 * HH], [X(56), s[1] - 0.12 * HH]], front: true };
      case "cheek": return { pts: [s, [X(16), s[1] + 0.05 * HH], [cx + side * (H.a + 2 * u), hc + 0.25 * H.b]], front: false };
      case "thumb": return { pts: [s, [X(20), s[1] + 0.12 * HH], [X(44), s[1] - 0.12 * HH]], front: false, thumb: true };
      default: return { pts: [s, [X(4), s[1] + 0.48 * HH], [X(3), chin + 1.04 * HH]], front: false };
    }
  };
  const arms = [arm(-1, L), arm(1, R)];
  LAST.arms = arms.map((x) => x.pts[2]); LAST.rot = p.rot; LAST.H = H; LAST.u = u; LAST.chin = chin; LAST.hc = hc; LAST.torsoBot = torsoBot; LAST.cx = cx;
  const drawArm = (a) => {
    if (O.jersey || O.short) {
      const c = curve(a.pts[0], a.pts[1], a.pts[2], 20), sl = c.slice(0, 13), e = sl[12], e0 = sl[10], dx = e[0] - e0[0], dy = e[1] - e0[1], l = Math.hypot(dx, dy) || 1;
      p.stroke(c, 7.6 * u, INK); p.stroke(c, 5.2 * u, skin);
      p.stroke(sl, 12.6 * u, INK); p.stroke(sl, 10 * u, O.tunic);
      p.stroke([[e[0] - dx / l * 2 * u, e[1] - dy / l * 2 * u], [e[0] - dx / l * 0.5 * u, e[1] - dy / l * 0.5 * u]], 10 * u, O.trim || (O.short ? mul(O.tunic, [0.85, 0.85, 0.88]) : "#ffffff"));
      const [hx, hy] = a.pts[2]; p.ell(hx, hy, 6.2 * u, 6.2 * u, skin, 1.8 * u);
      if (a.finger) { const fx = hx - a.pts[1][0], fy = hy - a.pts[1][1], fl = Math.hypot(fx, fy) || 1; p.stroke([[hx, hy], [hx + fx / fl * 14 * u, hy + fy / fl * 14 * u]], 2.6 * u); }
      if (a.thumb) p.stroke([[hx, hy], [hx + Math.sign(hx - cx) * 6 * u, hy - 12 * u]], 2.6 * u);
      return;
    }
    if (O.suit) p.stroke(curve(a.pts[0], a.pts[1], a.pts[2]), 7.6 * u, INK);
    p.stroke(curve(a.pts[0], a.pts[1], a.pts[2]), 5.2 * u, armCol);
    const [hx, hy] = a.pts[2];
    if (O.suit) { const dx = a.pts[2][0] - a.pts[1][0], dy = a.pts[2][1] - a.pts[1][1], l = Math.hypot(dx, dy) || 1;
      p.stroke([[hx - dx / l * 7 * u, hy - dy / l * 7 * u], [hx - dx / l * 3.5 * u, hy - dy / l * 3.5 * u]], 6 * u, O.shirt || "#f7f6f0");
      p.ell(hx, hy, 6.2 * u, 6.2 * u, skin, 1.8 * u); }
    else p.dot(hx, hy, 5.5 * u);
    if (a.finger) { const dx = a.pts[2][0] - a.pts[1][0], dy = a.pts[2][1] - a.pts[1][1], l = Math.hypot(dx, dy); p.stroke([[hx, hy], [hx + dx / l * 14 * u, hy + dy / l * 14 * u]], 2.6 * u); }
    if (a.thumb) p.stroke([[hx, hy], [hx + Math.sign(hx - cx) * 6 * u, hy - 12 * u]], 2.6 * u);
  };
  // spear behind
  if (O.spear && R === "spear") {
    const [hx, hy] = arms[1].pts[2], s0 = [hx + 2 * u, sole - 2 * u], s1 = [hx - 3 * u, 70];
    p.band([s0, s1], old ? "#6d5236" : "#8a5a34", 4.2 * u, 1.4 * u, "round");
    const tip = [[s1[0] - 7 * u, s1[1] + 6 * u], [s1[0], s1[1] - 34 * u], [s1[0] + 7 * u, s1[1] + 6 * u], [s1[0], s1[1] + 14 * u]];
    p.poly(tip, old ? "#8b7c6a" : "#c9cfd6", 2 * u);
    if (web) cobweb(p, s1[0] - 2 * u, s1[1] + 60 * u, 70 * u, u);
  }
  if (O.female && O.hair && !helmet) { const sv = p.rot, [qx, qy] = rotAbout([cx, chin], rad(tilt), [cx, hipY]), Aq = tilt + headTilt;
    p.rot = Aq ? [rad(Aq), cx, chin, qx - cx, qy - chin] : null; backHair(p, O, cx, hc, H, HH, light, thick, ow, seed, u); p.rot = sv; }
  for (const a of arms) if (!a.front) drawArm(a);
  // torso
  if (dress) {
    const D = { a: 0.5 * W * 0.98, b: 0.5 * ((sole - 0.35 * HH) - (chin - 0.2 * HH)), nTop: 2.0, nBot: 3.0, egg: 0.35, asym: 0, rot: 0, noise: 0.006, seed: seed + 9 };
    const dp = blobPts(cx, sole - 0.35 * HH - D.b, D);
    p.gradFill(dp, O.dress, mul(O.dress, SH_CLOTH), light); p.inkRing(dp, ow, thick);
  }
  // skirt / pteruges below the torso
  if (O.suit && O.tails) { // optional long coat tails (off by default: user wants plain hems)
    const ck = [[tcx - 0.98 * T.a, torsoBot - 0.3 * HH], [tcx + 0.98 * T.a, torsoBot - 0.3 * HH], [tcx + 1.06 * T.a, torsoBot + 0.5 * HH], [tcx + 0.07 * T.a, torsoBot + 0.5 * HH], [tcx, torsoBot + 0.22 * HH], [tcx - 0.07 * T.a, torsoBot + 0.5 * HH], [tcx - 1.06 * T.a, torsoBot + 0.5 * HH]];
    p.gradFill(ck, O.tunic, mul(O.tunic, SH_CLOTH), light); p.inkRing(ck, ow * 0.8, thick);
  }
  if (O.suit && O.skirt) { // pencil skirt
    const sk = [[tcx - 0.86 * T.a, torsoBot - 0.2 * HH], [tcx + 0.86 * T.a, torsoBot - 0.2 * HH], [tcx + 0.8 * T.a, torsoBot + 0.42 * HH], [tcx - 0.8 * T.a, torsoBot + 0.42 * HH]];
    p.gradFill(sk, O.skirt, mul(O.skirt, SH_CLOTH), light); p.inkRing(sk, ow * 0.8, thick);
  }
  if (!dress && !O.suit && !O.kameez && !O.lungi && !O.short) {
    const sk = [[tcx - 0.92 * T.a, torsoBot - 0.2 * HH], [tcx + 0.92 * T.a, torsoBot - 0.2 * HH], [tcx + 1.0 * T.a, torsoBot + 0.3 * HH], [tcx - 1.0 * T.a, torsoBot + 0.3 * HH]];
    p.gradFill(sk, O.tunic, mul(O.tunic, SH_CLOTH), light); p.poly(sk, null, ow * 0.8);
    if (O.armor) for (let i = -3; i <= 3; i++) { const x = tcx + i * 0.27 * T.a, st = [[x - 9 * u, torsoBot - 0.05 * HH], [x + 9 * u, torsoBot - 0.05 * HH], [x + 9 * u, torsoBot + 0.22 * HH], [x - 9 * u, torsoBot + 0.22 * HH]]; p.poly(st, old ? "#5e4632" : LEATHER, 1.6 * u); }
  }
  if (O.kameez) { // long tunic to the knee with side slits (salwar kameez, panjabi, kurta)
    const kb = torsoBot + (opts.sit ? 0.36 : (O.kameezLen ?? 0.62)) * HH;
    for (const s of [-1, 1]) { const kp = [[tcx, torsoBot - 0.3 * HH], [tcx + s * 0.96 * T.a, torsoBot - 0.3 * HH], [tcx + s * 1.08 * T.a, kb], [tcx, kb]];
      p.gradFill(kp, O.tunic, mul(O.tunic, SH_CLOTH), light); p.inkRing(kp, ow * 0.8, thick); }
    p.stroke([[tcx, torsoBot + 0.15 * HH], [tcx, kb]], 1.6 * u);
  }
  p.gradFill(tp, O.tunic, mul(O.tunic, SH_CLOTH), light);
  p.clip(tp, () => {
    if (O.jersey) jerseyDetails(p, O, tcx, T, chin, torsoBot, HH, u, skin);
    else if (O.suit) suitDetails(p, O, tcx, T, chin, torsoBot, HH, u);
    else if (O.plainShirt || O.kameez || O.vest || O.sari) {
      const top = chin - 0.06 * HH, dk = mul(O.tunic, [0.7, 0.7, 0.76]);
      if (O.vest) p.poly(ellPts(tcx, top - 0.02 * HH, 0.42 * T.a, 0.2 * HH, 0, 180, 0, 16), skin, 1.4 * u);
      else { p.poly([[tcx - 0.32 * T.a, top], [tcx, top + 0.16 * HH], [tcx + 0.32 * T.a, top]], dk, 1.4 * u);
        p.stroke([[tcx, top + 0.16 * HH], [tcx, top + 0.5 * HH]], 1.6 * u);
        for (let i = 0; i < 3; i++) p.ell(tcx + 3 * u, top + (0.24 + i * 0.1) * HH, 2.2 * u, 2.2 * u, O.button || "#f4efe2", 0.8 * u);
        if (O.pocket) p.poly(rrect(tcx - 0.62 * T.a, top + 0.22 * HH, tcx - 0.3 * T.a, top + 0.4 * HH, 2 * u), null, 1.4 * u); }
      if (O.sari) { p.band([[tcx + 1.0 * T.a, chin - 0.12 * HH], [tcx - 1.1 * T.a, torsoBot + 0.02 * HH]], O.sari, 0.34 * HH, 1.6 * u);
        p.stroke([[tcx + 1.1 * T.a, chin + 0.04 * HH], [tcx - 0.95 * T.a, torsoBot + 0.16 * HH]], 4 * u, O.border || "#f2c14e"); }
      else if (O.toga) p.band([[tcx - 1.0 * T.a, chin - 0.1 * HH], [tcx + 1.1 * T.a, torsoBot - 0.1 * HH]], O.toga, 0.16 * HH, 1.6 * u);
      if (O.bag) p.band([[tcx - 0.9 * T.a, chin - 0.06 * HH], [tcx + 0.9 * T.a, torsoBot - 0.05 * HH]], O.bag, 0.07 * HH, 1.4 * u);
    }
    else if (O.armor) {
      const top = chin - 0.1 * HH, bot = torsoBot - 0.25 * HH, n = 5;
      for (let i = 0; i < n; i++) {
        const y0 = top + (bot - top) * i / n, y1 = top + (bot - top) * (i + 1) / n;
        const c = old ? (i % 2 ? "#8d8679" : "#9a9384") : (i % 2 ? "#a7b0ba" : "#bcc4cc");
        p.poly([[tcx - 1.5 * T.a, y0], [tcx + 1.5 * T.a, y0 + 3 * u], [tcx + 1.5 * T.a, y1 + 3 * u], [tcx - 1.5 * T.a, y1]], c, 1.8 * u);
      }
      p.band([[tcx - 1.4 * T.a, torsoBot - 0.2 * HH], [tcx + 1.4 * T.a, torsoBot - 0.2 * HH]], LEATHER, 0.08 * HH, 1.5 * u);
      for (let i = -2; i <= 2; i++) p.dot(tcx + i * 0.3 * T.a, torsoBot - 0.2 * HH, 2.4 * u, BRASS);
      if (old) for (let i = 0; i < 5; i++) p.ell(tcx + Math.sin(i * 1.7) * 0.7 * T.a, top + (bot - top) * ((i * 0.31) % 1), 6 * u, 3 * u, "#8a4b22", 0);
    } else {
      p.band([[tcx - 1.4 * T.a, torsoBot - 0.24 * HH], [tcx + 1.4 * T.a, torsoBot - 0.24 * HH]], O.apron ? "#5a3b2a" : "#e2c27a", 0.05 * HH, 1.2 * u);
      if (O.toga) p.band([[tcx - 1.0 * T.a, chin - 0.1 * HH], [tcx + 1.1 * T.a, torsoBot - 0.1 * HH]], O.toga, 0.16 * HH, 1.6 * u);
      if (O.apron) p.poly([[tcx - 0.55 * T.a, torsoBot - 0.2 * HH], [tcx + 0.55 * T.a, torsoBot - 0.2 * HH], [tcx + 0.6 * T.a, torsoBot + 0.2 * HH], [tcx - 0.6 * T.a, torsoBot + 0.2 * HH]], O.apron, 1.6 * u);
      p.stroke([[tcx - 0.2 * T.a, chin + 0.02 * HH], [tcx, chin + 0.16 * HH], [tcx + 0.2 * T.a, chin + 0.02 * HH]], 2 * u);
    }
  });
  p.inkRing(tp, ow, thick);
  if (O.armor) for (const s of [-1, 1]) { // shoulder plates
    const sp = ellPts(tcx + s * 0.72 * T.a, chin + 0.1 * HH, 0.42 * T.a, 0.13 * HH, 180, 360, s * 8, 20);
    p.poly(sp, old ? "#9a9384" : "#c5ccd3", 1.8 * u);
  }
  if (O.moss) {/* reserved */}
  for (const a of arms) if (a.front) drawArm(a);
  // shield in front, held by the left hand
  if (O.shield && L === "shield") {
    const sx = tcx - 0.55 * T.a, sy = torsoBot + 0.05 * HH, sw = 0.36 * W, sh = 0.78 * HH;
    const sp = rrect(sx - sw, sy - sh, sx + sw, sy + sh, 8 * u);
    p.gradFill(sp, "#c0302c", "#7d1d22", light);
    p.clip(sp, () => {
      p.band([[sx - sw, sy], [sx + sw, sy]], BRASS, 6 * u, 1.2 * u);
      p.band([[sx, sy - sh], [sx, sy + sh]], BRASS, 6 * u, 1.2 * u);
      for (const s of [-1, 1]) { p.stroke([[sx + s * 12 * u, sy - 14 * u], [sx + s * 34 * u, sy - 46 * u], [sx + s * 22 * u, sy - 44 * u], [sx + s * 46 * u, sy - 74 * u]], 3.5 * u, BRASS); p.stroke([[sx + s * 12 * u, sy + 14 * u], [sx + s * 34 * u, sy + 46 * u], [sx + s * 22 * u, sy + 44 * u], [sx + s * 46 * u, sy + 74 * u]], 3.5 * u, BRASS); }
      p.stroke(ellPts(sx - sw * 0.5, sy - sh * 0.7, sw * 0.3, sh * 0.1, 200, 320, 0, 10), 3 * u, "#ffffff44");
    });
    p.ell(sx, sy, 13 * u, 13 * u, "#e6c068", 2.2 * u);
    p.inkRing(sp, ow, thick);
  }
  // ---- head ----
  const [cpx, cpy] = rotAbout([cx, chin], rad(tilt), [cx, hipY]);
  const Ah = tilt + headTilt;
  p.rot = Ah ? [rad(Ah), cx, chin, cpx - cx, cpy - chin] : null;
  if (helmet) galea(p, H, cx, hc, light, thick, ow, old, u);
  const hp = blobPts(cx, hc, H);
  if (O.female && O.hairStyle === "braids" && !helmet) braids(p, O, cx, hc, H, light, ow, u);
  if (O.hair && !helmet && O.hairStyle !== "cap") { const hb = blobPts(cx, hc - 0.03 * HH, { ...H, a: H.a * 1.04, b: H.b * 1.05 }); p.poly(hb, O.hair, 0); }
  p.shadedFill(hp, skin, mul(skin, SH_SKIN), light, H.a);
  p.inkRing(hp, ow, thick);
  if (helmet) {
    const bandY = hc - H.b * 0.42, bp = ellPts(cx, bandY, H.a * 1.05, H.b * 0.66, 180, 360, 0, 48);
    p.shadedFill(bp, old ? "#8f8a7e" : STEEL, mul(old ? "#8f8a7e" : STEEL, [0.62, 0.64, 0.72]), light, H.a, 0.4);
    p.clip(bp, () => { p.stroke(ellPts(cx - 20 * u, bandY - 0.3 * H.b, 0.25 * H.a, 0.18 * H.b, 200, 300, 0, 16), 5 * u, "#ffffff66");
      if (old) for (let i = 0; i < 9; i++) p.ell(cx + Math.sin(i * 2.3) * 0.8 * H.a, bandY - (0.08 + 0.5 * ((i * 0.37) % 1)) * H.b, (4 + (i % 3) * 2) * u, (2.5 + (i % 2)) * u, "#8a4b22", 0); });
    p.poly(bp, null, ow * 0.9);
    p.band([[cx - H.a * 1.05, bandY], [cx + H.a * 1.05, bandY]], old ? "#a88a4a" : BRASS, 7 * u, 1.8 * u, "round");
    p.poly(rrect(cx - 4 * u, bandY - 0.55 * H.b, cx + 4 * u, bandY - 3 * u, 2 * u), old ? "#a88a4a" : BRASS, 1.5 * u);
    cheeks(p, H, cx, hc, light, ow, old, u);
  } else if (O.cap) hatOn(p, { hat: "cap", cap: O.cap, jacket: O.tunic }, hp, H, cx, hc, light, seed, facing, false);
  else if (O.hair) {
    const st = O.female ? FEM_FRONT[O.hairStyle] || "side" : O.hairStyle;
    if (st === "cap") hatOn(p, { hat: "cap", cap: O.tunic, jacket: O.tunic }, hp, H, cx, hc, light, seed, facing, false);
    else if (HSTYLE[st]) topHair(p, O, st, hp, cx, hc, H, light, ow, u, skin);
    else hatOn(p, { hat: "hair", hair: O.hair, jacket: O.tunic }, hp, H, cx, hc, light, seed, facing, false);
    if (st === "headband") p.clip(hp, () => { const y = hc - 0.4 * H.b, B = [[cx - 1.1 * H.a, y + 3 * u], [cx, y - 2 * u], [cx + 1.1 * H.a, y + 3 * u]]; p.stroke(B, 11 * u, INK); p.stroke(B, 8 * u, O.trim || "#ffffff"); });
    if (O.female && !O.noBow && (O.hairStyle === "long" || O.hairStyle === "bob")) { const bx = cx - 0.6 * H.a, by = hc - 0.55 * H.b; p.ell(bx - 7 * u, by, 7 * u, 5 * u, O.trim || "#ff6f91", 1.6 * u, 0, 360, -20); p.ell(bx + 7 * u, by - 3 * u, 7 * u, 5 * u, O.trim || "#ff6f91", 1.6 * u, 0, 360, -20); p.ell(bx, by - 1.5 * u, 3.4 * u, 3.4 * u, O.tunic, 1.4 * u); }
  }
  else if (O.helmet && nohelmet) { // bald old head with white side tufts
    for (const s of [-1, 1]) p.ell(cx + s * 0.9 * H.a, hc - 0.1 * H.b, 0.22 * H.a, 0.3 * H.b, "#f4f1ea", 3 * u);
  }
  if (O.beard) {
    const bd = blobPts(cx + 6 * u * facing, hc + 0.85 * H.b, { a: 0.62 * H.a, b: 0.75 * H.b, nTop: 2.4, nBot: 1.6, egg: -0.35, asym: 0, rot: 0, noise: 0.02, seed: seed + 4 });
    p.shadedFill(bd, O.beard, mul(O.beard, [0.86, 0.86, 0.92]), light, 0.6 * H.a, 0.3);
    p.clip(bd, () => { for (let i = -3; i <= 3; i++) p.stroke([[cx + i * 9 * u, hc + 0.45 * H.b], [cx + i * 7 * u, hc + 1.35 * H.b]], 1.2 * u, "#c9c4bb"); });
    p.inkRing(bd, ow * 0.8, thick);
  }
  faceFront(p, cx, hc, W, expr, facing, look, lid, helmet, skin, O.beard ? O.beard : O.moustache, !!O.stout);
  if (O.female && expr !== "off") { const fx = cx + 7 * u * facing;
    for (const s of [-1, 1]) { const x = fx + s * 13 * u; p.stroke([[x + s * 5 * u, hc - 4 * u], [x + s * 10 * u, hc - 9 * u]], 2.2 * u); p.stroke([[x + s * 6.5 * u, hc - 0.5 * u], [x + s * 12 * u, hc - 3.5 * u]], 2.2 * u);
      p.ell(cx + 7 * u * facing + s * 27 * u, hc + 13 * u, 7 * u, 4 * u, "#ff8a9a70", 0); } }
  if (O.glasses && expr !== "off") { const fx = cx + 7 * u * facing; // round spectacles
    for (const s of [-1, 1]) { p.ell(fx + s * 13.5 * u, hc, 10.5 * u, 10.5 * u, "#ffffff30", 2.2 * u); p.stroke([[fx + s * 24 * u, hc - 1 * u], [cx + s * 0.97 * H.a, hc - 4 * u]], 2 * u); }
    p.stroke([[fx - 3 * u, hc - 1 * u], [fx + 3 * u, hc - 1 * u]], 2 * u); }
  if (O.brows) for (const s of [-1, 1]) p.ell(cx + 7 * u * facing + s * 14 * u, hc - 20 * u, 11 * u, 5 * u, O.brows, 2 * u);
  if (O.beard) { // re-draw the mouth over the beard for open mouths
    if (expr === "shock" || expr === "snore") p.ell(cx + 8 * u * facing, hc + 22 * u, 6 * u, 7 * u, "#5a1e28", 2 * u);
  }
  p.rot = null;
  if (arms.some((a) => a.swirl)) { // cuckoo swirl next to the temple
    const a = arms.find((x) => x.swirl), [hx, hy] = a.pts[2], ph = opts.swirl || 0, pts = [];
    for (let i = 0; i < 40; i++) { const t = i / 40 * Math.PI * 4 + ph, r = (4 + i * 0.7) * u; pts.push([hx + Math.cos(t) * r, hy - 40 * u + Math.sin(t) * r]); }
    p.stroke(pts, 3 * u, "#ffffff"); p.stroke(pts, 1.4 * u, INK);
  }
};

/** loose helmet prop card (lifted off the old soldier) */
export const helmetCard = (p) => {
  const H = headBlob(3, 118, 0), u = 2 * H.a / 100, hc = 560, light = rad(-120), thick = thickAngle(light), ow = 5 * u;
  galea(p, H, 300, hc, light, thick, ow, true, u);
  const bandY = hc - H.b * 0.42, bp = ellPts(300, bandY, H.a * 1.05, H.b * 0.66, 180, 360, 0, 48);
  // dark inside visible from below
  p.ell(300, bandY, H.a * 1.05, 0.12 * H.b, "#2a221e", 0);
  p.shadedFill(bp, "#8f8a7e", mul("#8f8a7e", [0.62, 0.64, 0.72]), light, H.a, 0.4);
  p.clip(bp, () => { for (let i = 0; i < 9; i++) p.ell(300 + Math.sin(i * 2.3) * 0.8 * H.a, bandY - (0.08 + 0.5 * ((i * 0.37) % 1)) * H.b, (4 + (i % 3) * 2) * u, (2.5 + (i % 2)) * u, "#8a4b22", 0); });
  p.poly(bp, null, ow * 0.9);
  p.band([[300 - H.a * 1.05, bandY], [300 + H.a * 1.05, bandY]], "#a88a4a", 7 * u, 1.8 * u, "round");
  cheeks(p, H, 300, hc, light, ow, true, u);
};

/** ZZZ for the sleeping guard */
export const fxZ = (p, t) => {
  const g = p.g; g.save(); g.font = "900 120px Arial Black, Arial"; g.lineJoin = "round";
  for (let i = 0; i < 3; i++) {
    const k = (t + i / 3) % 1, x = 220 + i * 70 + Math.sin(k * 6) * 20, y = 700 - k * 500, s = 0.5 + k * 0.7;
    g.save(); g.translate(x, y); g.scale(s, s); g.globalAlpha = Math.min(1, (1 - k) * 2.5);
    g.lineWidth = 16; g.strokeStyle = INK; g.strokeText("Z", 0, 0); g.fillStyle = "#ffffff"; g.fillText("Z", 0, 0); g.restore();
  }
  g.restore();
};
/** falling leaf */
export const fxLeaf = (p, col) => { p.poly([[300, 380], [420, 470], [300, 620], [180, 470]], col, 14); p.stroke([[300, 400], [300, 600]], 8); };
/** dust cloud puff (k 0..1 growth) */
export const fxDust = (p, k, col = "#e8dcc4") => {
  const g = p.g; g.save(); g.globalAlpha = Math.max(0, 1 - k * k);
  for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2, r = 90 + 150 * k; p.ell(300 + Math.cos(a) * r, 520 + Math.sin(a) * r * 0.6, 120 + 60 * k, 100 + 50 * k, col, 12); }
  p.ell(300, 520, 170 + 110 * k, 140 + 80 * k, col, 0);
  g.restore();
};
export const fxDrip = (p) => p.ell(300, 500, 40, 64, "#9fd4ff", 10);
export const fxWood = (p, seed) => { p.poly([[200, 420], [400, 400], [420, 560], [230, 600]], "#5b3d22", 14); p.stroke([[240, 450], [380, 440]], 6, "#3a2614"); p.ell(330, 520, 26, 18, "#4d7a32", 0); };

export const headCenter = (seed = 3) => { const H = headBlob(seed, 118, 0), HH = 2 * H.b; return 975 - 1.38 * HH - 1.08 * HH - H.b; };

/** varied cast (jr-motion rule 2026-12-03: never one haircut for everyone; women look like women).
 *  v % 4 === 1 -> a woman (6 styles), else a man (8 styles); off shifts styles per team so two teams don't match.
 *  Spread into an outfit: { suit: true, jersey: true, tunic: "#d9774f", trim: "#fbf1e3", pants: "#3b2f2c", shoe: "#f4f2ec", logo: "claude", ...castLook(v, 1) } */
export const MALE_HAIR = ["crop", "spiky", "quiff", "curly", "buzz", "sidepart", "headband", "cap"];
export const FEMALE_HAIR = ["long", "pony", "bun", "bob", "braids", "curlyLong"];
export const HAIR_COLS = ["#2b211c", "#5a3b2a", "#1e1714", "#8a5a34", "#3b2a20", "#c98f4a", "#141012", "#7a3a22"];
export const castLook = (v, off = 0) => v % 4 === 1
  ? { female: true, hairStyle: FEMALE_HAIR[(Math.floor(v / 4) + off) % 6], hair: HAIR_COLS[(v * 5 + 2 + off) % 8] }
  : { hairStyle: MALE_HAIR[(v * 3 + off * 2) % 8], hair: HAIR_COLS[(v * 5 + 2 + off) % 8] };

/** how far to sink a seated card (m) so its shoes touch the floor */
export const sitDrop = (seed = 3) => { const H = headBlob(seed, 118, 0), HH = 2 * H.b; return (975 - (975 - 1.38 * HH + 190 + 14)) * 0.00225; };
