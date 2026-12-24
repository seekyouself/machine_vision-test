// Blind spots: how much of the player each camera shows from every place that can be walked to. node test/cover.mjs [room,room] [--write]
// Prints a map per room (# wall, . seen, o partly, X hidden from the camera in use, digit = a camera that would show it) and --write stores
// the grids the game uses to pick a camera (src/vis.json).
import { launch, game } from './lib.mjs';
import { readFileSync, writeFileSync } from 'node:fs';
const args = process.argv.slice(2), write = args.includes('--write'), quiet = args.includes('--quiet'), only = args.find((a) => !a.startsWith('--'))?.split(',');
const b = await launch(), { page, errors } = await game(b, { w: 160, h: 90, start: false });
const res = await page.evaluate(async (only) => {
  const g = __g, W = g.world; W.hold = true; const out = {}, cache = {}, V = g.player.pos.constructor;
  const depth = (k) => (cache[k] ??= (() => { const im = W.plates[k].d.image, c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d', { willReadFrequently: true, colorSpace: 'srgb' }); x.drawImage(im, 0, 0); return { w: im.width, h: im.height, d: x.getImageData(0, 0, im.width, im.height).data, n: W.plates[k].j.near }; })());
  for (const id of Object.keys(g.rooms)) {
    if (only && !only.includes(id)) continue; W.load(id, { rooms: {}, flags: {} }); if (!W.def.cams.length || W.def.cams.some((c) => c.eye && W.def.live)) continue; const { w, h, g: G, x0, z0, s } = W.nav, reach = new Uint8Array(w * h), Q = [];
    const starts = Object.values(g.rooms).flatMap((R) => R.doors.filter((d) => d.to?.room === id).map((d) => d.to.pos)); if (id === 'office') starts.push([0.4, 0.9]);
    for (const q of starts) { const [i, j] = W.nearestOpen(...W.cell({ x: q[0], z: q[1] })); if (!reach[j * w + i]) { reach[j * w + i] = 1; Q.push([i, j]); } }
    while (Q.length) { const [i, j] = Q.pop(); for (const [a, c] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const x = i + a, y = j + c, m = y * w + x; if (x < 0 || y < 0 || x >= w || y >= h || G[m] || reach[m]) continue; reach[m] = 1; Q.push([x, y]); } }
    const cams = W.def.cams, plates = [...new Set(cams.map((c) => c.plate))], vis = {}, prim = new Uint8Array(w * h);
    for (const pl of plates) await W.fetch(pl); for (const pl of plates) { const c = cams.find((q) => q.plate === pl); W.setCam(c); const D = depth(pl), cam = W.camera, R = [cam.matrixWorld.elements[0], cam.matrixWorld.elements[2]], v = new V(), view = new V(), grid = new Uint8Array(w * h);
      for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { if (!reach[j * w + i]) continue; const X = x0 + (i + 0.5) * s, Z = z0 + (j + 0.5) * s, Y = W.floorY(X, Z); let n = 0; for (const [y, o] of [[0.35, 0], [0.75, 0.1], [0.75, -0.1], [1.1, 0.14], [1.1, -0.14], [1.4, 0.14], [1.4, -0.14], [1.62, 0]]) { v.set(X + R[0] * o, Y + y, Z + R[1] * o); view.copy(v).applyMatrix4(cam.matrixWorldInverse); const dep = -view.z; v.project(cam); if (dep < 0.4 || Math.abs(v.x) > 0.97 || Math.abs(v.y) > 0.97) continue; const px = Math.min(D.w - 1, (v.x * 0.5 + 0.5) * D.w | 0), py = Math.min(D.h - 1, (0.5 - v.y * 0.5) * D.h | 0), k = (py * D.w + px) * 4, inv = (D.d[k] * 256 + D.d[k + 1]) / 65535 / D.n; if (1 / Math.max(inv, 1e-4) > dep - 0.12) n++; } grid[j * w + i] = n; }
      vis[pl] = [...grid]; }
    const px = new Array(w * h).fill(''); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) if (reach[j * w + i]) { const X = x0 + (i + 0.5) * s, Z = z0 + (j + 0.5) * s; const p = cams.map((c) => { const z = c.zone, v = vis[c.plate][j * w + i]; return [v + (z && X >= z[0] && Z >= z[1] && X <= z[2] && Z <= z[3] ? 3 : 0), c.plate]; }); px[j * w + i] = p.reduce((a, b) => (b[0] > a[0] ? b : a))[1]; }
    for (const pl of plates) { const p = W.plates[pl]; p.c.dispose(); p.d.dispose(); p.c = p.d = p.job = null; } delete cache[id];
    out[id] = { w, h, x0, z0, s, reach: [...reach], plates, vis, px };
  } return out;
}, only);
await b.close(); let T = 0, B1 = 0, B2 = 0; const lines = [], store = {};
for (const [id, r] of Object.entries(res)) { let n = 0, bad = 0, never = 0; const rows = []; for (let j = 0; j < r.h; j++) { let L = ''; for (let i = 0; i < r.w; i++) { const m = j * r.w + i; if (!r.reach[m]) { L += ' '; continue; } n++; const v = r.vis[r.px[m]][m], best = Math.max(...r.plates.map((p) => r.vis[p][m])); if (v < 4) bad++; if (best < 4) never++; L += v >= 6 ? '.' : v >= 4 ? 'o' : best >= 5 ? String(r.plates.findIndex((p) => r.vis[p][m] === best) + 1) : 'X'; } rows.push(L); } T += n; B1 += bad; B2 += never; lines.push(`${id.padEnd(10)} cells ${String(n).padStart(4)}  hidden now ${(bad / n * 100).toFixed(0).padStart(3)}%  hidden from every camera ${(never / n * 100).toFixed(0).padStart(3)}%  (x0 ${r.x0} z0 ${r.z0})`); if (!quiet) lines.push(...rows.map((l) => '    ' + l));
  store[id] = Object.fromEntries(r.plates.map((p) => [p, r.vis[p].map((v) => v.toString(9)).join('')])); }
console.log(lines.join('\n')); console.log(`all rooms: hidden now ${(B1 / T * 100).toFixed(1)}%, hidden from every camera ${(B2 / T * 100).toFixed(1)}%`, errors); if (write) writeFileSync('src/vis.json', JSON.stringify(only ? { ...JSON.parse(readFileSync('src/vis.json', 'utf8')), ...store } : store));
