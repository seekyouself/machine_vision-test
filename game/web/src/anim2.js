// Hand-made motion for the people who shoot and for the big ones: the armed walk, taking aim, the raised fist, the grab, the needle, the hammer blow, the knee on the ground.
// Same rules as in anim.js: metres on a figure 1.0 tall at the hip, +Z ahead, the feet are placed and the legs solved.
import { LONGS, PALMS, sm, key } from './anim.js';
const { sin, cos, max, min, abs, PI } = Math;

/** Someone trained. st: {speed, aim (is he aiming), load (0..1 or null), recoil, weapon, flinch, dir, look, brace (stands still and square)}
 *  The short gun stays at the shoulder all the time: walking it points at the floor three steps ahead, aiming it comes up to the eye. A pistol is held in both hands against the chest and fired with one arm, side on. */
export function poseGunner(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, br = sin(t * 1.5), LG = LONGS[st.weapon], id = st.weapon, v = abs(st.speed), mv = v > 0.12, rc = st.recoil ?? 0, load = st.load != null; r.up = (r.up ?? 0) + ((st.aim ? 1 : 0) - (r.up ?? 0)) * (1 - Math.exp(-dt * 11)); const k = r.up, at = (x, y, z) => [x * r.h, y * r.h, z * r.h];
  let s = 0, co = 0; if (mv) { const a = r.gait(dt, v, { back: st.speed < 0, wide: 0.02, short: 0.86 }); s = sin(a); co = cos(a); } else { r.stand(t, { l: LG ? 0.15 : 0.05 + 0.10 * k, r: LG ? -0.14 : -0.06 - 0.09 * k, k: 0.5 }); }
  r.curl.L = 0.62; r.curl.R = 0.80; r.lookAt = st.aim ? 0 : (st.look ?? 0) * 0.8; r.jaw = 0.01;
  if (LG) {                                                                    // knees loose, weight forward, the upper body rides level over the steps
    r.hip.y -= 0.055 + 0.02 * k; r.rot('hips', 0.08, -0.20 - co * 0.06, -s * 0.025); r.rot('spine', 0.13 - rc * 0.08 + br * 0.006, -0.06 + co * 0.05, 0); r.rot('chest', 0.06 - rc * 0.08, -0.05, 0); r.rot('neck', 0.18 * k + 0.05, 0.12, 0.05 * k); r.rot('head', -0.20 - 0.06 * k, 0.20, 0.10 * k);
    if (load) {                                                                // the empty one falls, the hand fetches the next from the vest, a slap from below
      const u = st.load, n = min(LG.n - 0.001, max(0, (u - 0.10) / 0.78 * LG.n)), c = n % 1, q = u < 0.10 ? sm(0, 0.10, u) : n > LG.n - 0.5 && c > 0.64 ? 0 : key(c, 0, 1, 0.45, 0, 0.64, 0, 1, 1), hit = key(c, 0.42, 0, 0.55, 1, 0.75, 0), w = u < 0.10 ? 1 : sm(0.88, 0.97, u), grab = LG.port.map((p, i) => p + (LG.fore[i] - p) * w);
      r.rot('head', 0.30, 0.16, 0.04); r.gun(id, LG.butt, at(-0.130, 1.28, 0.12), 0.36, 0.30 + 0.05 * hit, 0.45, { on: true, left: { p: grab, q: PALMS.FEED.clone().slerp(PALMS.CUP, w), k: q, to: [0.13, 1.10, 0.17], pole: [0.6, -1, -0.1 - 0.9 * q] } }); return r.end(dt, 13);
    }
    const push = st.butt ? sm(0.40, 0.56, st.butt) * (1 - sm(0.7, 1.1, st.butt)) : 0, coil = st.butt ? sm(0, 0.35, st.butt) * (1 - sm(0.40, 0.56, st.butt)) : 0; if (st.butt) { r.add('spine', 0.15 * push, 0.5 * coil - 0.55 * push); r.hip.z += 0.14 * push - 0.06 * coil; }
    const low = 1 - k; r.gun(id, LG.butt, at(-0.112 + 0.012 * low, 1.408 - LG.up - 0.045 * low + (mv ? s * 0.004 : 0), 0.072 + (LG.tuck ?? 0) + 0.01 * low), 0.10 * low + co * 0.02 * (mv ? 1 : 0), -0.50 * low + rc * 0.12 + br * 0.008 * low, 0, { on: true, pole: [1, -0.45 + 0.30 * k, -0.45], left: { p: LG.fore, q: PALMS.CUP, pole: [1, -0.9, 0] } });
    gflinch(r, st, t); return r.end(dt, rc > 0.2 ? 60 : 17);
  }
  if (st.toss) { const u = st.toss, a = sm(0, 0.6, u) * (1 - sm(0.86, 1.0, u)), h = sm(0.86, 1.0, u) * (1 - sm(1.1, 1.3, u)); r.rot('hips', 0.02, 0.30 * a - 0.35 * h); r.rot('spine', 0.02 - 0.12 * a + 0.22 * h, 0.35 * a - 0.40 * h); r.rot('armL', -0.4 * a - 1.5 * h + 0.9 * a, 0, 0.55 * a); r.rot('foreL', -1.5 * a - 0.2 * h); r.curl.L = 0.8 - 0.6 * h; r.gun(id, [0, 0, 0], at(-0.13, 1.18, 0.24), 0.2, -0.3, 0, { on: true, pole: [1, -0.8, -0.5] }); return r.end(dt, 22); }
  // the officer: straight back, unhurried
  r.rot('hips', 0.01, -co * 0.07 - 0.55 * k, -s * 0.03); r.rot('spine', 0.02 + br * 0.006, co * 0.06 - 0.25 * k, 0); r.rot('chest', -0.03, -0.12 * k, 0); r.rot('neck', 0.02, 0.32 * k); r.rot('head', 0.02, 0.50 * k, 0);
  if (load) {
    const u = st.load, q = key(u, 0.04, 0, 0.34, 1, 0.44, 1, 0.68, 0), w = u < 0.40 ? 1 : sm(0.80, 0.93, u), hit = key(u, 0.68, 0, 0.73, 1, 0.82, 0), hold = [0.030, -0.046, 0.004], to = [0, -0.104, -0.014]; r.rot('head', 0.22, 0.05, 0);
    r.gun(id, [0, 0, 0], at(-0.07, 1.27 + 0.025 * hit, 0.31), 0.25, 0.42 + 0.08 * hit, 0.35, { pole: [0.9, -1, -0.2], left: { p: to.map((p, i) => p + (hold[i] - p) * w), q: PALMS.SLAP.clone().slerp(PALMS.WRAP, w), k: q, to: [0.20, 0.99, 0.12], pole: [0.6, -1, -0.1 - 0.9 * q] } }); return r.end(dt, 16);
  }
  if (k > 0.35) { r.gun(id, [0, 0, 0], at(-0.075, 1.30 + 0.135 * k + rc * 0.05, 0.30 + 0.24 * k - rc * 0.05), 0, -0.25 * (1 - k) + rc * 0.55, 0, { pole: [0.8, -0.8, -0.4] }); r.reach('L', 0.15, 1.03, -0.13, [1, -0.1, -0.8]); r.curl.L = 0.7; }                                     // the free hand goes to the small of the back
  else r.gun(id, [0, 0, 0], at(-0.045, 1.13 + (mv ? s * 0.006 : 0), 0.25), 0.55, -0.60 + br * 0.01, 0, { on: true, turn: true, pole: [1, -0.8, -0.5], left: { p: [0.030, -0.046, 0.004], q: PALMS.WRAP, pole: [0.7, -1, -0.3] } });
  gflinch(r, st, t); return r.end(dt, rc > 0.2 ? 60 : 15);
}
/** What a round does to someone in a vest: the shoulder goes, the gun stays. */
function gflinch(r, st, t) { const q = st.flinch ?? 0; if (q < 0.05) return; const y = sin(r.seed + t * 3) > 0 ? 1 : -1, d = st.dir < 0 ? -1 : 1; r.add('spine', d * 0.30 * q, y * 0.28 * q); r.add('chest', d * 0.12 * q, y * 0.12 * q); r.add('head', d * 0.26 * q, 0, 0.16 * q); r.hip.z += d * 0.04 * q; }

