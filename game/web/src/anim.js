// Procedural animation: every frame a pose function sets target rotations, the rig eases towards them.
import * as THREE from 'three';

const e = new THREE.Euler(), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion();
const v0 = new THREE.Vector3(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), v3 = new THREE.Vector3(), v4 = new THREE.Vector3();
const sin = Math.sin, cos = Math.cos, max = Math.max, min = Math.min, abs = Math.abs;

export class Rig {
  constructor(char) {
    Object.assign(this, char);
    this.names = Object.keys(this.b);
    this.target = Object.fromEntries(this.names.map((n) => [n, new THREE.Quaternion()]));
    this.hip = new THREE.Vector3(); this.hipNow = new THREE.Vector3();
    this.ik = []; this.phase = Math.random() * 6; this.time = Math.random() * 50; this.seed = Math.random() * 100;
  }
  begin() { for (const n of this.names) this.target[n].identity(); this.hip.set(0, 0, 0); this.ik.length = 0; }
  rot(n, x = 0, y = 0, z = 0) { if (this.target[n]) this.target[n].setFromEuler(e.set(x, y, z, 'YXZ')); }
  /** Reach for a model-space point; `hand` optionally fixes the hand orientation (model space euler). */
  reach(side, x, y, z, pole = [0.3, -1, -0.4], hand = null) { this.ik.push([side, x, y, z, pole, hand]); }
  end(dt, k = 14, hipK = k) {
    const s = 1 - Math.exp(-dt * k), h = 1 - Math.exp(-dt * hipK);
    const solved = new Set(this.ik.flatMap(([s]) => ['arm' + s, 'fore' + s, 'hand' + s]));
    for (const n of this.names) if (!solved.has(n)) this.b[n].quaternion.slerp(this.target[n], n === 'hips' ? h : s);
    this.hipNow.lerp(this.hip, h);
    this.b.hips.position.copy(this.b.hips.userData.rest).add(this.hipNow);
    if (this.ik.length) {
      this.root.updateMatrixWorld(true);
      for (const [side, x, y, z, pole, hand] of this.ik) this.solve(side, x, y, z, pole, hand, s);
    }
  }
  solve(side, x, y, z, pole, hand, s) {
    const up = this.b['arm' + side], lo = this.b['fore' + side], ha = this.b['hand' + side], par = up.parent;
    if (!lo) return;
    const t = par.worldToLocal(this.root.localToWorld(v0.set(x, y, z))).sub(up.position);
    par.getWorldQuaternion(q0).invert().multiply(this.root.getWorldQuaternion(q1));           // model -> parent rotation
    const pl = v1.set(pole[0] * (side === 'L' ? 1 : -1), pole[1], pole[2]).applyQuaternion(q0);
    const A = lo.userData.rest, Bv = ha.userData.rest, L1 = A.length(), L2 = Bv.length();
    const d = min(t.length(), (L1 + L2) * 0.995), dir = v2.copy(t).normalize();
    const a = (L1 * L1 - L2 * L2 + d * d) / (2 * d), hgt = Math.sqrt(max(0, L1 * L1 - a * a));
    pl.addScaledVector(dir, -pl.dot(dir)).normalize();
    const elbow = v3.copy(dir).multiplyScalar(a).addScaledVector(pl, hgt);
    const qu = q1.setFromUnitVectors(v4.copy(A).normalize(), elbow.clone().normalize()).clone();
    const ql = q2.setFromUnitVectors(v4.copy(Bv).normalize(), dir.multiplyScalar(d).sub(elbow).normalize()).clone();
    up.quaternion.slerp(qu, s);
    lo.quaternion.slerp(qu.clone().invert().multiply(ql), s);
    if (hand) ha.quaternion.slerp(ql.clone().invert().multiply(q0).multiply(q1.setFromEuler(e.set(...hand, 'YXZ'))), s);
    else ha.quaternion.slerp(q1.identity(), s);
  }
  /** Shared leg cycle. dir -1 walks backwards, limp 0..1 drags the right leg. */
  legs(speed, stride, lift, dir = 1, limp = 0) {
    const p = this.phase;
    for (const [s, o] of [['L', 0], ['R', Math.PI]]) {
      const k = s === 'R' ? 1 - 0.55 * limp : 1, sw = sin(p + o), up = max(0, cos(p + o) * dir);
      this.rot('thigh' + s, -sw * stride * k - up * lift * 0.35 * k + 0.04, 0, 0);
      this.rot('shin' + s, 0.08 + up * lift * k + (s === 'R' ? limp * 0.12 : 0), 0, 0);
      this.rot('foot' + s, sw * stride * 0.35 * k - up * 0.2, 0, 0);
    }
    this.hip.y -= stride * 0.055 * (1 - cos(2 * p)) * 0.5 + 0.01;
  }
}

