// ---------------------------------------------------------------- humanoid undead
/** st: {mode, speed, t (0..1 through the action), dir} */
const BIG = new Set(['brute', 'tyrant']);
export function poseZombie(r, dt, st, kind) {
  r.begin(); r.time += dt; const t = r.time, sd = r.seed, run = kind === 'runner', brute = BIG.has(kind), fat = kind === 'bloater', mat = kind === 'matron';
  const n1 = sin(t * 0.9 + sd) * 0.5 + sin(t * 1.7 + sd * 2) * 0.5, n2 = sin(t * 1.3 + sd * 3), tw = Math.pow(max(0, sin(t * 2.3 + sd * 5)), 24), m = st.mode, u = st.t ?? 0;
  if (m === 'dead' || m === 'down' || m === 'lying') {                          // legs give way, the weight goes over, a dull bounce
    const back = st.dir < 0 ? -1 : 1, kn = sm(0, 0.30, u), f = Math.pow(min(1, max(0, u - 0.18) / (brute ? 0.75 : 0.50)), 2.2), q = u - 0.18 - (brute ? 0.75 : 0.50), b = q > 0 ? Math.exp(-q * 8) * 0.12 * abs(sin(q * 13)) : 0, lean = sin(sd * 7) * 0.22;
    r.rot('hips', back * (0.15 * kn + 1.33 * f - b), lean * f, lean * 0.5 * f); r.hip.set(lean * 0.2 * f, (-0.26 * kn - 0.54 * f * (fat ? 0.86 : 1)) * (0.5 + r.h * 0.5), 0.26 * back * f);
    const kl = kn * (1 - f); r.rot('thighL', -0.75 * kl - 0.25 * f, 0, 0.12); r.rot('shinL', 1.25 * kl + (0.35 + 0.3 * abs(sin(sd))) * f); r.rot('thighR', -0.55 * kl + 0.08 * f, 0, -0.12); r.rot('shinR', 1.2 * kl + 0.12 * f); r.rot('footL', 0.5 * f); r.rot('footR', 0.6 * f);
    r.rot('spine', back * -0.12 * f + 0.2 * kl, 0, lean * 0.4); r.rot('armL', back * -0.5 * f + (back > 0 ? -1.8 * f : 0) - 0.5 * kl, 0, 0.55 * f); r.rot('armR', 0.2 - 0.4 * kl, 0, -0.80 * f); r.rot('foreL', -0.35); r.rot('foreR', -0.7 * f); r.rot('head', back * -0.25 * kl + 0.05, 0.65 * f * (sin(sd * 3) > 0 ? 1 : -1), 0.2 * f); r.jaw = 0.20 * f; r.curl.L = 0.35; r.curl.R = 0.2;
    if (m === 'down') { r.rot('spine', 0, sin(t * 6) * 0.1, 0); r.rot('foreL', -0.6 + sin(t * 5) * 0.3); }
    return r.end(dt, 16, 18);
  }
  if (m === 'eat') {
    r.jaw = 0.10 + 0.20 * sin(t * 9); r.curl.L = r.curl.R = 0.75;
    r.rot('hips', 0.75); r.hip.set(0, -0.52 * r.h, 0); r.rot('thighL', -1.75, 0, 0.25); r.rot('shinL', 2.0); r.rot('thighR', -1.4, 0, -0.25); r.rot('shinR', 2.1); r.rot('footL', -0.3); r.rot('footR', -0.6);
    const tug = max(0, sin(t * 1.9 + sd)); r.rot('spine', 0.50 + sin(t * 3) * 0.06 - tug * 0.18, sin(t * 1.1) * 0.12); r.rot('head', 0.35 + sin(t * 7) * 0.12 - tug * 0.35, sin(t * 2.2) * 0.2 + tug * 0.3); r.rot('armL', -0.95 + sin(t * 4) * 0.12, 0, 0.1); r.rot('armR', -0.95 - sin(t * 4) * 0.12, 0, -0.1); r.rot('foreL', -0.4 - tug * 0.5); r.rot('foreR', -0.4 - tug * 0.4);
    return r.end(dt, 8);
  }
  const hunt = m === 'chase' || m === 'swipe' || m === 'grab'; r.curl.L = hunt ? 0.42 + n1 * 0.18 : 0.30 + n2 * 0.10; r.curl.R = hunt ? 0.36 - n1 * 0.18 : 0.22 - n2 * 0.10; r.lookAt = m === 'dead' || m === 'down' || m === 'lying' || m === 'eat' || m === 'grab' ? 0 : (st.look ?? 0) * (hunt ? 0.8 : 1);
  r.jaw = m === 'grab' ? 0.16 + 0.24 * sin(t * 13) : m === 'swipe' ? 0.32 : m === 'vomit' ? 0.5 : m === 'stagger' ? 0.25 : m === 'chase' ? 0.12 + 0.12 * max(0, sin(t * 2.1 + sd)) + tw * 0.1 : -0.04 + 0.05 * sin(t * 1.1 + sd) + tw * 0.2;
  const moving = st.speed > 0.05, limp = run || brute || mat ? 0 : 0.55 + 0.4 * abs(sin(sd * 11)); let s = 0, co = 0;
  if (moving) { const a = r.gait(dt, st.speed, { run: run || (brute && st.speed > 2.4), limp, lift: run ? 0.24 : brute ? 0.09 : mat ? 0.03 : 0.035, wide: fat ? 0.05 : brute ? 0.04 : 0.012, sway: fat ? 0.05 : brute ? 0.03 : 0.02, short: mat ? 0.7 : 1 }); s = sin(a); co = cos(a); }
  else { r.stand(t * 1.3, { l: 0.10, r: -0.07, k: 2.2 }); }
  r.rot('hips', run ? 0.22 : 0.05, -co * (brute ? 0.16 : 0.12), s * (fat ? 0.12 : 0.06) + n1 * 0.03);
  r.rot('spine', (run ? 0.28 : brute ? 0.18 : fat ? -0.05 : 0.16) + n2 * 0.03, co * 0.14 + n1 * 0.06, n1 * 0.07 - s * 0.07);
  r.rot('chest', brute ? 0.16 : 0.06, co * 0.06 + n1 * 0.07, 0.03); r.rot('neck', 0.05 + (limp ? 0.06 * abs(s) : 0), 0, n1 * 0.12); r.rot('head', (run ? -0.40 : -0.10) + n2 * 0.08 + tw * 0.25, n1 * 0.22 + tw * 0.5, 0.16 * sin(sd * 7) + n1 * 0.12 - s * 0.05);
  const jit = run ? 0.10 : 0.05;
  if (mat && m !== 'swipe' && m !== 'stagger') {                                 // she feels her way: one long arm sweeps ahead, the head tilts to listen
    const h = m === 'listen' ? 1 : 0; r.rot('spine', 0.42 - h * 0.30, sin(t * 0.8) * 0.16 * (1 - h)); r.rot('head', -0.30, sin(t * 0.7) * 0.5, h * 0.55 + sin(t * 1.1) * 0.1); r.rot('armL', -0.95 + sin(t * 1.1) * 0.18, 0, -0.10 + sin(t * 1.1) * 0.22); r.rot('foreL', -0.25 + sin(t * 1.7) * 0.10); r.rot('armR', -0.30 + co * 0.2, 0, 0.05); r.rot('foreR', -0.55 - h * 0.9); r.rot('handL', -0.35 + sin(t * 3) * 0.1);
    return r.end(dt, 8);
  }
  if (m === 'chase' || m === 'grab') {
    const g = m === 'grab' ? 1 : 0;
    r.rot('armL', (run ? -0.6 : -1.15) - g * 0.35 + n1 * jit * 2 + co * (run ? 0.6 : 0.08), 0, -0.20); r.rot('foreL', run ? -1.2 : -0.45 - g * 0.6 + n2 * jit); r.rot('handL', -0.5);
    r.rot('armR', (run ? -0.6 : -0.90) - g * 0.55 - n2 * jit * 2 - co * (run ? 0.6 : 0.08), 0, 0.20); r.rot('foreR', run ? -1.2 : -0.65 - g * 0.4 + n1 * jit); r.rot('handR', -0.6);
    if (brute) { r.rot('armL', -0.20 + co * 0.40, 0, 0.06); r.rot('foreL', -0.6); r.rot('armR', 0.05 - co * 0.34, 0, -0.10); r.rot('foreR', -0.25); }
    if (g) { r.rot('spine', 0.35 + sin(t * 12) * 0.08); r.rot('head', 0.15 + sin(t * 14) * 0.25, 0.35, 0.3); }
  } else { r.rot('armL', 0.05 + n1 * 0.08 + co * 0.14, 0, -0.14); r.rot('foreL', -0.28 + n2 * 0.08); r.rot('armR', 0.0 - n1 * 0.08 - co * 0.14, 0, 0.12); r.rot('foreR', -0.40); }
  if (m === 'swipe') {
    const w = u < 0.45 ? u / 0.45 : 1, h = u < 0.45 ? 0 : min(1, (u - 0.45) / 0.18);
    r.rot('spine', 0.1 + 0.35 * h, -0.75 * w + 1.5 * h, 0); r.rot('chest', 0.05, -0.35 * w + 0.7 * h, 0);
    r.rot('armR', -0.6 * w - 1.0 * h, 0, -1.5 * w + 1.4 * h); r.rot('foreR', -0.9 * w + 0.7 * h); if (mat) { r.rot('armL', -0.6 * w - 0.9 * h, 0, 1.5 * w - 1.5 * h); r.rot('foreL', -0.8 * w + 0.6 * h); } r.foot('L', 0.13, 0, 0.12 + 0.20 * h); r.foot('R', -0.13, 0, -0.16, 0.5 * h); r.hip.y -= 0.06 * h; r.hip.z += 0.10 * h; r.rot('hips', 0.05 + 0.12 * h, -0.2 * w + 0.45 * h, 0);
    return r.end(dt, h > 0 && u < 0.75 ? 28 : 10);
  }
  if (m === 'vomit') { const w = u < 0.5 ? u / 0.5 : 1 - (u - 0.5) * 2; r.rot('spine', u < 0.5 ? -0.42 * w : 0.45 * w + 0.1); r.rot('head', u < 0.5 ? -0.45 * w : 0.1); r.rot('armL', 0.4, 0, 0.5); r.rot('armR', 0.4, 0, -0.5); return r.end(dt, 14); }
  if (m === 'leap') { r.rot('hips', 0.5); r.rot('spine', 0.3); r.rot('head', -0.6); r.rot('armL', -2.1, 0, -0.1); r.rot('armR', -2.1, 0, 0.1); r.rot('foreL', -0.4); r.rot('foreR', -0.4); r.ft.L.on = r.ft.R.on = false; r.rot('thighL', -0.9); r.rot('shinL', 1.2); r.rot('thighR', 0.6); r.rot('shinR', 0.5); return r.end(dt, 20); }
  if (m === 'stagger') { const k = sin(min(1, u) * Math.PI); r.rot('spine', -0.45 * k * st.dir, 0.35 * k, 0.15 * k); r.rot('chest', -0.2 * k * st.dir); r.rot('head', -0.45 * k * st.dir, 0.3 * k); r.rot('armL', -0.5 * k, 0, 0.7 * k); r.rot('armR', 0.4 * k, 0, -0.7 * k); r.foot('L', 0.12, 0, 0.10 - 0.10 * k * st.dir); r.foot('R', -0.13, 0.05 * sin(k * 3.1), -0.05 - 0.30 * k * (st.dir > 0 ? 1 : -1), 0.2 * k); r.hip.set(0, -0.06 * k, -0.10 * k * st.dir); return r.end(dt, 22); }
  r.end(dt, 9);
}

