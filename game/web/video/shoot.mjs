// node video/shoot.mjs <clip> <out dir> [width] [every] [from s] [to s]  → 0001.jpg … and sound.json. `every` keeps one frame in n, for a quick look.
import { createRequire } from 'node:module'; import { mkdirSync, writeFileSync, rmSync } from 'node:fs'; import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright'), [name, out, W = '1920', every = '1', from = '0', to = '999'] = process.argv.slice(2), w = +W, h = Math.round(w * 9 / 16), here = (f) => fileURLToPath(new URL(f, import.meta.url));
rmSync(out, { recursive: true, force: true }); mkdirSync(out, { recursive: true });
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'] }), page = await b.newPage({ viewport: { width: w, height: h } });
page.on('pageerror', (e) => console.log(name, 'error', e.message)); page.on('console', (m) => (m.type() === 'error' || m.text().startsWith('no route')) && console.log(name, m.text().slice(0, 200)));
await page.addInitScript({ path: here('./clock.js') }); await page.goto('file://' + here('../dist/blackwater.html')); await page.waitForFunction(() => window.__g?.state === 'title' && window.__g.ui.busy, null, { timeout: 90000 });
await page.addScriptTag({ path: here('./clips.js') });
const n = await page.evaluate(async (name) => {
  const g = __g, A = g.audio, C = CLIPS[name]; g.input.first(); A.start(); window.LOG = []; for (const k of ['tone', 'noise', 'voice']) A[k] = (o) => { LOG.push([film.now() / 1000, k, o]); }; const amb = A.ambience.bind(A); A.ambience = (k) => { if (A.kind !== k) LOG.push([film.now() / 1000, 'ambience', k]); amb(k); };
  for (let i = 0; i < 60 && g.later?.length; i++) await new Promise((r) => film.real.set(r, 400));
  if (!C.title) { g.ui.stack.length && g.input.fire('act'); for (let i = 0; i < 400 && !(g.state === 'play' && g.ui.busy); i++) await new Promise((r) => film.real.set(r, 50)); while (g.ui.busy || g.lock) { if (g.ui.busy) g.input.fire('act'); await new Promise((r) => film.real.set(r, 30)); } await g.world.need(C.room); }
  g.opt.bright = 1.14; g.post.mat.uniforms.bright.value = 1.14; film.freeze(); await new Promise((r) => film.real.set(r, 200)); film.seed(C.seed ?? 7); LOG.length = 0; A.kind = null; if (!C.title && !C.goal) document.querySelector('.goal').style.visibility = 'hidden'; C.set?.(); if (C.title) A.ambience('title'); if (name === 'end') document.head.append(Object.assign(document.createElement('style'), { textContent: '.title>*:not(.logo){visibility:hidden!important}' })); for (let i = 0; i < (C.title ? 1 : 12); i++) await film.frame(1000 / 30);
  window.T0 = film.now() / 1000; for (const e of LOG) e[0] = T0; const it = C.play(); let held = [];
  window.next = async () => { const v = it.next().value ?? {}, I = g.input; held.forEach((a) => I.down.delete('f' + a)); held = v.h ?? []; held.forEach((a) => I.down.set('f' + a, a)); (v.p ?? []).forEach((a) => I.fire(a)); await film.frame(1000 / 30); };
  return Math.round(C.sec * 30);
}, name);
const t = Date.now(); let k = 0; for (let i = 0; i < n; i++) { await page.evaluate(() => next()); if (i / 30 > +to) break; if (i % +every === 0 && i / 30 >= +from) await page.screenshot({ path: `${out}/${String(++k).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 93 }); }
writeFileSync(`${out}/sound.json`, JSON.stringify(await page.evaluate(() => LOG.map(([t, k, o]) => [+(t - T0).toFixed(4), k, o])))); console.log(name, k, 'pictures', ((Date.now() - t) / n).toFixed(0), 'ms a frame', await page.evaluate(() => JSON.stringify([__g.s.room, __g.s.hp, __g.enemies.map((e) => e.id + ':' + e.mode + (e.dead ? '†' : ''))]))); await b.close();
