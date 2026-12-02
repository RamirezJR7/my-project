// Shared helpers for the style demos. Every scene is a pure function of time t (seconds): window.seek(t).
export const W = 1080, H = 1920, FPS = 30;
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const smooth = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
export const easeOut = (t) => 1 - Math.pow(1 - clamp(t), 3);
export const back = (t, s = 1.9) => { t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1; };
export const pop = (t, a, d = 0.35) => back(seg(t, a, a + d));
// decaying shake: returns offset in px
export const shake = (t, at, amp = 14, dur = 0.35) => { const d = t - at; if (d < 0 || d > dur) return 0; return Math.sin(d * 90) * amp * (1 - d / dur); };
// deterministic pseudo-random
export const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

export const $ = (id) => document.getElementById(id);
export function attr(id, o) { const e = typeof id === 'string' ? $(id) : id; if (!e) return; for (const k in o) e.setAttribute(k, o[k]); }
export function tf(id, x, y, s = 1, r = 0, ox = 0, oy = 0) {
  attr(id, { transform: `translate(${x} ${y}) rotate(${r}) scale(${s}) translate(${-ox} ${-oy})` });
}
export function op(id, v) { attr(id, { opacity: clamp(v) }); }

// The story, same in every style (Bangla on screen).
export const STORY = {
  beat1: ['একজন সৈনিক', '৩০ বছর', 'সেতু পাহারা দিল'],
  beat2: ['হেলমেটের ভেতরে লেখা:', 'সেতুটা নিরাপদ না'],
  beat3: ['নিচে কাঠের খুঁটি', 'পচে যাচ্ছিল'],
};

// Style label strip (top), so each demo says which style it is.
export function badgeHTML(title, sub, dark = true) {
  return `<div id="badge" style="position:absolute;left:40px;top:40px;padding:14px 26px;border-radius:18px;
    background:${dark ? 'rgba(0,0,0,.72)' : 'rgba(255,255,255,.88)'};color:${dark ? '#fff' : '#14121A'};
    font-family:'Baloo Da 2';font-weight:800;font-size:40px;line-height:1.05;z-index:50;box-shadow:0 6px 18px rgba(0,0,0,.25)">
    ${title}<div style="font-weight:500;font-size:26px;opacity:.8">${sub}</div></div>`;
}

export const FONTS = `
@font-face{font-family:'Baloo Da 2';font-weight:800;src:url('baloo-da-2-bengali-800-normal.woff2') format('woff2');unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC}
@font-face{font-family:'Baloo Da 2';font-weight:800;src:url('baloo-da-2-latin-800-normal.woff2') format('woff2')}
@font-face{font-family:'Baloo Da 2';font-weight:700;src:url('baloo-da-2-bengali-700-normal.woff2') format('woff2');unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC}
@font-face{font-family:'Baloo Da 2';font-weight:700;src:url('baloo-da-2-latin-700-normal.woff2') format('woff2')}
@font-face{font-family:'Baloo Da 2';font-weight:500;src:url('baloo-da-2-bengali-500-normal.woff2') format('woff2');unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC}
@font-face{font-family:'Baloo Da 2';font-weight:500;src:url('baloo-da-2-latin-500-normal.woff2') format('woff2')}
@font-face{font-family:'Galada';src:url('Galada-Regular.ttf')}
@font-face{font-family:'Atma';font-weight:700;src:url('Atma-Bold.ttf')}
@font-face{font-family:'NSB';font-weight:800;src:url('noto-serif-bengali-bengali-800-normal.woff2') format('woff2')}
html,body{margin:0;padding:0;overflow:hidden;background:#000}
#stage{position:relative;width:${1080}px;height:${1920}px;overflow:hidden}
#wm{position:absolute;left:40px;top:280px;width:96px;opacity:.55;mix-blend-mode:difference;z-index:40}`;

