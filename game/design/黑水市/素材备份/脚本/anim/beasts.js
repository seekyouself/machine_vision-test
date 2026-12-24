export function poseCrawler(r, dt, st) {
  r.begin(); r.time += dt; const v = abs(st.speed), stride = 0.62, t = r.time, m = st.mode, u = st.t ?? 0; r.phase = (r.phase + dt * v / stride) % 1; const a = r.phase * 2 * Math.PI, dead = m === 'dead', f = dead ? sm(0, 0.28, u) : 0, l = 1 - f, on = min(1, v * 5);
  r.jaw = m === 'swipe' ? key(u, 0, 0.1, 0.4, 0.55, 0.6, 0.1) : dead ? 0.25 : 0.10 + 0.08 * sin(t * 2.3);
  r.rot('hips', 1.42, 0, sin(a) * 0.10 * l * on); r.hip.set(0, -0.80 + 0.03 * f, 0); r.rot('spine', -0.24 * l, 0, -sin(a) * 0.12 * on * l); r.rot('chest', -0.32 * l, 0, -sin(a) * 0.14 * on * l); r.rot('neck', -0.35 * l); r.rot('head', -0.50 * l - 0.02 * f, 0.9 * f + sin(t * 1.4) * 0.15 * l, sin(t) * 0.12 * l);
  r.rot('thighL', 0.05 + sin(a) * 0.1, 0, 0.08); r.rot('thighR', 0.02 - sin(a) * 0.1, 0, -0.08);
  const hand = (s, x, y, z) => r.reach(s, (s === 'L' ? 1 : -1) * x, 0.045 + y, z, [1, 0.25, -0.35], FLAT[s]);
  if (dead) { hand('L', 0.20 + 0.10 * f, 0, 0.72 + 0.12 * f); hand('R', 0.24 + 0.20 * f, 0, 0.72 - 0.38 * f); return r.end(dt, 14); }
  if (m === 'swipe') {                                                         // one hand holds the floor, the other claws at whatever stands there
    const h = key(u, 0, 0, 0.38, 1, 0.52, 0), k = sm(0.38, 0.52, u) * (1 - sm(0.75, 1, u)); r.add('spine', -0.16 * h - 0.05 * k, 0.25 * h - 0.30 * k); r.add('chest', -0.20 * h + 0.10 * k, 0.25 * h - 0.35 * k); r.curl.R = 0.45;
    hand('L', 0.24, 0, 0.68); r.reach('R', -0.26 - 0.10 * h + 0.24 * k, 0.05 + 0.50 * h + 0.10 * k, 0.70 + 0.28 * k - 0.10 * h, [1, 0.3, -0.4], FLAT.R); return r.end(dt, u > 0.36 && u < 0.7 ? 30 : 13);
  }
  if (m === 'stagger') { const s = u * (st.len ?? 1), q = sm(0, 0.08, s) * (1 - sm(0.30, max(0.5, st.len ?? 1), s)); r.add('spine', -0.30 * q, 0.20 * q); r.add('chest', -0.15 * q, 0.15 * q); r.add('head', -0.45 * q, 0.35 * q, 0.2 * q); hand('L', 0.24 + 0.05 * q, 0, 0.66); hand('R', 0.24 + 0.14 * q, 0.10 * q, 0.62); return r.end(dt, 26); }
  for (const [s, k] of [['L', 0], ['R', 0.5]]) {                                // a hand slaps down ahead, holds, and the rest is dragged up to it
    const c = (r.phase + k) % 1, D = 0.56, S = stride * D; let z = 0.90 - S * c / D, y = 0; if (c > D) { const q = (c - D) / (1 - D), w = sm(0, 1, q); z = 0.90 - S * (1 - w); y = 0.15 * sin(Math.PI * Math.pow(q, 0.8)) * on; } r.curl[s] = c > D ? 0.35 : 0.10; hand(s, 0.23, y, z);
  }
  if ((st.flinch ?? 0) > 0.05) { r.add('spine', -0.25 * st.flinch, 0.25 * st.flinch); r.add('head', -0.35 * st.flinch, 0, 0.3 * st.flinch); }
  r.end(dt, 14, 14); 
}

