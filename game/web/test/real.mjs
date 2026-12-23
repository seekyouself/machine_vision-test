// Real keyboard, real clock, no test shortcuts: title -> new game -> intro -> walk -> door cutscene -> next room.
import { launch } from './lib.mjs'; import { fileURLToPath } from 'node:url';
const out = process.argv[2], b = await launch(), p = await (await b.newContext({ viewport: { width: 480, height: 270 } })).newPage(), err = []; p.on('pageerror', (e) => err.push(e.message));
await p.goto('file://' + fileURLToPath(new URL('../dist/blackwater.html', import.meta.url))); await p.waitForFunction(() => window.__g?.ui.busy, null, { timeout: 30000 });
const until = (f) => p.waitForFunction(f, null, { timeout: 20000 }); await p.keyboard.press('Enter'); await until(() => __g.state === 'play' && __g.ui.busy);
for (let i = 0; i < 12 && await p.evaluate(() => __g.ui.busy); i++) { await p.keyboard.press('KeyE'); await p.waitForTimeout(250); }
const z = await p.evaluate(() => __g.player.pos.toArray()); await p.keyboard.down('KeyW'); await p.waitForTimeout(900); await p.keyboard.up('KeyW'); const dz = await p.evaluate((q) => Math.hypot(__g.player.pos.x - q[0], __g.player.pos.z - q[2]), z);
await p.evaluate(() => { const g = __g; g.setFlag('machine'); const d = g.world.def.doors.find((q) => q.back === 'astair'); g.player.place(d.arr[0], d.arr[1], Math.atan2(d.at[0] - d.arr[0], d.at[1] - d.arr[1])); }); await p.waitForTimeout(200); await p.keyboard.press('KeyE');
await until(() => __g.cut && __g.cut.t > 0.9); await p.screenshot({ path: out + '/door.png' }); await until(() => __g.s.room === 'astair' && !__g.lock);
await p.keyboard.press('Tab'); await p.waitForTimeout(400); const inv = await p.evaluate(() => !!document.querySelector('.inv')); await p.keyboard.press('Backspace'); await p.waitForTimeout(200);
await p.keyboard.press('Escape'); await p.waitForTimeout(300); const pause = await p.evaluate(() => !!document.querySelector('.pausem'));
const ok = dz > 0.2 && inv && pause && !err.length; console.log(ok ? '✓' : '✗', JSON.stringify({ dz, inv, pause, err })); await b.close(); process.exit(ok ? 0 : 1);
