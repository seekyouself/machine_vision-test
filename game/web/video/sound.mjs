// node video/sound.mjs <shots dir> <out.wav>  Plays every sound the shots logged into one offline mix, with a score underneath.
import { createRequire } from 'node:module'; import { readFileSync, writeFileSync, existsSync } from 'node:fs'; import { fileURLToPath } from 'node:url'; import { build } from 'esbuild'; import { PLAN, TOTAL } from './cut.mjs';
const { chromium } = createRequire(import.meta.url)('playwright'), [shots, out] = process.argv.slice(2);
const js = (await build({ stdin: { contents: `import { Audio } from '../src/audio.js'; window.GameAudio = Audio;`, resolveDir: fileURLToPath(new URL('.', import.meta.url)) }, bundle: true, write: false, format: 'iife' })).outputFiles[0].text;
const logs = {}; for (const { clip } of PLAN) if (existsSync(`${shots}/${clip}/sound.json`)) logs[clip] ??= JSON.parse(readFileSync(`${shots}/${clip}/sound.json`));
const b = await chromium.launch(), p = await b.newPage(); p.on('pageerror', (e) => console.log(e.message)); await p.setContent('<p>'); await p.addScriptTag({ content: js });
const pcm = await p.evaluate(async ([PLAN, TOTAL, logs]) => {
  const R = 48000, C = new OfflineAudioContext(2, Math.ceil((TOTAL + 0.5) * R), R); let now = 0; let s = 11; Math.random = () => ((s = (s * 16807) % 2147483647) - 1) / 2147483646;
  const ctx = new Proxy(C, { get: (o, k) => (k === 'currentTime' ? now : typeof o[k] === 'function' ? o[k].bind(o) : o[k]) }); window.AudioContext = function () { return ctx; }; window.setInterval = window.setTimeout = () => 0;
  const A = new GameAudio(); A.vol = 0.9; A.start(); const beds = [];
  for (const { clip, a, b, at } of PLAN) {
    const L = logs[clip] ?? []; let bed = null; for (const [t, k, o] of L) if (k === 'ambience' && t <= a + 0.05) bed = o;
    const ev = [...(bed ? [[a, 'ambience', bed]] : []), ...L.filter(([t, k]) => t > a + (k === 'ambience' ? 0.05 : -0.02) && t < b)];
    for (const [t, k, o] of ev) { now = Math.max(0, at + t - a); if (k === 'ambience') { const old = A.bed; A.bed = null; if (old) old.gain.setTargetAtTime(0, now, 0.12); A.kind = null; A.ambience(o); } else A[k](o); }
    now = at + b - a; if (A.bed) { A.bed.gain.setTargetAtTime(0, now - 0.05, 0.10); A.bed = null; }
  }
  // the score: a low drone, a few struck notes, a slow pulse that comes in with the danger
  const M = C.createGain(); M.gain.value = 0.62; M.connect(A.out); const wet = C.createGain(); wet.gain.value = 0.9; M.connect(wet); wet.connect(A.rev);
  const note = (t, f, d, g, type = 'triangle', a = 0.01, lp = 2400) => { const o = C.createOscillator(), v = C.createGain(), l = C.createBiquadFilter(); o.type = type; o.frequency.value = f; l.type = 'lowpass'; l.frequency.value = lp; v.gain.setValueAtTime(0.0001, t); v.gain.linearRampToValueAtTime(g, t + a); v.gain.exponentialRampToValueAtTime(0.0001, t + a + d); o.connect(l).connect(v).connect(M); o.start(t); o.stop(t + a + d + 0.05); };
  const pad = (t, d, fs, g, lp) => { for (const f of fs) for (const k of [0.997, 1.004]) { const o = C.createOscillator(), v = C.createGain(), l = C.createBiquadFilter(); o.type = 'sawtooth'; o.frequency.value = f * k; l.type = 'lowpass'; l.frequency.setValueAtTime(lp * 0.5, t); l.frequency.linearRampToValueAtTime(lp, t + d * 0.7); v.gain.setValueAtTime(0.0001, t); v.gain.linearRampToValueAtTime(g, t + d * 0.35); v.gain.linearRampToValueAtTime(0.0001, t + d); o.connect(l).connect(v).connect(M); o.start(t); o.stop(t + d); } };
  const boom = (t, g = 0.55) => { const o = C.createOscillator(), v = C.createGain(); o.frequency.setValueAtTime(88, t); o.frequency.exponentialRampToValueAtTime(30, t + 0.5); v.gain.setValueAtTime(g, t); v.gain.exponentialRampToValueAtTime(0.0001, t + 1.6); o.connect(v).connect(M); o.start(t); o.stop(t + 1.7); };
  const S = (c, i = 0) => PLAN.filter((q) => q.clip === c)[i], end = (q) => q.at + q.b - q.a, piano = (t, f, g = 0.16) => { note(t, f, 3.4, g); note(t, f * 2, 1.6, g * 0.28); note(t, f * 3.01, 0.7, g * 0.10, 'sine'); };
  const E = S('end').at, D = S('grab').at, W = S('w_avenue').at, B = S('matron').at;
  for (let t = 0; t < D; t += 8) pad(t, 9.5, t % 16 ? [55, 82.4, 103.8] : [55, 82.4, 98], 0.030, 420);
  const T = [220, 261.6, 329.6, 311.1, 261.6, 220, 207.7, 164.8]; for (let i = 0, t = 0.6; t < D - 1; i++, t += i % 4 === 3 ? 2.4 : 1.2) piano(t, T[i % 8], 0.13);
  for (let t = D; t < W; t += 6) pad(t, 7, [49, 73.4, 77.8], 0.040, 620); for (let t = D; t < W; t += 1.0) { boom(t, 0.34); boom(t + 0.24, 0.20); }
  for (const q of PLAN.filter((q) => q.clip.startsWith('w_'))) boom(q.at, 0.62); pad(W, B - W + 0.4, [55, 65.4, 82.4, 110], 0.050, 1500); for (let i = 0, t = W; t < B - 0.1; i++, t += 0.45) note(t, [220, 261.6, 329.6, 261.6][i % 4] * (t > W + (B - W) / 2 ? 1.0595 : 1), 0.5, 0.07, 'triangle');
  boom(B, 0.8); for (let t = B; t < E; t += 5) pad(t, Math.min(6, E - t + 0.3), [41.2, 61.7, 65.4, 87.3], 0.055, 1100); for (let t = B; t < E - 0.2; t += 0.52) boom(t, 0.30);
  boom(E, 0.95); pad(E, 5.6, [55, 82.4, 110, 130.8], 0.035, 700); [220, 261.6, 329.6, 440].forEach((f, i) => piano(E + 0.5 + i * 0.9, f, 0.17));
  A.out.gain.setValueAtTime(A.vol, TOTAL - 1.3); A.out.gain.linearRampToValueAtTime(0.0001, TOTAL);
  const buf = await C.startRendering(), L = buf.getChannelData(0), Q = buf.getChannelData(1); let peak = 0; for (let i = 0; i < L.length; i++) peak = Math.max(peak, Math.abs(L[i]), Math.abs(Q[i])); const n = Math.floor(TOTAL * R), o = new Int16Array(n * 2), k = 0.94 / peak * 32767; for (let i = 0; i < n; i++) { o[i * 2] = L[i] * k; o[i * 2 + 1] = Q[i] * k; }
  const u = new Uint8Array(o.buffer); let str = ''; for (let i = 0; i < u.length; i += 32768) str += String.fromCharCode(...u.subarray(i, i + 32768)); console.log(peak); return btoa(str);
}, [PLAN, TOTAL, logs]); await b.close();
const d = Buffer.from(pcm, 'base64'), h = Buffer.alloc(44); h.write('RIFF', 0); h.writeUInt32LE(36 + d.length, 4); h.write('WAVEfmt ', 8); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(2, 22); h.writeUInt32LE(48000, 24); h.writeUInt32LE(192000, 28); h.writeUInt16LE(4, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(d.length, 40); writeFileSync(out, Buffer.concat([h, d])); console.log('sound', (d.length / 192000).toFixed(1), 's');
