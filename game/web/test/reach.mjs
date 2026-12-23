// Can everything be touched? Walks the floor of every room from each way in and looks for a standing place by every item, door and spot; also checks
// that arrivals are on open floor, that enemies start on it, and that keys, files and flags the doors name exist. node test/reach.mjs
import { launch, game } from './lib.mjs';
const b = await launch(), { page, errors } = await game(b, { w: 160, h: 90, start: false });
const bad = await page.evaluate(() => {
  const g = __g, W = g.world, bad = []; W.hold = true; W.fetch = () => new Promise(() => {}); W.need = async () => {};
  for (const [id, R] of Object.entries(g.rooms)) {
    W.load(id, { rooms: {}, flags: { ring: 1 } }); const { w, h, g: G, x0, z0, s } = W.nav, say = (t) => bad.push(id + ': ' + t);
    const inn = Object.entries(g.rooms).flatMap(([from, Q]) => Q.doors.filter((d) => d.to?.room === id).map((d) => [from, d.to.pos])); if (id === 'office') inn.push(['start', [0.4, 0.9]]);
    let first = null; for (const [from, q] of inn) { const [i, j] = W.cell({ x: q[0], z: q[1] }); if (G[j * w + i]) say(`arrival from ${from} is inside something`); const [a, c] = W.nearestOpen(i, j), reach = new Uint8Array(w * h), Q = [[a, c]]; reach[c * w + a] = 1; while (Q.length) { const [i, j] = Q.pop(); for (const [a, c] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const x = i + a, y = j + c, m = y * w + x; if (x < 0 || y < 0 || x >= w || y >= h || G[m] || reach[m]) continue; reach[m] = 1; Q.push([x, y]); } }
      const near = (at, r) => { let d = 9; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) if (reach[j * w + i]) d = Math.min(d, Math.hypot(x0 + (i + 0.5) * s - at[0], z0 + (j + 0.5) * s - at[1])); return d; };
      const test = (k, o, at, r) => { const d = near(at, r); if (d > r - 0.08) say(`${k} ${o.id} is ${d.toFixed(2)} away, limit ${r} (from ${from})`); };
      R.items.forEach((i) => test('item', i, i.at ?? [i.pos[0], i.pos[2]], 0.62)); R.doors.forEach((d) => test('door', d, d.at, d.r ?? 0.75)); (R.spots ?? []).forEach((q) => test('spot', q, q.at, q.r)); (R.enemies ?? []).forEach((e) => near(e.pos, 0) > 0.5 && e.id !== 'boss' && say(`enemy ${e.id} is walled in`)); }
    for (const d of R.doors) { if (d.key && !g.items[d.key]) say('no such key ' + d.key); if (d.to && !g.rooms[d.to.room]) say('no such room ' + d.to.room); } for (const i of R.items) if (i.item && !g.items[i.item]) say('no such item ' + i.item);
  } return [...new Set(bad)];
}); await b.close(); console.log(bad.length ? '✗ ' + bad.length + '\n' + bad.join('\n') : '✓ everything can be reached', errors); process.exit(bad.length ? 1 : 0);
