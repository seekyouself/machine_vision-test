
// ---------------------------------------------------------------- player
/** The pump goes back as the kick dies away, throws the case, and slams forward. */
const pumping = (shot) => sm(0.26, 0.40, shot) * (1 - sm(0.46, 0.58, shot));
/** st: {move, speed, turn, aim, pitch, weapon, recoil, shot (seconds since), reload, slash, hurt, grabbed, shove, dead, pickup, low, danger} */
export function posePlayer(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, br = sin(t * 1.7), danger = st.danger, long = st.weapon === 'shotgun', knife = st.weapon === 'knife', run = st.move === 'run', pk = (r.pump = long ? pumping(st.shot ?? 9) : 0), fore = [LONG.fore[0], LONG.fore[1], LONG.fore[2] - pk * LONG.stroke];
  if (st.dead) {                                                               // the knees go first, then she pitches forward
    const kn = sm(0, 0.45, st.dead), f = Math.pow(min(1, max(0, st.dead - 0.35) / 0.55), 2), b = st.dead > 0.9 ? Math.exp(-(st.dead - 0.9) * 9) * 0.10 * abs(sin((st.dead - 0.9) * 14)) : 0;
    r.rot('hips', 0.25 * kn + 1.18 * f - b, 0.3 * f, 0.10 * f); r.hip.set(0, -0.40 * kn - 0.41 * f, 0.05 * kn + 0.30 * f); r.rot('thighL', -0.95 * kn + 1.0 * f); r.rot('shinL', 1.75 * kn - 1.55 * f); r.rot('thighR', -0.55 * kn + 0.55 * f); r.rot('shinR', 1.75 * kn - 1.0 * f); r.rot('footL', 0.7 * f); r.rot('footR', 0.7 * f);
    r.rot('spine', 0.35 * kn - 0.3 * f, 0, 0); r.rot('armL', -0.4 * kn - 1.9 * f, 0, 0.5 * f); r.rot('armR', -0.6 * kn, 0, -0.45 * f); r.rot('foreL', -0.6); r.rot('foreR', -0.4); r.rot('head', 0.35 * kn - 0.5 * f, 0.75 * f, 0);
    return r.end(dt, 13);
  }
  let a = 0, sw = 0, co = 0;
  if (st.move) { a = r.gait(dt, st.speed, { run, back: st.move === 'back', limp: danger * (run ? 0.6 : 0.9) }); sw = sin(a); co = cos(a); } else r.stand(t, { l: 0.07, r: -0.05, k: 1 + danger });
  const mv = st.move ? 1 : 0, drift = sin(t * 0.55 + r.seed), tn = st.turn || 0; r.curl.L = run ? 0.75 : 0.16; r.curl.R = st.weapon ? 0.80 : run ? 0.75 : 0.18; r.jaw = run ? 0.05 + 0.03 * sin(t * 7) : danger * (0.05 + 0.025 * sin(t * 3)); r.lookAt = st.aim ? 0 : (st.look ?? 0) + tn * 0.45;
  r.rot('hips', run ? 0.16 : 0.02 * mv, -co * (run ? 0.16 : 0.11) * mv, -sw * 0.045 * mv + (1 - mv) * drift * 0.030);
  r.rot('spine', (run ? 0.16 : 0.03) + danger * 0.24 + br * 0.008, co * (run ? 0.18 : 0.10) * mv + tn * 0.10, danger * 0.10 + sw * 0.03 * mv - (1 - mv) * drift * 0.035);
  r.rot('chest', (run ? 0.08 : 0.01) + br * 0.014 * (1 + danger * 1.6), co * (run ? 0.18 : 0.09) * mv, 0);
  r.rot('neck', -danger * 0.10 - (run ? 0.10 : 0), 0, 0); r.rot('head', run ? -0.16 : -0.02 - danger * 0.06 + cos(2 * a) * 0.012 * mv, -co * 0.07 * mv + (1 - mv) * (sin(t * 0.4) * 0.16 + sin(t * 0.23 + 2) * 0.14), 0);
  const bar = (z, y) => { r.curl.L = 0.62; r.gun('shotgun', [0, 0, 0.13], [0, y, z], 1.45, 0.10, 0, { pole: [1, -0.7, 0], left: { p: fore, q: CUP, pole: [1, -0.6, 0] } }); };      // the long gun held across, to keep something off
  if (st.pickup) {                                                             // whatever is in the right hand stays there: the left one takes it
    const u = min(1, st.pickup), k = key(u, 0, 0, 0.36, 1, 0.52, 1, 1, 0), s = st.weapon ? 'L' : 'R', m = s === 'L' ? 1 : -1; r.lookAt = 0; r.curl[s] = u > 0.40 ? 0.7 : 0.1;
    if (st.low) { r.rot('hips', 0.42 * k, -m * 0.18 * k); r.hip.y -= 0.40 * k; r.hip.z -= 0.06 * k; r.foot('L', 0.10, 0, m > 0 ? -0.18 * k : 0.16 * k, m > 0 ? 0.9 * k : 0); r.foot('R', -0.10, 0, m > 0 ? 0.16 * k : -0.18 * k, m > 0 ? 0 : 0.9 * k); r.rot('spine', 0.55 * k); r.rot('chest', 0.12 * k); r.rot('head', -0.15 * k); }
    else { r.rot('hips', 0.10 * k, -m * 0.14 * k); r.hip.y -= 0.03 * k; r.foot('L', 0.10, 0, 0.07 + (m < 0 ? 0 : 0.14 * k)); r.foot('R', -0.10, 0, -0.05 + (m < 0 ? 0.19 * k : 0)); r.rot('spine', 0.22 * k, -m * 0.16 * k); r.rot('head', 0.26 * k); }
    const y = st.low ? key(u, 0, 0.95, 0.36, 0.12, 0.52, 0.14, 1, 0.98) : key(u, 0, 0.95, 0.36, 0.95, 0.52, 0.98, 1, 0.98), z = st.low ? key(u, 0, 0.10, 0.36, 0.36, 0.52, 0.34, 1, 0.12) : key(u, 0, 0.10, 0.36, 0.52, 0.52, 0.48, 1, 0.12);
    r.reach(s, m * key(u, 0, 0.24, 0.36, 0.12, 0.6, 0.13, 1, 0.20), y, z, [0.8, -0.3, -0.7], [-0.9 * k, 0, 0]);
    if (long) r.gun('shotgun', [0, 0, 0], [-0.20, 1.02, 0.12], 0.10, -0.55 + 0.5 * k, 0, { on: true, pole: [0.8, -0.4, -1] }); else if (m > 0) { r.rot('armR', 0.10 - 0.35 * k, 0, 0.10); r.rot('foreR', -0.35 - 0.3 * k); }
    return r.end(dt, 20);
  }
  if (st.grabbed) {
    r.jaw = 0.22; r.curl.L = r.curl.R = 0.65; r.lookAt = 0;
    r.rot('spine', -0.28 + sin(t * 17) * 0.06, sin(t * 13) * 0.16, 0); r.rot('head', -0.35, sin(t * 11) * 0.3, 0); r.rot('hips', -0.10); r.foot('L', 0.11, 0, 0.10); r.foot('R', -0.11, 0.02, -0.26 + sin(t * 9) * 0.02, 0.35); r.hip.y -= 0.05;
    if (long) bar(0.25 + sin(t * 15) * 0.02, 1.28 + sin(t * 12) * 0.03); else { r.reach('L', 0.16, 1.38 + sin(t * 15) * 0.05, 0.36, [1, -0.6, 0], [-1.9, 0, 0]); r.reach('R', -0.16, 1.36 + cos(t * 14) * 0.05, 0.36, [1, -0.6, 0], [-1.9, 0, 0]); }
    return r.end(dt, 16);
  }
  if (st.shove >= 0) {                                                          // both palms into its chest, a step behind them
    const u = st.shove, k = u < 0.25 ? u / 0.25 : 1 - sm(0.45, 1, u); r.jaw = 0.3 * k; r.lookAt = 0; r.rot('hips', 0.14 * k); r.rot('spine', 0.34 * k - 0.05); r.rot('chest', 0.05); r.rot('head', -0.25 * k); r.hip.set(0, -0.06, 0.12 * k); r.foot('L', 0.12, 0, 0.26 * k + 0.05); r.foot('R', -0.12, 0, -0.24 * k, 0.3 * k);
    if (long) bar(0.22 + 0.30 * k, 1.28); else { r.reach('L', 0.13, 1.34, 0.22 + 0.42 * k, [1, -0.6, 0], [-1.0, 0, 0]); r.reach('R', -0.13, 1.34, 0.22 + 0.42 * k, [1, -0.6, 0], [-1.0, 0, 0]); } return r.end(dt, 34);
  }
  const port = () => {                                                         // both hands on the long gun, slung across the body and going with the chest
    r.curl.L = 0.62; const q = run ? [-0.09 + co * 0.012, 1.12 + sw * 0.012, 0.23] : [-0.02, 1.13 - danger * 0.03, 0.25];
    r.gun('shotgun', [0, 0, 0], q, (run ? 1.0 : 0.92) + co * 0.05 * mv, (run ? 0.72 : -0.65 - danger * 0.15) + sw * 0.03 * mv + br * 0.012, 0, { on: true, turn: true, left: { p: fore, q: CUP } });
  };
  if (st.hurt > 0) { const h = st.hurt; r.jaw = 0.20 * h; r.curl.L = 0.4; r.lookAt = 0; r.foot('L', 0.11, 0, 0.12); r.foot('R', -0.12, 0, -0.22, 0.2); r.hip.set(0, -0.07 * h, -0.07 * h); r.rot('hips', -0.12 * h, 0.2 * h, 0); r.rot('spine', 0.55 * h, 0.4 * h, 0); r.rot('head', 0.25 * h, -0.4 * h, 0); if (long) port(); else { r.reach('L', 0.10, 1.12, 0.20); if (st.weapon) { r.rot('armR', -0.25 * h, 0, -0.45 * h); r.rot('foreR', -0.8 * h); } } return r.end(dt, 26); }

  if (st.aim) r.curl.L = knife ? 0.7 : 0.62;
  if (st.aim && knife) {
    const s = st.slash;   // 0..1 through the swing
    r.hip.set(0, -0.075, 0.05 * sin(min(1, s) * Math.PI)); r.foot('L', 0.10, 0, 0.24 + (s > 0 ? 0.06 : 0)); r.foot('R', -0.13, 0, -0.18, s > 0 ? 0.45 * sin(s * Math.PI) : 0.1); r.rot('hips', 0.04, -0.35, 0);
    const a = s > 0 ? min(1, s * 1.5) : 0, sw = s > 0 ? Math.sin(min(1, a) * Math.PI * 0.5) : 0;
    const low = st.pitch < 0, y = low ? 0.75 : st.pitch > 0 ? 1.62 : 1.28;
    r.rot('spine', low ? 0.55 : 0.08, 0.35 - 0.95 * -sw * 0.8 - 0.3, 0); r.rot('chest', 0.05, 0.5 * sw, 0);
    r.reach('R', -0.34 + 0.52 * sw, y + 0.16 * (1 - sw), 0.20 + 0.42 * sin(max(0.15, sw) * 2.4), [1, -0.6, -0.3], [-1.35, 1.1 * sw - 0.4, 0]);
    r.reach('L', 0.17, 1.22, 0.26, [1, -0.8, -0.2], [-1.2, 0, 0.4]);
    return r.end(dt, s > 0 ? 30 : 14);
  }
  if (st.aim && long) {                                                        // bladed: left shoulder forward, butt in the right one, cheek on the stock
    const pit = st.pitch * 0.55, rc = st.recoil, u = 1 - st.reload, load = st.reload > 0;
    r.hip.set(-0.01, -0.055 + br * 0.002, -0.025 * rc); r.foot('L', 0.13, 0, 0.21); r.foot('R', -0.13, 0, -0.19, 0.04); r.rot('hips', 0.06 - rc * 0.03, -0.34, 0);
    r.rot('spine', 0.10 - pit * 0.42 - rc * 0.09 + br * 0.006, -0.16 + sin(t * 0.9) * 0.010, 0); r.rot('chest', 0.04 - pit * 0.30 - rc * 0.11, -0.10, 0); r.rot('neck', 0.10 - pit * 0.12, 0.22, 0.10); r.rot('head', 0.06 - pit * 0.14 + rc * 0.04, 0.34, 0.16);
    if (load) {                                                                // shells go from the belt into the port under the receiver, four of them
      const n = min(3.999, max(0, (u - 0.10) / 0.80 * 4)), c = n % 1, end = u > 0.90 || u < 0.10, k = end ? 0 : key(c, 0, 0, 0.42, 1, 0.55, 1, 0.92, 0), push = end ? 0 : key(c, 0.80, 0, 0.92, 1, 1, 0);
      r.rot('head', 0.38, 0.20, 0.05); r.rot('spine', 0.12, -0.10, 0); r.curl.L = 0.5;
      r.gun('shotgun', LONG.butt, [-0.135, 1.24, 0.13], 0.42, 0.22 + 0.03 * push, 0.55, { on: true, left: { p: end ? fore : LONG.port, q: end ? CUP : FEED, k, to: [0.20, 0.99, 0.12], tq: BELT } });
      return r.end(dt, 13);
    }
    r.gun('shotgun', LONG.butt, [-0.112, 1.395, 0.075], 0, pit + rc * 0.075 - pk * 0.05, 0, { on: true, pole: [1, -0.75, -0.55], left: { p: fore, q: CUP, pole: [0.75, -1, 0] } });
    return r.end(dt, rc > 0.2 ? 60 : 18);
  }
  if (st.aim) {
    const pit = st.pitch * 0.55, rc = st.recoil, tw = -0.10, u = 1 - st.reload;
    r.hip.set(sin(t * 0.8) * 0.006, -0.045 + br * 0.002, -0.02 * rc); r.foot('L', 0.12, 0, 0.17); r.foot('R', -0.12, 0, -0.17, 0.05); r.rot('hips', 0.03, tw * 0.5, 0);
    r.rot('spine', 0.05 - pit * 0.4 - rc * 0.10 + br * 0.006, tw * 0.3 + sin(t * 0.9) * 0.012, 0); r.rot('chest', -pit * 0.3 - rc * 0.13, tw * 0.2, 0); r.rot('head', -pit * 0.35 + 0.04, -tw * 0.9, 0);
    const id = st.weapon ?? 'handgun', hold = [0.030, -0.046, 0.004];
    if (st.reload > 0) {                                                       // the old magazine drops, the left hand brings a fresh one from the belt and drives it home
      const k = key(u, 0.06, 0, 0.36, 1, 0.46, 1, 0.70, 0), up = u > 0.46 && u < 0.86, hit = key(u, 0.70, 0, 0.75, 1, 0.84, 0); r.rot('head', 0.30, 0, 0.06); r.rot('spine', 0.10, 0, 0);
      r.gun(id, [0, 0, 0], [-0.07, 1.27 + 0.02 * hit, 0.31], 0.25, 0.42 + 0.06 * hit, 0.35, { pole: [0.9, -1, -0.2], left: { p: up ? (id === 'magnum' ? [0.030, 0.010, 0.036] : [0, -0.104, -0.014]) : hold, q: up ? SLAP : WRAP, k, to: [0.20, 0.99, 0.12], tq: BELT } });
      return r.end(dt, 16);
    }
    const L = 0.46 - rc * 0.07;
    r.gun(id, [0, 0, 0], [-0.020, 1.425 + sin(pit) * L + rc * 0.05, cos(pit) * L], 0, pit + rc * 0.62, 0, { pole: [0.9, -1, -0.1], left: { p: hold, q: WRAP, pole: [0.9, -1, -0.1] } });
    return r.end(dt, rc > 0.2 ? 60 : 18);
  }
  // relaxed arms: the forearm trails the upper arm
  const lag = cos(a - 0.55);
  if (long) port();
  else {
    const A = run ? 0.70 : 0.36; r.rot('armL', mv ? co * A + (run ? 0.12 : 0) : 0.05, 0, run ? 0.02 : -0.19); r.rot('foreL', run ? -1.45 + lag * 0.25 : -0.24 - mv * (0.18 - lag * 0.16)); r.rot('handL', -0.05, 0, 0.05);
    r.rot('armR', mv ? -co * A * 0.9 + (run ? 0.12 : 0) : 0.07, 0, run ? -0.02 : 0.19); r.rot('foreR', run ? -1.45 - lag * 0.25 : -0.30 - (st.weapon ? 0.12 : 0) - mv * (0.16 + lag * 0.14)); r.rot('handR', -0.08);
    if (danger > 0.5 && !run) r.reach('L', 0.06, 1.10 + br * 0.008, 0.17, [1, -0.5, -0.4]);
  }
  r.end(dt, run ? 18 : 13);
}