const knee = (r, k, d = 1) => { r.hip.y -= 0.40 * k * r.h; r.hip.z -= 0.03 * k * r.h; r.foot('L', 0.15, 0, 0.10 + 0.16 * k); r.foot('R', -0.14, 0, -0.07 - 0.30 * k * d, 1.15 * k); };
/** The big ones. st.act names the move, u runs 0..1 through the warning, v through the blow, w through getting over it. */
export function poseAct(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, { act, u, v, w } = st, br = sin(t * 2.1), up = sm(0, 0.45, u), back = 1 - sm(0.15, 1, w); r.curl.L = r.curl.R = 0.45; r.jaw = 0.10; r.lookAt = 0; let kf = 14;
  const shake = u > 0.55 && v <= 0 ? sin(t * 46) * 0.018 : 0;
  switch (act) {
    case 'fist': {                                                             // the left fist goes up over the head and stays there; then the shoulder comes first
      const run = v > 0 && w <= 0, h = up * back; r.curl.L = 1; r.curl.R = 0.7; r.jaw = 0.25 * h;
      if (run) { const a = r.gait(dt, st.speed || 4.6, { run: true, lift: 0.12, wide: 0.05, heavy: 1.6 }), c = cos(a); r.rot('hips', 0.26, -c * 0.14 + 0.20); r.rot('spine', 0.46, c * 0.10 + 0.34); r.rot('chest', 0.12, 0.20); r.rot('neck', -0.15); r.rot('head', -0.52, -0.50); r.rot('armL', -2.05, 0, 0.42); r.rot('foreL', -1.75); r.rot('armR', 0.55 - c * 0.2, 0, -0.30); r.rot('foreR', -0.9); return r.end(dt, 20); }
      r.foot('L', 0.17, 0, 0.04 - 0.14 * h); r.foot('R', -0.18, 0, 0.02 + 0.22 * h); r.hip.y -= 0.10 * h * r.h; r.hip.z -= 0.05 * h; r.rot('hips', 0.04, 0.30 * h); r.rot('spine', 0.14 - 0.20 * h, 0.42 * h, -0.08 * h); r.rot('chest', 0.10 - 0.12 * h, 0.18 * h); r.rot('neck', 0.05, -0.25 * h); r.rot('head', -0.06, -0.55 * h);
      r.rot('armL', -2.62 * h, 0, 0.16 * h + 0.06 + shake); r.rot('foreL', -0.30 - 0.62 * h + shake * 2); r.rot('armR', -0.55 * h, 0, -0.18 - 0.25 * h); r.rot('foreR', -0.35 - 0.75 * h); kf = 13; break;
    }
    case 'grab': {                                                             // opens like a door, and shuts
      const o = up * (1 - sm(0, 0.5, v)), g = sm(0, 0.6, v) * back; r.curl.L = r.curl.R = 0.15 + 0.75 * sm(0.6, 1, v); r.jaw = 0.35 * o; r.foot('L', 0.15, 0, 0.08 + 0.30 * g); r.foot('R', -0.16, 0, -0.10 - 0.05 * g, 0.4 * g); r.hip.y -= (0.05 * o + 0.10 * g) * r.h; r.hip.z += (0.16 * g - 0.05 * o) * r.h;
      r.rot('hips', 0.04 + 0.12 * g); r.rot('spine', 0.14 - 0.26 * o + 0.30 * g); r.rot('chest', 0.08 - 0.14 * o + 0.10 * g); r.rot('head', -0.14 - 0.24 * g + 0.06 * o);
      r.rot('armL', -0.55 * o - 1.48 * g, 0, 0.95 * o + shake - 0.05 * g); r.rot('armR', -0.55 * o - 1.48 * g, 0, -0.95 * o - shake + 0.05 * g); r.rot('foreL', -0.70 * o - 0.22 * g - 0.2); r.rot('foreR', -0.70 * o - 0.22 * g - 0.2); kf = v > 0 ? 34 : 13; break;
    }
    case 'carry': {                                                            // one hand on her shoulder at the end of a straight arm, walking her to the door
      let c = 0; if (abs(st.speed) > 0.1) c = cos(r.gait(dt, abs(st.speed), { wide: 0.04, sway: 0.03, heavy: 1.1 })); else r.stand(t, { l: 0.14, r: -0.12 }); r.curl.L = 0.75; r.rot('hips', 0.04, -c * 0.10); r.rot('spine', 0.10, 0.22 + c * 0.06); r.rot('chest', 0.05, 0.12); r.rot('head', -0.02, -0.30); r.rot('armL', -1.42 + br * 0.02, 0, -0.10); r.rot('foreL', -0.12); r.rot('armR', 0.05 + c * 0.2, 0, -0.16); r.rot('foreR', -0.35); kf = 16; break;
    }
    case 'needle': {                                                           // the elbow goes back past the ribs, the finger is the longest thing about him
      const o = up * (1 - sm(0, 0.35, v)), g = sm(0, 0.45, v) * back; r.curl.R = 0.02; r.curl.L = 0.8; r.foot('L', 0.13, 0, 0.12 + 0.34 * g); r.foot('R', -0.15, 0, -0.16 - 0.10 * g, 0.7 * g); r.hip.y -= (0.08 * o + 0.16 * g) * r.h; r.hip.z += (-0.08 * o + 0.22 * g) * r.h;
      r.rot('hips', 0.05 + 0.10 * g, -0.30 * o + 0.42 * g); r.rot('spine', 0.18 + 0.10 * g, -0.48 * o + 0.40 * g); r.rot('chest', 0.06, -0.22 * o + 0.22 * g); r.rot('head', -0.18 - 0.10 * g, 0.70 * o - 0.80 * g);
      r.rot('armR', 0.75 * o - 1.62 * g, 0, -0.32 * o + shake); r.rot('foreR', -1.90 * o - 0.05 * g - 0.2 + shake); r.rot('handR', -0.25 * o); r.rot('armL', -0.95 * o + 0.35 * g, 0, 0.18); r.rot('foreL', -0.65); kf = v > 0 ? 40 : 12; break;
    }
    case 'slam': {                                                             // both fists meet above the head and the floor pays for it
      const o = up * (1 - sm(0, 0.4, v)), g = sm(0, 0.45, v) * back; r.curl.L = r.curl.R = 0.95; r.jaw = 0.45 * o; r.foot('L', 0.19, 0, 0.12 + 0.12 * g); r.foot('R', -0.19, 0, -0.10); r.hip.y -= (0.02 + 0.26 * g) * r.h; r.hip.z -= 0.10 * g; r.rot('hips', 0.02 - 0.08 * o + 0.42 * g); r.rot('spine', 0.12 - 0.34 * o + 0.60 * g); r.rot('chest', 0.05 - 0.18 * o + 0.20 * g); r.rot('neck', 0.05 - 0.2 * g); r.rot('head', -0.05 + 0.10 * o - 0.50 * g);
      r.rot('armL', -2.75 * o - 1.05 * g, 0, 0.10 * o - 0.12 * g + shake); r.rot('armR', -2.75 * o - 1.05 * g, 0, -0.10 * o + 0.12 * g - shake); r.rot('foreL', -0.95 * o - 0.15 * g - 0.15); r.rot('foreR', -0.95 * o - 0.15 * g - 0.15); kf = v > 0 ? 44 : 11; break;
    }
    case 'drag': {                                                             // the long arm trails behind him, scraping, and comes round at knee height
      const o = up * (1 - sm(0, 0.5, v)), g = sm(0, 0.6, v) * back; r.curl.R = 0.25; r.foot('L', 0.17, 0, 0.16 + 0.12 * g); r.foot('R', -0.18, 0, -0.16, 0.4 * g); r.hip.y -= (0.14 * o + 0.18 * g) * r.h; r.rot('hips', 0.22, -0.55 * o + 0.62 * g); r.rot('spine', 0.42 * max(o, g) + 0.1, -0.55 * o + 0.60 * g, -0.16 * o); r.rot('chest', 0.12, -0.30 * o + 0.30 * g); r.rot('head', -0.50 * max(o, g), 0.95 * o - 0.85 * g);
      r.rot('armR', key(v, 0, 0.35 * o, 0.5, -0.55, 1, -0.75 * back), 0, key(v, 0, -0.95 * o, 0.4, -0.75, 1, 0.55 * back)); r.rot('foreR', -0.12); r.rot('armL', -0.4 * o + 0.4 * g, 0, 0.45); r.rot('foreL', -0.8); kf = v > 0 ? 36 : 12; break;
    }
    case 'plough': {                                                           // everything from the hip up turns into a shovel
      const g = v > 0 && w <= 0; if (g) { const a = r.gait(dt, st.speed || 5, { run: true, lift: 0.10, wide: 0.07, heavy: 1.8 }); r.rot('hips', 0.40, -cos(a) * 0.10); r.rot('spine', 0.62, cos(a) * 0.08); r.rot('head', -0.80); r.rot('armL', -1.15, 0, 0.55); r.rot('armR', -1.15, 0, -0.55); r.rot('foreL', -0.6); r.rot('foreR', -0.6); return r.end(dt, 22); }
      const h = up * back; r.foot('L', 0.19, 0, 0.18); r.foot('R', -0.19, 0, -0.20, 0.5 * h); r.hip.y -= 0.22 * h * r.h; r.rot('hips', 0.30 * h); r.rot('spine', 0.50 * h, sin(t * 9) * 0.05 * h); r.rot('head', -0.62 * h); r.rot('armL', 0.45 * h, 0, 0.55 * h); r.rot('armR', 0.45 * h, 0, -0.55 * h); r.rot('foreL', -0.7); r.rot('foreR', -0.7); break;
    }
    case 'kneel': {                                                            // one knee, one fist on the floor, the breath goes through all of him
      const k = sm(0, 0.10, u) * (1 - sm(0.86, 1, u)); knee(r, k); r.curl.R = 0.9; r.jaw = 0.2 + br * 0.08; r.rot('hips', 0.20 * k); r.rot('spine', 0.14 + 0.36 * k + br * 0.03, 0.10 * k); r.rot('chest', 0.10 + br * 0.03); r.rot('neck', 0.22 * k); r.rot('head', 0.34 * k + br * 0.02); r.rot('armR', -0.62 * k, 0, -0.10); r.rot('foreR', -0.15); r.rot('armL', -0.75 * k, 0, 0.20); r.rot('foreL', -1.05 * k); kf = u < 0.2 ? 20 : 9; break;
    }
    case 'shock': {                                                            // it holds him upright
      const j = () => (Math.random() - 0.5) * 0.30, q = max(0, sin(t * 7.3)) ** 2; r.hip.x += (Math.random() - 0.5) * 0.04; r.foot('L', 0.19, 0, 0.10); r.foot('R', -0.19, 0, -0.10); r.hip.y -= 0.10 * r.h; r.jaw = 0.5; r.curl.L = r.curl.R = 1; r.rot('spine', -0.20 - 0.22 * q + j(), j()); r.rot('chest', -0.12 - 0.10 * q); r.rot('head', -0.36 - 0.25 * q + j(), j(), j()); r.rot('armL', 0.15 + j(), 0, 0.75 - 0.25 * q + j()); r.rot('armR', 0.15 + j(), 0, -0.75 + 0.25 * q + j()); r.rot('foreL', -1.15 - 0.45 * q + j()); r.rot('foreR', -1.15 - 0.45 * q + j()); kf = 46; break;
    }
    case 'fit': {                                                              // both hands at the throat, folding over what is growing there
      const k = sm(0, 0.12, u) * (1 - sm(0.9, 1, u)), j = sin(t * 21) * 0.05 * k; r.foot('L', 0.17, 0, 0.12); r.foot('R', -0.17, 0, -0.10); r.hip.y -= 0.16 * k * r.h; r.jaw = 0.4 * k; r.curl.L = r.curl.R = 0.7; r.rot('hips', 0.16 * k); r.rot('spine', 0.14 + 0.46 * k + j, j * 2); r.rot('chest', 0.16 * k); r.rot('head', 0.30 * k + j, sin(t * 7) * 0.35 * k, j * 2); r.rot('armL', -1.15 * k, 0, -0.10 * k); r.rot('armR', -1.15 * k, 0, 0.10 * k); r.rot('foreL', -2.15 * k); r.rot('foreR', -2.15 * k); kf = 16; break;
    }
    case 'frozen': { r.foot('L', 0.17, 0, 0.12); r.foot('R', -0.17, 0, -0.12); r.hip.y -= 0.08; r.rot('spine', 0.35, 0.15); r.rot('head', 0.1, 0.2); r.rot('armL', -0.95, 0, 0.35); r.rot('armR', -0.75, 0, -0.4); r.rot('foreL', -0.9); r.rot('foreR', -1.1); kf = 8; break; }
    case 'roll': {                                                             // over one shoulder and up again
      const k = sm(0, 0.2, u) * (1 - sm(0.75, 1, u)); r.free = true; r.rot('hips', min(1, u) * 2 * PI); r.hip.set(0, -0.48 * k * r.h, 0); r.rot('spine', 0.7 * k); r.rot('chest', 0.35 * k); r.rot('neck', 0.3 * k); r.rot('head', 0.4 * k); for (const [q, m] of [['L', 1], ['R', -1]]) { r.rot('arm' + q, -1.1 * k, 0, m * 0.2); r.rot('fore' + q, -1.6 * k); r.rot('thigh' + q, -1.9 * k - 0.1); r.rot('shin' + q, 2.1 * k + 0.1); } kf = 40; break;
    }
    case 'brace': {                                                            // holds the gate up on both hands
      r.stand(t, { l: 0.16, r: -0.16, k: 0.3 }); r.hip.y -= 0.10 * r.h; r.rot('spine', 0.10 + sin(t * 13) * 0.01); r.rot('head', 0.05, br * 0.05); r.rot('armL', -2.95, 0, 0.22); r.rot('armR', -2.95, 0, -0.22); r.rot('foreL', -0.35); r.rot('foreR', -0.35); r.curl.L = r.curl.R = 0.2; break;
    }
  }
  r.end(dt, kf);
}
