// Small "Style: ..." badge PNGs for clips whose engine has no badge of its own.
import { chromium } from 'playwright'; import fs from 'fs';
const f = (n) => fs.readFileSync('html/' + n).toString('base64');
const css = `@font-face{font-family:B;font-weight:800;src:url(data:font/woff2;base64,${f('baloo-da-2-latin-800-normal.woff2')})}@font-face{font-family:B;font-weight:500;src:url(data:font/woff2;base64,${f('baloo-da-2-latin-500-normal.woff2')})}`;
const B = [['reachmora', 'Style: ReachMora 2D (new kit)', 'upload: reachmora-2d-longform · 16:9', 1.0], ['cartoon-short', 'Style: Cartoon Short 3D (new kit)', 'upload: cartoon-short-kit · 9:16', 1.0]];
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 900, height: 140 } });
for (const [k, t, s] of B) {
  await pg.setContent(`<style>${css}body{margin:0;background:transparent}</style><div style="display:inline-block;margin:10px;padding:14px 26px;border-radius:18px;background:rgba(0,0,0,.72);color:#fff;font:800 40px/1.05 B">${t}<div style="font-weight:500;font-size:26px;opacity:.8">${s}</div></div>`);
  await pg.evaluate(() => document.fonts.ready); await pg.screenshot({ path: `panels/badge_${k}.png`, omitBackground: true });
}
await b.close();