/** Each paw keeps its place on the floor while it carries weight, in a turn as well. Walk: one after the other; run: the back pair, the front pair, and a moment in the air. */
const PAWS = [['BL', 0.10, -0.39, 0, 0], ['L', 0.09, 0.19, 0.25, 0.47], ['BR', -0.10, -0.39, 0.5, 0.11], ['R', -0.09, 0.19, 0.75, 0.58]];
export function poseDog(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, m = st.mode, u = st.t ?? 0, w = r.vel?.va ?? 0, v = st.speed, run = v > 1.6, go = max(abs(v), abs(w) * 0.14), k = 45;
  const paw = (s, x, y, z, p = 0) => { const B = s.length > 1; r.ik.push([s, x, max(0, y) + (B ? 0.13 : 0.07), z, B ? [0, 0, 1] : [0, 0, -1], [p, 0, 0], k]); };
  const four = (o = {}) => { for (const [s, x, z] of PAWS) { const B = s.length > 1, g = o[B ? 'back' : 'front'] ?? [0, 0, 0]; paw(s, x + Math.sign(x) * g[0], g[1], z + g[2]); } };
  if (m === 'dead') {
    const x = min(1, u / 0.42), f = x * x, d = sin(Math.PI * x); r.rot('hips', 0.10 * d, 0, 1.50 * f); r.hip.set(0.10 * f, -0.45 * Math.pow(x, 1.4), 0); r.rot('spine', 0.05, 0.10 * f, 0); r.rot('neck', 0.25 - 0.35 * f, 0, 0.1 * f); r.rot('head', 0.25 * f); r.rot('jaw', 0.45); r.rot('tail', 0.6 * f);
    for (const [s, q] of [['L', 1], ['R', 0.6]]) { r.rot('arm' + s, -1.0 * d - 0.45 * f * q); r.rot('fore' + s, 1.9 * d + 0.25 * f); r.rot('hand' + s, 0.5 * f); r.rot('thigh' + s, -1.1 * d + 0.35 * f * q); r.rot('shin' + s, 1.5 * d + 0.2 * f); r.rot('foot' + s, 0.3 * f); } return r.end(dt, 30);
  }
  r.rot('neck', 0.22 + sin(t * 1.3) * 0.05); r.rot('head', -0.12, sin(t * 0.8 + r.seed) * 0.25 * (run ? 0 : 1)); r.rot('jaw', m === 'chase' || m === 'ready' ? 0.30 + sin(t * 9) * 0.12 : 0.08); r.rot('tail', 0.3, sin(t * 3) * 0.3); r.rot('chest', sin(t * 5.5) * 0.012);
  if (m === 'leap') {                                                          // it leaves the back legs, hangs stretched out, and comes down on the front ones
    const g = sm(0, 0.30, u), e = sm(0.55, 1, u); r.rot('hips', key(u, 0, 0.05, 0.25, -0.42, 1, 0.34)); r.rot('spine', key(u, 0, 0.20, 0.3, -0.18, 1, 0.14)); r.rot('neck', key(u, 0, 0.3, 0.3, 0.05, 0.6, 0.35, 1, 0.1)); r.rot('head', key(u, 0, -0.2, 0.4, -0.30, 1, -0.45)); r.rot('jaw', key(u, 0, 0.3, 0.3, 0.95, 0.85, 0.9, 1, 0.3));
    for (const s of ['L', 'R']) { const j = s === 'L' ? 0 : 0.18; r.rot('arm' + s, key(u, 0, -0.2, 0.3, -1.25 + j, 1, -0.95 + j)); r.rot('fore' + s, key(u, 0, 0.3, 0.2, 0.9, 0.5, 0.20, 1, 0.05)); r.rot('hand' + s, 0.35 * g * (1 - e)); r.rot('thigh' + s, key(u, 0, -0.2, 0.25, 0.95 - j, 0.7, 0.75, 1, -0.45 + j)); r.rot('shin' + s, key(u, 0, 0.3, 0.25, 0.05, 1, 0.55)); r.rot('foot' + s, 0.45 * g); } r.rot('tail', -0.4); return r.end(dt, 34);
  }
  if (m === 'ready') { r.hip.set(0, -0.10, -0.07); r.rot('hips', 0.10); r.rot('spine', 0.13); r.rot('neck', 0.55); r.rot('head', -0.62 + sin(t * 38) * 0.02); r.rot('tail', -0.2, 0); four({ front: [0.02, 0, 0.05], back: [0.01, 0, 0.04] }); return r.end(dt, 18); }
  if (m === 'swipe') {                                                         // back on its haunches, then the teeth close at half time, and it tears
    const h = key(u, 0, 0, 0.32, 1, 0.50, 0), b = sm(0.36, 0.50, u) * (1 - sm(0.78, 1, u)), q = sm(0.56, 0.62, u) * (1 - sm(0.85, 0.98, u)) * sin(u * 34); r.hip.set(0, -0.08 * h - 0.05 * b, -0.10 * h + 0.17 * b); r.rot('hips', 0.05 * h - 0.10 * b); r.rot('spine', -0.04 * h - 0.08 * b, q * 0.10); r.rot('neck', 0.22 - 0.50 * h + 0.28 * b, q * 0.25); r.rot('head', -0.10 + 0.20 * h - 0.25 * b, q * 0.40, q * 0.35); r.rot('jaw', key(u, 0, 0.2, 0.34, 0.95, 0.48, 0.95, 0.54, 0.05, 1, 0.2)); four({ front: [0.01, 0, 0.09 * b] }); return r.end(dt, u > 0.34 ? 36 : 18);
  }
  if (m === 'stagger') {                                                       // knocked off its line: the front end folds, the head whips round, it scrambles back up
    const s = u * (st.len ?? 1), L = max(0.45, st.len ?? 1), q = sm(0, 0.08, s) * (1 - sm(L * 0.35, L * 0.95, s)), d = r.seed % 2 > 1 ? 1 : -1; r.hip.set(-0.05 * d * q, -0.13 * q, -0.05 * q); r.rot('hips', 0.10 * q, 0.10 * d * q, -0.30 * d * q); r.rot('spine', 0.08 * q, 0.40 * d * q, 0); r.rot('chest', 0.10 * q, 0.15 * d * q); r.rot('neck', 0.22 + 0.45 * q, 0.35 * d * q); r.rot('head', -0.12 + 0.20 * q, 0.35 * d * q, 0.45 * d * q); r.rot('jaw', 0.8 * q + 0.1); r.rot('tail', 0.9 * q); four({ front: [0.07 * q, 0, 0.06 * q], back: [0.05 * q, 0, 0.05 * q] }); return r.end(dt, 28);
  }
  if (m === 'eat') { const p = max(0, sin(t * 1.9)); r.hip.set(0, -0.09, -0.02); r.rot('hips', 0.17); r.rot('spine', 0.12); r.rot('neck', 1.30 - 0.18 * p + sin(t * 8) * 0.03, sin(t * 0.9) * 0.12); r.rot('head', -0.12 + 0.10 * p, 0, sin(t * 11) * 0.10 * p); r.rot('jaw', 0.22 + sin(t * 8) * 0.18); four({ front: [0.05, 0, 0.02] }); return r.end(dt, 18); }
  if (go < 0.06) four();
  else {
    const T = (run ? 1.55 * Math.sqrt(v / 3.9) : 0.34 + 0.28 * min(1, go)) / max(go, 0.3), D = run ? 0.27 : 0.66; r.phase = (r.phase + dt / T) % 1; const a = r.phase * 2 * Math.PI;
    for (const [s, x, z, p0, p1] of PAWS) {
      const c = (r.phase - (run ? p1 : p0) + 1) % 1, B = s.length > 1, X = w * z * T * D, Z = (v - w * x) * T * D, q = (c - D) / (1 - D), e = c < D ? c / D : 1 - sm(0.05, 0.95, q), y = c < D ? 0 : (run ? (B ? 0.15 : 0.17) : 0.06) * sin(Math.PI * Math.pow(q, 0.8)), fw = run ? (B ? 0.20 : 0.08) : 0.02;
      paw(s, x + X * (0.5 - e), y, z + fw + Z * (0.5 - e), c < D ? sm(0.7, 1, c / D) * 0.25 : (B ? 0.9 : 1.2) * sin(Math.PI * min(1, q * 1.15)) * (run ? 1 : 0.6));
    }
    if (run) { const g = cos(a - 0.35); r.hip.y = -0.075 + 0.035 * cos(2 * a + 1.2); r.rot('hips', -0.17 * g + 0.03, w * 0.03, -w * 0.05); r.rot('spine', 0.30 * g - 0.04, w * 0.05); r.rot('chest', 0.05 * g); r.rot('neck', 0.36 - 0.20 * g, w * 0.05); r.rot('head', -0.28 + 0.04 * g); r.rot('tail', -0.35 + 0.25 * g); }
    else { r.hip.set(sin(a) * 0.010, -0.030 + 0.008 * cos(2 * a), 0); r.rot('hips', 0, sin(a) * 0.06, sin(a) * 0.04); r.rot('spine', 0.02, -sin(a) * 0.08); r.add('neck', 0.10 + 0.05 * cos(2 * a), -sin(a) * 0.05); }
  }
  const fl = st.flinch ?? 0; if (fl > 0.05) { const d = r.seed % 2 > 1 ? 1 : -1; r.add('spine', 0.06 * fl, 0.35 * d * fl); r.add('neck', 0.20 * fl, 0.30 * d * fl); r.add('head', 0.30 * fl, 0, 0.5 * d * fl); r.hip.y -= 0.05 * fl; }
  r.end(dt, 20);
}
