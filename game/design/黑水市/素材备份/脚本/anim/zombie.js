
// ---------------------------------------------------------------- humanoid undead
/** st: {mode, speed, t (0..1 through the action, seconds when falling), len (seconds the action takes), dir (-1: hit from the front), flinch, miss, dist} */
const BIG = new Set(['brute', 'tyrant']);
export function poseZombie(r, dt, st, kind) {
  r.begin(); r.time += dt; const t = r.time, sd = r.seed, run = kind === 'runner', brute = BIG.has(kind), fat = kind === 'bloater', mat = kind === 'matron';
  const n1 = sin(t * 0.9 + sd) * 0.5 + sin(t * 1.7 + sd * 2) * 0.5, n2 = sin(t * 1.3 + sd * 3), tw = Math.pow(max(0, sin(t * 2.3 + sd * 5)), 24), m = st.mode, u = st.t ?? 0, len = st.len ?? 1;
  const floored = m === 'dead' && r.floored; if (!floored && !(m === 'rise' && r.back)) r.back = st.dir < 0 ? -1 : 1; r.floored = floored || (m === 'down' && u > 0.6) || (m === 'rise' && u < 0.3);
  if (m === 'dead' || m === 'down' || m === 'lying') {                          // legs give way, the weight goes over, a dull bounce
    topple(r, floored || m === 'lying' ? 9 : u, r.back, brute || fat ? 0.68 : 0.50, sin(sd * 7), sin(sd * 3)); r.jaw = 0.20; r.curl.L = 0.35; r.curl.R = 0.2;
    if (m === 'down' && u > 0.9) { r.add('spine', 0, sin(t * 6) * 0.08, sin(t * 4.3) * 0.06); r.add('head', sin(t * 5) * 0.10, sin(t * 3.3) * 0.25); r.add('foreL', -0.3 - sin(t * 5) * 0.3); r.add('armR', 0, 0, -0.15 - 0.15 * sin(t * 3.7)); }
    return r.end(dt, u > 0.9 ? 12 : 26, 26);
  }
  if (m === 'rise') { getUp(r, u, r.back, t); r.jaw = 0.1; return r.end(dt, 13); }
  if (m === 'eat') {
    r.jaw = 0.10 + 0.20 * sin(t * 9); r.curl.L = r.curl.R = 0.75; const tug = max(0, sin(t * 1.9 + sd));
    r.rot('hips', 0.62 - tug * 0.05); r.hip.set(0, -0.56 * r.h, -0.10); r.foot('L', 0.16, 0, 0.16, 0.10); r.foot('R', -0.14, 0, -0.24, 1.0);
    r.rot('spine', 0.55 + sin(t * 3) * 0.06 - tug * 0.22, sin(t * 1.1) * 0.12); r.rot('chest', 0.12); r.rot('head', 0.30 + sin(t * 7) * 0.12 - tug * 0.40, sin(t * 2.2) * 0.2 + tug * 0.3);
    r.reach('L', 0.12, 0.20 + tug * 0.18 + sin(t * 4) * 0.02, 0.44 - tug * 0.05, [1, -0.2, -0.4]); r.reach('R', -0.10, 0.20 + tug * 0.12 - sin(t * 4) * 0.02, 0.46 - tug * 0.04, [1, -0.2, -0.4]);
    return r.end(dt, 9);
  }
  const hunt = m === 'chase' || m === 'swipe' || m === 'grab' || m === 'lunge'; r.curl.L = hunt ? 0.42 + n1 * 0.18 : 0.30 + n2 * 0.10; r.curl.R = hunt ? 0.36 - n1 * 0.18 : 0.22 - n2 * 0.10; r.lookAt = m === 'grab' || m === 'stagger' ? 0 : (st.look ?? 0) * (hunt ? 0.8 : 1);
  r.jaw = m === 'grab' ? 0.16 + 0.24 * sin(t * 13) : m === 'swipe' ? 0.32 : m === 'lunge' ? 0.4 : m === 'vomit' ? 0.5 : m === 'stagger' ? 0.25 : m === 'chase' ? 0.12 + 0.12 * max(0, sin(t * 2.1 + sd)) + tw * 0.1 : -0.04 + 0.05 * sin(t * 1.1 + sd) + tw * 0.2;
  const v = abs(st.speed), moving = v > 0.05 && m !== 'swipe' && m !== 'stagger', limp = run || brute || mat ? 0 : 0.55 + 0.4 * abs(sin(sd * 11)); let s = 0, co = 0;
  if (moving) { const a = r.gait(dt, v, { run: v > 2.4 && (run || brute || kind === 'tyrant'), back: st.speed < 0, limp, lift: run ? 0.24 : brute ? 0.09 : mat ? 0.03 : 0.035, wide: fat ? 0.05 : brute ? 0.04 : 0.012, sway: fat ? 0.05 : brute ? 0.03 : 0.02, short: mat ? 0.7 : 1 }); s = sin(a); co = cos(a); }
  else { r.stand(t * 1.3, { l: 0.10, r: -0.07, k: 2.2 }); }
  r.rot('hips', run ? 0.22 : 0.05, -co * (brute ? 0.16 : 0.12), s * (fat ? 0.12 : 0.06) + n1 * 0.03);
  r.rot('spine', (run ? 0.28 : brute ? 0.18 : fat ? -0.05 : 0.16) + n2 * 0.03, co * 0.14 + n1 * 0.06, n1 * 0.07 - s * 0.07);
  r.rot('chest', brute ? 0.16 : 0.06, co * 0.06 + n1 * 0.07, 0.03); r.rot('neck', 0.05 + (limp ? 0.06 * abs(s) : 0), 0, n1 * 0.12); r.rot('head', (run ? -0.40 : -0.10) + n2 * 0.08 + tw * 0.25, n1 * 0.22 + tw * 0.5, 0.16 * sin(sd * 7) + n1 * 0.12 - s * 0.05);
  const jit = run ? 0.10 : 0.05;
  if (mat && m !== 'swipe' && m !== 'stagger' && m !== 'recover') {              // she feels her way: one long arm sweeps ahead, the head tilts to listen
    const h = m === 'listen' ? 1 : 0; r.rot('spine', 0.42 - h * 0.30, sin(t * 0.8) * 0.16 * (1 - h)); r.rot('head', -0.30, sin(t * 0.7) * 0.5, h * 0.55 + sin(t * 1.1) * 0.1); r.rot('armL', -0.95 + sin(t * 1.1) * 0.18, 0, -0.10 + sin(t * 1.1) * 0.22); r.rot('foreL', -0.25 + sin(t * 1.7) * 0.10); r.rot('armR', -0.30 + co * 0.2, 0, 0.05); r.rot('foreR', -0.55 - h * 0.9); r.rot('handL', -0.35 + sin(t * 3) * 0.1);
    flinch(r, st, t, 0.5); return r.end(dt, st.flinch > 0.3 ? 26 : 8);
  }
  if (m === 'grab') {                                                          // both hands on her shoulders, the teeth go for the neck
    const bite = sin(t * 12); r.foot('L', 0.13, 0, 0.16); r.foot('R', -0.13, 0, -0.18, 0.25); r.hip.z += 0.04; r.rot('hips', 0.10, 0.08 * bite, 0); r.rot('spine', 0.26 + bite * 0.06, 0.10 * sin(t * 5)); r.rot('chest', 0.12); r.rot('neck', 0.20); r.rot('head', 0.05 + sin(t * 14) * 0.16, 0.30, 0.30);
    const y = 1.36 + bite * 0.02, z = 0.42; r.curl.L = r.curl.R = 0.55; r.reach('L', 0.20, y, z, [1, -0.5, -0.1], [-1.35, -0.35, 0.2]); r.reach('R', -0.20, y - 0.02, z, [1, -0.5, -0.1], [-1.35, 0.35, -0.2]); return r.end(dt, 20);
  }
  if (m === 'chase') {
    const near = brute || run ? 0 : sm(1.9, 1.0, st.dist ?? 9) * 0.30;
    r.rot('armL', (run ? -0.6 : -1.15) - near + n1 * jit * 2 + co * (run ? 0.6 : 0.08), 0, -0.20); r.rot('foreL', run ? -1.2 : -0.45 + n2 * jit); r.rot('handL', -0.5);
    r.rot('armR', (run ? -0.6 : -0.90) - near * 1.4 - n2 * jit * 2 - co * (run ? 0.6 : 0.08), 0, 0.20); r.rot('foreR', run ? -1.2 : -0.65 + near * 0.5 + n1 * jit); r.rot('handR', -0.6);
    if (brute) { const c = v > 2.4 ? 1.5 : 1; r.rot('armL', -0.20 + co * 0.40 * c, 0, 0.10); r.rot('foreL', -0.6 * c); r.rot('armR', 0.05 - co * 0.34 * c, 0, -0.14); r.rot('foreR', -0.25 - 0.5 * (c - 1)); if (c > 1) { r.rot('spine', 0.36, co * 0.18); r.rot('head', -0.35); } }
  } else { r.rot('armL', 0.05 + n1 * 0.08 + co * 0.14, 0, -0.14); r.rot('foreL', -0.28 + n2 * 0.08); r.rot('armR', 0.0 - n1 * 0.08 - co * 0.14, 0, 0.12); r.rot('foreR', -0.40); }
  if (m === 'lunge') {                                                         // rears up with its arms high, then throws its whole weight forward
    const w = sm(0, 0.40, u) * (1 - sm(0.50, 0.62, u)), f = sm(0.50, 0.66, u); r.rot('hips', 0.05 - 0.08 * w + 0.16 * f); r.rot('spine', 0.16 - 0.40 * w + 0.36 * f, n1 * 0.05); r.rot('chest', 0.05 - 0.12 * w + 0.12 * f); r.rot('head', -0.10 - 0.10 * w - 0.42 * f, 0, 0.2 * f);
    r.rot('armL', key(u, 0, -1.15, 0.40, -2.05, 0.50, -2.15, 0.64, -1.75), 0, 0.30 * w - 0.12 * f); r.rot('armR', key(u, 0, -0.95, 0.40, -1.95, 0.50, -2.05, 0.64, -1.70), 0, -0.30 * w + 0.12 * f); r.rot('foreL', -0.45 - 0.55 * w + 0.35 * f); r.rot('foreR', -0.60 - 0.45 * w + 0.45 * f); r.rot('handL', 0.5 * w - 0.6 * f); r.rot('handR', 0.5 * w - 0.6 * f); return r.end(dt, 26);
  }
  if (m === 'recover') {                                                       // nothing there: the swing carries it over its own feet
    const k = st.miss ? sm(0, 0.10, u) * (1 - sm(0.45, 0.95, u)) : 0.25 * (1 - sm(0, 0.5, u)), o = sin(u * len * 5) * Math.exp(-u * len * 1.4); r.add('hips', 0.18 * k, 0, 0.10 * o * k); r.add('spine', 0.62 * k, 0.28 * k, 0.12 * o); r.add('head', 0.30 * k, 0, 0.2 * o); r.hip.y -= 0.07 * k; if (!moving) { r.foot('L', 0.13, 0, 0.10 + 0.20 * k); r.foot('R', -0.12, 0, -0.07 - 0.08 * k, 0.3 * k); }
    r.rot('armL', -0.95 * k + 0.05 + o * 0.25 * k, 0, 0.10 * k - 0.14); r.rot('armR', -0.70 * k - o * 0.25 * k, 0, 0.12 - 0.2 * k); r.rot('foreL', -0.25); r.rot('foreR', -0.35); flinch(r, st, t, 1); return r.end(dt, 13);
  }
  if (m === 'swipe') {                                                         // the claw lands at 0.52 of the swing
    const w = sm(0, 0.34, u) * (1 - sm(0.42, 0.54, u)), h = sm(0.42, 0.55, u), b = 1 - sm(0.70, 1, u);
    r.foot('L', 0.13, 0, 0.12 + 0.20 * h * b); r.foot('R', -0.13, 0, -0.16, 0.5 * h * b); r.hip.y -= (0.03 * w + 0.07 * h * b) * r.h; r.hip.z += (-0.05 * w + 0.12 * h * b) * r.h; r.rot('head', -0.10 - 0.05 * w - 0.12 * h * b, 0.35 * w - 0.35 * h * b);
    if (brute) {                                                               // a fist like a hammer, from over the shoulder down across the body
      r.rot('hips', 0.05 - 0.08 * w + 0.20 * h * b, (-0.30 * w + 0.45 * h * b)); r.rot('spine', 0.16 - 0.26 * w + 0.52 * h * b, -0.45 * w + 0.60 * h * b, 0.10 * w); r.rot('chest', 0.10 - 0.10 * w + 0.20 * h * b, -0.25 * w + 0.35 * h * b);
      r.rot('armR', key(u, 0, 0, 0.34, -2.55, 0.42, -2.70, 0.55, -1.15, 0.70, -0.75, 1, 0), 0, key(u, 0, -0.14, 0.34, -0.55, 0.42, -0.55, 0.55, 0.30, 0.70, 0.45, 1, -0.14)); r.rot('foreR', key(u, 0, -0.3, 0.34, -1.35, 0.42, -1.30, 0.55, -0.12, 0.70, -0.2, 1, -0.3)); r.rot('armL', key(u, 0, 0, 0.34, -0.7, 0.55, 0.45, 1, 0), 0, 0.30 * w + 0.35 * h * b); r.rot('foreL', -0.7);
    } else {
      r.rot('hips', 0.05 + 0.12 * h * b, -0.22 * w + 0.32 * h * b); r.rot('spine', 0.12 - 0.10 * w + 0.32 * h * b, -0.50 * w + 0.60 * h * b, 0); r.rot('chest', 0.05, -0.32 * w + 0.45 * h * b, 0);
      r.rot('armR', key(u, 0, -0.9, 0.34, -1.25, 0.42, -1.25, 0.54, -1.60, 0.70, -1.05, 1, -0.9), 0, key(u, 0, 0.2, 0.34, -1.35, 0.42, -1.40, 0.54, 0.05, 0.70, 0.55, 1, 0.2)); r.rot('foreR', key(u, 0, -0.65, 0.34, -1.25, 0.42, -1.25, 0.54, -0.10, 0.70, -0.25, 1, -0.65)); r.rot('handR', 0.35 * w - 0.5 * h); r.rot('armL', key(u, 0, -1.15, 0.34, -0.8, 0.54, 0.25, 0.75, 0.2, 1, -1.0), 0, 0.25); r.rot('foreL', -0.6);
      if (mat) { r.rot('armL', key(u, 0, -0.95, 0.34, -1.25, 0.42, -1.25, 0.54, -1.60, 0.70, -1.05, 1, -0.95), 0, key(u, 0, -0.1, 0.34, 1.35, 0.42, 1.40, 0.54, -0.05, 0.70, -0.5, 1, -0.1)); r.rot('foreL', key(u, 0, -0.4, 0.34, -1.2, 0.42, -1.2, 0.54, -0.1, 0.7, -0.25, 1, -0.4)); r.rot('spine', 0.30 - 0.45 * w + 0.35 * h * b); r.rot('chest', 0.05 - 0.15 * w + 0.15 * h * b); r.rot('hips', 0.05); }
    }
    return r.end(dt, u > 0.40 && u < 0.72 ? 40 : 14);
  }
  if (m === 'vomit') { const w = u < 0.5 ? u / 0.5 : 1 - (u - 0.5) * 2; r.rot('spine', u < 0.5 ? -0.42 * w : 0.45 * w + 0.1); r.rot('head', u < 0.5 ? -0.45 * w : 0.1); r.rot('armL', 0.4, 0, 0.5); r.rot('armR', 0.4, 0, -0.5); return r.end(dt, 14); }
  if (m === 'leap') { r.rot('hips', 0.5); r.rot('spine', 0.3); r.rot('head', -0.6); r.rot('armL', -2.1, 0, -0.1); r.rot('armR', -2.1, 0, 0.1); r.rot('foreL', -0.4); r.rot('foreR', -0.4); r.ft.L.on = r.ft.R.on = false; r.rot('thighL', -0.9); r.rot('shinL', 1.2); r.rot('thighR', 0.6); r.rot('shinR', 0.5); return r.end(dt, 20); }
  if (m === 'stagger') {                                                       // the blow lands at once; getting over it takes the rest of the time
    const x = u * len, d = st.dir < 0 ? -1 : 1, k = sm(0, 0.09, x) * (1 - sm(min(0.45, 0.25 / len + 0.15), 1, u)) * (brute ? 0.75 : 1), o = sin(x * 8.5) * Math.exp(-x * 2.6), y = sin(sd * 5 + (r.stag ?? 0)) > 0 ? 1 : -1;
    r.rot('hips', d * 0.22 * k, y * 0.22 * k, 0.10 * o); r.rot('spine', d * 0.58 * k + 0.12 * (1 - k), y * 0.42 * k, y * 0.18 * k + 0.12 * o); r.rot('chest', d * 0.24 * k, y * 0.20 * k); r.rot('neck', d * 0.12 * k); r.rot('head', d * 0.42 * k * (x < 0.12 ? -0.4 : 1) - 0.06, y * 0.35 * k, 0.25 * o);
    r.rot('armL', (d < 0 ? -0.95 : 0.55) * k + 0.05 - 0.35 * o, 0, 0.75 * k); r.rot('armR', (d < 0 ? -0.55 : 0.75) * k + 0.35 * o, 0, -0.85 * k); r.rot('foreL', -0.35 - 0.45 * k); r.rot('foreR', -0.40 - 0.55 * k); r.hip.set(0, -0.09 * k * r.h, 0.10 * k * d * r.h); r.foot('L', 0.13, 0, 0.10 + 0.13 * d * k); r.foot('R', -0.14, 0, -0.07 + 0.13 * d * k, 0.15 * k); return r.end(dt, x < 0.16 ? 34 : 13);
  }
  r.stag = t; flinch(r, st, t, brute ? 0.5 : 1);
  r.end(dt, st.flinch > 0.3 ? 30 : 9);
}
/** A bullet that does not stop it still shakes it. */
function flinch(r, st, t, k) { const q = (st.flinch ?? 0) * k, d = st.dir < 0 ? -1 : 1; if (q < 0.05) return; const y = sin(r.seed + t * 3) > 0 ? 1 : -1; r.add('spine', d * 0.42 * q, y * 0.34 * q); r.add('chest', d * 0.22 * q, y * 0.14 * q); r.add('head', d * 0.40 * q, 0, 0.25 * q); r.add('armL', 0.25 * q, 0, 0.40 * q); r.add('armR', 0.25 * q, 0, -0.40 * q); r.hip.z += d * 0.05 * q; r.hip.y -= 0.03 * q; }
/** The whole figure goes over, backwards (-1) or on its face (1): the knees give, the weight falls as a thing falls, the floor stops it. a, b in -1..1 vary where the limbs end up. */
function topple(r, u, back, T, a = 0, b = 1, wait = 0.14) {
  const x = min(1, max(0, (u - wait) / T)), kn = sm(0, wait + 0.18, u), f = Math.pow(x, 2.2), q = u - wait - T, bo = q > 0 ? Math.exp(-q * 9) * abs(sin(q * 12)) : 0, air = sin(Math.PI * min(1, x)), H0 = r.b.hips.userData.rest.y, lie = H0 - r.deep[back < 0 ? 0 : 1], g = 1 - f, sd = b > 0 ? 1 : -1; r.free = true;
  if (back < 0) {
    r.rot('hips', -0.12 * kn - 1.42 * f + bo * 0.10, a * 0.20 * f, a * 0.10 * f); r.hip.set(a * 0.05 * f, -(0.16 * kn * r.h * g + lie * f) + bo * 0.05, (-0.10 * kn - 0.36 * f) * r.h);
    r.foot('L', 0.10 + 0.07 * f, 0.10 * air + f * 0.02, 0.06 * kn + (0.36 - 0.13 * abs(a)) * f, -1.05 * f); r.foot('R', -0.10 - 0.08 * f, 0.05 * air, -0.04 + 0.44 * f, -1.15 * f);
    r.rot('spine', 0.25 * kn * g + 0.32 * air - 0.02 * f - bo * 0.3, 0, a * 0.08); r.rot('chest', -0.10 * kn * g + 0.05 * f); r.rot('neck', 0.25 * air); r.rot('head', -0.25 * kn * g + 0.35 * air + 0.05 * f - bo * 0.9, 0.7 * f * sd, 0.12 * f);
    r.rot('armL', -0.6 * kn * g - 1.0 * air + 0.16 * f - bo, 0, 0.45 * kn + (0.45 + 0.35 * a) * f); r.rot('armR', -0.4 * kn * g - 0.7 * air + 0.16 * f - bo, 0, -0.45 * kn - (0.75 - 0.35 * a) * f); r.rot('foreL', -0.5 * g - 0.15 * f); r.rot('foreR', -0.6 * g - 0.10 * f);
  } else {
    r.rot('hips', 0.18 * kn + 1.36 * f - bo * 0.08, a * 0.20 * f, a * 0.10 * f); r.hip.set(a * 0.05 * f, -(0.34 * kn * r.h * g + lie * f) + bo * 0.04, (0.06 * kn + 0.34 * f) * r.h);
    r.foot('L', 0.10 + 0.05 * f, 0, -0.10 * kn - 0.32 * f, 0.9 * kn + 0.45 * f); r.foot('R', -0.11 - 0.06 * f, 0, -0.16 * kn - 0.26 * f, 0.9 * kn + 0.45 * f);
    r.rot('spine', 0.30 * kn * g - 0.22 * air - 0.02 * f, 0, a * 0.08); r.rot('chest', 0.10 * kn * g); r.rot('neck', -0.05 * f); r.rot('head', 0.35 * kn * g - 0.35 * air - 0.05 * f + bo * 0.5, 1.05 * f * sd, 0);
    const up = [-2.86 * f - 0.9 * air * g - 0.3 * kn * g, -0.12 * f - 1.1 * air - 0.3 * kn * g], [L, R] = sd > 0 ? up : [up[1], up[0]]; r.rot('armL', L, 0, (0.35 + 0.15 * a) * f); r.rot('armR', R, 0, -(0.40 - 0.15 * a) * f); r.rot('foreL', -0.4 * g - 0.05); r.rot('foreR', -0.5 * g - 0.05);
  }
}
/** And up again in 1.4 seconds: from the back over a sitting twist and one planted hand, from the front off both hands and one knee. */
function getUp(r, u, back, t) {
  const H0 = r.b.hips.userData.rest.y, h = r.h, lie = H0 - r.deep[back < 0 ? 0 : 1], n = sin(t * 1.3) * 0.03, w = sm(0.80, 1, u); r.free = u < 0.50;
  if (back < 0) {
    r.rot('hips', key(u, 0, -1.54, 0.28, -0.72, 0.50, 0.70, 0.70, 0.62, 1, 0.05), key(u, 0, 0, 0.28, -0.35, 0.55, -0.20, 1, 0)); r.hip.set(0, -lie * key(u, 0, 1, 0.28, 0.99, 0.50, 0.66, 0.70, 0.42, 1, 0.02), h * key(u, 0, -0.46, 0.28, -0.36, 0.50, -0.08, 1, 0));
    r.foot('L', 0.13, 0, key(u, 0, 0.36, 0.30, 0.16, 1, 0.10), key(u, 0, -1.05, 0.25, 0)); r.foot('R', -0.13, 0, key(u, 0, 0.40, 0.45, -0.14, 1, -0.07), key(u, 0, -1.15, 0.25, 0, 0.45, 0.8, 0.75, 0.7, 1, 0));
    r.rot('spine', key(u, 0, 0, 0.28, 0.62, 0.55, 0.50, 0.75, 0.55, 1, 0.16)); r.rot('chest', key(u, 0, 0.05, 0.28, 0.20, 1, 0.06)); r.rot('head', key(u, 0, 0.05, 0.28, 0.15, 0.55, 0.10, 0.75, 0.30, 1, -0.10) + n);
    if (u > 0.06 && u < 0.52) r.reach('R', -0.30, 0.09, h * key(u, 0.06, -0.60, 0.30, -0.62, 0.52, -0.30), [1, 0, -0.6], [-0.4, 0, -0.9]); else r.rot('armR', key(u, 0, 0.16, 0.6, -0.65, 0.8, -0.5, 1, 0), 0, key(u, 0, -0.6, 0.6, -0.15, 1, 0.12));
    r.rot('armL', key(u, 0, 0.16, 0.28, -0.95, 0.6, -0.9, 0.8, -0.7, 1, 0.05), 0, key(u, 0, 0.45, 0.3, 0.1, 1, -0.14)); r.rot('foreL', -0.35); r.rot('foreR', -0.35);
  } else {
    r.rot('hips', key(u, 0, 1.54, 0.28, 1.20, 0.52, 0.85, 0.74, 0.60, 1, 0.05)); r.hip.set(0, -lie * key(u, 0, 1, 0.28, 0.66, 0.52, 0.56, 0.74, 0.36, 1, 0.02), h * key(u, 0, 0.40, 0.28, 0.10, 0.52, 0, 1, 0));
    r.foot('L', 0.14, 0, key(u, 0, -0.42, 0.28, -0.40, 0.50, 0.16, 1, 0.10), key(u, 0, 1.35, 0.28, 1.3, 0.48, 0)); r.foot('R', -0.13, 0, key(u, 0, -0.42, 0.50, -0.36, 0.72, -0.12, 1, -0.07), key(u, 0, 1.35, 0.50, 1.2, 0.85, 0));
    r.rot('spine', key(u, 0, -0.02, 0.28, -0.10, 0.52, 0.30, 0.74, 0.50, 1, 0.16)); r.rot('chest', 0.06); r.rot('head', key(u, 0, -0.05, 0.28, -0.45, 0.55, -0.10, 0.78, 0.25, 1, -0.10) + n, key(u, 0, 0.6, 0.2, 0));
    if (u < 0.50) for (const [s, m] of [['L', 1], ['R', -1]]) r.reach(s, m * 0.24, 0.09, h * key(u, 0, 0.78, 0.28, 0.62, 0.5, 0.52), [1, 0.2, -0.7], [-1.45, 0, 0]); else { r.rot('armL', key(u, 0.5, -1.2, 0.75, -0.8, 1, 0.05), 0, -0.10); r.rot('armR', key(u, 0.5, -1.2, 0.75, -0.65, 1, 0), 0, 0.10); r.rot('foreL', -0.30); r.rot('foreR', -0.40); }
  }
  if (w) r.hip.x += sin(t * 0.7) * 0.02 * w;
}
