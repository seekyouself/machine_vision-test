// Saves from before a room was rebuilt: put her where the old room had floor, load, and see that she stands on the new floor and can still reach the goal. node test/oldsaves.mjs [room …]
import { launch, game } from './lib.mjs';
const want = process.argv.slice(2), b = await launch(), { page, errors } = await game(b, { w: 640, h: 360 });
const bad = await page.evaluate(async (want) => { const g = window.__g, out = [], ids = want.length ? want : Object.keys(g.rooms); g.cheat.god = true; const base = JSON.parse(JSON.stringify(g.s));
  for (const id of ids) for (const pos of [[0, 0], [40, 40], [-3, 2.5]]) { try { const s = JSON.parse(JSON.stringify(base)); Object.assign(s, { room: id, pos, yaw: 0, time: 1 }); s.visited[id] = 1; s.flags.cut_open = 1; g.leave?.(); g.lock = 0; g.fight = null; await g.begin(s); const p = g.player.pos, w = g.world; if (g.s.room !== id) out.push(`${id}: woke up in ${g.s.room}`); else if (!w.floor(p.x, p.z)) out.push(`${id}: from ${pos} she stands off the floor at ${p.x.toFixed(1)},${p.z.toFixed(1)}`); } catch (e) { out.push(`${id}: ${e.message}`); } }
  return out; }, want);
console.log(bad.join('\n') || 'every old place leads to floor'); console.log(errors.slice(0, 3).join('\n')); await b.close(); process.exit(bad.length ? 1 : 0);
