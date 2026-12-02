// usage: node tools/render_html.mjs <page.html> <outdir> <seconds> [w h] [frameList "a-b"]
// Each page exposes window.ready and window.seek(t). Frames -> outdir/f0000.jpg
import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path';
const [,, page, outdir, secs, w = '1080', h = '1920', spec] = process.argv;
fs.mkdirSync(outdir, { recursive: true });
const root = path.dirname(path.resolve(page));
const types = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, s) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0);
await new Promise((r) => srv.on('listening', r));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const pg = await b.newPage({ viewport: { width: +w, height: +h } });
pg.on('pageerror', (e) => console.log('ERR', e.message));
await pg.goto(`http://localhost:${srv.address().port}/${path.basename(page)}`);
await pg.waitForFunction(() => window.ready, null, { timeout: 120000 });
await pg.evaluate(() => document.fonts.ready);
const N = Math.round(+secs * 30);
let frames = [...Array(N).keys()];
if (spec) { frames = []; for (const part of spec.split(',')) { if (part.includes('-')) { const [a, c] = part.split('-').map(Number); for (let f = a; f <= c; f++) frames.push(f); } else frames.push(+part); } }
const t0 = Date.now();
for (const f of frames) {
  await pg.evaluate((t) => window.seek(t), f / 30);
  await pg.screenshot({ path: path.join(outdir, `f${String(f).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 92 });
}
console.log(`done ${frames.length} frames ${((Date.now() - t0) / frames.length).toFixed(0)} ms/frame`);
await b.close(); srv.close();
