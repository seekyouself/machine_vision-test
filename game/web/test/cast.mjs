// Portrait sheets of the whole cast under neutral light: node test/cast.mjs <out>
import { launch, game } from './lib.mjs';
const only = process.argv[3], out = process.argv[2], b = await launch(), rows = [['player', 'shambler', 'worker', 'cop', 'nurse', 'patient'], ['runner', 'bloater', 'crawler', 'matron', 'brute', 'tyrant', 'leech']];
await Promise.all(rows.map(async (row, n) => {
  if (only && n != only) return;
  const { page, errors } = await game(b, { w: 1280, h: 720 });
  await page.evaluate((row) => { const g = window.__g; put('subway', -4, 0.6, 0); const W = g.world, S = W.scene; g.enemies.forEach((e) => e.rig.root.removeFromParent()); g.enemies.length = 0; W.plate.visible = false; W.look = null; S.fog.near = 90; S.fog.far = 100; S.background = S.background.clone().set('#1a1d1f'); g.player.rig.root.visible = false;
    const gap = row.length > 6 ? 1.35 : 0.95; row.forEach((k, i) => { const x = i * gap, yaw = [0.35, -0.3, 0.3, -0.2, 0.25, -0.35, 0.2][i]; if (k === 'player') { g.player.rig.root.visible = true; g.player.place(x, 0, yaw); for (let j = 0; j < 20; j++) g.player.pose(0.05, {}); return; } const e = new g.enemyClass(g, { id: k, kind: k, pos: [x, 0], yaw }); if (k === 'leech') { e.mode = 'chase'; e.rise = -0.85; } for (let j = 0; j < 25; j++) e.pose(0.05); });
    const c = W.camera, m = (row.length - 1) * gap / 2; c.fov = 24; c.updateProjectionMatrix(); c.position.set(m, 1.3, gap * row.length * 1.42); c.lookAt(m, row.length > 6 ? 1.15 : 0.95, 0); c.updateMatrixWorld(); W.fill.position.set(m - 3, 4, 8); W.fill.target.position.set(m, 0.8, 0); W.fill.intensity = 2.6; g.draw(); }, row);
  await page.screenshot({ path: `${out}/cast${n + 1}.jpg`, type: 'jpeg', quality: 92 });
  if (!n) { await page.evaluate(() => { const g = window.__g, c = g.world.camera; c.position.set(0.45, 1.62, 1.9); c.lookAt(0.45, 1.55, 0); c.updateMatrixWorld(); g.draw(); }); await page.screenshot({ path: `${out}/cast3.jpg`, type: 'jpeg', quality: 92 }); }
  if (errors.length) console.log(errors.slice(0, 3));
})); await b.close();