// Shared line-art props (geometry same in every style; each style passes its own paint).
// P = { ink, sw, fill, fill2, accent, filt }
export function soldierSVG(P, id = 'sol') {
  const s = `stroke="${P.ink}" stroke-width="${P.sw}" stroke-linecap="round" stroke-linejoin="round"`;
  return `<g id="${id}" ${P.filt ? `filter="${P.filt}"` : ''}>
    <path d="M60,-330 L60,20" ${s} fill="none"/><path d="M60,-330 l-14,40 h28z" fill="${P.accent}" ${s}/>
    <path d="M-22,-160 L-30,0 M22,-160 L30,0" ${s} fill="none"/>
    <rect x="-55" y="-300" width="110" height="150" rx="30" fill="${P.fill}" ${s}/>
    <rect x="-75" y="-260" width="60" height="110" rx="12" fill="${P.accent}" ${s}/>
    <path d="M45,-270 Q70,-230 60,-200" ${s} fill="none"/>
    <circle cx="0" cy="-370" r="62" fill="${P.fill2}" ${s}/>
    <path d="M-66,-372 Q-66,-446 0,-448 Q66,-446 66,-372 Z" fill="${P.fill}" ${s}/>
    <path d="M-50,-452 Q0,-520 50,-452" fill="${P.accent}" ${s}/>
    <circle id="${id}-eL" cx="-20" cy="-362" r="7" fill="${P.ink}"/><circle id="${id}-eR" cx="22" cy="-362" r="7" fill="${P.ink}"/>
    <path d="M-16,-330 H18" ${s} fill="none"/>
  </g>`;
}
export function bridgeSVG(P, id = 'br') {
  const s = `stroke="${P.ink}" stroke-width="${P.sw}" stroke-linecap="round" stroke-linejoin="round"`;
  let posts = '';
  for (let i = 0; i < 7; i++) { const x = -420 + i * 140; posts += `<path d="M${x},0 V-70" ${s}/>`; }
  return `<g id="${id}" ${P.filt ? `filter="${P.filt}"` : ''}>
    <path d="M-470,40 Q0,-40 470,40 L470,80 Q0,0 -470,80 Z" fill="${P.fill}" ${s}/>
    <path d="M-440,-70 Q0,-150 440,-70" fill="none" ${s}/>${posts}
    <path d="M-300,80 V330 M-100,62 V330 M100,62 V330 M300,80 V330" ${s} stroke-width="${P.sw * 2.2}"/>
    <path d="M-560,330 Q-300,300 0,330 T560,330" fill="none" stroke="${P.accent2 || P.ink}" stroke-width="${P.sw}" stroke-dasharray="40 26"/>
  </g>`;
}
export function helmetSVG(P, id = 'hel', text = 'সেতুটা নিরাপদ না') {
  const s = `stroke="${P.ink}" stroke-width="${P.sw}" stroke-linecap="round" stroke-linejoin="round"`;
  return `<g id="${id}" ${P.filt ? `filter="${P.filt}"` : ''}>
    <ellipse cx="0" cy="0" rx="300" ry="230" fill="${P.fill}" ${s}/>
    <ellipse cx="0" cy="10" rx="250" ry="185" fill="${P.fill2}" ${s}/>
    <text x="0" y="-10" text-anchor="middle" font-family="${P.font || "'Baloo Da 2'"}" font-weight="800" font-size="62" fill="${P.textc || P.ink}">${text.split(' ')[0]}</text>
    <text x="0" y="70" text-anchor="middle" font-family="${P.font || "'Baloo Da 2'"}" font-weight="800" font-size="62" fill="${P.textc || P.ink}">${text.split(' ').slice(1).join(' ')}</text>
  </g>`;
}
export function beamsSVG(P, id = 'bm') {
  const s = `stroke="${P.ink}" stroke-width="${P.sw}" stroke-linecap="round" stroke-linejoin="round"`;
  let g = '';
  [-260, 0, 260].forEach((x, i) => {
    g += `<g id="${id}${i}"><rect x="${x - 55}" y="-420" width="110" height="840" rx="10" fill="${P.fill}" ${s}/>`;
    for (let k = 0; k < 5; k++) g += `<ellipse cx="${x + (rnd(i * 9 + k) - .5) * 60}" cy="${-300 + k * 150 + rnd(k + i) * 40}" rx="${16 + rnd(k * 3 + i) * 18}" ry="${10 + rnd(k + 7 * i) * 10}" fill="${P.rot}" opacity=".9"/>`;
    g += `</g>`;
  });
  g += `<path id="${id}-crack" d="M-20,-60 l40,30 -34,26 40,34 -30,30" fill="none" stroke="${P.accent}" stroke-width="${P.sw * 1.3}" stroke-linecap="round"/>`;
  g += `<path d="M-480,-420 H480" ${s} stroke-width="${P.sw * 2}"/>`;
  return `<g id="${id}" ${P.filt ? `filter="${P.filt}"` : ''}>${g}</g>`;
}
// stroke draw-on helper: set dash on every path in a group
export function drawOn(gid, p) {
  const g = $(gid); if (!g) return;
  g.querySelectorAll('path,ellipse,rect,circle').forEach((e) => {
    if (!e.__len) { try { e.__len = e.getTotalLength ? e.getTotalLength() : 2000; } catch { e.__len = 2000; } }
    e.style.strokeDasharray = e.__len; e.style.strokeDashoffset = e.__len * (1 - clamp(p));
  });
}
