// What each part of the city sounds like, the two pieces of music, and the noises of its machines. Everything is synthesised; A is the Audio object.
const R = Math.random, N = (n) => 440 * 2 ** ((n - 69) / 12), later = (A, ms, f) => { const id = setInterval(() => !document.hidden && f(), ms); A.timers.push(id); return id; };
/** Plays f's sounds through another node than the master. */
const through = (A, node, f) => { const o = A.out; A.out = node; try { f(); } finally { A.out = o; } };
/** A felt-covered piano, far away: the note, its octave, and the thump of the key. */
const key = (A, n, g, d = 3.2, when = 0) => { const f = N(n); A.tone({ f, d, a: 0.012, g, type: 'triangle', lp: 1100, when }); A.tone({ f: f * 2.003, d: d * 0.45, a: 0.008, g: g * 0.22, when }); A.noise({ f: 190, q: 1.2, d: 0.05, g: g * 0.5, when }); };

// The room with the tape recorder. Four bars that never quite come home; now and then a bar is left out.
const HOME = [[57, 64, 69, 72], [55, 62, 67, 71], [53, 60, 65, 69], [52, 59, 64, 68]], OVER = [[76, 0, 0, 74], [74, 0, 71, 0], [72, 0, 0, 0], [71, 0, 0, 0], [76, 0, 79, 0], [78, 0, 74, 0], [72, 0, 69, 0], [68, 0, 0, 0]];
// What the mall plays: a slow waltz from a tape whose motor is dying.
const WALTZ = [[48, 72, 0, 76], [48, 79, 0, 0], [53, 77, 76, 74], [53, 72, 0, 0], [50, 74, 0, 77], [55, 74, 71, 0], [48, 72, 0, 67], [48, 0, 0, 0]], UNDER = { 48: [64, 67], 53: [65, 69], 50: [65, 69], 55: [65, 71] };

