import { launch, game } from '/home/user/machine_vision-test/game/web/test/lib.mjs';
const b = await launch(), { page } = await game(b, { w: 160, h: 90, start: false });
for (const a of process.argv.slice(2)) { const [id, x, z] = a.split(','); console.log(a, JSON.stringify(await page.evaluate(([id, x, z]) => { const W = __g.world; W.hold = true; W.fetch = () => new Promise(() => {}); W.load(id, { rooms: {}, flags: {} }); let r = []; for (let j = -8; j <= 8; j++) { let l = ''; for (let i = -10; i <= 10; i++) { const [a, c] = W.cell({ x: +x + i * 0.2, z: +z + j * 0.2 }); l += a < 0 || c < 0 || a >= W.nav.w || c >= W.nav.h || W.nav.g[c * W.nav.w + a] ? '#' : i || j ? '.' : 'o'; } r.push(l); } return r; }, [id, x, z]), null, 1)); }
await b.close();