// ---------------------------------------------------------------- player
/** st: {move, speed, turn, aim, pitch, weapon, recoil, reload, slash, hurt, grabbed, dead, pickup, danger} */
export function posePlayer(r, dt, st) {
  r.begin(); r.time += dt; r.phase += dt * st.speed * (st.move === 'run' ? 3.05 : 4.4) * (st.move === 'back' ? -1 : 1) + (st.move ? 0 : dt * abs(st.turn) * 6);
  const t = r.time, br = sin(t * 1.7), p = r.phase, danger = st.danger, long = st.weapon === 'shotgun';
  if (st.dead) {
    const fall = min(1, st.dead * 1.4);
    r.rot('hips', 1.45 * fall, 0.3 * fall, 0); r.hip.set(0, -0.80 * fall, 0.25 * fall);
    r.rot('armL', -2.4 * fall, 0, 0.5); r.rot('armR', -0.6, 0, -0.4 * fall); r.rot('foreL', -0.6); r.rot('head', -0.2, 0.7 * fall, 0); r.rot('thighL', 0.1); r.rot('shinR', 0.7 * fall);
    return r.end(dt, 6);
  }
  if (st.move) {
    if (st.move === 'run') r.legs(st.speed, 0.78, 1.35, 1, danger * 0.6); else r.legs(st.speed, st.move === 'back' ? 0.34 : 0.44, 0.75, st.move === 'back' ? -1 : 1, danger);
  } else if (st.turn) r.legs(1, 0.13, 0.5, 1);
  else { r.rot('thighL', -0.05, 0, 0.03); r.rot('thighR', 0.05, 0, -0.03); r.rot('shinL', 0.07); r.rot('shinR', 0.05); r.rot('footL', -0.02); r.rot('footR', -0.10); }
  const run = st.move === 'run', sway = st.move ? sin(p) : 0;
  r.rot('hips', run ? 0.10 : 0, -sway * 0.10, 0);
  r.rot('spine', (run ? 0.12 : 0.02) + danger * 0.22 + br * 0.008, sway * 0.08, danger * 0.10);
  r.rot('chest', (run ? 0.06 : 0) + br * 0.012, sway * 0.10, 0);
  r.rot('neck', -danger * 0.08, 0, 0); r.rot('head', run ? -0.12 : -0.02 - danger * 0.05, -sway * 0.06 + (st.move ? 0 : sin(t * 0.4) * 0.12), 0);
  if (st.pickup) {
    const k = sin(min(1, st.pickup) * Math.PI);
    r.rot('hips', 0.55 * k); r.hip.y -= 0.38 * k; r.rot('thighL', -1.5 * k); r.rot('shinL', 1.75 * k); r.rot('thighR', -0.55 * k); r.rot('shinR', 1.7 * k); r.rot('footL', -0.3 * k); r.rot('spine', 0.5 * k);
    r.rot('armR', -1.2 * k, 0, -0.1); r.rot('armL', -0.3 * k, 0, 0.2);
    return r.end(dt, 16);
  }
  if (st.grabbed) {
    r.rot('spine', -0.28 + sin(t * 17) * 0.06, sin(t * 13) * 0.16, 0); r.rot('head', -0.35, sin(t * 11) * 0.3, 0); r.rot('hips', -0.08); r.rot('thighR', 0.3); r.rot('shinR', 0.3);
    r.reach('L', 0.16, 1.38 + sin(t * 15) * 0.05, 0.36, [1, -0.6, 0], [-1.9, 0, 0]); r.reach('R', -0.16, 1.36 + cos(t * 14) * 0.05, 0.36, [1, -0.6, 0], [-1.9, 0, 0]);
    return r.end(dt, 16);
  }
  if (st.hurt > 0) { r.rot('spine', 0.45 * st.hurt, 0.4 * st.hurt, 0); r.rot('head', 0.25 * st.hurt, -0.4 * st.hurt, 0); r.reach('L', 0.10, 1.12, 0.20); return r.end(dt, 18); }

  const knife = st.weapon === 'knife';
  if (st.aim && knife) {
    const s = st.slash;   // 0..1 through the swing
    r.rot('hips', 0, -0.35, 0); r.rot('thighL', -0.38, 0.1); r.rot('shinL', 0.42); r.rot('thighR', 0.25); r.rot('shinR', 0.35); r.hip.y -= 0.06;
    const a = s > 0 ? min(1, s * 1.5) : 0, sw = s > 0 ? Math.sin(min(1, a) * Math.PI * 0.5) : 0;
    const low = st.pitch < 0, y = low ? 0.75 : st.pitch > 0 ? 1.62 : 1.28;
    r.rot('spine', low ? 0.55 : 0.08, 0.35 - 0.95 * -sw * 0.8 - 0.3, 0); r.rot('chest', 0.05, 0.5 * sw, 0);
    r.reach('R', -0.34 + 0.52 * sw, y + 0.16 * (1 - sw), 0.20 + 0.42 * sin(max(0.15, sw) * 2.4), [1, -0.6, -0.3], [-1.35, 1.1 * sw - 0.4, 0]);
    r.reach('L', 0.17, 1.22, 0.26, [1, -0.8, -0.2], [-1.2, 0, 0.4]);
    return r.end(dt, s > 0 ? 30 : 14);
  }
  if (st.aim) {
    const pit = st.pitch * 0.55, rc = st.recoil, tw = long ? -0.45 : -0.10;
    r.rot('hips', 0, tw * 0.5, 0); r.rot('thighL', -0.24, 0.08); r.rot('shinL', 0.22); r.rot('thighR', 0.18); r.rot('shinR', 0.16); r.rot('footR', -0.2); r.hip.y -= 0.025;
    r.rot('spine', 0.05 - pit * 0.4 - rc * 0.10, tw * 0.3, 0); r.rot('chest', -pit * 0.3 - rc * 0.08, tw * 0.2, 0); r.rot('head', -pit * 0.35 + 0.04, -tw * 0.9, long ? -0.12 : 0);
    if (st.reload > 0) {
      const k = sin(st.reload * Math.PI);
      if (long) { r.reach('R', -0.15, 1.16, 0.20, [0.8, -1, -0.4], [-1.25, 0.1, 0]); r.reach('L', 0.02 - 0.05 * k, 1.12 - 0.10 * abs(sin(st.reload * 16)), 0.38, [1, -1, 0], [-1.2, 0, 0.5]); }
      else { r.reach('R', -0.09, 1.24, 0.30, [0.9, -1, -0.2], [-1.9, 0.2, 0]); r.reach('L', 0.02 + 0.12 * k, 1.17 - 0.24 * k, 0.28 - 0.14 * k, [1, -1, 0], [-1.3, -0.3, 0]); }
      return r.end(dt, 14);
    }
    const hand = [-H + -pit - rc * 0.55, 0, 0];
    if (long) {
      const y = 1.30 + st.pitch * 0.10, z = 0.20 - rc * 0.09, f = 0.34;
      r.reach('R', -0.12, y, z, [1, -0.7, -0.4], hand); r.reach('L', -0.09, y + sin(pit) * f - 0.02, z + cos(pit) * f, [0.8, -1, 0], [-H - pit + 0.2, 0, 0.7]);
    } else {
      const L = 0.46 - rc * 0.07, y = 1.40 + sin(pit) * L + rc * 0.05, z = cos(pit) * L;
      r.reach('R', -0.045, y, z, [0.9, -1, -0.1], hand); r.reach('L', 0.035, y - 0.035, z - 0.015, [0.9, -1, -0.1], [-H - pit, 0.15, 0.6]);
    }
    return r.end(dt, rc > 0.2 ? 40 : 16);
  }
  // relaxed arms
  const sw = run ? 0.85 : 0.38;
  if (long) { r.reach('R', -0.16, 0.98 + sway * 0.015, 0.16, [1, -0.3, -0.8], [-1.05, 0.95, 0]); r.reach('L', 0.15, 1.16 + sway * 0.02, 0.29, [1, -1, -0.3], [-1.3, 0, 0.6]); }
  else {
    r.rot('armR', st.move ? -sin(p) * -sw * 0.8 + (run ? 0.1 : 0) : 0.06, 0, 0.10); r.rot('foreR', run ? -1.35 : -0.30 - (st.weapon ? 0.12 : 0));
    r.rot('armL', st.move ? -sin(p) * sw * 0.8 + (run ? 0.1 : 0) : 0.04, 0, -0.10); r.rot('foreL', run ? -1.35 : -0.25);
    if (danger > 0.5 && !run) r.reach('L', 0.06, 1.10, 0.17, [1, -0.5, -0.4]);
  }
  r.end(dt, 13);
}
const H = Math.PI / 2;