export const BEDS = {
  safe(A, b) { b.osc(55, 'sine', 0.035, 200); b.air(240, 0.5, 0.012); let i = 0, rest = 0; const beat = () => { const bar = (i >> 2) % 8, q = i % 4; if (q === 0) rest = i > 31 && R() < 0.18; if (!rest) { key(A, HOME[bar % 4][q], q ? 0.036 : 0.056, q ? 2.6 : 4.2); const m = OVER[bar][q]; if (m && (i >> 5) % 2) key(A, m, 0.050, 3.4, 0.02); } i++; }; beat(); later(A, 880, beat); },
  /** Escalator motors, a transformer, and the tape. */
  mall(A, b) {
    b.osc(50, 'sawtooth', 0.028, 150); b.osc(100.4, 'sine', 0.018, 400); b.air(260, 0.6, 0.022); const c = A.ctx, horn = c.createBiquadFilter(), g = c.createGain(); horn.type = 'bandpass'; horn.frequency.value = 900; horn.Q.value = 0.9; g.gain.value = 0.70; horn.connect(g).connect(b.bed); let i = 0, sick = 0;
    later(A, 560, () => { if (i % 24 === 0) sick = R(); const bar = WALTZ[((i / 3) | 0) % 8], q = i % 3, drag = 1 - 0.022 * Math.max(0, Math.sin(i * 0.21)) - (sick > 0.7 ? 0.05 * ((i % 24) / 24) ** 2 : 0); i++; if (sick < 0.16) return; through(A, horn, () => { const t = (n, v, d) => { const f = N(n) * drag; A.tone({ f, f2: f * (0.994 + R() * 0.008), d, a: 0.03, g: v, type: 'triangle', wet: false }); }; if (q === 0) t(bar[0], 0.10, 0.9); else for (const n of UNDER[bar[0]]) t(n, 0.035, 0.45); const m = bar[1 + q]; if (m) t(m, 0.085, 1.0); }); });
    later(A, 7300, () => R() < 0.4 && A.noise({ f: 170, q: 2, d: 0.5, a: 0.1, g: 0.09 }));                                   // something settles, two floors up
  },
  /** Studio: racks of equipment, a monitor's whistle, a carrier wave with nobody on it. */
  studio(A, b) { b.osc(60, 'sawtooth', 0.045, 180); b.osc(120, 'sine', 0.024, 400); b.osc(9800, 'sine', 0.0016, 12000); b.air(700, 0.5, 0.016); later(A, 5200, () => { if (R() < 0.45) A.noise({ f: 1900, q: 0.9, a: 0.1, d: 0.8 + R(), g: 0.030 }); else if (R() < 0.3) A.tone({ f: 1000, d: 0.35, g: 0.010 }); }); },
  /** Platforms: a big hollow, drips, now and then a rail that sings. */
  metro(A, b) { b.osc(38, 'sine', 0.075, 140); b.air(180, 0.6, 0.050); b.air(620, 0.8, 0.012); later(A, 1900, () => { if (R() < 0.45) A.tone({ f: 1400 + R() * 900, d: 0.08, g: 0.026 }); else if (R() < 0.07) { A.tone({ f: 233, f2: 226, a: 1.4, d: 2.6, g: 0.022, type: 'triangle' }); A.noise({ f: 90, q: 1, a: 1.2, d: 2.4, g: 0.16 }); } }); },
  /** Outside at the water: wind that rises and drops, a halyard against a pole, a buoy. */
  river(A, b) { const w = b.air(480, 0.5, 0.10), v = b.air(1500, 0.7, 0.025); b.air(130, 0.7, 0.10); b.sway(w, 0.10, 0.065, 0.07); b.sway(v, 0.025, 0.020, 0.11); later(A, 3100, () => { if (R() < 0.35) for (let i = 0; i < 3; i++) A.tone({ f: 1720 + R() * 60, d: 0.10, g: 0.011, when: i * 0.23 + R() * 0.05 }); else if (R() < 0.10) A.toll2(); }); },
  /** The park: the same wind through leaves, and no birds. */
  park(A, b) { const w = b.air(3400, 0.35, 0.050); b.air(420, 0.5, 0.055); b.sway(w, 0.050, 0.036, 0.09); later(A, 4300, () => { if (R() < 0.3) A.noise({ f: 2600, f2: 1500, q: 0.6, a: 0.25, d: 0.6, g: 0.035 }); else if (R() < 0.12) A.tone({ f: 392, f2: 311, a: 0.25, d: 1.7, g: 0.010, lp: 900, type: 'sawtooth' }); }); },
  /** Pumps behind the glass, bubbles, and pressure. */
  aqua(A, b) { b.osc(47, 'sawtooth', 0.045, 130); b.osc(47.6, 'sine', 0.05, 200); b.air(210, 0.9, 0.035); let i = 0; later(A, 820, () => { i++; A.noise({ f: 120, q: 2.5, a: 0.08, d: 0.34, g: i % 2 ? 0.10 : 0.065, wet: false }); if (R() < 0.16) for (let k = 0, n = 2 + (R() * 5 | 0); k < n; k++) { const f = 380 + R() * 500; A.tone({ f, f2: f * 1.7, d: 0.05, g: 0.018, when: k * 0.09 + R() * 0.04 }); } if (R() < 0.02) A.tone({ f: 88, f2: 61, a: 0.8, d: 2.6, g: 0.05, lp: 300, type: 'sawtooth' }); }); },
  /** Wards: ventilation, one monitor still counting somebody, a trolley. */
  ward(A, b) { b.osc(60, 'sine', 0.030, 200); b.air(360, 0.5, 0.030); b.osc(119, 'sine', 0.010, 300); let i = 0; later(A, 1240, () => { i++; if (i % 60 < 22) A.tone({ f: 940, d: 0.09, g: 0.0075 }); if (R() < 0.03) for (let k = 0; k < 6; k++) A.noise({ f: 2700 + R() * 300, q: 7, d: 0.05, g: 0.022, when: k * 0.16 }); else if (R() < 0.03) A.noise({ f: 210, q: 2, d: 0.2, g: 0.08 }); }); },
  /** The laboratory: air under pressure, a clean tone, valves that open by themselves. */
  lab(A, b) { b.osc(73.4, 'sine', 0.042, 300); b.osc(110.3, 'sine', 0.020, 300); const w = b.air(1100, 0.4, 0.030); b.air(170, 0.8, 0.045); b.sway(w, 0.030, 0.008, 0.16); later(A, 4700, () => { if (R() < 0.35) A.noise({ f: 4800, f2: 2600, q: 0.7, a: 0.05, d: 0.9, g: 0.028 }); else if (R() < 0.35) { A.tone({ f: 1320, d: 0.12, g: 0.010 }); A.tone({ f: 990, d: 0.18, g: 0.010, when: 0.16 }); } }); },
};

