// Every room loads, and everything in it can be walked to from its first door: doors, things, places to use, people.
import { launch, game } from './lib.mjs';
const b = await launch(), { page, errors } = await game(b, { start: true });
const out = await page.evaluate(async () => {
  const g = window.__g, bad = [], D = [], t0 = performance.now(); g.lock = 1; let n = 0;
  for (const id of Object.keys(g.rooms)) {
    const R = g.rooms[id]; try { g.enter(id, R.doors[0]?.id ?? null); for (let i = 0; i < 3; i++) R.tick?.(g.world, 1 / 30, i / 30); } catch (e) { bad.push(`${id}: ${e.stack.split('\n').slice(0, 3).join(' | ')}`); continue; }
    n++; const w = g.world, N = w.nav, cell = (x, z) => { const i = Math.floor((x - N.x0) / N.s), j = Math.floor((z - N.z0) / N.s); return i < 0 || j < 0 || i >= N.w || j >= N.h ? -1 : j * N.w + i; }, P = g.player.pos, seen = new Uint8Array(N.w * N.h), q = []; { let s = -1, sd = 9; for (let c = 0; c < seen.length; c++) if (!N.g[c]) { const x = N.x0 + (c % N.w + .5) * N.s, z = N.z0 + ((c / N.w | 0) + .5) * N.s, d = Math.hypot(x - P.x, z - P.z); if (d < sd) { sd = d; s = c; } } if (sd > 0.5) bad.push(`${id}: no floor at the first door (${sd.toFixed(2)})`); if (s >= 0) { seen[s] = 1; q.push(s); } }
    while (q.length) { const c = q.pop(), i = c % N.w, j = c / N.w | 0; for (const [a, d] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const u = i + a, v = j + d; if (u < 0 || v < 0 || u >= N.w || v >= N.h) continue; const k = v * N.w + u; if (!seen[k] && !N.g[k]) { seen[k] = 1; q.push(k); } } }
    const near = (x, z) => { let m = 99; for (let c = 0; c < seen.length; c++) if (seen[c]) m = Math.min(m, Math.hypot(N.x0 + (c % N.w + .5) * N.s - x, N.z0 + ((c / N.w | 0) + .5) * N.s - z)); return m; };
    for (const d of R.doors) { if (!d.at || !d.arr) { bad.push(`${id}: door ${d.back} has no place`); continue; } const m = near(...d.at); if (m > d.r) bad.push(`${id}: door to ${d.back} is ${m.toFixed(2)} from the floor (r ${d.r.toFixed(2)})`); if (near(...d.arr) > 0.3) bad.push(`${id}: arrives off the floor from ${d.back}`); }
    for (let i = 0; i < R.doors.length; i++) for (let j = 0; j < i; j++) { const a = R.doors[i].at, c = R.doors[j].at; if (a && c && Math.hypot(a[0] - c[0], a[1] - c[1]) < 0.5 && Math.hypot(a[0] - c[0], a[1] - c[1]) > 0.02) bad.push(`${id}: doors to ${R.doors[i].back} and ${R.doors[j].back} coincide`); }
    const wet = (at) => R.basin && !R.basin.open && at && Math.abs(at[0] - R.basin.x) < R.basin.a + 0.8 && Math.abs(at[1] - R.basin.z) < R.basin.b + 0.8;                   // under water until the pool is drained
    for (const s of R.spots) if (!s.live && !wet(s.at) && (!s.at || near(...s.at) > s.r)) bad.push(`${id}: spot ${s.id} is ${s.at ? near(...s.at).toFixed(2) : 'nowhere'} (r ${s.r.toFixed(2)})`);
    for (const i of R.items) { const p = i.at ?? [i.pos[0], i.pos[2]]; if (!(R.basin && !R.basin.open && i.pos?.[1] < -1) && near(...p) > 0.8) bad.push(`${id}: ${i.id} is ${near(...p).toFixed(2)} away`); }
    for (const e of R.enemies) if (!e.hidden && near(...e.pos) > 0.6) bad.push(`${id}: ${e.id} stands off the floor`);
  }
  return { n, bad, ms: performance.now() - t0 | 0 };
});
console.log(out.n, 'rooms,', out.ms, 'ms'); console.log(out.bad.join('\n')); console.log([...new Set(errors)].slice(0, 10).join('\n')); await b.close(); process.exit(out.bad.length || errors.length ? 1 : 0);
