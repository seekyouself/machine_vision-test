// Portrait sheet of the whole cast under neutral light: node test/cast.mjs <out>
import { launch, game } from './lib.mjs';
const b = await launch(), { page, errors } = await game(b, { w: 1280, h: 720 });
await page.evaluate(() => { const g = window.__g; put('subway', -4, 0.6, 0); const W = g.world, S = W.scene; g.enemies.forEach((e) => e.rig.root.removeFromParent()); g.enemies.length = 0; W.plate.visible = false; S.background = S.background.clone().set('#1a1d1f');
  g.player.rig.root.position.set(-4.35, 0, 0); g.player.rig.root.rotation.y = 0.25; ['shambler', 'worker', 'runner', 'bloater', 'brute'].forEach((k, i) => { const e = new g.enemyClass(g, { id: k, kind: k, pos: [-3.6 + i * 0.85, 0], yaw: [0.2, -0.2, 0.3, -0.1, -0.3][i] }); for (let j = 0; j < 20; j++) e.pose(0.05); });
  const c = W.camera; c.fov = 24; c.updateProjectionMatrix(); c.position.set(-2.1, 1.35, 6.4); c.lookAt(-2.1, 1.0, 0); W.fill.position.copy(c.position); W.fill.intensity = 2.2; g.draw(); });
await page.screenshot({ path: `${process.argv[2]}/cast.jpg`, type: 'jpeg', quality: 90 });
await page.evaluate(() => { const g = window.__g, c = g.world.camera; c.position.set(-3.7, 1.55, 3.0); c.lookAt(-3.7, 1.35, 0); c.updateMatrixWorld(); g.draw(); });
await page.screenshot({ path: `${process.argv[2]}/cast2.jpg`, type: 'jpeg', quality: 90 }); console.log(errors.slice(0, 3)); await b.close();