// ---------------------------------------------------------------- humanoid undead
/** st: {mode, speed, t (0..1 through the action), dir} */
export function poseZombie(r, dt, st, kind) {
  r.begin(); r.time += dt; const t = r.time, sd = r.seed;
  const run = kind === 'runner', brute = kind === 'brute', fat = kind === 'bloater';
  r.phase += dt * st.speed * (run ? 3.0 : brute ? 2.9 : 4.6);
  const p = r.phase, n1 = sin(t * 0.9 + sd) * 0.5 + sin(t * 1.7 + sd * 2) * 0.5, n2 = sin(t * 1.3 + sd * 3);
  const m = st.mode, u = st.t ?? 0;
  if (m === 'dead' || m === 'down' || m === 'lying') {
    const f = min(1, u * 2.2), back = st.dir < 0 ? -1 : 1;
    r.rot('hips', back * 1.48 * f, 0.1 * f, 0); r.hip.set(0, -0.80 * f * (fat ? 0.86 : 1), 0.22 * back * f);
    r.rot('armL', back * -0.5 * f + (back > 0 ? -1.8 * f : 0), 0, 0.5 * f); r.rot('armR', 0.2, 0, -0.75 * f); r.rot('foreR', -0.7 * f); r.rot('head', 0.05, 0.6 * f, 0.2 * f);
    r.rot('thighL', -0.25 * f, 0, 0.12); r.rot('shinL', 0.55 * f); r.rot('thighR', 0.08, 0, -0.1);
    if (m === 'down') { r.rot('spine', 0, sin(t * 6) * 0.1, 0); r.rot('foreL', -0.6 + sin(t * 5) * 0.3); }
    return r.end(dt, 9, 7);
  }
  if (m === 'eat') {
    r.rot('hips', 0.75); r.hip.set(0, -0.52, 0); r.rot('thighL', -1.75, 0, 0.25); r.rot('shinL', 2.0); r.rot('thighR', -1.4, 0, -0.25); r.rot('shinR', 2.1); r.rot('footL', -0.3); r.rot('footR', -0.6);
    r.rot('spine', 0.45 + sin(t * 3) * 0.06); r.rot('head', 0.35 + sin(t * 7) * 0.12, sin(t * 2.2) * 0.2); r.rot('armL', -0.95 + sin(t * 4) * 0.12, 0, 0.1); r.rot('armR', -0.95 - sin(t * 4) * 0.12, 0, -0.1); r.rot('foreL', -0.4); r.rot('foreR', -0.4);
    return r.end(dt, 8);
  }
  const moving = st.speed > 0.05, limp = run || brute ? 0 : 0.8;
  if (moving) r.legs(st.speed, run ? 0.74 : brute ? 0.42 : fat ? 0.26 : 0.32, run ? 1.25 : 0.62, 1, limp);
  else { r.rot('thighL', -0.08, 0, 0.05); r.rot('thighR', 0.08, 0, -0.05); r.rot('shinL', 0.16); r.rot('shinR', 0.12); }
  const s = moving ? sin(p) : 0;
  r.rot('hips', run ? 0.22 : 0.04, -s * 0.12, s * (fat ? 0.12 : 0.06) + n1 * 0.03);
  r.rot('spine', (run ? 0.28 : brute ? 0.18 : fat ? -0.05 : 0.16) + n2 * 0.03, s * 0.10 + n1 * 0.06, n1 * 0.07 - s * 0.05);
  r.rot('chest', brute ? 0.16 : 0.06, n1 * 0.07, 0.03); r.rot('neck', 0.05, 0, n1 * 0.12); r.rot('head', run ? -0.40 : -0.10 + n2 * 0.08, n1 * 0.22, 0.16 * sin(sd * 7) + n1 * 0.12);
  const jit = run ? 0.10 : 0.05;
  if (m === 'chase' || m === 'grab') {
    const g = m === 'grab' ? 1 : 0;
    r.rot('armL', (run ? -0.6 : -1.15) - g * 0.35 + n1 * jit * 2 + s * (run ? 0.6 : 0.06), 0, -0.20); r.rot('foreL', run ? -1.2 : -0.45 - g * 0.6 + n2 * jit); r.rot('handL', -0.5);
    r.rot('armR', (run ? -0.6 : -0.90) - g * 0.55 - n2 * jit * 2 - s * (run ? 0.6 : 0.06), 0, 0.20); r.rot('foreR', run ? -1.2 : -0.65 - g * 0.4 + n1 * jit); r.rot('handR', -0.6);
    if (brute) { r.rot('armL', -0.35 - s * 0.35, 0, -0.05); r.rot('foreL', -0.6); r.rot('armR', 0.05 + s * 0.3, 0, 0.0); r.rot('foreR', -0.25); }
    if (g) { r.rot('spine', 0.35 + sin(t * 12) * 0.08); r.rot('head', 0.15 + sin(t * 14) * 0.25, 0.35, 0.3); }
  } else { r.rot('armL', 0.05 + n1 * 0.08 - s * 0.12, 0, 0.04); r.rot('foreL', -0.28 + n2 * 0.08); r.rot('armR', 0.0 - n1 * 0.08 + s * 0.12, 0, -0.04); r.rot('foreR', -0.40); }
  if (m === 'swipe') {
    const w = u < 0.45 ? u / 0.45 : 1, h = u < 0.45 ? 0 : min(1, (u - 0.45) / 0.18);
    r.rot('spine', 0.1 + 0.35 * h, -0.75 * w + 1.5 * h, 0); r.rot('chest', 0.05, -0.35 * w + 0.7 * h, 0);
    r.rot('armR', -0.6 * w - 1.0 * h, 0, -1.5 * w + 1.4 * h); r.rot('foreR', -0.9 * w + 0.7 * h); r.rot('thighL', -0.4 * h - 0.1); r.rot('shinL', 0.35 * h);
    return r.end(dt, h > 0 && u < 0.75 ? 28 : 10);
  }
  if (m === 'vomit') { const w = u < 0.5 ? u / 0.5 : 1 - (u - 0.5) * 2; r.rot('spine', u < 0.5 ? -0.42 * w : 0.45 * w + 0.1); r.rot('head', u < 0.5 ? -0.45 * w : 0.1); r.rot('armL', 0.4, 0, 0.5); r.rot('armR', 0.4, 0, -0.5); return r.end(dt, 14); }
  if (m === 'leap') { r.rot('hips', 0.5); r.rot('spine', 0.3); r.rot('head', -0.6); r.rot('armL', -2.1, 0, -0.1); r.rot('armR', -2.1, 0, 0.1); r.rot('foreL', -0.4); r.rot('foreR', -0.4); r.rot('thighL', -0.9); r.rot('shinL', 1.2); r.rot('thighR', 0.6); r.rot('shinR', 0.5); return r.end(dt, 20); }
  if (m === 'stagger') { const k = sin(min(1, u) * Math.PI); r.rot('spine', -0.45 * k * st.dir, 0.35 * k, 0.15 * k); r.rot('chest', -0.2 * k * st.dir); r.rot('head', -0.45 * k * st.dir, 0.3 * k); r.rot('armL', -0.5 * k, 0, 0.7 * k); r.rot('armR', 0.4 * k, 0, -0.7 * k); r.rot('thighR', 0.35 * k); return r.end(dt, 22); }
  r.end(dt, 9);
}

export function poseCrawler(r, dt, st) {
  r.begin(); r.time += dt; r.phase += dt * st.speed * 7; const p = r.phase, t = r.time, m = st.mode, u = st.t ?? 0;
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
export const poseEnemy = (r, dt, st, kind) => (kind === 'dog' ? poseDog(r, dt, st) : kind === 'crawler' ? poseCrawler(r, dt, st) : poseZombie(r, dt, st, kind));
