// Renders one 1920x1080 info panel PNG per style (Bangla shaped by Chromium) for the comparison reel.
// usage: node tools/panels.mjs   -> panels/<key>.png  (clip area left transparent)
import { chromium } from 'playwright'; import fs from 'fs'; import path from 'path';
const S = JSON.parse(fs.readFileSync('tools/styles.json', 'utf8'));
fs.mkdirSync('panels', { recursive: true });
const font = (f, w) => `@font-face{font-family:B;font-weight:${w};unicode-range:${f.includes('bengali') ? 'U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC' : 'U+0000-00FF,U+2000-206F,U+2190-21FF'};src:url(data:font/woff2;base64,${fs.readFileSync('html/' + f).toString('base64')})}`;
const css = [font('baloo-da-2-bengali-800-normal.woff2', 800), font('baloo-da-2-bengali-500-normal.woff2', 500), font('baloo-da-2-latin-800-normal.woff2', 800), font('baloo-da-2-latin-500-normal.woff2', 500)].join('');
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
for (const s of S) {
  const tall = s.ratio === '9:16';
  // clip box: 9:16 -> 540x960 at (90,60); 16:9 -> 1280x720 at (60,60)
  const hole = tall ? 'left:90px;top:60px;width:540px;height:960px' : 'left:60px;top:60px;width:1280px;height:720px';
  const txt = tall ? 'left:700px;top:90px;width:1140px' : 'left:1380px;top:70px;width:500px';
  const li = (a, c) => a.map((x) => `<li style="margin:6px 0"><span style="color:${c}">●</span> ${x}</li>`).join('');
  const html = `<style>${css}body{margin:0;width:1920px;height:1080px;background:#111216;font-family:B;color:#fff;position:relative;overflow:hidden}
    ul{list-style:none;padding:0;margin:0}</style>
    <div style="position:absolute;${hole};background:#000;border-radius:18px;box-shadow:0 0 0 4px #2a2c34"></div>
    <div style="position:absolute;${txt}">
      <div style="font-weight:800;font-size:${tall ? 40 : 30}px;color:#FFD84D">স্টাইল ${'০১২৩৪৫৬৭৮৯'[s.n]} / ৯</div>
      <div style="font-weight:800;font-size:${tall ? 78 : 50}px;line-height:1.05">${s.name}</div>
      <div style="font-weight:500;font-size:${tall ? 32 : 24}px;color:#9aa0ad;margin:6px 0 ${tall ? 34 : 18}px">${s.src} · ${s.ratio}</div>
      <div style="font-weight:800;font-size:${tall ? 40 : 30}px;color:#7BE38A">ভালো</div>
      <ul style="font-weight:500;font-size:${tall ? 38 : 26}px;line-height:1.25;margin-bottom:${tall ? 26 : 14}px">${li(s.good, '#7BE38A')}</ul>
      <div style="font-weight:800;font-size:${tall ? 40 : 30}px;color:#FF7A6B">দুর্বল</div>
      <ul style="font-weight:500;font-size:${tall ? 38 : 26}px;line-height:1.25">${li(s.bad, '#FF7A6B')}</ul>
    </div>
    ${tall ? '' : `<div style="position:absolute;left:60px;top:812px;width:1280px;font-weight:500;font-size:30px;color:#9aa0ad">একই গল্প: সৈনিক ৩০ বছর সেতু পাহারা দিল → হেলমেটে লেখা "সেতুটা নিরাপদ না" → নিচে খুঁটি পচা</div>`}`;
  await pg.setContent(html); await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: `panels/${s.key}.png` });
}
await b.close(); console.log('panels ok');
