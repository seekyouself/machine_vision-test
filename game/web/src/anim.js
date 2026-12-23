// Procedural animation: every frame a pose function sets target rotations, the rig eases towards them.
import * as THREE from 'three';

const e = new THREE.Euler(), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), q3 = new THREE.Quaternion();
const v0 = new THREE.Vector3(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), v3 = new THREE.Vector3(), v4 = new THREE.Vector3(), v5 = new THREE.Vector3();
const sin = Math.sin, cos = Math.cos, max = Math.max, min = Math.min, abs = Math.abs;

export class Rig {
  constructor(char) {
    Object.assign(this, char);
    this.names = Object.keys(this.b);
    this.target = Object.fromEntries(this.names.map((n) => [n, new THREE.Quaternion()]));
    this.hip = new THREE.Vector3(); this.hipNow = new THREE.Vector3();
    this.ik = []; this.curl = { L: 0, R: 0 }; this.lk = 0; this.h = (this.b.hips.userData.rest?.y ?? 0.95) / 0.95; this.w = Math.abs(this.b.thighL?.userData.rest.x ?? 0.098) / 0.098; this.ft = Object.fromEntries(['L', 'R'].map((s) => [s, { on: false, w: 0, p: 0, pw: 0, now: new THREE.Vector3(s === 'L' ? 0.1 : -0.1, 0.085, 0), want: new THREE.Vector3() }])); this.phase = Math.random(); this.time = Math.random() * 50; this.seed = Math.random() * 100;
  }
  begin() { for (const n of this.names) this.target[n].identity(); this.hip.set(0, 0, 0); this.ik.length = 0; this.ft.L.on = this.ft.R.on = false; this.curl.L = this.curl.R = 0.12; this.spread = 0; this.jaw = 0; this.lookAt = 0; }
  /** Things that follow from the main pose: shoulder girdle, fingers, jaw, a tail of hair. */
  follow(dt) {
    const b = this.b; if (!b.clavL) return;
    for (const [s, m] of [['L', 1], ['R', -1]]) {
      const ik = this.ik.find((q) => q[0] === s); let up, fw;
      if (ik) { up = (ik[2] / this.h - 1.05) * 0.55; fw = ik[3] * 0.55; } else { v0.set(0, -1, 0).applyQuaternion(this.target['arm' + s]); up = max(0, v0.y + 0.55) * 0.42; fw = v0.z * 0.22; }
      this.rot('clav' + s, 0, -m * min(0.32, max(-0.18, fw)), m * min(0.42, max(-0.06, up)));
      const c = this.curl[s], j = sin(this.time * 1.7 + (m > 0 ? 0 : 2) + this.seed) * 0.03; this.rot('fing' + s, this.spread * 0.2, 0, -m * (c * 1.15 + j)); this.rot('tip' + s, 0, 0, -m * (c * 1.25 + j)); this.rot('thum' + s, c * 0.25, -m * c * 0.75, -m * c * 0.10);
    }
    this.rot('jaw', this.jaw);
    if (b.tail) {                                                                // a damped pendulum driven by the way the head moves
      const T = (this.sway ??= { x: 0, z: 0, vx: 0, vz: 0, p: new THREE.Vector3(), v: new THREE.Vector3(), s: 0 }), p = b.head.getWorldPosition(v0), k = min(dt, 0.05); if (!T.s || T.p.distanceTo(p) > 0.6) { T.p.copy(p); T.v.set(0, 0, 0); T.s = 1; }
      const v = v1.copy(p).sub(T.p).divideScalar(max(k, 1e-3)); b.head.getWorldQuaternion(q0).invert(); const g = v2.set(0, -1, 0).applyQuaternion(q0); T.v.lerp(v, 0.5); const a = v3.copy(T.v).applyQuaternion(q0); T.p.copy(p);
      const wx = Math.atan2(-g.z, -g.y) * 0.8 + max(-0.7, min(0.9, a.z * 0.22 + a.y * 0.16)), wz = Math.atan2(g.x, -g.y) * 0.8 - max(-0.6, min(0.6, a.x * 0.25)); for (let i = 0; i < 2; i++) { const h = k / 2; T.vx += ((wx - T.x) * 95 - T.vx * 7.5) * h; T.vz += ((wz - T.z) * 95 - T.vz * 7.5) * h; T.x += T.vx * h; T.z += T.vz * h; }
      T.x = max(-0.25, min(1.3, T.x)); b.tail.quaternion.setFromEuler(e.set(T.x, 0, T.z)); this.target.tail.copy(b.tail.quaternion);
    }
  }
  rot(n, x = 0, y = 0, z = 0) { if (this.target[n]) this.target[n].setFromEuler(e.set(x, y, z, 'YXZ')); }
  /** Reach for a model-space point; `hand` optionally fixes the hand orientation (model space euler). */
  reach(side, x, y, z, pole = [0.3, -1, -0.4], hand = null) { this.ik.push([side, x, y, z, pole, hand]); }
  end(dt, k = 14, hipK = k, legK = 32) {
    this.lk += ((this.lookAt ?? 0) - this.lk) * (1 - Math.exp(-dt * 4)); if (abs(this.lk) > 0.01 && this.b.neck) { this.target.head.premultiply(q0.setFromAxisAngle(v0.set(0, 1, 0), this.lk * 0.62)); this.target.neck.premultiply(q0.setFromAxisAngle(v0, this.lk * 0.28)); if (this.target.chest) this.target.chest.premultiply(q0.setFromAxisAngle(v0, this.lk * 0.10)); }
    this.follow(dt);
    const s = 1 - Math.exp(-dt * k), h = 1 - Math.exp(-dt * hipK);
    const solved = new Set(this.ik.flatMap(([s]) => ['arm' + s, 'fore' + s, 'hand' + s])); for (const s of ['L', 'R']) if (this.ft[s].on) for (const n of ['thigh', 'shin', 'foot']) solved.add(n + s); else this.ft[s].w = 0;
    for (const n of this.names) if (!solved.has(n)) this.b[n].quaternion.slerp(this.target[n], n === 'hips' ? h : s);
    this.hipNow.lerp(this.hip, h);
    this.b.hips.position.copy(this.b.hips.userData.rest).add(this.hipNow);
    if (this.ft.L.on) { const kf = 1 - Math.exp(-dt * legK); this.solveLeg('L', 1, kf); this.solveLeg('R', -1, kf); }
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
  /** Put an ankle at a model-space point (metres on a 1.0 body); pitch > 0 lifts the heel. The leg is solved after the pelvis has moved, so feet stay planted. */
  foot(s, x, y, z, pitch = 0) { const f = this.ft[s]; f.on = true; f.want.set(x * this.w, y + 0.085, z).multiplyScalar(this.h); f.pw = pitch; }
  /** Walk or run cycle. The planted foot moves back at exactly the ground speed. o: {run, back, limp, lift, wide}. Returns the phase angle of the left leg. */
  gait(dt, speed, o = {}) {
    const run = o.run, stride = max(0.30, (run ? 2.10 : 1.32) * Math.sqrt(speed / (run ? 3.15 : 1.4)) * this.h * (o.short ?? 1)), D = run ? 0.38 : 0.62, S = stride * D / this.h;
    this.phase = (this.phase + dt * speed / stride * (o.back ? -1 : 1) + 1) % 1;
    for (const [s, m, k] of [['L', 1, 0], ['R', -1, 0.5]]) {
      const c = (this.phase + k) % 1, drag = s === 'R' ? o.limp ?? 0 : 0, front = S * (run ? 0.38 : 0.42); let y = 0, z, pit;
      if (c < D) { const v = c / D, roll = sm(0.55, 1, v) * (1 - drag * 0.6); z = front - S * v + roll * (run ? 0.16 : 0.12); y = roll * (run ? 0.14 : 0.10); pit = roll * 0.85 - (1 - sm(0, 0.18, v)) * 0.28 * (1 - drag); }
      else { const u = (c - D) / (1 - D), e = u * u * (3 - 2 * u), z0 = front - S + (run ? 0.16 : 0.12) * (1 - drag * 0.6); z = z0 + (front - z0) * e; y = (o.lift ?? (run ? 0.30 : 0.075)) * sin(Math.PI * Math.pow(u, 0.75)) * (1 - drag * 0.85) + (run ? 0.14 : 0.10) * (1 - e) * (1 - drag * 0.6); pit = (0.85 + (run ? 0.6 : 0)) * (1 - sm(0, 0.75, u)) - 0.28 * sm(0.6, 1, u) * (1 - drag) + drag * 0.45 * sin(Math.PI * u); }
      this.foot(s, (0.075 + (o.wide ?? 0)) * m, y, z, pit);
    }
    const a = this.phase * 2 * Math.PI; this.hip.y -= (run ? 0.055 + 0.035 * cos(2 * a - 2.3) : 0.040 + 0.020 * cos(2 * a)) * this.h + (o.limp ?? 0) * 0.03 * (1 + sin(a + Math.PI)) * 0.5; this.hip.x += (run ? 0.012 : 0.022 + (o.sway ?? 0)) * sin(a) * this.h; return a;
  }
  /** Stand with the weight drifting from leg to leg; the feet do not move. */
  stand(t, o = {}) { const k = o.k ?? 1; this.hip.x += sin(t * 0.55 + this.seed) * 0.020 * k; this.hip.y -= 0.012 + abs(sin(t * 0.55 + this.seed)) * 0.006; this.foot('L', 0.095, 0, o.l ?? 0.05); this.foot('R', -0.10, 0, o.r ?? -0.05); }
  solveLeg(s, m, kf) {
    const f = this.ft[s], th = this.b['thigh' + s], sh = this.b['shin' + s], ft = this.b['foot' + s]; f.now.lerp(f.want, kf); f.p += (f.pw - f.p) * kf; f.w = min(1, f.w + kf * 0.45);
    const hq = this.b.hips.quaternion, H = v0.copy(th.userData.rest).applyQuaternion(hq).add(this.b.hips.position), A = sh.userData.rest, B = ft.userData.rest, L1 = A.length(), L2 = B.length(), t = v1.copy(f.now).sub(H), d = min(t.length(), (L1 + L2) * 0.9985), dir = t.normalize(), a = (L1 * L1 - L2 * L2 + d * d) / (2 * d), hg = Math.sqrt(max(0, L1 * L1 - a * a));
    const pole = v2.set(m * 0.16, 0, 1); pole.addScaledVector(dir, -pole.dot(dir)).normalize(); const knee = v3.copy(dir).multiplyScalar(a).addScaledVector(pole, hg);
    q0.setFromUnitVectors(v4.copy(A).normalize(), v5.copy(knee).normalize()); q1.setFromUnitVectors(v4.copy(B).normalize(), v5.copy(dir).multiplyScalar(d).sub(knee).normalize());
    th.quaternion.slerp(q2.copy(hq).invert().multiply(q0), f.w); sh.quaternion.slerp(q2.copy(q0).invert().multiply(q1), f.w); ft.quaternion.slerp(q2.copy(q1).invert().multiply(q3.setFromEuler(e.set(f.p, m * 0.14, 0, 'YXZ'))), f.w);
    const toe = this.b['toe' + s]; if (toe) { q3.setFromEuler(e.set(-min(0.75, max(0, f.p) * 0.85), 0, 0)); toe.quaternion.slerp(q3, f.w); this.target['toe' + s].copy(toe.quaternion); }
  }
}
const sm = (a, b, x) => { const t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// ---------------------------------------------------------------- player
/** st: {move, speed, turn, aim, pitch, weapon, recoil, reload, slash, hurt, grabbed, dead, pickup, danger} */
export function posePlayer(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, br = sin(t * 1.7), danger = st.danger, long = st.weapon === 'shotgun', run = st.move === 'run';
  if (st.dead) {                                                               // the knees go first, then she pitches forward
    const kn = sm(0, 0.45, st.dead), f = Math.pow(min(1, max(0, st.dead - 0.35) / 0.55), 2), b = st.dead > 0.9 ? Math.exp(-(st.dead - 0.9) * 9) * 0.10 * abs(sin((st.dead - 0.9) * 14)) : 0;
    r.rot('hips', 0.25 * kn + 1.18 * f - b, 0.3 * f, 0.10 * f); r.hip.set(0, -0.40 * kn - 0.41 * f, 0.05 * kn + 0.30 * f); r.rot('thighL', -0.95 * kn + 1.0 * f); r.rot('shinL', 1.75 * kn - 1.55 * f); r.rot('thighR', -0.55 * kn + 0.55 * f); r.rot('shinR', 1.75 * kn - 1.0 * f); r.rot('footL', 0.7 * f); r.rot('footR', 0.7 * f);
    r.rot('spine', 0.35 * kn - 0.3 * f, 0, 0); r.rot('armL', -0.4 * kn - 1.9 * f, 0, 0.5 * f); r.rot('armR', -0.6 * kn, 0, -0.45 * f); r.rot('foreL', -0.6); r.rot('foreR', -0.4); r.rot('head', 0.35 * kn - 0.5 * f, 0.75 * f, 0);
    return r.end(dt, 13);
  }
  let a = 0, sw = 0, co = 0;
  if (st.move) { a = r.gait(dt, st.speed, { run, back: st.move === 'back', limp: danger * (run ? 0.6 : 0.9) }); sw = sin(a); co = cos(a); }
  else if (st.turn) { r.phase = (r.phase + dt * 1.5) % 1; for (const [s, m, k] of [['L', 1, 0], ['R', -1, 0.5]]) { const c = (r.phase + k) % 1; r.foot(s, 0.09 * m, c < 0.5 ? 0.06 * sin(c * 2 * Math.PI) : 0, 0.05 * m, c < 0.5 ? 0.35 * sin(c * 2 * Math.PI) : 0); } r.hip.y -= 0.03; }
  else r.stand(t, { l: 0.07, r: -0.05, k: 1 + danger });
  const mv = st.move ? 1 : 0, drift = sin(t * 0.55 + r.seed); r.curl.L = run ? 0.75 : 0.16; r.curl.R = st.weapon ? 0.80 : run ? 0.75 : 0.18; r.jaw = run ? 0.05 + 0.03 * sin(t * 7) : danger * (0.05 + 0.025 * sin(t * 3)); r.lookAt = st.aim ? 0 : st.look ?? 0;
  r.rot('hips', run ? 0.16 : 0.02 * mv, -co * (run ? 0.16 : 0.11) * mv, -sw * 0.045 * mv + (1 - mv) * drift * 0.030);
  r.rot('spine', (run ? 0.16 : 0.03) + danger * 0.24 + br * 0.008, co * (run ? 0.18 : 0.10) * mv, danger * 0.10 + sw * 0.03 * mv - (1 - mv) * drift * 0.035);
  r.rot('chest', (run ? 0.08 : 0.01) + br * 0.014 * (1 + danger * 1.6), co * (run ? 0.18 : 0.09) * mv, 0);
  r.rot('neck', -danger * 0.10 - (run ? 0.10 : 0), 0, 0); r.rot('head', run ? -0.16 : -0.02 - danger * 0.06 + cos(2 * a) * 0.012 * mv, -co * 0.07 * mv + (1 - mv) * (sin(t * 0.4) * 0.16 + sin(t * 0.23 + 2) * 0.14), 0);
  if (st.pickup) {
    const k = sin(min(1, st.pickup) * Math.PI);
    r.rot('hips', 0.42 * k); r.hip.y -= 0.40 * k; r.hip.z -= 0.06 * k; r.foot('L', 0.10, 0, 0.16 * k, 0); r.foot('R', -0.10, 0.07 * k, -0.20 * k, 0.9 * k); r.rot('spine', 0.55 * k); r.rot('head', -0.15 * k);
    r.rot('armR', -1.2 * k, 0, -0.1); r.rot('armL', -0.3 * k, 0, 0.2);
    return r.end(dt, 16);
  }
  if (st.grabbed) {
    r.jaw = 0.22; r.curl.L = r.curl.R = 0.65; r.lookAt = 0;
    r.rot('spine', -0.28 + sin(t * 17) * 0.06, sin(t * 13) * 0.16, 0); r.rot('head', -0.35, sin(t * 11) * 0.3, 0); r.rot('hips', -0.10); r.foot('L', 0.11, 0, 0.10); r.foot('R', -0.11, 0.02, -0.26 + sin(t * 9) * 0.02, 0.35); r.hip.y -= 0.05;
    r.reach('L', 0.16, 1.38 + sin(t * 15) * 0.05, 0.36, [1, -0.6, 0], [-1.9, 0, 0]); r.reach('R', -0.16, 1.36 + cos(t * 14) * 0.05, 0.36, [1, -0.6, 0], [-1.9, 0, 0]);
    return r.end(dt, 16);
  }
  if (st.hurt > 0) { r.jaw = 0.20 * st.hurt; r.curl.L = 0.4; r.lookAt = 0; r.foot('L', 0.11, 0, 0.12); r.foot('R', -0.12, 0, -0.22, 0.2); r.hip.set(0, -0.07 * st.hurt, -0.07 * st.hurt); r.rot('hips', -0.12 * st.hurt, 0.2 * st.hurt, 0); r.rot('spine', 0.55 * st.hurt, 0.4 * st.hurt, 0); r.rot('head', 0.25 * st.hurt, -0.4 * st.hurt, 0); r.reach('L', 0.10, 1.12, 0.20); return r.end(dt, 18); }

  const knife = st.weapon === 'knife';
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
  if (st.aim) {
    const pit = st.pitch * 0.55, rc = st.recoil, tw = long ? -0.45 : -0.10;
    r.hip.set(sin(t * 0.8) * 0.006, -0.045 + br * 0.002, -0.02 * rc); r.foot('L', 0.12, 0, 0.17); r.foot('R', -0.12, 0, -0.17, 0.05); r.rot('hips', 0.03, tw * 0.5, 0);
    r.rot('spine', 0.05 - pit * 0.4 - rc * 0.10 + br * 0.006, tw * 0.3 + sin(t * 0.9) * 0.012, 0); r.rot('chest', -pit * 0.3 - rc * 0.08, tw * 0.2, 0); r.rot('head', -pit * 0.35 + 0.04, -tw * 0.9, long ? -0.12 : 0);
    if (st.reload > 0) {
      const k = sin(st.reload * Math.PI);
      if (long) { r.reach('R', -0.15, 1.16, 0.20, [0.8, -1, -0.4], [-1.25, 0.1, 0]); r.reach('L', 0.02 - 0.05 * k, 1.12 - 0.10 * abs(sin(st.reload * 16)), 0.38, [1, -1, 0], [-1.2, 0, 0.5]); }
      else { r.reach('R', -0.09, 1.24, 0.30, [0.9, -1, -0.2], [-1.9, 0.2, 0]); r.reach('L', 0.02 + 0.12 * k, 1.17 - 0.24 * k, 0.28 - 0.14 * k, [1, -1, 0], [-1.3, -0.3, 0]); }
      return r.end(dt, 14);
    }
    const hand = [-H + -pit - rc * 0.55, 0, 0.28];
    if (long) {
      const y = 1.30 + st.pitch * 0.10, z = 0.20 - rc * 0.09, f = 0.34;
      r.reach('R', -0.12, y, z, [1, -0.7, -0.4], hand); r.reach('L', -0.070, y + sin(pit) * f - 0.022, z + cos(pit) * f, [0.8, -1, 0], [-H - pit, 0.95, -0.35]);
    } else {
      const L = 0.46 - rc * 0.07, y = 1.40 + sin(pit) * L + rc * 0.05, z = cos(pit) * L;
      r.reach('R', -0.045, y, z, [0.9, -1, -0.1], hand); r.reach('L', 0.012, y - 0.030, z - 0.004, [0.9, -1, -0.1], [-H - pit + 0.10, 0.30, -0.62]);
    }
    return r.end(dt, rc > 0.2 ? 40 : 16);
  }
  // relaxed arms: the forearm trails the upper arm
  const lag = cos(a - 0.55);
  if (long) { r.reach('R', -0.16, 0.98 + sw * 0.015, 0.16 + co * 0.02 * mv, [1, -0.3, -0.8], [-1.05, 0.95, 0]); r.reach('L', 0.15, 1.16 + sw * 0.02, 0.29 + co * 0.02 * mv, [1, -1, -0.3], [-1.3, 0, 0.6]); }
  else {
    const A = run ? 0.70 : 0.36; r.rot('armL', mv ? co * A + (run ? 0.12 : 0) : 0.05, 0, run ? 0.02 : -0.19); r.rot('foreL', run ? -1.45 + lag * 0.25 : -0.24 - mv * (0.18 - lag * 0.16)); r.rot('handL', -0.05, 0, 0.05);
    r.rot('armR', mv ? -co * A * 0.9 + (run ? 0.12 : 0) : 0.07, 0, run ? -0.02 : 0.19); r.rot('foreR', run ? -1.45 - lag * 0.25 : -0.30 - (st.weapon ? 0.12 : 0) - mv * (0.16 + lag * 0.14)); r.rot('handR', -0.08);
    if (danger > 0.5 && !run) r.reach('L', 0.06, 1.10 + br * 0.008, 0.17, [1, -0.5, -0.4]);
  }
  r.end(dt, run ? 18 : 13);
}
const H = Math.PI / 2;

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
