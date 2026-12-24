// Loudness of every ambience and noise, played for real: node test/sound.mjs [seconds]. Prints RMS and peak in dB; complains when something is silent, too loud or throws.
import { launch, game } from './lib.mjs';
const T = +(process.argv[2] ?? 5), b = await launch(), { page, errors } = await game(b, { w: 320, h: 180 });
const out = await page.evaluate(async (T) => {
  const g = window.__g, A = g.audio, wait = (s) => new Promise((r) => setTimeout(r, s * 1000)); g.state = 'pause'; A.start(); await A.ctx.resume(); A.setVolume(0.7); const an = A.ctx.createAnalyser(); an.fftSize = 32768; A.out.connect(an); const buf = new Float32Array(an.fftSize), dB = (x) => +(20 * Math.log10(x + 1e-6)).toFixed(1);
  const listen = async (s) => { let sq = 0, n = 0, pk = 0; for (let t = 0; t < s; t += 0.6) { await wait(0.6); an.getFloatTimeDomainData(buf); for (const v of buf) { sq += v * v; pk = Math.max(pk, Math.abs(v)); } n += buf.length; } return [dB(Math.sqrt(sq / n)), dB(pk)]; }, res = {};
  for (const k of ['safe', 'inside', 'street', 'under', 'mall', 'studio', 'metro', 'river', 'park', 'aqua', 'ward', 'lab', 'boss', 'lullaby']) { A.ambience(k); await wait(2.6); res[k] = await listen(T); }
  A.ambience('none'); A.hunted(true); await wait(1); res.hunted = await listen(T); A.hunted(false); await wait(3); for (const k of ['horn', 'centrifuge', 'spin', 'spindown', 'record', 'recstop', 'squad']) { A.play(k); res['*' + k] = await listen(1.3); await wait(1.2); } return res;
}, T);
let bad = 0; for (const [k, [r, p]] of Object.entries(out)) { const no = r < -62 || p > -1; bad += no; console.log((no ? '✗ ' : '✓ ') + k.padEnd(12), 'RMS', r, 'peak', p); } if (errors.length) { console.log(errors.slice(0, 5).join('\n')); bad++; } await b.close(); process.exit(bad ? 1 : 0);
