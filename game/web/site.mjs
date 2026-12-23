// The same game as a small web site: code in one file, the largest pictures as they are (fetched when a room needs them), the rest in a few packs. node site.mjs → dist/site/
import { build } from 'esbuild';
import { copyFileSync, readFileSync, writeFileSync, mkdirSync, rmSync, readdirSync, statSync } from 'node:fs';
import { basename } from 'node:path';
const out = 'dist/site', PACKS = 4, FILES = 230, all = new Map(), loose = new Set(readdirSync('assets', { recursive: true }).filter((f) => f.endsWith('.webp')).map((f) => 'assets/' + f).sort((a, b) => statSync(b).size - statSync(a).size).slice(0, FILES).map((f) => basename(f))); rmSync(out, { recursive: true, force: true }); mkdirSync(out + '/p', { recursive: true });
const js = (contents) => ({ loader: 'js', contents }), take = (path) => { const n = basename(path); if (loose.has(n)) copyFileSync(path, `${out}/p/${n}`); else all.set(n, readFileSync(path).toString('base64')); return JSON.stringify(n); };
const pack = { name: 'pack', setup(b) { b.onLoad({ filter: /\.(jpg|png|webp)$/ }, ({ path }) => js(`export default globalThis.ASSETS.url(${take(path)})`)); b.onLoad({ filter: /\.bin$/ }, ({ path }) => js(`export default globalThis.ASSETS.bytes(${take(path)})`)); } };
await build({ entryPoints: { game: 'src/main.js' }, bundle: true, minify: true, outdir: out, format: 'esm', target: 'es2022', plugins: [pack], charset: 'utf8' });
// single.txt is the double-click version of the page with @@name@@ where each picture belongs
const mark = { name: 'mark', setup(b) { b.onLoad({ filter: /\.(jpg|png|webp)$/ }, ({ path }) => js(`export default "@@${basename(path)}@@"`)); b.onLoad({ filter: /\.bin$/ }, ({ path }) => js(`const s = atob("@@${basename(path)}@@"), a = new Uint8Array(s.length); for (let i = 0; i < a.length; i++) a[i] = s.charCodeAt(i); export default a;`)); } };
const one = await build({ entryPoints: ['src/main.js'], bundle: true, minify: true, write: false, format: 'iife', target: 'es2022', plugins: [mark], charset: 'utf8' }), page = readFileSync('index.html', 'utf8');
const css = readFileSync('src/style.css', 'utf8').replace(/url\(asset:([^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${readFileSync('assets/' + f).toString('base64')})`); writeFileSync(`${out}/style.css`, css);
writeFileSync(`${out}/single.txt`, page.replace('/*CSS*/', () => css).replace('/*JS*/', () => one.outputFiles[0].text.replaceAll('</script', '<\\/script')));
const packs = Array.from({ length: PACKS }, () => ({ size: 0, d: {} })); for (const [n, s] of [...all].sort((a, b) => b[1].length - a[1].length)) { const p = packs.reduce((a, b) => (b.size < a.size ? b : a)); p.d[n] = s; p.size += s.length; }
packs.forEach((p, i) => writeFileSync(`${out}/pack${i + 1}.json`, JSON.stringify(p.d))); const total = packs.reduce((a, p, i) => a + statSync(`${out}/pack${i + 1}.json`).size, 0);
writeFileSync(`${out}/start.js`, `// Fetches the packs with a real progress bar, starts the game, and offers it as one file.
const TOTAL = ${total}, data = {}, MIME = { jpg: 'image/jpeg', png: 'image/png', webp: 'image/webp' }, mime = (n) => MIME[n.split('.').pop()], bar = document.querySelector('#load i'), word = document.querySelector('#load span'); let got = 0;
const bytes = (n) => { const s = atob(data[n]), a = new Uint8Array(s.length); for (let i = 0; i < a.length; i++) a[i] = s.charCodeAt(i); return a; };
globalThis.ASSETS = { bytes, url: (n) => (n in data ? URL.createObjectURL(new Blob([bytes(n)], { type: mime(n) })) : new URL('./p/' + n, location.href).href) };
async function load(name) {
  const r = await fetch('./' + name); if (!r.ok) throw new Error(name + ' ' + r.status); const parts = [], rd = r.body.getReader();
  for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); got += value.length; bar.style.width = Math.min(100, got / TOTAL * 100) + '%'; word.textContent = '载入中 ' + (got / 1e6).toFixed(0) + ' / ' + (TOTAL / 1e6).toFixed(0) + ' MB'; }
  Object.assign(data, JSON.parse(await new Blob(parts).text()));
}
try { await Promise.all([${packs.map((_, i) => `'pack${i + 1}.json'`).join(', ')}].map(load)); word.textContent = '载入中'; bar.style.width = '0'; await import('./game.js'); } catch (e) { word.textContent = '载入失败，请刷新页面（' + e.message + '）'; throw e; }
/** The whole game as one HTML file. */
async function single(tell) {
  const r = await fetch('./single.txt'); if (!r.ok) throw new Error('single'); const text = await r.text(), rest = [...new Set([...text.matchAll(/@@([\\w.]+)@@/g)].map((m) => m[1]))].filter((n) => !(n in data)), all = { ...data }, n = rest.length;
  const b64 = (b) => new Promise((ok, no) => { const f = new FileReader(); f.onload = () => ok(f.result.split(',')[1]); f.onerror = no; f.readAsDataURL(b); });
  await Promise.all(Array.from({ length: 6 }, async () => { for (let k; (k = rest.pop());) { const q = await fetch('./p/' + k); if (!q.ok) throw new Error(k); all[k] = await b64(await q.blob()); tell(1 - rest.length / n); } }));
  return new Blob(text.split(/@@([\\w.]+)@@/).map((t, i) => (i % 2 ? (mime(t) ? 'data:' + mime(t) + ';base64,' : '') + all[t] : t)), { type: 'text/html' });
}
const btn = document.getElementById('dl'), downloads = await window.claude?.use?.('downloads').catch(() => null);
if (downloads) { btn.hidden = false; let busy = false, blob; const label = btn.textContent; for (const t of ['keydown', 'keyup', 'mousedown']) btn.addEventListener(t, (e) => e.stopPropagation());
  btn.addEventListener('click', async (e) => { e.stopPropagation(); if (busy) return; busy = true;
    try { btn.textContent = '正在打包…'; blob ??= await single((k) => { btn.textContent = '正在打包 ' + Math.round(k * 100) + '%'; }); btn.textContent = '请在弹窗里确认保存'; await downloads.save({ filename: '黑水市_试玩版.html', data: blob }); btn.textContent = '已保存，双击文件即可玩'; }
    catch (x) { btn.textContent = x?.code === 'declined' ? label : x?.code === 'host_unavailable' ? '请用电脑浏览器打开本页再下载' : '没有成功，点击重试'; } busy = false; btn.blur(); }); }
`);
const extra = '#dl{position:fixed;right:16px;bottom:16px;z-index:50;min-height:44px;padding:0 18px;border:1px solid #8a7a5a;background:#17130ee6;color:#e6dcc4;font:16px/1.2 serif;cursor:pointer;display:none}#dl:hover,#dl:focus-visible{background:#7d2415;outline:none}body:has(.title) #dl:not([hidden]){display:block}';
writeFileSync(`${out}/index.html`, page.replace('<style>/*CSS*/</style>', () => '<meta name="claude:search" content="A playable survival horror game with fixed cameras and tank controls, set in a rain-soaked city overrun in one night. Explore, solve locks, manage a small inventory and fight or avoid the infected. Dark, rainy, pre-rendered look. Keyboard controls; Chinese text. A button saves the whole game as one file."><link rel="stylesheet" href="./style.css"><style>' + extra + '</style>').replace('<script>/*JS*/</script>', () => '<button id="dl" type="button" hidden>下载单文件版（' + Math.round(statSync('dist/blackwater.html').size / 1e6) + ' MB，可离线玩）</button><script type="module" src="./start.js"></script>'));
let sum = 0, count = 0; for (const n of readdirSync(out, { recursive: true })) { const q = statSync(`${out}/${n}`); if (q.isFile()) { sum += q.size; count++; if (!n.startsWith('p/')) console.log(n, (q.size / 2 ** 20).toFixed(2), 'MiB'); } } console.log(`${count} files, ${(sum / 2 ** 20).toFixed(1)} MiB (limits: 256 files, 64 MiB)`); if (count > 256 || sum > 64 * 2 ** 20) process.exitCode = 1;
