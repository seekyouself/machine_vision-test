import { launch, game } from '/home/user/machine_vision-test/game/web/test/lib.mjs';
const b = await launch(), { page, errors } = await game(b), r = await page.evaluate(async () => { const g = window.__g; g.fast = false; const out = {};
  for (const s of ['lab', 'double', 'walk', 'wood']) { let done = false; g.doorCut(s).then(() => { done = true; }); let t = 0, cls = ''; while (!done && t < 8) { g.update(1 / 30); t += 1 / 30; cls ||= document.querySelector('.doorcut').className; if (Math.round(t * 30) % 4 === 0) await new Promise((r) => setTimeout(r, 16)); } out[s] = [done, +t.toFixed(1), cls, getComputedStyle(document.querySelector('.doorcut')).display]; } return out; });
console.log(JSON.stringify(r), errors); await b.close();
