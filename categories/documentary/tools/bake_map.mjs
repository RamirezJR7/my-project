// Bake a North Atlantic map (real Natural Earth coastlines) into SVG path data.
// usage: node bake_map.mjs out.json
import fs from "fs";
import { geoConicConformal, geoPath, geoGraticule10, geoInterpolate, geoBounds } from "d3-geo";
import { feature } from "topojson-client";

const W = 1500, H = 1000;
const topo = JSON.parse(fs.readFileSync(new URL("./node_modules/world-atlas/countries-50m.json", import.meta.url)));
const countries = feature(topo, topo.objects.countries).features;
const view = { type: "Polygon", coordinates: [[[-82, 30], [-82, 62], [14, 62], [14, 30], [-82, 30]]] };
const proj = geoConicConformal().parallels([38, 58]).rotate([34, 0]).fitExtent([[30, 30], [W - 30, H - 30]], view);
const path = geoPath(proj);

const out = { W, H, countries: [], graticule: path(geoGraticule10()), pts: {}, route: "", plan: "", samples: [] };
for (const f of countries) {
  const [[x0, y0], [x1, y1]] = geoBounds(f);
  if (x1 < -95 || x0 > 30 || y1 < 25 || y0 > 72) continue;
  const d = path(f);
  if (!d) continue;
  const c = path.centroid(f);
  if (!isFinite(c[0])) continue;
  out.countries.push({ name: f.properties.name, d, cx: Math.round(c[0]), cy: Math.round(c[1]) });
}
const P = { SOUTHAMPTON: [-1.40, 50.90], CHERBOURG: [-1.62, 49.65], QUEENSTOWN: [-8.29, 51.85], SINK: [-49.95, 41.73], "NEW YORK": [-74.0, 40.71] };
for (const k in P) out.pts[k] = proj(P[k]).map(v => Math.round(v * 10) / 10);
// sailed route: the three ports, then a great circle toward the sinking site
const legs = [[P.SOUTHAMPTON, P.CHERBOURG], [P.CHERBOURG, P.QUEENSTOWN], [P.QUEENSTOWN, P.SINK]];
const pts = [];
for (const [a, b] of legs) {
  const ip = geoInterpolate(a, b);
  const n = a === P.QUEENSTOWN ? 60 : 12;
  for (let i = 0; i <= n; i++) pts.push(proj(ip(i / n)));
}
out.route = "M" + pts.map(p => p[0].toFixed(1) + " " + p[1].toFixed(1)).join(" L");
out.samples = pts.map(p => [Math.round(p[0] * 10) / 10, Math.round(p[1] * 10) / 10]);
const ip2 = geoInterpolate(P.SINK, P["NEW YORK"]);
out.plan = "M" + Array.from({ length: 31 }, (_, i) => proj(ip2(i / 30))).map(p => p[0].toFixed(1) + " " + p[1].toFixed(1)).join(" L");
fs.writeFileSync(process.argv[2], JSON.stringify(out));
console.log("countries", out.countries.length, "pts", JSON.stringify(out.pts));
