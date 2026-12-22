// Staged pictures for showing the game: node test/show.mjs <out>
import { launch, game } from './lib.mjs';
const out = process.argv[2], b = await launch();
const J = {
  '01_街道': () => { put('street', -2.6, -9.4, 1.2); const e = __g.enemies.find((q) => q.id === 'z1'); e.pos.set(1.0, 0, -8.3); e.awake = true; e.set('chase'); step(0.7, ['aim']); },
  '02_海关大街': () => { put('avenue', -5, 1.6, 0.9); step(0.6); },
  '03_警察局': () => { put('police', -1.0, 0.9, 2.8); step(0.8, ['up']); },
  '04_侦探室': () => { put('squad', -1.4, -0.4, 1.4); __g.enemies[0].pos.set(0.7, 0, -0.3); step(0.8, ['aim']); },
  '05_医院病房': () => { put('ward', -2.0, 0.1, 1.5); step(1.0, ['aim']); },
  '06_医院楼梯间': () => { put('hstair', -0.6, 1.6, 2.7); step(0.9, ['aim']); },
  '07_护士长': async () => { put('theatre', 1.9, 1.6, -1.4); await skip(); const g = __g; g.setFlag('matronUp'); g.spawn('boss'); const e = g.enemies[0]; e.pos.set(-1.2, 0, 2.2); e.wake(g.player.pos); step(0.45, ['aim']); },
  '08_沉渠者': () => { const g = __g; put('basin', -3.0, 3.2, 2.4); g.setFlag('leechUp'); g.spawn('boss'); const e = g.enemies[0]; for (let i = 0; i < 90 && (e.mode !== 'chase' || !e.shown || e.under); i++) step(0.1); step(0.3, ['aim']); g.s.hp = 100; g.hurtFx = 0; },
  '09_码头决战': () => { const g = __g; put('pier', 0.4, 1.3, -1.35); g.setFlag('final'); g.enemies.forEach((q) => q.rig.root.removeFromParent()); g.enemies.length = 0; g.spawn('boss'); const e = g.enemies[0]; e.pos.set(-2.6, 0, 0.5); e.yaw = 1.4; step(0.4, ['aim']); },
  '10_密码盘': async () => { put('police', -6.4, -3.0, -1.57); __g.ui.code('输入四位密码', 4); await key('right', 'up', 'up', 'up', 'up', 'right', 'up'); },
};
const only = process.argv[3], list = Object.entries(J).filter(([n]) => !only || n.match(only)), run = async () => { for (let j; (j = list.shift());) { const { page, errors } = await game(b, { w: 1280, h: 720, dpr: 2 }); await page.evaluate(`(async () => { await (${j[1]})(); __g.draw(); })()`); await page.waitForTimeout(350); await page.screenshot({ path: `${out}/${j[0]}.jpg`, type: 'jpeg', quality: 86 }); if (errors.length) console.log(j[0], errors.slice(0, 2)); await page.context().close(); } };
await Promise.all([run(), run(), run()]); await b.close();