export function poseCrawler(r, dt, st) {
  r.begin(); r.time += dt; r.phase += dt * st.speed * 7; const p = r.phase, t = r.time, m = st.mode, u = st.t ?? 0; r.jaw = m === 'grab' ? 0.15 + 0.25 * sin(t * 13) : m === 'dead' ? 0.25 : 0.10 + 0.08 * sin(t * 2.3); r.curl.L = 0.25 + 0.4 * max(0, sin(p)); r.curl.R = 0.25 + 0.4 * max(0, -sin(p));
  const dead = m === 'dead', f = dead ? min(1, u * 3) : 0, g = m === 'grab' || m === 'swipe' ? 1 : 0;
  r.rot('hips', 1.42, 0, sin(p) * 0.10 * (1 - f)); r.hip.set(0, -0.80, 0);
  r.rot('spine', -0.22 * (1 - f)); r.rot('chest', -0.30 * (1 - f) - 0.25 * g, 0, sin(p) * 0.10); r.rot('neck', -0.35 * (1 - f)); r.rot('head', -0.55 * (1 - f) + 0.1 * f, 0.6 * f + sin(t * 1.4) * 0.15 * (1 - f), sin(t) * 0.12);
  r.rot('thighL', 0.05 + sin(p) * 0.1, 0, 0.08); r.rot('thighR', 0.02 - sin(p) * 0.1, 0, -0.08);
  if (dead) { r.rot('armL', -2.3, 0, 0.4); r.rot('armR', -0.4, 0, -0.5); return r.end(dt, 9); }
  if (g) { r.rot('armL', -2.5 + sin(t * 9) * 0.2, 0, 0.1); r.rot('armR', -2.4 - sin(t * 9) * 0.2, 0, -0.1); return r.end(dt, 14); }
  const a = sin(p), b = -a;
  r.rot('armL', -2.15 - a * 0.55, 0, 0.25); r.rot('foreL', -0.35 - max(0, -a) * 0.9); r.rot('handL', 0.5); r.rot('armR', -2.15 - b * 0.55, 0, -0.25); r.rot('foreR', -0.35 - max(0, -b) * 0.9); r.rot('handR', 0.5);
  r.end(dt, 12);
}

