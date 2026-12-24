// Everything is synthesised; no sound files.
import { BEDS, NOISES, hunted } from './score.js';
export class Audio {
  constructor() { this.vol = 0.7; this.ctx = null; this.timers = []; }
  start() {
    if (this.ctx) return;
    const c = (this.ctx = new (window.AudioContext || window.webkitAudioContext)());
    this.out = c.createGain(); this.out.gain.value = this.vol;
    const comp = c.createDynamicsCompressor(); this.out.connect(comp).connect(c.destination);
    this.noiseBuf = c.createBuffer(1, c.sampleRate * 2, c.sampleRate);
    const d = this.noiseBuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    const len = c.sampleRate * 1.6, ir = c.createBuffer(2, len, c.sampleRate);
    for (let ch = 0; ch < 2; ch++) { const x = ir.getChannelData(ch); for (let i = 0; i < len; i++) x[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3.2); }
    this.rev = c.createConvolver(); this.rev.buffer = ir; const rg = c.createGain(); rg.gain.value = 0.35; this.rev.connect(rg).connect(this.out);
    if (this.pending) this.ambience(this.pending);
  }
  setVolume(v) { this.vol = v; if (this.out) this.out.gain.value = v; }
  env(g, a, peak, d, t = this.ctx.currentTime) { g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(peak, t + a); g.gain.exponentialRampToValueAtTime(0.0001, t + a + d); }
  noise({ f = 1000, q = 1, type = 'bandpass', a = 0.002, d = 0.2, g = 0.4, f2, when = 0, wet = true }) {
    if (!this.ctx) return; const c = this.ctx, t = c.currentTime + when, s = c.createBufferSource(), fl = c.createBiquadFilter(), gn = c.createGain();
    s.buffer = this.noiseBuf; fl.type = type; fl.frequency.setValueAtTime(f, t); if (f2) fl.frequency.exponentialRampToValueAtTime(f2, t + a + d); fl.Q.value = q;
    this.env(gn, a, g, d, t); s.connect(fl).connect(gn); gn.connect(this.out); if (wet) gn.connect(this.rev); s.start(t, Math.random()); s.stop(t + a + d + 0.05);
  }
  tone({ f = 220, f2, type = 'sine', a = 0.005, d = 0.3, g = 0.2, when = 0, wet = true, lp }) {
    if (!this.ctx) return; const c = this.ctx, t = c.currentTime + when, o = c.createOscillator(), gn = c.createGain();
    o.type = type; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + a + d);
    this.env(gn, a, g, d, t); let n = o; if (lp) { const l = c.createBiquadFilter(); l.type = 'lowpass'; l.frequency.value = lp; o.connect(l); n = l; }
    n.connect(gn); gn.connect(this.out); if (wet) gn.connect(this.rev); o.start(t); o.stop(t + a + d + 0.05);
  }
  voice({ f = 90, d = 1.2, g = 0.18, rough = 26, vowel = 600, f2 = f * 0.8 }) {
    if (!this.ctx) return; const c = this.ctx, t = c.currentTime, o = c.createOscillator(), m = c.createOscillator(), mg = c.createGain(), b = c.createBiquadFilter(), gn = c.createGain();
    o.type = 'sawtooth'; o.frequency.setValueAtTime(f, t); o.frequency.linearRampToValueAtTime(f * 1.15, t + d * 0.3); o.frequency.linearRampToValueAtTime(f2, t + d);
    m.frequency.value = rough; mg.gain.value = f * 0.35; m.connect(mg).connect(o.frequency); b.type = 'bandpass'; b.Q.value = 2.2; b.frequency.setValueAtTime(vowel * 0.7, t); b.frequency.linearRampToValueAtTime(vowel, t + d * 0.4); b.frequency.linearRampToValueAtTime(vowel * 0.5, t + d);
    this.env(gn, d * 0.25, g * 2.4, d * 0.75, t); o.connect(b).connect(gn); gn.connect(this.out); gn.connect(this.rev); o.start(t); m.start(t); o.stop(t + d + 0.1); m.stop(t + d + 0.1);
  }
  step(surface, run) { const g = run ? 0.16 : 0.09; if (surface === 'wood') { this.noise({ f: 260, q: 2, d: 0.07, g: g * 2, wet: true }); this.tone({ f: 95, f2: 60, d: 0.07, g: g }); } else if (surface === 'wet') { this.noise({ f: 1500, f2: 700, q: 0.8, d: 0.11, g: g * 1.1 }); this.noise({ f: 240, d: 0.06, g }); } else this.noise({ f: 700, f2: 300, q: 1.2, d: 0.07, g: g * 1.5 }); }
  shot(w) {
    if (w === 'knife') return this.noise({ f: 2400, f2: 900, q: 1.4, a: 0.03, d: 0.13, g: 0.22, wet: false });
    const big = w === 'handgun' ? 1 : w === 'shotgun' ? 1.5 : 1.8;
    this.noise({ f: 2600, f2: 240, q: 0.4, type: 'lowpass', d: 0.22 * big, g: 0.9 }); this.tone({ f: 170 / big, f2: 38, d: 0.22 * big, g: 0.75, type: 'triangle' }); this.noise({ f: 5000, type: 'highpass', d: 0.04, g: 0.35 });
    if (w === 'shotgun') { this.noise({ f: 1500, q: 4, d: 0.06, g: 0.25, when: 0.42 }); this.noise({ f: 1900, q: 4, d: 0.06, g: 0.25, when: 0.58 }); }
  }
  /** Knuckles on wood, the great clock, and a bar of the xylophone. */
  knock(when = 0) { this.noise({ f: 210, q: 2, d: 0.09, g: 0.8, when }); this.tone({ f: 120, f2: 70, d: 0.1, g: 0.4, when }); }
  toll(when = 0) { for (const [f, g] of [[147, 0.22], [294, 0.1], [352, 0.08], [587, 0.04]]) this.tone({ f, d: 2.6, g, when }); }
  toll2() { for (const [f, g] of [[262, 0.016], [421, 0.010], [688, 0.006]]) this.tone({ f, d: 3.0, g }); }
  hunted(on) { hunted(this, on); }
  bar(i) { this.tone({ f: [523, 587, 659, 784][i], d: 0.6, g: 0.16, type: 'triangle' }); }
  /** pan: -1 left of the picture, 1 right of it. */
  play(n, pan) {
    const S = {
      empty: () => this.noise({ f: 3200, q: 5, d: 0.03, g: 0.25 }), reload: () => { this.noise({ f: 1500, q: 5, d: 0.05, g: 0.3 }); this.noise({ f: 900, q: 4, d: 0.07, g: 0.3, when: 0.55 }); this.noise({ f: 2300, q: 5, d: 0.05, g: 0.3, when: 0.95 }); },
      hit: () => { this.noise({ f: 480, f2: 150, q: 0.8, d: 0.12, g: 0.55 }); this.noise({ f: 1700, q: 1, d: 0.05, g: 0.18 }); }, burst: () => { this.noise({ f: 700, f2: 110, q: 0.5, d: 0.5, g: 0.9 }); this.tone({ f: 110, f2: 40, d: 0.3, g: 0.4 }); },
      bite: () => { this.noise({ f: 900, f2: 380, q: 2, d: 0.16, g: 0.5 }); }, hurt: () => this.voice({ f: 330, f2: 250, d: 0.32, g: 0.12, rough: 9, vowel: 1200 }), die: () => { this.voice({ f: 320, f2: 150, d: 1.1, g: 0.14, rough: 8, vowel: 1100 }); this.tone({ f: 55, d: 3.5, g: 0.4, type: 'triangle' }); },
      fall: () => { this.noise({ f: 180, d: 0.18, g: 0.7 }); this.tone({ f: 70, f2: 40, d: 0.15, g: 0.4 }); }, move: () => this.tone({ f: 640, d: 0.035, g: 0.05, wet: false }), ok: () => { this.tone({ f: 520, d: 0.06, g: 0.08 }); this.tone({ f: 780, d: 0.09, g: 0.07, when: 0.05 }); }, cancel: () => this.tone({ f: 380, f2: 260, d: 0.09, g: 0.08 }), deny: () => { this.tone({ f: 160, d: 0.12, g: 0.16, type: 'square', lp: 700 }); },
      pick: () => { this.tone({ f: 440, d: 0.1, g: 0.08 }); this.tone({ f: 660, d: 0.18, g: 0.08, when: 0.08 }); }, heal: () => { this.noise({ f: 4000, d: 0.35, g: 0.10 }); this.tone({ f: 520, f2: 780, d: 0.4, g: 0.07 }); }, type: () => { this.noise({ f: 2600 + Math.random() * 900, q: 3, d: 0.025, g: 0.22 }); }, bell: () => this.tone({ f: 2100, d: 0.9, g: 0.10 }), chain: () => { for (let i = 0; i < 9; i++) this.noise({ f: 1800 + Math.random() * 1600, q: 6, d: 0.05, g: 0.2, when: i * 0.07 + Math.random() * 0.03 }); }, ice: () => { this.noise({ f: 5200, f2: 1600, q: 1.2, d: 0.25, g: 0.4 }); for (let i = 0; i < 6; i++) this.tone({ f: 2400 + Math.random() * 2600, d: 0.12, g: 0.05, when: Math.random() * 0.3 }); }, alarm: () => { for (let i = 0; i < 4; i++) this.tone({ f: 620, f2: 470, type: 'square', a: 0.02, d: 0.5, g: 0.09, when: i * 0.8, lp: 1400 }); }, gas: () => this.noise({ f: 3000, f2: 1400, q: 0.5, a: 0.05, d: 2, g: 0.35 }),
      locked: () => { this.noise({ f: 1300, q: 5, d: 0.05, g: 0.35 }); this.noise({ f: 1100, q: 5, d: 0.05, g: 0.35, when: 0.13 }); }, unlock: () => { this.noise({ f: 1900, q: 6, d: 0.04, g: 0.3 }); this.noise({ f: 700, q: 4, d: 0.08, g: 0.45, when: 0.16 }); }, box: () => { this.noise({ f: 300, f2: 700, q: 6, a: 0.1, d: 0.4, g: 0.25 }); this.noise({ f: 200, d: 0.12, g: 0.4, when: 0.45 }); },
      labdoor: () => { this.tone({ f: 1180, d: 0.07, g: 0.12 }); this.noise({ f: 5200, f2: 1800, q: 0.8, a: 0.03, d: 0.55, g: 0.3, when: 0.35 }); this.noise({ f: 180, f2: 320, q: 3, a: 0.1, d: 0.6, g: 0.3, when: 0.45 }); }, labshut: () => { this.noise({ f: 2400, f2: 900, q: 0.8, a: 0.02, d: 0.3, g: 0.22 }); this.noise({ f: 160, d: 0.1, g: 0.45, when: 0.28 }); },
      door: () => { this.noise({ f: 900, q: 5, d: 0.06, g: 0.35 }); this.creak(0.35); }, slam: () => { this.noise({ f: 200, d: 0.25, g: 0.8 }); this.tone({ f: 65, f2: 38, d: 0.25, g: 0.6 }); }, power: () => { this.tone({ f: 60, d: 2.0, g: 0.25, type: 'sawtooth', lp: 400, a: 0.4 }); this.noise({ f: 3000, d: 0.12, g: 0.4 }); }, spit: () => this.noise({ f: 500, f2: 1400, q: 1.5, a: 0.05, d: 0.35, g: 0.4 }), splash: () => this.noise({ f: 1200, f2: 400, d: 0.35, g: 0.35 }),
      stinger: () => { for (const [i, f] of [87, 92.5, 138, 146].entries()) this.tone({ f, d: 2.6, a: 0.02 + i * 0.02, g: 0.12, type: 'sawtooth', lp: 1300 }); this.tone({ f: 44, d: 2.5, g: 0.5 }); }, radio: () => { this.noise({ f: 1800, q: 0.7, d: 0.9, g: 0.12, a: 0.05 }); this.tone({ f: 1050, d: 0.12, g: 0.06, when: 0.9 }); }, slot: () => this.noise({ f: 1000, q: 3, d: 0.05, g: 0.2 }),
      zap: () => { for (let i = 0; i < 9; i++) this.noise({ f: 2600 + Math.random() * 3000, q: 1.5, d: 0.05 + Math.random() * 0.08, g: 0.4, when: i * 0.11 + Math.random() * 0.05 }); this.tone({ f: 100, d: 1.2, g: 0.35, type: 'square', lp: 900 }); }, blast: () => { this.noise({ f: 1800, f2: 60, q: 0.3, type: 'lowpass', d: 1.5, g: 1.2 }); this.tone({ f: 90, f2: 24, d: 1.0, g: 1.0, type: 'triangle' }); this.noise({ f: 4200, type: 'highpass', d: 0.12, g: 0.4 }); for (let i = 0; i < 5; i++) this.noise({ f: 1500 + i * 500, q: 9, d: 0.12, g: 0.12, when: 0.4 + i * 0.13 }); },
      hum: () => { for (const [i, f] of [392, 440, 392, 330].entries()) this.tone({ f: f * 0.75, f2: f * 0.745, d: 0.75, a: 0.18, g: 0.055, when: i * 0.62, type: 'triangle', lp: 900 }); },
      groan: () => this.voice({ f: 74 + Math.random() * 26, d: 1.1 + Math.random() * 0.8, g: 0.11, vowel: 420 + Math.random() * 260 }), grab: () => this.voice({ f: 105, d: 0.8, g: 0.2, rough: 34, vowel: 800 }), scream: () => this.voice({ f: 380, f2: 240, d: 0.9, g: 0.15, rough: 55, vowel: 1700 }), gurgle: () => this.voice({ f: 52, d: 1.5, g: 0.2, rough: 13, vowel: 330 }), growl: () => this.voice({ f: 88, d: 0.7, g: 0.13, rough: 48, vowel: 540 }), bark: () => { this.voice({ f: 210, f2: 120, d: 0.2, g: 0.2, rough: 60, vowel: 950 }); }, roar: () => { this.voice({ f: 62, f2: 40, d: 1.9, g: 0.34, rough: 24, vowel: 520 }); this.noise({ f: 300, d: 1.2, a: 0.2, g: 0.2 }); }, heart: () => { this.tone({ f: 58, f2: 40, d: 0.12, g: 0.35, wet: false }); this.tone({ f: 52, f2: 38, d: 0.12, g: 0.25, when: 0.17, wet: false }); },
    };
    for (const k in NOISES) S[k] = () => NOISES[k](this); if (!this.ctx) return; if (!pan) return S[n]?.(); const all = this.out, P = this.ctx.createStereoPanner(); P.pan.value = Math.max(-1, Math.min(1, pan)); P.connect(all); this.out = P; S[n]?.(); this.out = all; setTimeout(() => P.disconnect(), 5000);
  }
  creak(when = 0) { for (let i = 0; i < 9; i++) this.tone({ f: 210 + Math.sin(i * 1.7) * 55 + i * 9, f2: 190 + i * 14, d: 0.09, g: 0.05, type: 'sawtooth', lp: 1500, when: when + i * 0.085 }); }
  ambience(kind) {
    this.pending = kind; if (!this.ctx || this.kind === kind) return; this.kind = kind;
    const c = this.ctx, t = c.currentTime; this.bed?.gain.setTargetAtTime(0, t, 0.5); const old = this.bedNodes; setTimeout(() => old?.forEach((n) => n.stop()), 2500); clearInterval(this.timer); this.timers.splice(0).forEach(clearInterval);
    const bed = (this.bed = c.createGain()); bed.gain.value = 0; bed.gain.setTargetAtTime(1, t, 1.2); bed.connect(this.out); this.bedNodes = [];
    const osc = (f, type, g, lp) => { const o = c.createOscillator(), a = c.createGain(), l = c.createBiquadFilter(); o.type = type; o.frequency.value = f; a.gain.value = g; l.type = 'lowpass'; l.frequency.value = lp; o.connect(l).connect(a).connect(bed); o.start(); this.bedNodes.push(o); };
    const air = (f, q, g) => { const s = c.createBufferSource(), l = c.createBiquadFilter(), a = c.createGain(); s.buffer = this.noiseBuf; s.loop = true; l.type = 'bandpass'; l.frequency.value = f; l.Q.value = q; a.gain.value = g; s.connect(l).connect(a).connect(bed); s.start(0, Math.random()); this.bedNodes.push(s); return a; };
    if (BEDS[kind]) BEDS[kind](this, { bed, osc, air, sway: (a, base, k, hz) => { const o = c.createOscillator(), m = c.createGain(); o.frequency.value = hz; m.gain.value = k; o.connect(m).connect(a.gain); o.start(); this.bedNodes.push(o); } });
    else if (kind === 'under') { osc(41, 'sine', 0.07, 160); air(320, 0.5, 0.03); this.timer = setInterval(() => Math.random() < 0.5 && (Math.random() < 0.6 ? this.tone({ f: 1500 + Math.random() * 900, d: 0.08, g: 0.03 }) : [0, 0.7, 1.5].forEach((w) => this.noise({ f: 170, q: 1.5, d: 0.16, g: 0.12, when: w }))), 1700); }   // drips, and feet on the glass overhead
    else if (kind === 'street') { air(5200, 0.35, 0.05); air(900, 0.5, 0.045); osc(49, 'sawtooth', 0.035, 130); this.timer = setInterval(() => Math.random() < 0.4 && this.tone({ f: 640, f2: 480, d: 2.4, a: 0.8, g: 0.012 }), 5000); }
    else if (kind === 'boss') { osc(41, 'sawtooth', 0.12, 220); osc(43.6, 'sawtooth', 0.10, 220); let i = 0; this.timer = setInterval(() => { this.tone({ f: i % 8 === 6 ? 62 : 52, d: 0.22, g: 0.42, type: 'triangle' }); if (i % 4 === 2) this.noise({ f: 1800, d: 0.05, g: 0.08 }); if (i % 16 === 0) this.tone({ f: 155, f2: 146, d: 2.8, a: 0.4, g: 0.06, type: 'sawtooth', lp: 800 }); i++; }, 260); }
    else if (kind === 'lullaby') { osc(49, 'sine', 0.06, 200); air(420, 0.6, 0.02); const N = [392, 440, 392, 330, 392, 440, 392, 330, 0, 0, 0, 0]; let i = 0; this.timer = setInterval(() => { const f = N[i++ % 12]; if (f) this.tone({ f: f * 0.75, f2: f * 0.742, d: 1.0, a: 0.22, g: 0.05, type: 'triangle', lp: 900 }); }, 780); }
    else if (kind === 'title') { osc(55, 'sawtooth', 0.05, 160); osc(82.6, 'sine', 0.05, 300); air(500, 0.4, 0.03); }
    else { osc(46, 'sawtooth', 0.05, 140); osc(69.4, 'sine', 0.035, 200); air(320, 0.7, 0.03); this.timer = setInterval(() => { if (Math.random() < 0.35) this.creak(); else if (Math.random() < 0.3) this.noise({ f: 160, d: 0.3, g: 0.12 }); }, 6500); }
  }
}