/** Being hunted: it lies over whatever the room sounds like. A pulse, a rub of two low strings, and nothing else; on 0..1. */
export function hunted(A, on) {
  if (!A.ctx) return; const c = A.ctx, t = c.currentTime; if (!A.hunt) { if (!on) return; const g = c.createGain(); g.gain.value = 0; g.connect(A.out); A.hunt = { g, on: false, n: 0 }; }
  const H = A.hunt; if (H.on === on) return; H.on = on; H.g.gain.cancelScheduledValues(t); H.g.gain.setTargetAtTime(on ? 1 : 0, t, on ? 0.5 : 1.8); clearTimeout(H.off);
  if (!on) { H.off = setTimeout(() => { clearInterval(H.timer); H.timer = 0; }, 6500); return; }
  if (H.timer) return; H.n = 0; H.timer = setInterval(() => { if (document.hidden) return; const i = H.n++, L = [0, 0, 1, 0, 0, 3, 1, 0][(i >> 4) % 8]; through(A, H.g, () => { if (i % 4 === 0 || i % 16 === 14) A.tone({ f: 49 * 2 ** (L / 12), f2: 43, d: 0.20, g: i % 8 ? 0.26 : 0.36, type: 'triangle' }); if (i % 2) A.noise({ f: 5200, q: 1.5, d: 0.025, g: i % 8 === 7 ? 0.035 : 0.014, wet: false }); if (i % 16 === 0) for (const k of [0, 1.06]) A.tone({ f: 147 * 2 ** ((L + k) / 12), d: 2.3, a: 0.7, g: 0.030, type: 'sawtooth', lp: 700 }); if (i % 64 === 40) A.tone({ f: 294, f2: 311, a: 1.2, d: 1.6, g: 0.022, type: 'sawtooth', lp: 1200 }); }); }, 168);
}

/** The machines of the story. */
export const NOISES = {
  horn: (A) => { for (const f of [311, 370, 466]) A.tone({ f, f2: f * 0.985, a: 0.03, d: 1.7, g: 0.13, type: 'sawtooth', lp: 2200 }); A.noise({ f: 900, d: 0.4, g: 0.1 }); },
  /** 0.8 s of clunk, then a run-up; the hum of the run itself is spin(). */
  centrifuge: (A) => { A.noise({ f: 700, q: 4, d: 0.07, g: 0.4 }); A.noise({ f: 260, q: 2, d: 0.1, g: 0.4, when: 0.12 }); A.tone({ f: 60, f2: 410, a: 0.3, d: 3.2, g: 0.10, type: 'sawtooth', lp: 900, when: 0.3 }); A.noise({ f: 300, f2: 1500, q: 1.4, a: 0.6, d: 3.0, g: 0.10, when: 0.3 }); },
  spin: (A) => { A.tone({ f: 408, f2: 404, a: 0.3, d: 1.0, g: 0.030, type: 'sawtooth', lp: 900 }); A.noise({ f: 1500, q: 1.6, a: 0.3, d: 1.0, g: 0.035 }); A.noise({ f: 170, q: 3, d: 0.12, g: 0.10, when: 0.4 }); },
  spindown: (A) => { A.tone({ f: 400, f2: 45, a: 0.02, d: 3.0, g: 0.08, type: 'sawtooth', lp: 900 }); A.noise({ f: 1400, f2: 180, q: 1.4, a: 0.02, d: 2.8, g: 0.09 }); for (const w of [2.9, 3.05]) A.tone({ f: 1180, d: 0.08, g: 0.09, when: w }); },
  record: (A) => { A.noise({ f: 1300, q: 4, d: 0.04, g: 0.45 }); A.noise({ f: 420, q: 3, d: 0.07, g: 0.4, when: 0.05 }); A.noise({ f: 5200, q: 0.5, a: 0.25, d: 1.7, g: 0.035, when: 0.15, wet: false }); for (let i = 0; i < 9; i++) A.noise({ f: 900, q: 6, d: 0.02, g: 0.045, when: 0.3 + i * 0.17, wet: false }); },
  recstop: (A) => { A.tone({ f: 260, f2: 90, d: 0.16, g: 0.05, type: 'triangle' }); A.noise({ f: 1000, q: 4, d: 0.05, g: 0.5, when: 0.12 }); A.noise({ f: 330, q: 3, d: 0.09, g: 0.4, when: 0.17 }); },
  /** A clipped voice on a military set: key click, a few syllables that cannot be made out, squelch tail. */
  squad: (A) => { A.tone({ f: 1450, d: 0.05, g: 0.05 }); const n = 3 + (R() * 4 | 0); let w = 0.12; for (let i = 0; i < n; i++) { const d = 0.07 + R() * 0.10, f = 125 + R() * 45; A.tone({ f, f2: f * (0.85 + R() * 0.3), a: 0.01, d, g: 0.11, type: 'sawtooth', lp: 1700, when: w }); A.noise({ f: 1100 + R() * 1300, q: 3, a: 0.01, d, g: 0.10, when: w }); w += d + 0.03 + (R() < 0.25 ? 0.12 : 0); } A.noise({ f: 2300, q: 0.7, a: 0.005, d: 0.16, g: 0.14, when: w }); },
  buoy: (A) => A.toll2(),
};
