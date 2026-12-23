// Backed into a corner: how often the pack gets to strike, and whether a player who fights back gets out. node test/corner.mjs
import { launch, game } from './lib.mjs';
const b = await launch(), { page, errors } = await game(b, { w: 160, h: 90 });
const out = await page.evaluate(async () => {
  const g = __g, R = [], E = g.enemyClass, set = (kinds) => { put('theatre', 0, 3, 0); g.setFlag('matronUp'); g.enemies = []; g.s.hp = 100; g.s.poison = false; g.hazards = []; g.attackT = 0; at(-5.2, 0.4, Math.PI / 2); g.player.inv = 0; kinds.forEach((k, i) => { const e = new E(g, { id: 'q' + i, kind: k, pos: [-4.3, 0.4 + (i - (kinds.length - 1) / 2) * 0.75], yaw: -Math.PI / 2 }); e.awake = true; e.set('chase'); e.cool = 0.3; g.enemies.push(e); }); };
  // the west wall between basin and cupboard is a pocket: open to the east only
  for (const kinds of [['shambler'], ['shambler', 'nurse'], ['shambler', 'cop', 'patient'], ['dog'], ['dog', 'dog'], ['runner'], ['crawler'], ['brute']]) {
    const gaps = []; let last = null, esc = [], hurtOut = [];
    for (let n = 0; n < 6; n++) { set(kinds); last = null; let was = g.player.grab, h0 = g.s.hp; for (let t = 0; t < 14; t += 1 / 30) { g.s.hp = Math.max(g.s.hp, 60); h0 = g.s.hp; step(1 / 30, [], g.player.grab && Math.floor(t * 30) % 5 === 0 ? ['act'] : []); const p = g.player, start = (p.grab && !was) || (!p.grab && !was && g.s.hp < h0 - 3); if (start) { if (last != null) gaps.push(t - last); last = t; } was = p.grab; } }
    for (let n = 0; n < 12; n++) { set(kinds); let t = 0, lost = 0; for (; t < 15; t += 1 / 30) { const p = g.player, h = g.s.hp; g.s.hp = Math.max(g.s.hp, 60); const e = g.enemies.filter((q) => !q.dead).sort((x, y) => Math.hypot(x.pos.x - p.pos.x, x.pos.z - p.pos.z) - Math.hypot(y.pos.x - p.pos.x, y.pos.z - p.pos.z))[0]; const to = Math.atan2(1.5 - p.pos.x, 0.5 - p.pos.z), d = Math.atan2(Math.sin(to - p.yaw), Math.cos(to - p.yaw)); const h1 = g.s.hp; step(1 / 30, p.grab ? [] : [...(d > 0.1 ? ['left'] : d < -0.1 ? ['right'] : []), ...(Math.abs(d) < 0.8 ? ['up', 'run'] : [])], p.grab && Math.floor(t * 30) % 5 === 0 ? ['act'] : []); lost += Math.max(0, h1 - g.s.hp); if (Math.hypot(p.pos.x + 5.2, p.pos.z - 0.4) > 2.6) break; } esc.push(t); hurtOut.push(lost); }
    const m = (a) => (a.length ? (a.reduce((x, y) => x + y, 0) / a.length).toFixed(1) : '-'); R.push(`${kinds.join('+').padEnd(24)} between strikes: mean ${m(gaps)} s, shortest ${gaps.length ? Math.min(...gaps).toFixed(1) : '-'} s | out of the corner: mean ${m(esc)} s, worst ${Math.max(...esc).toFixed(1)} s, health lost ${m(hurtOut)}`);
  } return R;
});
console.log(out.join('\n'), errors); await b.close();