export function poseDog(r, dt, st) {
  r.begin(); r.time += dt; const run = st.speed > 1.6, t = r.time, m = st.mode, u = st.t ?? 0;
  r.phase += dt * st.speed * (run ? 3.1 : 6.5); const p = r.phase;
  if (m === 'dead') { const f = min(1, u * 3); r.rot('hips', 0, 0, 1.45 * f); r.hip.set(0.12 * f, -0.44 * f, 0); for (const s of ['L', 'R']) { r.rot('arm' + s, -0.5 * f); r.rot('thigh' + s, 0.4 * f); r.rot('shin' + s, -0.3); } r.rot('head', 0.2 * f); r.rot('jaw', 0.5); return r.end(dt, 12); }
  const leg = (u, l, f, ph, A) => { const s = sin(p + ph), c = max(0, cos(p + ph)); r.rot(u, -s * A); r.rot(l, (u.startsWith('arm') ? 1 : -1) * -c * A * 1.1 * (u.startsWith('arm') ? -1 : 1)); r.rot(f, c * 0.5); };
  if (m === 'leap') { r.rot('hips', -0.30 + u * 0.7); r.rot('head', 0.1); r.rot('jaw', 0.75); for (const s of ['L', 'R']) { r.rot('arm' + s, -1.0); r.rot('fore' + s, 0.3); r.rot('thigh' + s, 0.9); r.rot('shin' + s, 0.3); } return r.end(dt, 22); }
  if (st.speed > 0.05) {
    const A = run ? 0.85 : 0.40;
    if (run) { leg('armL', 'foreL', 'handL', 0, A); leg('armR', 'foreR', 'handR', 0.5, A); leg('thighL', 'shinL', 'footL', Math.PI, A); leg('thighR', 'shinR', 'footR', Math.PI + 0.5, A); r.hip.y = abs(sin(p)) * 0.07 - 0.03; r.rot('spine', sin(p) * 0.16); r.rot('hips', -sin(p) * 0.10); }
    else { leg('armL', 'foreL', 'handL', 0, A); leg('thighR', 'shinR', 'footR', 0.4, A); leg('armR', 'foreR', 'handR', Math.PI, A); leg('thighL', 'shinL', 'footL', Math.PI + 0.4, A); }
  } else if (m === 'ready') { r.hip.y = -0.07; r.rot('hips', 0.12); for (const s of ['L', 'R']) { r.rot('arm' + s, -0.3); r.rot('fore' + s, 0.5); r.rot('thigh' + s, -0.4); r.rot('shin' + s, 0.6); r.rot('foot' + s, -0.3); } }
  r.rot('neck', 0.25 + sin(t * 1.3) * 0.05, 0); r.rot('head', -0.15, sin(t * 0.8 + r.seed) * 0.25 * (run ? 0 : 1)); r.rot('jaw', m === 'chase' || m === 'ready' ? 0.35 + sin(t * 9) * 0.15 : 0.08); r.rot('tail', 0.3, sin(t * 3) * 0.3);
  if (m === 'stagger') { r.rot('spine', 0, 0.5 * sin(u * 3.1), 0); r.rot('head', 0.4, 0.5); }
  if (m === 'swipe') { const k = sin(min(1, u * 1.1) * 3.14); r.rot('spine', -0.15 * k); r.rot('neck', 0.25 - 0.5 * k); r.rot('head', -0.2 * k, sin(u * 18) * 0.3 * k); r.rot('jaw', 0.8 * (1 - k * 0.6)); r.hip.z = 0.16 * k; }
  if (m === 'eat') { r.rot('neck', 0.95); r.rot('head', 0.35 + sin(t * 8) * 0.12); r.rot('jaw', 0.3 + sin(t * 8) * 0.2); }
  r.end(dt, 18);
}
/** The thing in the basin: a trunk standing out of the water. */
export function poseLeech(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, m = st.mode, u = st.t ?? 0, w = sin(t * 1.6), w2 = sin(t * 2.3 + 1); r.hip.y = st.rise; r.jaw = m === 'lash' || m === 'spit' ? 0.45 : 0.14 + w * 0.12; r.curl.L = 0.25 + w * 0.2; r.curl.R = 0.25 - w2 * 0.2;
  r.rot('hips', 0.05 + w * 0.05, w2 * 0.10, w * 0.10); r.rot('spine', 0.10 + w2 * 0.06, 0, -w * 0.12); r.rot('chest', 0.12 + w * 0.05); r.rot('neck', 0.2); r.rot('head', -0.35 + w * 0.10, w2 * 0.25, w * 0.2);
  r.rot('armL', -0.9 + w * 0.25, 0, 0.35); r.rot('foreL', -0.7 + w2 * 0.25); r.rot('armR', -0.8 - w * 0.25, 0, -0.35); r.rot('foreR', -0.8 - w2 * 0.2);
  if (m === 'lash') { const a = u < 0.45 ? u / 0.45 : 1, h = u < 0.45 ? 0 : min(1, (u - 0.45) / 0.16); r.rot('spine', -0.40 * a + 1.05 * h); r.rot('chest', -0.2 * a + 0.5 * h); r.rot('armL', -2.4 * a + 1.1 * h, 0, 0.3); r.rot('armR', -2.4 * a + 1.1 * h, 0, -0.3); r.rot('foreL', -0.9 * a + 0.8 * h); r.rot('foreR', -0.9 * a + 0.8 * h); r.rot('head', -0.4); return r.end(dt, h && u < 0.8 ? 26 : 9); }
  if (m === 'spit') { const a = u < 0.5 ? u * 2 : 2 - u * 2; r.rot('spine', u < 0.5 ? -0.4 * a : 0.4 * a); r.rot('head', u < 0.5 ? -0.6 * a : 0); }
  if (m === 'stun') { r.rot('spine', 0.75 + sin(t * 31) * 0.05); r.rot('head', 0.5 + sin(t * 27) * 0.1, 0.3); r.rot('armL', -1.3 + sin(t * 37) * 0.08, 0, 0.2); r.rot('armR', -1.2 + sin(t * 33) * 0.08, 0, -0.2); return r.end(dt, 20); }
  if (m === 'dead') { const f = min(1, u); r.rot('spine', 0.8 * f, 0, 0.4 * f); r.rot('head', 0.6 * f); r.rot('armL', -1.6, 0, 0.5); r.rot('armR', -1.0, 0, -0.6); }
  r.end(dt, 9);
}
export const poseEnemy = (r, dt, st, kind) => (kind === 'leech' ? poseLeech(r, dt, st) : kind === 'dog' ? poseDog(r, dt, st) : kind === 'crawler' ? poseCrawler(r, dt, st) : poseZombie(r, dt, st, kind));
