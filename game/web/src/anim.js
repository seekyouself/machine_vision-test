// Every frame a pose function sets target rotations, from recorded clips and by hand, and the rig eases towards them.
import * as THREE from 'three';
import { CLIPS, BONES, joint, hips } from './clips.js';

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
  begin() { for (const n of this.names) this.target[n].identity(); this.hip.set(0, 0, 0); this.ik.length = 0; this.ft.L.on = this.ft.R.on = false; this.curl.L = this.curl.R = 0.12; this.spread = 0; this.jaw = 0; this.lookAt = 0; this.rec = null; this.ease = null; }
  /** Take the pose of a recorded clip at t seconds. part: all, legs (pelvis and below) or upper; w blends over what is set already. */
  play(name, t, { w = 1, part = 'all' } = {}) {
    const c = CLIPS[name]; for (let i = 0; i < BONES.length; i++) { const n = BONES[i], T = this.target[n]; if (!T || (part !== 'all' && LOW.test(n) !== (part === 'legs'))) continue; joint(c, i, t, q0); if (w >= 1) T.copy(q0); else T.slerp(q0, w); }
    if (part !== 'upper') { hips(c, t, v0).multiplyScalar(this.h); if (w >= 1) this.hip.copy(v0); else this.hip.lerp(v0, w); this.ft.L.on = this.ft.R.on = false; this.rec = name; } this.recUp = part !== 'legs';
  }
  /** Walk on the spot at exactly the ground speed: cycle a with w of cycle b in the legs and up of it above the belt (two clips whose feet land together). Returns the phase angle. */
  cycle(dt, speed, a, b = a, w = 0, up = w) {
    const len = (n) => CLIPS[n].speed * CLIPS[n].T * (GRIP[n] ?? 1), L = (len(a) * (1 - w) + len(b) * w) * this.h * (b === 'jog' ? (a === 'walk' ? 0.78 : w > 0.3 ? 1 : 0.88) : 1); this.phase = (this.phase + dt * speed / L + 10) % 1; const at = (n) => (this.phase + (SHIFT[n] ?? 0)) * CLIPS[n].T;
    this.play(a, at(a)); if (w) this.play(b, at(b), { w, part: 'legs' }); if (up) this.play(b, at(b), { w: up, part: 'upper' }); this.recUp = true; this.rec = a + b; this.settle(w > 0.15 && b !== 'zWalk'); return this.phase * 2 * Math.PI;
  }
  /** Bring the lower sole down (or up) to the floor; a runner may leave it. */
  settle(air) {
    let y = Infinity; const R = (n) => this.b[n].userData.rest; q1.copy(this.target.hips); const H = v0.copy(R('hips')).add(this.hip), hy = H.y;
    for (const s of ['L', 'R']) { let p = hy; q2.copy(q1); for (const n of ['thigh', 'shin', 'foot', 'toe']) { p += v1.copy(R(n + s)).applyQuaternion(q2).y; q2.multiply(this.target[n + s]); if (n === 'foot') y = min(y, p + v1.set(0, -0.085, -0.045).multiplyScalar(this.h).applyQuaternion(q2).y); } y = min(y, p + v1.set(0, -0.022, 0).multiplyScalar(this.h).applyQuaternion(q2).y, p + v1.set(0, -0.022, 0.07).multiplyScalar(this.h).applyQuaternion(q2).y); }
    this.hip.y -= air && y > 0 ? y * 0.4 : y; return y;
  }
  /** Pull a joint part of the way to a pose of its own. */
  mix(w, n, x = 0, y = 0, z = 0) { if (this.target[n] && w > 0) this.target[n].slerp(q0.setFromEuler(e.set(x, y, z, 'YXZ')), min(1, w)); }
  /** Turn a joint further, on top of what is set. */
  add(n, x = 0, y = 0, z = 0) { if (this.target[n]) this.target[n].multiply(q0.setFromEuler(e.set(x, y, z, 'YXZ'))); }
  /** Things that follow from the main pose: shoulder girdle, fingers, jaw, a tail of hair. */
  follow(dt) {
    const b = this.b; if (!b.clavL) return;
    for (const [s, m] of [['L', 1], ['R', -1]]) {
      const ik = this.ik.find((q) => q[0] === s); let up, fw;
      if (ik) { up = (ik[2] / this.h - 1.05) * 0.55; fw = ik[3] * 0.55; } else { v0.set(0, -1, 0).applyQuaternion(this.target['arm' + s]); up = max(0, v0.y + 0.55) * 0.42; fw = v0.z * 0.22; }
      if (ik || !this.rec || !this.recUp) this.rot('clav' + s, 0, -m * min(0.32, max(-0.18, fw)), m * min(0.42, max(-0.06, up)));
      const c = this.curl[s]; if (this.rec && this.recUp && c <= 0.5) continue; const j = sin(this.time * 1.7 + (m > 0 ? 0 : 2) + this.seed) * 0.03; this.rot('fing' + s, this.spread * 0.2, 0, -m * (c * 1.15 + j)); this.rot('tip' + s, 0, 0, -m * (c * 1.25 + j)); this.rot('thum' + s, c * 0.25, -m * c * 0.75, -m * c * 0.10);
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
    this.follow(dt); if (this.rec !== this.recWas) { this.recWas = this.rec; this.recT = 0; } this.recT += dt; if (this.rec) { const u = min(1, this.recT / (this.ease ?? 0.30)); k = hipK = (this.ease ? 3 : 9) + 61 * u * u; }      // ease into a new clip, then follow it closely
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
const GRIP = { walk: 0.92, zWalk: 0.78 }, SHIFT = { jog: 0.95, sprint: 0.87 }, LOW = /^(hips|thigh|shin|foot|toe)/, sm = (a, b, x) => { const t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// ---------------------------------------------------------------- player
/** st: {move, speed, turn, aim, pitch, weapon, recoil, reload, slash, hurt, grabbed, dead, pickup, danger} */
export function posePlayer(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, br = sin(t * 1.7), danger = st.danger, long = st.weapon === 'shotgun', run = st.move === 'run';
  if (st.dead) { r.play('death', st.dead); r.jaw = 0.12; return r.end(dt); }
  let a = 0, sw = 0, co = 0;
  r.curl.L = run ? 0.55 : 0.16; r.curl.R = st.weapon ? 0.80 : run ? 0.55 : 0.18; r.jaw = run ? 0.05 + 0.03 * sin(t * 7) : danger * (0.05 + 0.025 * sin(t * 3)); r.lookAt = st.aim ? 0 : st.look ?? 0;
  if (st.move === 'back') a = r.cycle(dt, -st.speed, 'walk'); else if (st.move) a = run ? r.cycle(dt, st.speed, 'walk', 'jog', 0.27, 0.72) : r.cycle(dt, st.speed, 'walk', 'zWalk', 0.42 * danger);
  else { r.play('idle', t); if (st.turn) { r.phase = (r.phase + dt * 1.5) % 1; for (const [s, m, k] of [['L', 1, 0], ['R', -1, 0.5]]) { const c = (r.phase + k) % 1; r.foot(s, 0.09 * m, c < 0.5 ? 0.06 * sin(c * 2 * Math.PI) : 0, 0.05 * m, c < 0.5 ? 0.35 * sin(c * 2 * Math.PI) : 0); } } else r.settle(); }
  const mv = st.move ? 1 : 0; sw = sin(a); co = cos(a);
  r.add('spine', danger * (mv ? 0.12 : 0.24), 0, danger * 0.08); r.add('chest', br * 0.012 * (1 + danger * 1.6)); r.add('head', run ? -0.10 : -danger * 0.10, (1 - mv) * (sin(t * 0.4) * 0.16 + sin(t * 0.23 + 2) * 0.14), 0);
  if (st.pickup) {
    if (!st.low) { r.play('pick', st.pickup * CLIPS.pick.T); r.settle(); r.add('spine', 0.12 * sin(st.pickup * Math.PI)); return r.end(dt); }
    r.rec = null; const k = sin(min(1, st.pickup) * Math.PI);
    r.rot('hips', 0.42 * k); r.hip.y -= 0.40 * k; r.hip.z -= 0.06 * k; r.foot('L', 0.10, 0, 0.16 * k, 0); r.foot('R', -0.10, 0.07 * k, -0.20 * k, 0.9 * k); r.rot('spine', 0.55 * k); r.rot('head', -0.15 * k);
    r.rot('armR', -1.2 * k, 0, -0.1); r.rot('armL', -0.3 * k, 0, 0.2);
    return r.end(dt, 16);
  }
  if (st.grabbed) {
    r.rec = null;    r.jaw = 0.22; r.curl.L = r.curl.R = 0.65; r.lookAt = 0;
    r.rot('spine', -0.28 + sin(t * 17) * 0.06, sin(t * 13) * 0.16, 0); r.rot('head', -0.35, sin(t * 11) * 0.3, 0); r.rot('hips', -0.10); r.foot('L', 0.11, 0, 0.10); r.foot('R', -0.11, 0.02, -0.26 + sin(t * 9) * 0.02, 0.35); r.hip.y -= 0.05;
    r.reach('L', 0.16, 1.38 + sin(t * 15) * 0.05, 0.36, [1, -0.6, 0], [-1.9, 0, 0]); r.reach('R', -0.16, 1.36 + cos(t * 14) * 0.05, 0.36, [1, -0.6, 0], [-1.9, 0, 0]);
    return r.end(dt, 16);
  }
  if (st.shove >= 0) {                                                          // both palms into its chest, a step behind them
    const u = st.shove, k = u < 0.25 ? u / 0.25 : 1 - sm(0.45, 1, u); r.rec = null; r.jaw = 0.3 * k; r.lookAt = 0; r.rot('hips', 0.10 * k); r.rot('spine', 0.30 * k - 0.05); r.rot('head', -0.15 * k); r.hip.set(0, -0.06, 0.10 * k); r.foot('L', 0.12, 0, 0.24 * k + 0.05); r.foot('R', -0.12, 0, -0.24 * k, 0.3 * k);
    r.reach('L', 0.13, 1.34, 0.22 + 0.40 * k, [1, -0.6, 0], [-1.0, 0, 0]); r.reach('R', -0.13, 1.34, 0.22 + 0.40 * k, [1, -0.6, 0], [-1.0, 0, 0]); return r.end(dt, 34);
  }
  if (st.hurt > 0) { r.play('hitChest', (1 - st.hurt) * CLIPS.hitChest.T); r.settle(); r.jaw = 0.20 * st.hurt; r.lookAt = 0; r.reach('L', 0.10, 1.12, 0.20); return r.end(dt); }

  const knife = st.weapon === 'knife';
  if (st.aim) { r.rec = null; r.curl.L = knife ? 0.7 : 0.62; }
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
    r.rot('spine', 0.05 - pit * 0.4 - rc * 0.10 + br * 0.006, tw * 0.3 + sin(t * 0.9) * 0.012, 0); r.rot('chest', -pit * 0.3 - rc * 0.13, tw * 0.2, 0); r.rot('head', -pit * 0.35 + 0.04, -tw * 0.9, long ? -0.12 : 0);
    if (st.reload > 0) {
      const k = sin(st.reload * Math.PI);
      if (long) { r.reach('R', -0.15, 1.16, 0.20, [0.8, -1, -0.4], [-1.25, 0.1, 0]); r.reach('L', 0.02 - 0.05 * k, 1.12 - 0.10 * abs(sin(st.reload * 16)), 0.38, [1, -1, 0], [-1.2, 0, 0.5]); }
      else { r.reach('R', -0.09, 1.24, 0.30, [0.9, -1, -0.2], [-1.9, 0.2, 0]); r.reach('L', 0.02 + 0.12 * k, 1.17 - 0.24 * k, 0.28 - 0.14 * k, [1, -1, 0], [-1.3, -0.3, 0]); }
      return r.end(dt, 14);
    }
    const hand = [-H + -pit - rc * 0.62, 0, 0.28];
    if (long) {
      const y = 1.30 + st.pitch * 0.10, z = 0.20 - rc * 0.09, f = 0.34;
      r.reach('R', -0.12, y, z, [1, -0.7, -0.4], hand); r.reach('L', -0.070, y + sin(pit) * f - 0.022, z + cos(pit) * f, [0.8, -1, 0], [-H - pit, 0.95, -0.35]);
    } else {
      const L = 0.46 - rc * 0.07, y = 1.40 + sin(pit) * L + rc * 0.05, z = cos(pit) * L;
      r.reach('R', -0.045, y, z, [0.9, -1, -0.1], hand); r.reach('L', 0.012, y - 0.030, z - 0.004, [0.9, -1, -0.1], [-H - pit + 0.10, 0.30, -0.62]);
    }
    return r.end(dt, rc > 0.2 ? 60 : 20);
  }
  if (long) { r.reach('R', -0.16, 0.98 + sw * 0.015, 0.16 + co * 0.02 * mv, [1, -0.3, -0.8], [-1.05, 0.95, 0]); r.reach('L', 0.15, 1.16 + sw * 0.02, 0.29 + co * 0.02 * mv, [1, -1, -0.3], [-1.3, 0, 0.6]); }
  else if (danger > 0.5 && !run) r.reach('L', 0.06, 1.06 + br * 0.008, 0.19, [1, -0.5, -0.4]);
  r.end(dt);
}
const H = Math.PI / 2;

// ---------------------------------------------------------------- humanoid undead
/** st: {mode, speed, t (0..1 through the action), dir} */
const BIG = new Set(['brute', 'tyrant']);
export function poseZombie(r, dt, st, kind) {
  r.begin(); r.time += dt; const t = r.time, sd = r.seed, run = kind === 'runner', brute = BIG.has(kind), fat = kind === 'bloater', mat = kind === 'matron';
  const n1 = sin(t * 0.9 + sd) * 0.5 + sin(t * 1.7 + sd * 2) * 0.5, n2 = sin(t * 1.3 + sd * 3), tw = Math.pow(max(0, sin(t * 2.3 + sd * 5)), 24), m = st.mode, u = st.t ?? 0;
  const over = m !== 'lying' && st.dir < 0;                                      // hit from the front: thrown on the back, and up again from there
  if (m === 'dead' && r.floored) { r.play('knock', 9); r.jaw = 0.22; r.add('head', 0, 0.5 * sin(sd * 3)); return r.end(dt); } r.floored = over && (m === 'down' || m === 'rise' && u < 0.3);
  if (over && (m === 'down' || m === 'dead')) { const c = m === 'down' || sin(sd * 3) > 0.2 ? 'knock' : 'death'; r.play(c, u * (brute ? 0.7 : 1)); const fly = r.settle(true); if (c === 'knock' && u < 0.6 && fly > 0) r.hip.y -= fly * 0.30; r.jaw = 0.22; if (m === 'down' && u > 1) { r.add('chest', 0, sin(t * 6) * 0.08); r.add('head', sin(t * 5) * 0.12, sin(t * 3.3) * 0.25); } return r.end(dt); }
  if (m === 'rise') { r.jaw = 0.1; if (over) { r.play('getUp', u * CLIPS.getUp.T); r.play('zIdle', t, { w: sm(0.55, 1, u) }); r.end(dt); } else { if (u < 0.5) r.play('crouch', 0.4); else r.play('zIdle', t); r.settle(); r.ease = 0.55; r.end(dt); } return; }
  if (m === 'dead' || m === 'down' || m === 'lying') {                          // legs give way, the weight goes over, a dull bounce
    const back = st.dir < 0 ? -1 : 1, kn = sm(0, 0.30, u), f = Math.pow(min(1, max(0, u - 0.18) / (brute ? 0.75 : 0.50)), 2.2), q = u - 0.18 - (brute ? 0.75 : 0.50), b = q > 0 ? Math.exp(-q * 8) * 0.12 * abs(sin(q * 13)) : 0, lean = sin(sd * 7) * 0.22;
    r.rot('hips', back * (0.15 * kn + 1.33 * f - b), lean * f, lean * 0.5 * f); r.hip.set(lean * 0.2 * f, (-0.26 * kn - 0.54 * f * (fat ? 0.86 : 1)) * (0.5 + r.h * 0.5), 0.26 * back * f);
    const kl = kn * (1 - f); r.rot('thighL', -0.75 * kl - 0.25 * f, 0, 0.12); r.rot('shinL', 1.25 * kl + (0.35 + 0.3 * abs(sin(sd))) * f); r.rot('thighR', -0.55 * kl + 0.08 * f, 0, -0.12); r.rot('shinR', 1.2 * kl + 0.12 * f); r.rot('footL', 0.5 * f); r.rot('footR', 0.6 * f);
    r.rot('spine', back * -0.12 * f + 0.2 * kl, 0, lean * 0.4); r.rot('armL', back * -0.5 * f + (back > 0 ? -1.8 * f : 0) - 0.5 * kl, 0, 0.55 * f); r.rot('armR', 0.2 - 0.4 * kl, 0, -0.80 * f); r.rot('foreL', -0.35); r.rot('foreR', -0.7 * f); r.rot('head', back * -0.25 * kl + 0.05, 0.65 * f * (sin(sd * 3) > 0 ? 1 : -1), 0.2 * f); r.jaw = 0.20 * f; r.curl.L = 0.35; r.curl.R = 0.2;
    if (m === 'down') { r.rot('spine', 0, sin(t * 6) * 0.1, 0); r.rot('foreL', -0.6 + sin(t * 5) * 0.3); }
    r.settle(true); return r.end(dt, 16, 18);
  }
  if (m === 'eat') {
    r.jaw = 0.10 + 0.20 * sin(t * 9); r.curl.L = r.curl.R = 0.75;
    const a = (t * 0.8 + sd) % 5.2, tug = max(0, sin(t * 1.9 + sd)); r.play('kneel', 1.1 + (a < 2.6 ? a : 5.2 - a)); r.add('spine', 0.30 + sin(t * 3) * 0.05 - tug * 0.16); r.add('head', 0.25 + sin(t * 7) * 0.12 - tug * 0.35, sin(t * 2.2) * 0.2 + tug * 0.3); r.add('foreL', -tug * 0.4); r.add('foreR', -tug * 0.4);
    return r.end(dt);
  }
  const hunt = m === 'chase' || m === 'swipe' || m === 'grab'; r.curl.L = hunt ? 0.42 + n1 * 0.18 : 0.30 + n2 * 0.10; r.curl.R = hunt ? 0.36 - n1 * 0.18 : 0.22 - n2 * 0.10; r.lookAt = m === 'dead' || m === 'down' || m === 'lying' || m === 'eat' || m === 'grab' ? 0 : (st.look ?? 0) * (hunt ? 0.8 : 1);
  r.jaw = m === 'grab' ? 0.16 + 0.24 * sin(t * 13) : m === 'swipe' ? 0.32 : m === 'vomit' ? 0.5 : m === 'stagger' ? 0.25 : m === 'chase' ? 0.12 + 0.12 * max(0, sin(t * 2.1 + sd)) + tw * 0.1 : -0.04 + 0.05 * sin(t * 1.1 + sd) + tw * 0.2;
  const v = 0.86 + 0.28 * abs(sin(sd * 11)); let a = 0; if (st.speed > 0.05) a = run || brute && st.speed > 2.4 ? r.cycle(dt, st.speed, 'zWalk', 'jog', brute ? 0.40 : 0.27, 0.75) : brute ? r.cycle(dt, st.speed, 'zWalk', 'walk', 0.60) : r.cycle(dt, st.speed, 'zWalk', 'walk', kind === 'cop' || kind === 'nurse' ? 0.35 : 0.12); else { r.play('zIdle', t * v + sd); r.settle(); }
  const co = cos(a), s = sin(a), up = hunt ? 0.22 : 0.05;                         // the recorded walk looks at the floor; a hunting one lifts its face
  r.add('hips', 0, 0, s * (fat ? 0.06 : 0.02) + n1 * 0.02); r.add('spine', (fat ? -0.32 : 0) - up + n2 * 0.03, n1 * 0.05, n1 * 0.05 + 0.10 * sin(sd * 5)); r.add('neck', -up * 0.6, 0, n1 * 0.06); r.add('head', -up * (run ? 0.6 : 1.4) + n2 * 0.06 + tw * 0.25, n1 * 0.16 + tw * 0.5, 0.20 * sin(sd * 7) + n1 * 0.08);
  if (mat && m !== 'swipe' && m !== 'stagger') {                                 // she feels her way: one long arm sweeps ahead, the head tilts to listen
    const h = m === 'listen' ? 1 : 0; r.rot('spine', 0.42 - h * 0.30, sin(t * 0.8) * 0.16 * (1 - h)); r.rot('chest', 0.05); r.rot('neck', -0.12); r.rot('head', -0.42, sin(t * 0.7) * 0.5, h * 0.55 + sin(t * 1.1) * 0.1); r.rot('armL', -1.75 + sin(t * 1.1) * 0.18, 0, -0.10 + sin(t * 1.1) * 0.22); r.rot('foreL', -0.25 + sin(t * 1.7) * 0.10); r.rot('armR', -0.30 + co * 0.2, 0, 0.05); r.rot('foreR', -0.55 - h * 0.9); r.rot('handL', -0.35 + sin(t * 3) * 0.1);
    return r.end(dt);
  }
  // arms come up as it closes in; each one has a stronger side
  const g = m === 'grab' ? 1 : 0, near = g || (m === 'chase' && !brute ? sm(3.2, 1.5, st.dist ?? 9) * 0.9 + (sin(sd * 9) > 0.4 ? 0.3 : 0) : 0), side = sin(sd * 13) > 0 ? 1 : 0.55; r.arms = (r.arms ?? 0) + (near - (r.arms ?? 0)) * (1 - Math.exp(-dt * (g ? 12 : 4))); const A = min(1, r.arms) * (run ? 0.6 : 1);
  if (m === 'chase' || g) {
    const W = 1 / side * 0.6; r.mix(A * min(1, side + 0.1), 'armL', -1.55 - g * 0.15 + n1 * 0.10, 0, -0.16); r.mix(A, 'foreL', -0.40 - g * 0.6 + n2 * 0.06); r.mix(A, 'handL', -0.45); r.mix(A * min(1, W + 0.1), 'armR', -1.45 - g * 0.25 - n2 * 0.10, 0, 0.16); r.mix(A, 'foreR', -0.55 - g * 0.4 + n1 * 0.06); r.mix(A, 'handR', -0.55);
    if (g) { r.add('spine', 0.10 + sin(t * 12) * 0.08); r.add('head', 0.45 + sin(t * 14) * 0.25, 0.35, 0.3); }
  }
  if (st.flinch > 0.05 && m !== 'grab') { const q = st.flinch * (brute ? 0.5 : 1), d = st.dir < 0 ? -1 : 1; r.add('spine', d * 0.30 * q, sin(sd + t * 3) * 0.22 * q); r.add('chest', d * 0.16 * q); r.add('head', d * 0.35 * q, 0, 0.2 * q); r.add('armL', 0, 0, 0.35 * q); r.add('armR', 0, 0, -0.35 * q); }
  if (m === 'lunge') {                                                         // rears up, then throws its whole weight forward
    const w = sm(0, 0.45, u) * (1 - sm(0.52, 0.66, u)), f = sm(0.52, 0.70, u); r.add('spine', -0.30 * w + 0.42 * f); r.add('head', -0.25 * w - 0.25 * f); r.mix(1, 'armL', -1.9 * w - 2.05 * f - 0.3, 0, 0.45 * w - 0.10 * f); r.mix(1, 'armR', -1.9 * w - 1.95 * f - 0.3, 0, -0.45 * w + 0.10 * f); r.mix(1, 'foreL', -0.9 * w - 0.15 * f); r.mix(1, 'foreR', -0.9 * w - 0.15 * f); r.jaw = 0.4; return r.end(dt, 26);
  }
  if (m === 'recover' && st.miss) { const k = sm(0, 0.12, u) * (1 - sm(0.55, 1, u)); r.add('spine', 0.55 * k, 0.25 * k); r.add('head', 0.30 * k); r.mix(k, 'armL', -0.7, 0, 0.15); r.mix(k, 'armR', -0.5, 0, -0.15); r.settle(); }
  if (m === 'swipe') {                                                         // the claw lands at 0.52 of the swing
    if (brute) { r.play(u < 0.62 ? 'hook' : 'hookRec', u < 0.62 ? sm(0, 0.62, u) * CLIPS.hook.T : (u - 0.62) / 0.38 * CLIPS.hookRec.T); r.hip.z *= 0.6; r.settle(); r.jaw = 0.4; }
    else { const T = CLIPS.zScratch.T, k = u < 0.52 ? u / 0.52 * 0.47 : 0.47 + (u - 0.52) / 0.48 * 0.40; r.play('zScratch', k * T); if (mat) r.add('armL', -0.9 * sin(u * Math.PI), 0, 0.2); const hit = sm(0.40, 0.55, u) * (1 - sm(0.75, 1, u)); r.add('spine', -0.30 * hit); r.add('chest', -0.15 * hit); r.add('armR', -0.35 * hit); r.add('head', -0.3 - 0.4 * hit); r.settle(); }
    r.end(dt); return;
  }
  if (m === 'vomit' || m === 'leap') r.rec = null;
  if (m === 'vomit') { const w = u < 0.5 ? u / 0.5 : 1 - (u - 0.5) * 2; r.rot('spine', u < 0.5 ? -0.42 * w : 0.45 * w + 0.1); r.rot('head', u < 0.5 ? -0.45 * w : 0.1); r.stand(t, { l: 0.12, r: -0.08 }); r.rot('hips'); r.hip.y -= 0.03; r.rot('armL', 0.4, 0, 0.5); r.rot('armR', 0.4, 0, -0.5); return r.end(dt, 14); }
  if (m === 'leap') { r.rot('hips', 0.5); r.rot('spine', 0.3); r.rot('head', -0.6); r.rot('armL', -2.1, 0, -0.1); r.rot('armR', -2.1, 0, 0.1); r.rot('foreL', -0.4); r.rot('foreR', -0.4); r.ft.L.on = r.ft.R.on = false; r.rot('thighL', -0.9); r.rot('shinL', 1.2); r.rot('thighR', 0.6); r.rot('shinR', 0.5); return r.end(dt, 20); }
  if (m === 'stagger') { const c = sin(sd * 5 + r.stag) > 0.3 ? 'hitHead' : 'hitChest', k = sin(min(1, u) * Math.PI); if (st.dir < 0) { r.play(c, u * 1.1 * CLIPS[c].T, { w: 0.85 * (1 - sm(0.45, 1, u)) }); r.add('spine', -0.30 * k, 0.30 * k * (c === 'hitHead' ? -1 : 1)); } else { r.add('spine', 0.55 * k, 0.25 * k); r.add('head', 0.3 * k); } r.settle(); r.add('armL', -0.4 * k, 0, 0.4 * k); r.add('armR', 0.2 * k, 0, -0.4 * k); r.rec = 'stagger'; } else r.stag = t;
  r.end(dt);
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
  if (st.flinch > 0.05) { r.rot('spine', 0, 0.5 * st.flinch, 0); r.rot('head', 0.3 * st.flinch, 0.5 * st.flinch); }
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
