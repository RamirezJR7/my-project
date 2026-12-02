// jr-motion explainer presets 1 Kagoj / 3 Chalk / 4 Rong / 5 Khata — same story, same layout grammar:
// tag pill → headline with accent word → graphic in the middle → subtitle line (accent word) → progress bar.
import { FONTS, badgeHTML, soldierSVG, bridgeSVG, helmetSVG, beamsSVG, drawOn, seg, smooth, easeOut, pop, shake, clamp, lerp, tf, op, attr, $ } from './common.js';

const THEMES = {
  kagoj: { name: 'Preset 1 · কাগজ', bg: '#FBF6EF', grid: 'rgba(20,18,26,.05)', ink: '#14121A', acc: '#F00E14', sub: '#14121A',
    pill: { bg: '#14121A', fg: '#fff' }, paint: { ink: '#14121A', sw: 9, fill: '#FFFFFF', fill2: '#F4D9C4', accent: '#F00E14', rot: '#3B5E2B' }, darkFlash: true },
  chalk: { name: 'Preset 3 · চক', bg: '#1F3B2F', grid: 'rgba(255,255,255,.035)', ink: '#F1EFE6', acc: '#FFE27A', sub: '#F1EFE6',
    pill: { bg: 'transparent', fg: '#F1EFE6', border: '3px dashed #F1EFE6' }, paint: { ink: '#F1EFE6', sw: 7, fill: 'none', fill2: 'none', accent: '#FFE27A', rot: 'rgba(255,226,122,.55)', filt: 'url(#chalk)', textc: '#FFE27A' }, chalk: true },
  rong: { name: 'Preset 4 · রং', bg: '#0F8F86', grid: 'rgba(0,0,0,0)', ink: '#16302D', acc: '#FF6A2B', sub: '#FFFFFF', subAcc: '#FFD166', headInk: '#FFFFFF', headAcc: '#FFD166',
    pill: { bg: '#FF6A2B', fg: '#fff' }, paint: { ink: '#16302D', sw: 8, fill: '#FFFFFF', fill2: '#F7C9A9', accent: '#FF6A2B', rot: '#4B6B3A' }, cards: true },
  khata: { name: 'Preset 5 · খাতা', bg: '#FDFDF8', grid: 'none', ink: '#1D3B8F', acc: '#D7262B', sub: '#1D3B8F',
    pill: { bg: '#1D3B8F', fg: '#fff' }, paint: { ink: '#1D3B8F', sw: 8, fill: '#FDFDF8', fill2: '#FDFDF8', accent: '#D7262B', rot: 'rgba(29,59,143,.35)', filt: 'url(#wob)' }, khata: true },
};
const th = THEMES[window.THEME];
const DUR = 8;

const bgCSS = th.khata
  ? `background:#FDFDF8 repeating-linear-gradient(0deg, transparent 0 62px, #CFE0F5 62px 65px);`
  : `background:${th.bg};background-image:linear-gradient(${th.grid} 2px,transparent 2px),linear-gradient(90deg,${th.grid} 2px,transparent 2px);background-size:60px 60px;`;

