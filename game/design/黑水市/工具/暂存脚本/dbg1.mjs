import { launch, game } from '/home/user/machine_vision-test/game/web/test/lib.mjs';
const b = await launch(); const t0 = Date.now(); let r; try { r = await game(b, { w: 960, h: 540 }); } catch (e) { console.log('boot fail', e.message.slice(0, 300)); }
console.log('boot', Date.now() - t0); const { page, errors } = r;
const out = process.argv[2];
const shots = [['hall1', 'hall', -3.4, 0, 1.57], ['street', 'street', -3.4, -9.0, 0.6], ['ave', 'avenue', -5, 1.6, 0.9], ['pol', 'police', 1.6, 0.6, -1.2]];
for (const [n, room, x, z, y] of shots) { const t = await page.evaluate(([room, x, z, y]) => { const g = window.__g, t = performance.now(); put(room, x, z, y); step(0.6); g.draw(); return performance.now() - t; }, [room, x, z, y]); console.log(n, t | 0); await page.screenshot({ path: `${out}/${n}.jpg`, type: 'jpeg', quality: 88 }); }
console.log([...new Set(errors)].slice(0, 6)); await b.close();
