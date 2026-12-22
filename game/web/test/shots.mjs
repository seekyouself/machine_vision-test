import { launch, game } from './lib.mjs';
const out = process.argv[2], b = await launch();
const V = [['office1', 'office', -0.6, 0.6, 2.4], ['office2', 'office', 2.0, 0.6, -1.2], ['hall1', 'hall', -3.4, 0, 1.57], ['hall2', 'hall', 1.0, 0.1, 1.57], ['hall3', 'hall', 5.9, -2.0, 3.14], ['store1', 'storage', 0, 1.2, 3.14], ['store2', 'storage', -0.6, -1.8, 2.6], ['alley', 'street', -15.6, -13.8, 1.57], ['street', 'street', -3.4, -9.0, 0.6], ['corner', 'street', 3.6, -7.6, 3.14], ['hotel1', 'hotel', -1.6, 2.2, 2.6], ['hotel2', 'hotel', 0.6, -1.7, 2.6]];
const n = 3, t0 = Date.now();
await Promise.all(Array.from({ length: n }, async (_, k) => {
  const { page, errors } = await game(b, { w: 960, h: 540 });
  for (const [name, room, x, z, yaw] of V.filter((_, i) => i % n === k)) { await page.evaluate(([room, x, z, yaw]) => { const g = window.__g; if (g.s.room !== room) put(room, x, z, yaw); else at(x, z, yaw); step(0.7, yaw > 2 ? ['aim'] : []); g.draw(); }, [room, x, z, yaw]); await page.screenshot({ path: `${out}/r_${name}.jpg`, type: 'jpeg', quality: 85 }); }
  if (errors.length) console.log('ERRORS', [...new Set(errors)].slice(0, 5));
}));
console.log('done', Date.now() - t0); await b.close();