document.body.innerHTML = `<style>${FONTS}
#bg{position:absolute;inset:0;${bgCSS}}
.pill{position:absolute;left:50%;top:330px;transform:translateX(-50%);padding:8px 30px;border-radius:40px;font:700 40px 'Baloo Da 2';white-space:nowrap}
.head{position:absolute;left:0;right:0;text-align:center;font:800 104px/1.05 'Baloo Da 2';white-space:nowrap}
.sub{position:absolute;left:60px;right:60px;top:1245px;text-align:center;font:800 76px/1.1 'Baloo Da 2';color:${th.sub}}
.card{position:absolute;left:110px;right:110px;height:120px;background:#fff;border-radius:28px;box-shadow:0 12px 0 rgba(0,0,0,.18);display:flex;align-items:center;gap:26px;padding:0 36px;font:700 52px 'Baloo Da 2';color:#16302D}
.num{width:76px;height:76px;border-radius:50%;background:#FF6A2B;color:#fff;display:flex;align-items:center;justify-content:center;font:800 46px 'Baloo Da 2'}
#flash{position:absolute;inset:0;background:#000;opacity:0}
#bar{position:absolute;left:0;bottom:0;height:16px;background:${th.acc}}
</style>
<div id="stage"><div id="bg"></div>
${th.khata ? '<div style="position:absolute;left:150px;top:0;bottom:0;width:4px;background:#F08A8A"></div>' : ''}
<div id="flash"></div>
<svg id="sv" width="1080" height="1920" style="position:absolute;inset:0">
 <defs>
  <filter id="chalk"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="5"/><feComponentTransfer><feFuncA type="table" tableValues="0 .95"/></feComponentTransfer></filter>
  <filter id="wob"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter>
 </defs>
 <g id="A">${bridgeSVG(th.paint, 'br')}<g id="solW">${soldierSVG(th.paint, 'sol')}</g></g>
 <g id="B">${helmetSVG({ ...th.paint, fill: th.chalk ? 'none' : '#C9CDD6', fill2: th.chalk ? 'none' : (th.khata ? '#FDFDF8' : '#6E7480'), textc: th.chalk ? '#FFE27A' : (th.khata ? '#D7262B' : '#FFFFFF') }, 'hel')}</g>
 <g id="C">${beamsSVG(th.paint, 'bm')}</g>
 <path id="wavy" d="M240,0 q25,-18 50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0" fill="none" stroke="#D7262B" stroke-width="8" stroke-linecap="round" opacity="0"/>
</svg>
<div class="pill" id="pill" style="background:${th.pill.bg};color:${th.pill.fg};border:${th.pill.border || 'none'}">ইতিহাসের গল্প</div>
<div class="head" id="h1" style="top:420px;color:${th.headInk || th.ink}">একজন সৈনিক</div>
<div class="head" id="h2" style="top:530px;color:${th.headAcc || th.acc};font-size:150px">৩০ বছর</div>
<div class="head" id="h3" style="top:420px;color:${th.headInk || th.ink};font-size:84px">হেলমেটের ভেতরে লেখা</div>
<div class="head" id="h4" style="top:420px;color:${th.headInk || th.ink};font-size:96px">আসল কারণ</div>
<div class="head" id="h5" style="top:530px;color:${th.headAcc || th.acc};font-size:132px">নিচে!</div>
${th.cards ? `<div class="card" id="c1" style="top:1150px"><div class="num">১</div>খুঁটি পচে নরম</div><div class="card" id="c2" style="top:1290px"><div class="num">২</div>সৈনিক সেটা জানত</div>` : ''}
<div class="sub" id="s1">সেতু ছেড়ে <span style="color:${th.subAcc || th.acc}">নড়েনি</span></div>
<div class="sub" id="s2">সেতুটা <span style="color:${th.subAcc || th.acc}">নিরাপদ না</span></div>
<div class="sub" id="s3">কাঠের খুঁটি <span style="color:${th.subAcc || th.acc}">পচে যাচ্ছিল</span></div>
${th.khata ? `<div id="note" style="position:absolute;left:690px;top:760px;width:300px;font-size:40px;padding:24px;background:#FFE680;box-shadow:6px 8px 0 rgba(0,0,0,.12);font:700 44px/1.15 'Atma';color:#1D3B8F;transform:rotate(4deg)">৩০ বছর = ১০,৯৫০ দিন!</div>` : ''}
<img id="wm" src="logo_jr.png">
<div id="bar"></div>
${badgeHTML('Style: ' + th.name, 'jr-motion explainer preset · 9:16', !th.khata && !th.kagoj)}
</div>`;

const show = (id, v, dy = 0) => { const e = $(id); if (!e) return; e.style.opacity = clamp(v); e.style.transform = (e.classList.contains('pill') ? 'translateX(-50%) ' : '') + `translateY(${dy}px) scale(${lerp(.85, 1, clamp(v))})`; };

