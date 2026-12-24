// Procedural animation: every frame a pose function sets target rotations, the rig eases towards them.
import * as THREE from 'three';

const e = new THREE.Euler(), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), q3 = new THREE.Quaternion(), q4 = new THREE.Quaternion(), qg = new THREE.Quaternion(), qh = new THREE.Quaternion(), qr = new THREE.Quaternion();
const v0 = new THREE.Vector3(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), v3 = new THREE.Vector3(), v4 = new THREE.Vector3(), v5 = new THREE.Vector3(), pg = new THREE.Vector3(), ph = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0);
const sin = Math.sin, cos = Math.cos, max = Math.max, min = Math.min, abs = Math.abs, H = Math.PI / 2;
const sm = (a, b, x) => { const t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
/** Eased value at u through pairs of time and value. */
const key = (u, ...k) => { let i = 0; while (i + 4 < k.length && u > k[i + 2]) i += 2; return k[i + 1] + (k[i + 3] - k[i + 1]) * sm(k[i], k[i + 2], u); };
const wrap = (a) => Math.atan2(sin(a), cos(a));

/** How a weapon lies in the right hand: turned by (pitch, roll), with its point `at` in the middle of the fist. */
const lay = (pitch, roll, at, fist = [0.004, -0.078, 0.008]) => { const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(pitch, 0, roll, 'ZXY')); return { q, p: new THREE.Vector3(...fist).sub(new THREE.Vector3(...at).applyQuaternion(q)) }; };
export const HOLD = { handgun: lay(H, -0.27, [0, -0.033, 0]), magnum: lay(H, -0.27, [0, -0.033, 0]), knife: lay(H, -0.27, [0, 0.004, 0]), shotgun: lay(H - 0.42, -0.16, [0, -0.014, -0.066], [0.012, -0.072, 0.006]) };
/** Points of the shotgun: where it meets the shoulder, the pump from below, and the loading port. */
export const LONG = { butt: [0, -0.034, -0.286], fore: [0, -0.0225, 0.272], port: [0, -0.022, 0.060], stroke: 0.055 };
export const PALM = new THREE.Vector3(-0.011, -0.076, 0.006);
/** Orientation of the left hand from the way its palm faces and its fingers point. */
const palm = (n, d) => { const x = new THREE.Vector3(...n).normalize().negate(), y = new THREE.Vector3(...d).negate(); y.addScaledVector(x, -y.dot(x)).normalize(); return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, new THREE.Vector3().crossVectors(x, y))); };
const CUP = palm([-0.30, 1, 0.05], [-0.70, 0, 0.72]), WRAP = palm([-1, 0.05, -0.15], [-0.25, -0.30, 1]), FEED = palm([-0.2, 1, 0.1], [-0.5, 0.35, 0.8]), SLAP = palm([-0.25, 1, 0.2], [-0.7, 0.1, 0.7]), BELT = palm([-1, 0, -0.35], [-0.2, -1, 0.35]);

