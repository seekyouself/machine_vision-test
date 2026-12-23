// Figures beside Erin in a real room, at the distance the game shows them: node test/stage.mjs out.png room[@x,z] kind[:pose][,kind...] [room2[@x,z] kinds2 ...]
// Living people stand as the story has them; everybody else is an enemy that has not noticed her. They stand in a row to her left and look at the camera.
import { launch, game } from './lib.mjs';
const [, , out, ...rest] = process.argv; if (rest.length < 2) { console.log('node test/stage.mjs out.png room[@x,z] kind[,kind...]'); process.exit(1); }
const b = await launch(), { page, errors } = await game(b, { w: 1280, h: 720 }), im = [];
await page.evaluate(async () => { const g = window.__g; g.cheat.god = true; await g.world.need('diner'); g.enter('diner', g.rooms.diner.doors[0].id); for (let i = 0; i < 9; i++) await tick(); await skip(400); window.Actor = g.actors[0]?.constructor; });
for (let i = 0; i < rest.length; i += 2) {
  const [room, at] = rest[i].split('@'), n = await page.evaluate(async ([room, at, kinds]) => {
    const g = window.__g, p = g.player; g.lock = 0; g.fight = null; await g.world.need(room); g.enter(room, g.rooms[room].doors[0].id); for (let i = 0; i < 9; i++) await tick(); await skip(400); for (const e of [...g.enemies]) e.rig.root.removeFromParent(); g.enemies.length = 0; for (const a of g.actors ?? []) a.rig.root.removeFromParent(); g.actors = [];
    const o = at ? { x: at[0], z: at[1] } : g.world.nearest(p.pos.x, p.pos.z) && { x: p.pos.x + Math.sin(p.yaw) * 1.2, z: p.pos.z + Math.cos(p.yaw) * 1.2 }; p.place(o.x, o.z, 0); g.world.updateCamera(p.pos, true); await skip(300); const c = g.world.camera; c.updateMatrixWorld(); const E = c.matrixWorld.elements, rx = E[0], rz = E[2], l = Math.hypot(rx, rz) || 1, face = Math.atan2(c.position.x - o.x, c.position.z - o.z); p.place(o.x, o.z, face + 0.35); let n = 0;
    for (const [i, k] of kinds.entries()) { const d = 0.95 * (i + 1) + (/reaper|kane[23]/.test(k) ? 0.35 : 0), x = o.x + rx / l * d, z = o.z + rz / l * d, yaw = face - 0.25; let r; if (['jason', 'mei'].includes(k)) { const a = new window.Actor(g, k, x, z, yaw, {}); g.actors.push(a); r = a; } else { const id = 'stage' + i, D = g.world.def.enemies; D.push({ id, kind: k, pos: [x, z], yaw }); g.spawn(id); D.pop(); r = g.enemies.find((e) => e.id === id); if (r) { r.awake = false; r.set('idle'); r.yaw = yaw; } } if (r) n++; }
    g.lock = 1; for (let i = 0; i < 40; i++) { for (const e of g.enemies) e.pose(1 / 30); for (const a of g.actors) a.rig && a.step(1 / 30); } g.world.updateCamera(p.pos, true); g.frame(1 / 30); g.frame(1 / 30); g.lock = 0; return n;
  }, [room, at?.split(',').map(Number), rest[i + 1].split(',')]);
  console.log(room, n + ' placed'); im.push((await page.screenshot({ type: 'jpeg', quality: 90 })).toString('base64'));
}
const p = await b.newPage(); await p.setViewportSize({ width: 1280, height: 720 * im.length }); await p.setContent(`<body style="margin:0;font-size:0">${im.map((i) => `<img src="data:image/jpeg;base64,${i}">`).join('')}`); await p.screenshot({ path: out }); console.log(errors.slice(0, 5).join('\n')); await b.close();