window.seek = (t) => {
  // beats: A 0-2.7, B 2.7-5.3, C 5.3-8
  const inA = 1 - seg(t, 2.55, 2.75), inB = seg(t, 2.65, 2.85) * (1 - seg(t, 5.15, 5.35)), inC = seg(t, 5.25, 5.45);
  show('pill', pop(t, .05) * (1 - seg(t, 7.6, 7.9)));
  show('h1', pop(t, .1) * inA); show('h2', pop(t, .45) * inA, -10 * Math.sin(t * 3));
  show('h3', pop(t, 2.8) * inB); show('h4', pop(t, 5.35) * inC); show('h5', pop(t, 5.6) * inC);
  show('s1', pop(t, 1.2) * inA); show('s2', pop(t, 3.9) * inB); show('s3', pop(t, 6.0) * inC);
  // A: bridge + soldier, slow push in
  const z = lerp(1, 1.08, smooth(seg(t, 0, 2.7)));
  tf('A', 540, 1020, z * 0.6, 0, 0, 0); op('A', inA);
  tf('solW', 0, 30 + Math.sin(t * 4) * 3, 1, 0);
  if (th.chalk || th.khata) { drawOn('br', seg(t, .05, 1.3)); drawOn('solW', seg(t, .5, 1.6)); }
  // blink
  const bl = (t % 2.3) < .1 ? .2 : 1; attr('sol-eL', { transform: `translate(-20 -362) scale(1 ${bl}) translate(20 362)` }); attr('sol-eR', { transform: `translate(22 -362) scale(1 ${bl}) translate(-22 362)` });
  // B: helmet flips in, pushes
  const hb = back(seg(t, 2.75, 3.3)); tf('B', 540, 950 + shake(t, 3.9, 12), .85 * lerp(.3, 1, hb) * lerp(1, 1.06, seg(t, 3.3, 5.2)), lerp(-30, 0, hb)); op('B', inB);
  if (th.chalk || th.khata) drawOn('hel', seg(t, 2.8, 3.8));
  // C: beams, crack draws, last beam tips
  tf('C', 540 + shake(t, 6.6, 18), th.cards ? 905 : 965, th.cards ? .5 : .6, 0); op('C', inC);
  if (th.chalk || th.khata) drawOn('bm', seg(t, 5.3, 6.2));
  const cr = $('bm-crack'); if (!cr.__l) cr.__l = cr.getTotalLength(); cr.style.strokeDasharray = cr.__l; cr.style.strokeDashoffset = cr.__l * (1 - seg(t, 6.0, 6.6));
  attr('bm2', { transform: `rotate(${12 * easeOut(seg(t, 6.6, 7.4))} 260 420)` });
  if (th.cards) { show('c1', pop(t, 6.3) * inC); show('c2', pop(t, 6.9) * inC); $('s3').style.opacity = 0; }
  if (th.khata) { const n = $('note'); n.style.opacity = pop(t, 1.6) * inA; const w = $('wavy'); w.setAttribute('transform', 'translate(0 1340)'); w.setAttribute('opacity', inB * seg(t, 4.2, 4.3)); if (!w.__l) w.__l = w.getTotalLength(); w.style.strokeDasharray = w.__l; w.style.strokeDashoffset = w.__l * (1 - seg(t, 4.2, 4.8)); }
  // Kagoj: cream → black flash for the twist
  if (th.darkFlash) {
    const d = seg(t, 2.7, 2.78) * (1 - seg(t, 5.2, 5.3)); $('flash').style.opacity = d;
    const fg = d > .5 ? '#fff' : th.ink; ['h3', 's2'].forEach((i) => { $(i).style.color = fg; });
    $('s2').querySelector('span').style.textShadow = d > .5 ? '0 0 28px rgba(240,14,20,.8)' : 'none';
  }
  $('bar').style.width = (t / DUR * 100) + '%';
};
function back(x) { return pop(x, 0, 1); }
window.ready = true;
