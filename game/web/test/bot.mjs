// Plays the whole level with held keys only: walks, fights, heals, solves the locks. Proves the demo can be finished.
import { launch, game } from './lib.mjs';
const b = await launch(), N = 4, half = process.argv[2];   // a: up to the hotel boss, b: from the car park to the lift, nothing: two runs of each
const runs = await Promise.all(Array.from({ length: N }, async (_, k) => {
  const part = half ?? 'ab'[k % 2], { page, errors } = await game(b, { w: 320, h: 180 });
  const r = await page.evaluate(async (part) => {
    const g = window.__g, p = g.player, log = []; let end = null, t = 0, wait = 0; const wrap = (a) => Math.atan2(Math.sin(a), Math.cos(a)); g.ui.ended = async (x) => { end = x; return new Promise(() => {}); };
    const s = (d, h = [], q = []) => { step(d, h, q); t += d; }, ang = (q) => wrap(Math.atan2(q.x - p.pos.x, q.z - p.pos.z) - p.yaw), slot = (f) => g.s.inv.findIndex((x) => x && f(x));
    const heal = () => { const i = slot((x) => ['herbG', 'herbGR', 'herbGG', 'herbGB', 'spray'].includes(x.id)); if (i >= 0 && (g.s.hp < 50)) g.useHeal(i); };
    const fight = () => {                                              // returns true when it acted
      if (p.grab) { s(0.1, [], ['act']); return true; }
      const e = g.enemies.filter((e) => !e.dead && (e.awake || (e.mode !== 'eat' && !e.isLow())) && Math.hypot(e.pos.x - p.pos.x, e.pos.z - p.pos.z) < (e.def.boss ? 7 : 5) && g.world.sees(p.pos, e.pos)).sort((a, b) => p.pos.distanceTo(a.pos) - p.pos.distanceTo(b.pos))[0]; if (!e) return false;
      const gun = ['magnum', 'shotgun', 'handgun'].filter((id) => e.def.boss || id !== 'magnum' || !['shotgun', 'handgun'].some((q) => slot((x) => x.id === q && x.mag > 0) >= 0)).map((id) => slot((x) => x.id === id && (x.mag > 0 || g.count({ magnum: 'ammo44', shotgun: 'shells', handgun: 'ammo9' }[id]) > 0))).find((i) => i >= 0); if (gun == null) return false; if (g.s.equip !== gun) g.equip(gun); const G = g.s.inv[gun], am = slot((x) => x.id === { magnum: 'ammo44', shotgun: 'shells', handgun: 'ammo9' }[G.id]); if (!G.mag && am >= 0) g.combine(am, gun);   // reload from the inventory, as players do
     
      const a = ang(e.pos), low = e.isLow() && p.pos.distanceTo(e.pos) < 3.4, h = ['aim']; if (e.isLow() && !low) { if (!e.awake || ++wait > 60) return false; s(0.1); return true; } wait = 0; if (low) h.push('down'); if (Math.abs(a) > 0.1) h.push(a > 0 ? 'left' : 'right'); s(1 / 30, h, Math.abs(a) < 0.16 ? ['act'] : []); return true;
    };
    const goto = async (room, x, z, tx, tz) => { let n = 0; while (Math.hypot(p.pos.x - x, p.pos.z - z) > 0.28 && n++ < 6000) { if (g.s.hp <= 0) throw new Error('died in ' + g.s.room + ' at ' + t.toFixed(0) + 's by ' + g.enemies.filter((e) => e.awake && !e.dead).map((e) => e.kind)); heal(); if (g.ui.busy) await skip(); if (fight()) continue; const w = g.world.route(p.pos, { x, z }); if (!w) throw new Error('no route ' + room); const a = ang(w), h = []; if (Math.abs(a) > 0.08) h.push(a > 0 ? 'left' : 'right'); if (Math.abs(a) < 0.5) h.push('up', ...(Math.hypot(p.pos.x - x, p.pos.z - z) > 1 ? ['run'] : [])); s(1 / 30, h); } if (n >= 6000) throw new Error(`stuck ${room} ${p.pos.x.toFixed(1)},${p.pos.z.toFixed(1)}`); for (let i = 0; i < 60 && Math.abs(ang({ x: tx, z: tz })) > 0.1; i++) s(1 / 30, [ang({ x: tx, z: tz }) > 0 ? 'left' : 'right']); };
    const boss = async (done) => { for (let i = 0; i < 6000 && !done(); i++) { heal(); if (g.ui.busy || g.lock) { await skip(2); await tick(); } if (g.s.hp <= 0) throw new Error('died to boss'); if (!fight()) { const e = g.enemies.find((e) => e.id === 'boss' && !e.dead); if (e && p.pos.distanceTo(e.pos) < 2.4) s(1 / 30, ['up', 'run', 'left']); else s(1 / 30); } if (i % 20 === 0) await tick(); } };
    const act = async (x, z, tx, tz) => { await goto(g.s.room, x, z, tx, tz); s(1 / 30, [], ['act']); for (let i = 0; i < 6; i++) await tick(); await skip(); };
    try {
      if (part !== 'b') {
      await act(2.2, 1.55, 2.4, 2); await act(2.0, 1.55, 2.15, 2.1); await act(2.35, 0.6, 3, 0.6); if (g.s.room !== 'hall') throw new Error('not hall'); log.push(['hall', g.s.hp]);
      await act(-2.9, 0.35, -2.9, 0.9); await act(5.3, -6.0, 5.15, -6.5); await act(5.9, -6.25, 5.9, -7); log.push([g.s.room, g.s.hp, t | 0]);
      await act(0.0, -13.9, 0.1, -13.2); log.push(['key', g.has('storageKey'), g.s.hp]); for (let i = 0; i < 900 && g.enemies.some((e) => e.awake && !e.dead); i++) { heal(); if (!fight()) s(1 / 30); if (g.s.hp <= 0) throw new Error('died runner'); }
      await act(5.4, -9.2, 5.4, -9); await act(-18.0, -14.6, -18.6, -15.3); log.push([g.s.room, g.s.hp, t | 0]); await act(0, -0.5, 0, -1); if (g.s.room === 'hall') await act(0, -0.5, 0, -1); log.push([g.s.room, g.s.hp]);
      await act(1.2, -1.95, 1.2, -2.6); await act(0.4, -1.95, 0.4, -2.6); await act(-2.35, -2.1, -2.4, -3); log.push(['shotgun', g.has('shotgun'), 'fuse', g.has('fuse')]); await act(0, 2.35, 0, 3); await act(5.9, -6.25, 5.9, -7);
      await act(5.6, -12.4, 6.2, -12.4); log.push(['power', g.flag('power'), g.s.hp]); await act(5.85, -13.9, 6.5, -13.9); log.push([g.s.room, g.s.hp, t | 0]);
      await act(0.4, 2.95, 0.4, 3.6); await act(4.3, 0.0, 5.1, -0.1); await act(2.5, -3.3, 2.5, -2.6); await act(3.1, -3.3, 3.1, -2.6); log.push(['magnum', g.has('magnum'), g.s.hp]); const m = slot((x) => x.id === 'magnum'); if (m >= 0) g.equip(m); await act(1.4, -3.3, 1.4, -2.6); log.push(['boss', g.enemies.some((e) => e.id === 'boss')]);
      await boss(() => g.flag('side')); await skip(); log.push(['boss down', g.s.hp, t | 0]); if (g.flag('side')) end = 'half'; }
      if (part !== 'a') {
        g.s.inv = [{ id: 'handgun', n: 1, mag: 12 }, { id: 'shotgun', n: 1, mag: 6 }, { id: 'magnum', n: 1, mag: 6 }, { id: 'ammo9', n: 24 }, { id: 'shells', n: 10 }, { id: 'spray', n: 1 }, null, null]; g.equip(0); g.setFlag('side'); put('garage', -7.1, -1.2, 1.57);
        const mark = (k) => log.push([k, g.s.room, g.s.hp, t | 0, g.count('ammo9') + '/' + g.count('shells')]), clear = async () => { for (let i = 0; i < 1500 && g.enemies.some((e) => e.awake && !e.dead); i++) { heal(); if (g.ui.busy) await skip(); if (!fight()) s(1 / 30); if (g.s.hp <= 0) throw new Error('died in ' + g.s.room); } };
        const pass = async (room, ...a) => { for (let i = 0; i < 3 && g.s.room !== room; i++) await act(...a); if (g.s.room !== room) throw new Error('not in ' + room); mark(room); };
        await act(-6.6, 1.55, -6.6, 1.2); await act(-1.3, -2.5, -1.4, -3); await pass('apartment', -5.4, -4.9, -5.4, -6); await act(3.2, 0.95, 4, 0.95); await act(3.2, -0.12, 4, -0.12); log.push(['cutter', g.has('boltCutter')]); await clear(); await pass('garage', -1.4, 2.35, -1.4, 3);
        await act(7.4, -3.2, 8, -3.4); log.push(['gate', g.flag('door_g4')]); await pass('hospital', 7.35, 3.1, 8, 2.75); await act(-3.7, -1.0, -3.7, -1.6); log.push(['card', g.has('staffCard')]); await clear(); await act(3.9, 1.5, 3.9, 2.6); await act(3.5, -2.3, 3, -2.8); await pass('garage', -4, 2.7, -4, 3.4); await pass('park', 7.4, -3.2, 8, -3.4);
        await act(-1.6, 1.9, -1.6, 2.4); await act(4.2, -1.3, 4.2, -1.9); await pass('subway', 6.35, -4.0, 6.55, -5); await act(-6.2, 0.45, -6.3, 0.3); await act(9.5, -1.4, 9.7, -1.8); await pass('train', 1.4, -1.95, 1.4, -3); await act(-4.4, -0.4, -4.5, -0.9); await pass('sewer', 4.4, -0.75, 4.4, -2);
        await act(4.6, 4.2, 4.6, 4.8); for (const x of [7.0, 4.2, 5.6]) await act(x, -4.0, x, -5); log.push(['drain', g.flag('drain')]); await act(-6.6, -4.0, -6.6, -4.5); await act(-2.8, -4.5, -2.8, -5); await pass('lab', -4.9, -4.6, -4.9, -5.5);
        await act(6.1, -2.7, 6.6, -2.7); await act(-1.4, 4.2, -1.4, 4.8); await act(2.6, 4.2, 2.6, 4.7); const m = slot((x) => x.id === 'magnum'); if (m >= 0) g.equip(m); await act(-0.9, 1.4, -0.9, 0.5); log.push(['boss', g.enemies.some((e) => e.id === 'boss')]); await boss(() => g.flag('lift')); await skip(); mark('boss down'); if (g.flag('lift')) { await goto('lab', 6.8, 1.75, 7.5, 1.75); s(1 / 30, [], ['act']); for (let i = 0; i < 40 && !end; i++) { await skip(3); await tick(); } } }
    } catch (e) { log.push('STOP ' + e.message); }
    return { end, min: (t / 60).toFixed(1), log: JSON.stringify(log), left: g.s.inv.filter(Boolean).map((x) => x.id + (x.mag ?? x.n)).join(' ') };
  }, part); r.part = part; r.errors = errors.slice(0, 2); await page.context().close(); return r;
}));
await b.close(); runs.forEach((r) => console.log(r.end ? '✓' : '✗', JSON.stringify(r)));
