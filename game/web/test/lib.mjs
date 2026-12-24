// Drives the real build in headless Chromium with a fixed time step.
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright');
export async function launch() { return chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); }
export async function game(browser, { w = 640, h = 360, start = true, dpr = 1 } = {}) {
  const page = await (await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dpr })).newPage(), errors = [];
  page.on('pageerror', (e) => errors.push((e.stack ?? e.message).split('\n').slice(0, 4).join(' '))); page.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
  await page.goto('file://' + fileURLToPath(new URL('../dist/' + (process.env.TRY ? 'try.html' : process.env.DRAFTS ? 'drafts.html' : 'blackwater.html'), import.meta.url)));
  await page.waitForFunction(() => window.__g?.state === 'title' && window.__g.ui.busy, null, { timeout: 45000 });
  await page.evaluate((start) => {
    const g = window.__g; g.manual = true; g.fast = true; const I = g.input;
    // step(seconds, held actions, pressed on first frame)
    window.step = (sec, held = [], press = []) => { held.forEach((a) => I.down.set('t' + a, a)); press.forEach((a) => I.fire(a)); for (let t = 0; t < sec; t += 1 / 30) g.update(1 / 30); held.forEach((a) => I.down.delete('t' + a)); };
    window.tick = () => new Promise((r) => setTimeout(r, 0));
    // press a key through menus, letting promises settle
    window.key = async (...as) => { for (const a of as) { I.fire(a); for (let i = 0; i < 4; i++) await tick(); g.update(1 / 30); for (let i = 0; i < 4; i++) await tick(); } };
    window.skip = async (max = 60) => { for (let i = 0; i < max && (g.ui.busy || g.lock); i++) { if (g.ui.busy) await key('act'); else { g.update(1 / 30); await tick(); } } };
    window.put = (room, x, z, yaw) => { g.leave(); g.enter(room, [x, z], yaw); };
    window.at = (x, z, yaw) => { g.player.place(x, z, yaw); g.world.updateCamera(g.player.pos, true); };
    return start;
  }, start);
  if (start) await page.evaluate(async () => { await key('up', 'up', 'up', 'up'); const g = window.__g; while (g.ui.busy) { const s = document.querySelector('.title .opt.sel')?.textContent; if (!s) break; if (s === '新游戏') { await key('act'); break; } await key('down'); } await skip(); });
  return { page, errors };
}