export class Rig {
  constructor(char) {
    Object.assign(this, char);
    this.names = Object.keys(this.b);
    this.target = Object.fromEntries(this.names.map((n) => [n, new THREE.Quaternion()]));
    this.hip = new THREE.Vector3(); this.hipNow = new THREE.Vector3(); const R = (n) => this.b[n]?.userData.rest ?? v0.set(0, 0, 0); this.chest = R('hips').clone().add(R('spine')).add(R('chest'));
    this.ik = []; this.curl = { L: 0, R: 0 }; this.lk = 0; this.lw = 0; this.pump = 0; this.h = (this.b.hips.userData.rest?.y ?? 0.95) / 0.95; this.w = Math.abs(this.b.thighL?.userData.rest.x ?? 0.098) / 0.098; this.ft = Object.fromEntries(['L', 'R'].map((s) => [s, { on: false, w: 0, p: 0, pw: 0, yaw: 0, at: null, now: new THREE.Vector3(s === 'L' ? 0.1 : -0.1, 0.085, 0), want: new THREE.Vector3() }])); this.phase = Math.random(); this.time = Math.random() * 50; this.seed = Math.random() * 100;
  }
  begin() { for (const n of this.names) this.target[n].identity(); this.hip.set(0, 0, 0); this.ik.length = 0; this.arm = null; this.free = false; this.ft.L.on = this.ft.R.on = false; this.curl.L = this.curl.R = 0.12; this.spread = 0; this.jaw = 0; this.lookAt = 0; }
  /** Things that follow from the main pose: shoulder girdle, fingers, jaw, a tail of hair. */
  follow(dt) {
    const b = this.b; if (!b.clavL) return;
    for (const [s, m] of [['L', 1], ['R', -1]]) {
      const ik = this.ik.find((q) => q[0] === s) ?? this.arm?.near[s]; let up, fw;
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
  /** Turn a joint further, on top of what is set. */
  add(n, x = 0, y = 0, z = 0) { if (this.target[n]) this.target[n].multiply(q0.setFromEuler(e.set(x, y, z, 'YXZ'))); }
  /** Reach for a model-space point; `hand` optionally fixes the hand orientation (model space euler). */
  reach(side, x, y, z, pole = [0.3, -1, -0.4], hand = null) { this.ik.push([side, x, y, z, pole, hand]); }
  /** The weapon leads and the hands follow. Its point `a` lies on `p` (model space at rest) and it points along yaw and pitch; on: p moves with the chest, turn: so does the direction.
   *  left: {p, q} where the left palm meets the weapon and how; k carries it from there to `to`, a point of the body. */
  gun(id, a, p, yaw, pitch, roll, o = {}) {
    const q = new THREE.Quaternion().setFromEuler(e.set(-pitch, yaw, roll, 'YXZ')), grip = new THREE.Vector3(...p).sub(v0.set(...a).applyQuaternion(q)), near = { R: ['R', grip.x, grip.y, grip.z] }; if (o.left) { v0.set(...o.left.p).applyQuaternion(q).add(grip); near.L = ['L', v0.x, v0.y, v0.z]; }
    this.arm = { id, a, p, q, near, pole: [0.8, -1, -0.5], ...o };
  }
  carry(dt, s) {
    const G = this.arm, W = HOLD[G.id], b = this.b; this.root.updateMatrixWorld(true); this.root.getWorldQuaternion(qr).invert();
    b.chest.getWorldQuaternion(q4).premultiply(qr); pg.set(...G.p); if (G.on) pg.sub(this.chest).applyQuaternion(q4).add(this.root.worldToLocal(b.chest.getWorldPosition(v0))); qg.copy(G.q); if (G.turn) qg.premultiply(q4); pg.sub(v0.set(...G.a).applyQuaternion(qg));
    qh.copy(qg).multiply(q3.copy(W.q).invert()); ph.copy(W.p).applyQuaternion(qh).negate().add(pg); this.solve('R', ph.x, ph.y, ph.z, G.pole, qh.clone(), s);
    const L = G.left; if (!L) { this.lw = 0; return; }
    b.armR.updateMatrixWorld(true); this.root.getWorldQuaternion(qr).invert(); b.handR.getWorldQuaternion(qg).premultiply(qr); this.root.worldToLocal(b.handR.getWorldPosition(pg)).add(v0.copy(W.p).applyQuaternion(qg)); qg.multiply(W.q);      // where the weapon really is, not where it should be
    qh.copy(qg).multiply(L.q); ph.set(...L.p).applyQuaternion(qg).add(pg); if (L.k) { ph.lerp(v0.set(...L.to), L.k); ph.z += 0.05 * sin(L.k * Math.PI); ph.x += 0.03 * sin(L.k * Math.PI); qh.slerp(L.tq ?? BELT, L.k); } ph.sub(v0.copy(PALM).applyQuaternion(qh));
    this.lw = min(1, this.lw + dt * 4.5); this.solve('L', ph.x, ph.y, ph.z, L.pole ?? [0.7, -1, -0.1], qh.clone(), max(s, this.lw * this.lw));
  }
  end(dt, k = 14, hipK = k, legK = 32) {
    this.lk += ((this.lookAt ?? 0) - this.lk) * (1 - Math.exp(-dt * 4)); if (abs(this.lk) > 0.01 && this.b.neck) { this.target.head.premultiply(q0.setFromAxisAngle(v0.set(0, 1, 0), this.lk * 0.62)); this.target.neck.premultiply(q0.setFromAxisAngle(v0, this.lk * 0.28)); if (this.target.chest) this.target.chest.premultiply(q0.setFromAxisAngle(v0, this.lk * 0.10)); }
    this.track(dt); this.follow(dt); if (!this.arm) this.lw = 0;
    const s = 1 - Math.exp(-dt * k), h = 1 - Math.exp(-dt * hipK);
    const solved = new Set([...this.ik.map(([s]) => s), ...(this.arm ? ['R', this.arm.left && 'L'] : [])].flatMap((s) => ['arm' + s, 'fore' + s, 'hand' + s])); for (const s of ['L', 'R']) if (this.ft[s].on) for (const n of ['thigh', 'shin', 'foot']) solved.add(n + s); else { this.ft[s].w = 0; this.ft[s].at = null; }
    if (this.ft.L.on) for (const s of ['L', 'R']) if (!this.ft[s].w) this.ankle(s);
    for (const n of this.names) if (!solved.has(n)) this.b[n].quaternion.slerp(this.target[n], n === 'hips' ? h : s);
    this.hipNow.lerp(this.hip, h);
    this.b.hips.position.copy(this.b.hips.userData.rest).add(this.hipNow);
    if (this.ft.L.on) { const kf = 1 - Math.exp(-dt * legK); this.plant(dt); this.solveLeg('L', 1, kf); this.solveLeg('R', -1, kf); }
    if (this.ik.length) {
      this.root.updateMatrixWorld(true);
      for (const [side, x, y, z, pole, hand] of this.ik) this.solve(side, x, y, z, pole, hand, s);
    }
    if (this.arm) this.carry(dt, s);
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
    if (!hand) { lo.quaternion.slerp(qu.clone().invert().multiply(ql), s); ha.quaternion.slerp(q1.identity(), s); return; }
    const want = ql.clone().invert().multiply(q0).multiply(hand.isQuaternion ? hand : q1.setFromEuler(e.set(...hand, 'YXZ'))), ax = v4.copy(Bv).normalize(), tw = q2.set(0, 0, 0, 1), dt = want.x * ax.x + want.y * ax.y + want.z * ax.z;      // the forearm takes half of the hand's roll, as the two bones in it do
    tw.setFromAxisAngle(ax, wrap(2 * Math.atan2(dt, want.w)) * 0.5); lo.quaternion.slerp(qu.clone().invert().multiply(ql).multiply(tw), s); ha.quaternion.slerp(tw.invert().multiply(want), s);
  }
  /** Put an ankle at a model-space point (metres on a 1.0 body); pitch > 0 lifts the heel. The leg is solved after the pelvis has moved, so feet stay planted. */
  foot(s, x, y, z, pitch = 0) { const f = this.ft[s]; f.on = true; f.want.set(x * this.w, y + 0.085, z).multiplyScalar(this.h); f.pw = pitch; }
  /** Take over a leg from wherever it is. */
  ankle(s) { const f = this.ft[s]; this.root.updateMatrixWorld(true); this.root.worldToLocal(this.b['foot' + s].getWorldPosition(f.now)); }
  /** How fast the game is moving the whole figure. */
  track(dt) { const R = this.root.position, a = this.root.rotation.y, V = (this.vel ??= { x: R.x, z: R.z, a, vx: 0, vz: 0, va: 0 }), k = 1 - Math.exp(-dt * 14), d = max(dt, 1e-3); V.vx += (max(-6, min(6, (R.x - V.x) / d)) - V.vx) * k; V.vz += (max(-6, min(6, (R.z - V.z) / d)) - V.vz) * k; V.va += (max(-8, min(8, wrap(a - V.a) / d)) - V.va) * k; V.x = R.x; V.z = R.z; V.a = a; }
  /** Feet that are not in a gait stay where they are on the floor and take a step once the body has moved too far from them. */
  plant(dt) {
    const R = this.root, yaw = R.rotation.y, c = cos(yaw), n = sin(yaw), F = [this.ft.L, this.ft.R], V = this.vel, T = 0.20;
    if (this.free) { for (const f of F) { f.at = null; f.yaw *= Math.exp(-dt * 14); } return; }
    for (const f of F) {
      const w = f.want, x = R.position.x + w.x * c + w.z * n, z = R.position.z - w.x * n + w.z * c, G = (f.at ??= { x: R.position.x + f.now.x * c + f.now.z * n, z: R.position.z - f.now.x * n + f.now.z * c, a: yaw + f.yaw, u: 1 });
      G.d = Math.hypot(x - G.x, z - G.z) / this.h + abs(wrap(yaw - G.a)) * 0.20; if (G.d > 1.1) Object.assign(G, { x, z, a: yaw, u: 1, d: 0 }); f.go = [x, z];
    }
    for (const [i, f] of F.entries()) {
      const G = f.at, O = F[1 - i].at; if (G.u >= 1 && O.u > 0.8 && G.d > 0.10 && G.d >= O.d) { G.u = 0; G.fx = G.x; G.fz = G.z; G.fa = G.a; G.l = 0.03 + min(0.06, G.d * 0.15); }
      if (G.u < 1) { const u = (G.u = min(1, G.u + dt / T)), k = sm(0, 1, u), q = T * (1 - u) + 0.09; G.x = G.fx + (f.go[0] + V.vx * q - G.fx) * k; G.z = G.fz + (f.go[1] + V.vz * q - G.fz) * k; G.a = G.fa + wrap(yaw + V.va * q - G.fa) * k; f.want.y += G.l * this.h * sin(u * Math.PI); f.pw += 0.35 * sin(min(1, u * 1.4) * Math.PI); }
      const x = G.x - R.position.x, z = G.z - R.position.z; f.want.x = x * c - z * n; f.want.z = x * n + z * c; f.yaw = wrap(G.a - yaw);
    }
  }
  /** Walk or run cycle. The planted foot moves back at exactly the ground speed. o: {run, back, limp, lift, wide}. Returns the phase angle of the left leg. */
  gait(dt, speed, o = {}) {
    this.free = true; const run = o.run, stride = max(0.30, (run ? 2.10 : 1.32) * Math.sqrt(speed / (run ? 3.15 : 1.4)) * this.h * (o.short ?? 1)), D = run ? 0.38 : 0.62, S = stride * D / this.h;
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
    const f = this.ft[s], th = this.b['thigh' + s], sh = this.b['shin' + s], ft = this.b['foot' + s]; if (f.at) { f.now.x = f.want.x; f.now.z = f.want.z; f.now.y += (f.want.y - f.now.y) * kf; } else f.now.lerp(f.want, kf); f.p += (f.pw - f.p) * kf; f.w = min(1, f.w + kf * 0.45);
    const hq = this.b.hips.quaternion, H = v0.copy(th.userData.rest).applyQuaternion(hq).add(this.b.hips.position), A = sh.userData.rest, B = ft.userData.rest, L1 = A.length(), L2 = B.length(), t = v1.copy(f.now).sub(H), d = min(t.length(), (L1 + L2) * 0.9985), dir = t.normalize(), a = (L1 * L1 - L2 * L2 + d * d) / (2 * d), hg = Math.sqrt(max(0, L1 * L1 - a * a));
    const pole = v2.set(0, 0, 1).applyQuaternion(hq).add(v3.set(m * 0.32, 0, 1)); pole.addScaledVector(dir, -pole.dot(dir)).normalize(); const knee = v3.copy(dir).multiplyScalar(a).addScaledVector(pole, hg);
    q0.setFromUnitVectors(v4.copy(A).normalize(), v5.copy(knee).normalize()); q1.setFromUnitVectors(v4.copy(B).normalize(), v5.copy(dir).multiplyScalar(d).sub(knee).normalize());
    th.quaternion.slerp(q2.copy(hq).invert().multiply(q0), f.w); sh.quaternion.slerp(q2.copy(q0).invert().multiply(q1), f.w); ft.quaternion.slerp(q2.copy(q1).invert().multiply(q3.setFromEuler(e.set(f.p, m * 0.14 + f.yaw, 0, 'YXZ'))), f.w);
    const toe = this.b['toe' + s]; if (toe) { q3.setFromEuler(e.set(-min(0.75, max(0, f.p) * 0.85), 0, 0)); toe.quaternion.slerp(q3, f.w); this.target['toe' + s].copy(toe.quaternion); }
  }
}
