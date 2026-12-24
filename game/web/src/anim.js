// Procedural animation: every frame a pose function sets target rotations, the rig eases towards them.
import * as THREE from 'three';

const e = new THREE.Euler(), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), q3 = new THREE.Quaternion(), q4 = new THREE.Quaternion(), qg = new THREE.Quaternion(), qh = new THREE.Quaternion(), qr = new THREE.Quaternion();
const v0 = new THREE.Vector3(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), v3 = new THREE.Vector3(), v4 = new THREE.Vector3(), v5 = new THREE.Vector3(), pg = new THREE.Vector3(), ph = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0);
const PI = Math.PI, sin = Math.sin, cos = Math.cos, max = Math.max, min = Math.min, abs = Math.abs, H = Math.PI / 2;
export const sm = (a, b, x) => { const t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
/** Eased value at u through pairs of time and value. */
export const key = (u, ...k) => { let i = 0; while (i + 4 < k.length && u > k[i + 2]) i += 2; return k[i + 1] + (k[i + 3] - k[i + 1]) * sm(k[i], k[i + 2], u); };
const wrap = (a) => Math.atan2(sin(a), cos(a));

/** How far the trunk stands off the floor when it lies on its back and on its front. */
function depth(g, y) {
  if (!g) return [0.14, 0.15]; if (g.userData.deep) return g.userData.deep; const P = g.attributes.position; let a = 0, b = 0;
  for (let i = 0; i < P.count; i++) if (abs(P.getX(i)) < 0.11 && P.getY(i) > y * 0.74 && P.getY(i) < y * 1.12) { a = min(a, P.getZ(i)); b = max(b, P.getZ(i)); } return (g.userData.deep = [0.01 - a, b - 0.015]);
}

/** How a weapon lies in the right hand: turned by (pitch, roll), with its point `at` in the middle of the fist. */
const lay = (pitch, roll, at, fist = [0.004, -0.078, 0.008]) => { const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(pitch, 0, roll, 'ZXY')); return { q, p: new THREE.Vector3(...fist).sub(new THREE.Vector3(...at).applyQuaternion(q)) }; };
export const HOLD = { handgun: lay(H, -0.42, [0, -0.033, 0]), magnum: lay(H, -0.42, [0, -0.033, 0]), knife: lay(H, -0.27, [0, 0.004, 0]), shotgun: lay(H - 0.50, -0.50, [0, -0.014, -0.066], [0.012, -0.072, 0.006]), smg: lay(H, -0.42, [0, -0.033, 0]), spear: lay(H, -0.42, [0, -0.033, 0]) };
/** Points of the two-handed weapons: where they meet the shoulder, where the left hand carries them from below, where they are loaded and how often it goes there; `up` raises the sights to the eye. */
export const LONGS = {
  shotgun: { butt: [0, -0.034, -0.286], fore: [0, -0.0225, 0.272], port: [0, -0.022, 0.060], stroke: 0.07, n: 4, up: 0 },
  smg: { butt: [0, 0.004, -0.262], fore: [0, 0.004, 0.232], port: [0, -0.150, 0.088], stroke: 0, n: 1, up: 0.008, tuck: 0.02 },
  spear: { butt: [0, 0.002, -0.245], fore: [0, 0.004, 0.300], port: [0, 0.030, 0.520], stroke: 0, n: 1, up: 0.004 },
};
export const LONG = LONGS.shotgun;
export const PALM = new THREE.Vector3(-0.007, -0.076, 0.006);
/** Orientation of the left hand from the way its palm faces and its fingers point. */
const palm = (n, d) => { const x = new THREE.Vector3(...n).normalize().negate(), y = new THREE.Vector3(...d).negate(); y.addScaledVector(x, -y.dot(x)).normalize(); return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, new THREE.Vector3().crossVectors(x, y))); };
const PUSH = palm([-0.7, -0.7, 0], [-0.7, 0.7, 0.2]), CUP = palm([0, 1, 0], [-0.92, 0, 0.38]), WRAP = palm([-0.91, -0.42, 0], [-0.2, 0.48, 0.87]), FEED = palm([-0.2, 1, 0.1], [-0.5, 0.35, 0.8]), SLAP = palm([-0.25, 1, 0.2], [-0.7, 0.1, 0.7]), BELT = palm([-1, 0, -0.35], [-0.2, -1, 0.35]);
export const PALMS = { CUP, WRAP, FEED, SLAP, PUSH };
/** A hand flat on the floor, and the bones of each limb that reaches for a point; BL and BR are the back legs of a dog. */
const FLAT = { L: palm([0, -1, 0.1], [-0.15, -0.05, 1]), R: palm([0, 1, -0.1], [0.15, -0.05, 1]) }, PRESS = { L: palm([0, 0, 1], [-0.25, 1, 0.35]), R: palm([0, 0, -1], [0.25, 1, 0.35]) }, LIMB = Object.fromEntries(['L', 'R'].flatMap((s) => [[s, ['arm' + s, 'fore' + s, 'hand' + s]], ['B' + s, ['thigh' + s, 'shin' + s, 'foot' + s]]]));

export class Rig {
  constructor(char) {
    Object.assign(this, char);
    this.names = Object.keys(this.b);
    this.target = Object.fromEntries(this.names.map((n) => [n, new THREE.Quaternion()]));
    this.hip = new THREE.Vector3(); this.hipNow = new THREE.Vector3(); const R = (n) => this.b[n]?.userData.rest ?? v0.set(0, 0, 0); this.chest = R('hips').clone().add(R('spine')).add(R('chest'));
    this.deep = depth(this.mesh?.geometry, this.chest.y); this.ik = []; this.curl = { L: 0, R: 0 }; this.lk = 0; this.lw = 0; this.pump = 0; this.h = (this.b.hips.userData.rest?.y ?? 0.95) / 0.95; this.w = Math.abs(this.b.thighL?.userData.rest.x ?? 0.098) / 0.098; this.ft = Object.fromEntries(['L', 'R'].map((s) => [s, { on: false, w: 0, p: 0, pw: 0, yaw: 0, at: null, now: new THREE.Vector3(s === 'L' ? 0.1 : -0.1, 0.085, 0), want: new THREE.Vector3() }])); this.phase = Math.random(); this.time = Math.random() * 50; this.seed = Math.random() * 100;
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
    if (b.foreS) { const u = max(0, min(1, (v0.set(0, -1, 0).applyQuaternion(this.target.armL).y + 0.3) / 1.1)), j = sin(this.time * 5.1) * 0.05 * u + sin(this.time * 0.8) * 0.04; this.rot('foreS', -1.05 + 1.15 * u + j, 0, 0.10 - 0.25 * u); this.rot('handS', -0.25 + 0.30 * u); }   // the arm that is still his: held against the chest, and stretched out when the great one goes up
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
    this.arm = { id, a, p, q, near, pole: [1, -0.15, -0.45], ...o };
  }
  carry(dt, s) {
    const G = this.arm, W = HOLD[G.id], b = this.b; this.root.updateMatrixWorld(true); this.root.getWorldQuaternion(qr).invert();
    b.chest.getWorldQuaternion(q4).premultiply(qr); pg.set(...G.p); if (G.on) pg.sub(this.chest).applyQuaternion(q4).add(this.root.worldToLocal(b.chest.getWorldPosition(v0))); qg.copy(G.q); if (G.turn) qg.premultiply(q4); pg.sub(v0.set(...G.a).applyQuaternion(qg));
    qh.copy(qg).multiply(q3.copy(W.q).invert()); ph.copy(W.p).applyQuaternion(qh).negate().add(pg); this.solve('R', ph.x, ph.y, ph.z, G.pole, qh.clone(), s);
    const L = G.left; if (!L) { this.lw = 0; return; }
    b.armR.updateMatrixWorld(true); this.root.getWorldQuaternion(qr).invert(); b.handR.getWorldQuaternion(qg).premultiply(qr); this.root.worldToLocal(b.handR.getWorldPosition(pg)).add(v0.copy(W.p).applyQuaternion(qg)); qg.multiply(W.q);      // where the weapon really is, not where it should be
    qh.copy(qg).multiply(L.q); ph.set(...L.p).applyQuaternion(qg).add(pg); if (L.k) { ph.lerp(v0.set(...L.to), L.k); ph.z += 0.05 * sin(L.k * Math.PI); ph.x += 0.03 * sin(L.k * Math.PI); qh.slerp(BELT, L.k); } ph.sub(v0.copy(PALM).applyQuaternion(qh));
    this.lw = min(1, this.lw + dt * 4.5); this.solve('L', ph.x, ph.y, ph.z, L.pole ?? [0.7, -1, -0.1], qh.clone(), max(s, this.lw * this.lw));
  }
  end(dt, k = 14, hipK = k, legK = 32) {
    this.lk += ((this.lookAt ?? 0) - this.lk) * (1 - Math.exp(-dt * 4)); if (abs(this.lk) > 0.01 && this.b.neck) { this.target.head.premultiply(q0.setFromAxisAngle(v0.set(0, 1, 0), this.lk * 0.62)); this.target.neck.premultiply(q0.setFromAxisAngle(v0, this.lk * 0.28)); if (this.target.chest) this.target.chest.premultiply(q0.setFromAxisAngle(v0, this.lk * 0.10)); }
    const sag = this.settle(dt); this.track(dt); this.follow(dt); if (!this.arm) this.lw = 0;
    const s = 1 - Math.exp(-dt * k), h = 1 - Math.exp(-dt * hipK);
    const solved = new Set([...this.ik.map(([s]) => s), ...(this.arm ? ['R', ...(this.arm.left ? ['L'] : [])] : [])].flatMap((s) => LIMB[s])); for (const s of ['L', 'R']) if (this.ft[s].on) for (const n of ['thigh', 'shin', 'foot']) solved.add(n + s); else { this.ft[s].w = 0; this.ft[s].at = null; }
    if (this.ft.L.on) for (const s of ['L', 'R']) if (!this.ft[s].w) this.ankle(s);
    for (const n of this.names) if (!solved.has(n)) this.b[n].quaternion.slerp(this.target[n], n === 'hips' ? h : s);
    this.hipNow.lerp(this.hip, h);
    this.b.hips.position.copy(this.b.hips.userData.rest).add(this.hipNow); this.b.hips.position.y += sag;
    if (this.ft.L.on) { const kf = 1 - Math.exp(-dt * legK); this.plant(dt); this.solveLeg('L', 1, kf); this.solveLeg('R', -1, kf); }
    if (this.ik.length) {
      this.root.updateMatrixWorld(true);
      for (const [side, x, y, z, pole, hand, k] of this.ik) this.solve(side, x, y, z, pole, hand, k ? 1 - Math.exp(-dt * k) : s);
    }
    if (this.arm) this.carry(dt, s);
  }
  solve(side, x, y, z, pole, hand, s) {
    const [up, lo, ha] = LIMB[side].map((n) => this.b[n]), par = up.parent;
    if (!lo) return;
    const t = par.worldToLocal(this.root.localToWorld(v0.set(x, y, z))).sub(up.position);
    par.getWorldQuaternion(q0).invert().multiply(this.root.getWorldQuaternion(q1));           // model -> parent rotation
    const pl = v1.set(pole[0] * (side.endsWith('L') ? 1 : -1), pole[1], pole[2]).applyQuaternion(q0);
    const A = lo.userData.rest, Bv = ha.userData.rest, L1 = A.length(), L2 = Bv.length();
    const d = min(t.length(), (L1 + L2) * 0.995), dir = v2.copy(t).normalize();
    const a = (L1 * L1 - L2 * L2 + d * d) / (2 * d), hgt = Math.sqrt(max(0, L1 * L1 - a * a));
    pl.addScaledVector(dir, -pl.dot(dir)).normalize();
    const elbow = v3.copy(dir).multiplyScalar(a).addScaledVector(pl, hgt);
    const qu = q1.setFromUnitVectors(v4.copy(A).normalize(), elbow.clone().normalize()).clone();
    const ql = q2.setFromUnitVectors(v4.copy(Bv).normalize().applyQuaternion(qu), dir.multiplyScalar(d).sub(elbow).normalize()).multiply(qu).clone();      // the forearm folds out of the upper arm's frame, so it cannot spin
    up.quaternion.slerp(qu, s);
    if (!hand) { lo.quaternion.slerp(qu.clone().invert().multiply(ql), s); ha.quaternion.slerp(q1.identity(), s); return; }
    const want = ql.clone().invert().multiply(q0).multiply(hand.isQuaternion ? hand : q1.setFromEuler(e.set(...hand, 'YXZ'))), ax = v4.copy(Bv).normalize(), tw = q2.set(0, 0, 0, 1), dt = want.x * ax.x + want.y * ax.y + want.z * ax.z;      // the forearm takes half of the hand's roll, as the two bones in it do
    tw.setFromAxisAngle(ax, wrap(2 * Math.atan2(dt, want.w)) * 0.5); lo.quaternion.slerp(qu.clone().invert().multiply(ql).multiply(tw), s); ha.quaternion.slerp(tw.invert().multiply(want), s);
  }
  /** Put an ankle at a model-space point (metres on a 1.0 body); pitch > 0 lifts the heel. The leg is solved after the pelvis has moved, so feet stay planted. */
  foot(s, x, y, z, pitch = 0) { const f = this.ft[s]; f.on = true; y = max(y, 0.125 * sin(pitch), -0.045 * sin(pitch)) + 0.05 * min(0, cos(pitch)); f.want.set(x * this.w, y + 0.085, z).multiplyScalar(this.h); f.pw = pitch; }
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
      const c = (this.phase + k) % 1, was = this.step?.[s] ?? c; (this.step ??= {})[s] = c; if (o.back ? c > was + 0.5 : c < was - 0.5) this.land(o.heavy ?? (run ? 0.55 : 0.35), m);
      const drag = s === 'R' ? o.limp ?? 0 : 0, front = S * (run ? 0.38 : 0.42); let y = 0, z, pit;
      if (c < D) { const v = c / D, roll = sm(0.55, 1, v) * (1 - drag * 0.6); z = front - S * v + roll * (run ? 0.16 : 0.12); y = roll * (run ? 0.14 : 0.10); pit = roll * 0.85 - (1 - sm(0, 0.18, v)) * 0.28 * (1 - drag); }
      else { const u = (c - D) / (1 - D), e = u * u * (3 - 2 * u), z0 = front - S + (run ? 0.16 : 0.12) * (1 - drag * 0.6); z = z0 + (front - z0) * e; y = (o.lift ?? (run ? 0.30 : 0.075)) * sin(Math.PI * Math.pow(u, 0.75)) * (1 - drag * 0.85) + (run ? 0.14 : 0.10) * (1 - e) * (1 - drag * 0.6); pit = (0.85 + (run ? 0.6 : 0)) * (1 - sm(0, 0.75, u)) - 0.28 * sm(0.6, 1, u) * (1 - drag) + drag * 0.45 * sin(Math.PI * u); }
      this.foot(s, (0.075 + (o.wide ?? 0)) * m, y, z, pit);
    }
    const a = this.phase * 2 * Math.PI; this.hip.y -= (run ? 0.055 + 0.035 * cos(2 * a - 2.3) : 0.040 + 0.020 * cos(2 * a)) * this.h + (o.limp ?? 0) * 0.03 * (1 + sin(a + Math.PI)) * 0.5; this.hip.x += (run ? 0.012 : 0.022 + (o.sway ?? 0)) * sin(a) * this.h; return a;
  }
  /** A foot has come down: everything above it arrives a moment later, sinks and springs back. k: how heavy (1 = a big man), side: which foot. */
  land(k, side = 0) { const J = (this.jolt ??= { x: 0, v: 0, s: 0 }); J.v += 34 * k; J.s = side; }
  settle(dt) {
    const J = this.jolt; if (!J || (abs(J.x) < 1e-3 && abs(J.v) < 1e-2)) return 0; const h = min(dt, 0.05) / 4; for (let i = 0; i < 4; i++) { J.v += (-250 * J.x - 16 * J.v) * h; J.x += J.v * h; } const x = max(-0.8, min(1.8, J.x)); if (this.free) {
      this.add('spine', 0.075 * x, 0, -0.025 * x * J.s); this.add('chest', 0.045 * x); this.add('neck', 0.05 * x); this.add('head', 0.06 * x + J.v * 0.0022); if (!this.arm) for (const [s, m] of [['L', 1], ['R', -1]]) { this.add('arm' + s, 0.13 * x, 0, m * 0.04 * x); this.add('fore' + s, -0.10 * x - J.v * 0.003); this.add('hand' + s, J.v * 0.006); }
    } return -0.030 * x * this.h;
  }
  /** Stand with the weight drifting from leg to leg; the feet do not move. */
  stand(t, o = {}) { const k = o.k ?? 1; this.hip.x += sin(t * 0.55 + this.seed) * 0.020 * k; this.hip.y -= 0.012 + abs(sin(t * 0.55 + this.seed)) * 0.006; this.foot('L', 0.095, 0, o.l ?? 0.05); this.foot('R', -0.10, 0, o.r ?? -0.05); }
  solveLeg(s, m, kf) {
    const f = this.ft[s], th = this.b['thigh' + s], sh = this.b['shin' + s], ft = this.b['foot' + s]; if (f.at) { f.now.x = f.want.x; f.now.z = f.want.z; f.now.y += (f.want.y - f.now.y) * kf; } else f.now.lerp(f.want, kf); f.p += (f.pw - f.p) * kf; f.w = min(1, f.w + kf * 0.45);
    const hq = this.b.hips.quaternion, H = v0.copy(th.userData.rest).applyQuaternion(hq).add(this.b.hips.position), A = sh.userData.rest, B = ft.userData.rest, L1 = A.length(), L2 = B.length(), t = v1.copy(f.now).sub(H), d = min(t.length(), (L1 + L2) * 0.9985), dir = t.normalize(), a = (L1 * L1 - L2 * L2 + d * d) / (2 * d), hg = Math.sqrt(max(0, L1 * L1 - a * a));
    const pole = v2.set(0, 0, 1).applyQuaternion(hq).add(v3.set(m * 0.32, 0, 1)); pole.addScaledVector(dir, -pole.dot(dir)).normalize(); const knee = v3.copy(dir).multiplyScalar(a).addScaledVector(pole, hg);
    q0.setFromUnitVectors(v4.copy(A).normalize(), v5.copy(knee).normalize()); q1.setFromUnitVectors(v4.copy(B).normalize(), v5.copy(dir).multiplyScalar(d).sub(knee).normalize());
    th.quaternion.slerp(q2.copy(hq).invert().multiply(q0), f.w); sh.quaternion.slerp(q2.copy(q0).invert().multiply(q1), f.w); ft.quaternion.slerp(q2.copy(q1).invert().multiply(q3.setFromEuler(e.set(f.p, m * 0.14 + f.yaw, 0, 'YXZ'))), f.w);
    const toe = this.b['toe' + s]; if (toe) { q3.setFromEuler(e.set(-min(0.75, max(0, sin(f.p)) * 0.95), 0, 0)); toe.quaternion.slerp(q3, f.w); this.target['toe' + s].copy(toe.quaternion); }
  }
}

// ---------------------------------------------------------------- player
/** The pump goes back as the kick dies away, throws the case, and slams forward. */
const pumping = (shot) => sm(0.26, 0.40, shot) * (1 - sm(0.46, 0.58, shot));
/** st: {move, speed, turn, aim, pitch, weapon, recoil, shot (seconds since), reload, slash, hurt, grabbed, shove, dead, pickup, low, danger} */
export function posePlayer(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, br = sin(t * 1.7), danger = st.danger, id0 = st.weapon, LG = LONGS[id0], long = !!LG, knife = st.weapon === 'knife', run = st.move === 'run', pk = (r.pump = LG?.stroke ? pumping(st.shot ?? 9) : 0), fore = long ? [LG.fore[0], LG.fore[1], LG.fore[2] - pk * LG.stroke] : null;
  if (st.dead) {                                                               // the knees go first, then she pitches forward
    topple(r, st.dead, 1, 0.52, 0.4, 1, 0.40); r.jaw = 0.12; r.curl.R = st.weapon ? 0.8 : 0.3;
    return r.end(dt, st.dead > 1 ? 12 : 22, 22);
  }
  let a = 0, sw = 0, co = 0;
  if (st.move) { a = r.gait(dt, st.speed, { run, back: st.move === 'back', limp: danger * (run ? 0.6 : 0.9) }); sw = sin(a); co = cos(a); } else r.stand(t, { l: 0.07, r: -0.05, k: 1 + danger });
  const mv = st.move ? 1 : 0, drift = sin(t * 0.55 + r.seed), tn = st.turn || 0; r.curl.L = run ? 0.75 : 0.16; r.curl.R = st.weapon ? 0.80 : run ? 0.75 : 0.18; r.jaw = run ? 0.05 + 0.03 * sin(t * 7) : danger * (0.05 + 0.025 * sin(t * 3)); r.lookAt = st.aim ? 0 : (st.look ?? 0) + tn * 0.45;
  r.rot('hips', run ? 0.16 : 0.02 * mv, -co * (run ? 0.16 : 0.11) * mv, -sw * 0.045 * mv + (1 - mv) * drift * 0.030);
  r.rot('spine', (run ? 0.16 : 0.03) + danger * 0.24 + br * 0.008, co * (run ? 0.18 : 0.10) * mv + tn * 0.10, danger * 0.10 + sw * 0.03 * mv - (1 - mv) * drift * 0.035);
  r.rot('chest', (run ? 0.08 : 0.01) + br * 0.014 * (1 + danger * 1.6), co * (run ? 0.18 : 0.09) * mv, 0);
  r.rot('neck', -danger * 0.10 - (run ? 0.10 : 0), 0, 0); r.rot('head', run ? -0.16 : -0.02 - danger * 0.06 + cos(2 * a) * 0.012 * mv, -co * 0.07 * mv + (1 - mv) * (sin(t * 0.4) * 0.16 + sin(t * 0.23 + 2) * 0.14), 0);
  const bar = (z, y) => { r.curl.L = 0.62; r.gun(id0, [0, 0, 0.13], [0, y, z], 1.45, 0.10, 0, { pole: [1, -0.7, 0], left: { p: [0.016, 0.016, fore[2]], q: PUSH, pole: [1, -1, 0] } }); };      // the long gun held across, to keep something off
  if (st.pickup) {                                                             // whatever is in the right hand stays there: the left one takes it
    const u = min(1, st.pickup), k = key(u, 0, 0, 0.36, 1, 0.52, 1, 1, 0), s = st.weapon ? 'L' : 'R', m = s === 'L' ? 1 : -1; r.lookAt = 0; r.curl[s] = u > 0.40 ? 0.7 : 0.1;
    if (st.low) { r.rot('hips', 0.42 * k, -m * 0.18 * k); r.hip.y -= 0.40 * k; r.hip.z -= 0.06 * k; r.foot('L', 0.10, 0, m > 0 ? -0.18 * k : 0.16 * k, m > 0 ? 0.9 * k : 0); r.foot('R', -0.10, 0, m > 0 ? 0.16 * k : -0.18 * k, m > 0 ? 0 : 0.9 * k); r.rot('spine', 0.55 * k); r.rot('chest', 0.12 * k); r.rot('head', -0.15 * k); }
    else { r.rot('hips', 0.10 * k, -m * 0.14 * k); r.hip.y -= 0.03 * k; r.foot('L', 0.10, 0, 0.07 + (m < 0 ? 0 : 0.14 * k)); r.foot('R', -0.10, 0, -0.05 + (m < 0 ? 0.19 * k : 0)); r.rot('spine', 0.22 * k, -m * 0.16 * k); r.rot('head', 0.26 * k); }
    const y = st.low ? key(u, 0, 0.95, 0.36, 0.12, 0.52, 0.14, 1, 0.98) : key(u, 0, 0.95, 0.36, 0.95, 0.52, 0.98, 1, 0.98), z = st.low ? key(u, 0, 0.10, 0.36, 0.36, 0.52, 0.34, 1, 0.12) : key(u, 0, 0.10, 0.36, 0.52, 0.52, 0.48, 1, 0.12);
    r.reach(s, m * key(u, 0, 0.24, 0.36, 0.12, 0.6, 0.13, 1, 0.20), y, z, [0.8, -0.3, -0.7], [-0.9 * k, 0, 0]);
    if (long) r.gun(id0, [0, 0, 0], [-0.20, 1.02, 0.12], 0.10, -0.55 + 0.5 * k, 0, { on: true, pole: [0.8, -0.4, -1] }); else if (m > 0) { r.rot('armR', 0.10 - 0.35 * k, 0, 0.10); r.rot('foreR', -0.35 - 0.3 * k); }
    return r.end(dt, 20);
  }
  if (st.grabbed) {
    r.jaw = 0.22; r.curl.L = r.curl.R = 0.65; r.lookAt = 0;
    r.rot('spine', -0.28 + sin(t * 17) * 0.06, sin(t * 13) * 0.16, 0); r.rot('head', -0.18, sin(t * 11) * 0.3, 0); r.rot('hips', -0.10); r.foot('L', 0.11, 0, 0.10); r.foot('R', -0.11, 0.02, -0.26 + sin(t * 9) * 0.02, 0.35); r.hip.y -= 0.05;
    if (long) bar(0.20 + sin(t * 15) * 0.02, 1.24 + sin(t * 12) * 0.03); else { r.reach('L', 0.13, 1.20 + sin(t * 15) * 0.03, 0.17, [1, -0.7, -0.2], PRESS.L); r.reach('R', -0.13, 1.18 + cos(t * 14) * 0.03, 0.17, [1, -0.7, -0.2], PRESS.R); }
    return r.end(dt, 16);
  }
  if (st.shove >= 0) {                                                          // both palms into its chest, a step behind them
    const u = st.shove, k = u < 0.25 ? u / 0.25 : 1 - sm(0.45, 1, u); r.jaw = 0.3 * k; r.lookAt = 0; r.rot('hips', 0.14 * k); r.rot('spine', 0.34 * k - 0.05); r.rot('chest', 0.05); r.rot('head', -0.25 * k); r.hip.set(0, -0.06, 0.12 * k); r.foot('L', 0.12, 0, 0.26 * k + 0.05); r.foot('R', -0.12, 0, -0.24 * k, 0.3 * k);
    if (long) bar(0.22 + 0.30 * k, 1.28); else { r.reach('L', 0.13, 1.30, 0.17 + 0.42 * k, [1, -0.6, 0], PRESS.L); r.reach('R', -0.13, 1.30, 0.17 + 0.42 * k, [1, -0.6, 0], PRESS.R); } return r.end(dt, 34);
  }
  const port = () => {                                                         // both hands on the long gun, slung across the body and going with the chest
    r.curl.L = 0.62; const q = run ? [-0.09 + co * 0.012, 1.12 + sw * 0.012, 0.23] : [-0.02, 1.13 - danger * 0.03, 0.25];
    r.gun(id0, [0, 0, 0], q, (run ? 1.0 : 1.02) + co * 0.05 * mv, (run ? 0.72 : -0.50 - danger * 0.18) + sw * 0.03 * mv + br * 0.012, 0, { on: true, turn: true, pole: run ? [1, -1, -0.5] : [1, -0.2, -0.4], left: { p: fore, q: CUP } });
  };
  if (st.hurt > 0) { const h = st.hurt; r.jaw = 0.20 * h; r.curl.L = 0.4; r.lookAt = 0; r.foot('L', 0.11, 0, 0.12); r.foot('R', -0.12, 0, -0.22, 0.2); r.hip.set(0, -0.07 * h, -0.07 * h); r.rot('hips', -0.12 * h, 0.2 * h, 0); r.rot('spine', 0.55 * h, 0.4 * h, 0); r.rot('head', 0.25 * h, -0.4 * h, 0); if (long) port(); else { r.reach('L', 0.10, 1.12, 0.20); if (st.weapon) { r.rot('armR', -0.25 * h, 0, -0.45 * h); r.rot('foreR', -0.8 * h); } } return r.end(dt, 26); }

  if (st.aim) r.curl.L = knife ? 0.7 : 0.62;
  if (st.aim && knife) {
    const u = st.slash, low = st.pitch < 0, h = low ? -0.46 : st.pitch > 0 ? 0.20 : 0, on = u > 0, w = on ? key(u, 0, 0, 0.17, 1, 0.42, 0) : 0, c = on ? sm(0.17, 0.44, u) * (1 - sm(0.66, 1, u)) : 0;      // the arm goes back, the hips start it, the blade crosses at a third of the time
    const st2 = on ? sm(0.12, 0.34, u) * (1 - sm(0.70, 1, u)) : 0; r.hip.set(0.02 * w - 0.03 * c, -0.075 - (low ? 0.16 : 0) - 0.075 * st2 + 0.02 * w, -0.07 * w + 0.19 * st2); r.foot('L', 0.12, on ? 0.09 * sin(Math.PI * sm(0.10, 0.36, u)) + 0.05 * sin(Math.PI * sm(0.70, 1, u)) : 0, 0.23 + 0.26 * st2); r.foot('R', -0.13, 0, -0.20, 0.15 + 0.60 * c); r.rot('hips', 0.06 + (low ? 0.12 : 0) + 0.06 * st2, -0.30 - 0.26 * w + 0.60 * c); r.rot('spine', 0.10 + (low ? 0.34 : 0) - 0.10 * w + 0.20 * c, 0.05 - 0.40 * w + 0.45 * c, 0.10 * w - 0.10 * c); r.rot('chest', 0.05, -0.24 * w + 0.38 * c); r.rot('neck', 0.04, 0.10); r.rot('head', -0.06 - (low ? 0.05 : 0), 0.14 + 0.46 * w - 0.95 * c);
    r.gun('knife', [0, 0, 0], [-0.15 - 0.24 * w + key(c, 0, 0, 0.5, 0.18, 1, 0.50), 1.25 + h + 0.30 * w - (low ? 0.12 : 0.24) * c, 0.33 - 0.24 * w + 0.42 * sin(c * Math.PI) + 0.10 * st2], 0.25 - 0.85 * w + 1.05 * c, (low ? -0.30 : 0.32) + 0.25 * w - 0.30 * c, -0.25 - 0.70 * max(w, c), { pole: [0.40 + 0.5 * w, -1, -0.3 + 0.3 * c] });
    r.reach('L', 0.13 + (low ? 0.14 : 0.06) * c, 1.19 + h * 0.75, 0.27 + (low ? 0.10 + 0.14 * c : -0.04 * c), [low ? 0.9 : 0.35, -1, -0.2], WRAP); return r.end(dt, on ? 38 : 14);
  }
  if (st.aim && long) {                                                        // bladed: left shoulder forward, butt in the right one, cheek on the stock
    const pit = st.pitch * 0.55, rc = st.recoil, u = 1 - st.reload, load = st.reload > 0;
    r.hip.set(-0.01, -0.055 + br * 0.002, -0.025 * rc); r.foot('L', 0.13, 0, 0.21); r.foot('R', -0.13, 0, -0.19, 0.04); r.rot('hips', 0.06 - rc * 0.03, -0.34, 0);
    r.rot('spine', 0.10 - pit * 0.42 - rc * 0.09 + br * 0.006, -0.16 + sin(t * 0.9) * 0.010, 0); r.rot('chest', 0.04 - pit * 0.30 - rc * 0.11, -0.10, 0); r.rot('neck', 0.26 - pit * 0.12, 0.20, 0.12); r.rot('head', -0.30 - pit * 0.14 + rc * 0.04, 0.38, 0.16);
    if (load) {                                                                // shells go from the belt into the port under the receiver, four of them
      const n = min(LG.n - 0.001, max(0, (u - 0.10) / 0.78 * LG.n)), c = n % 1, k = u < 0.10 ? sm(0, 0.10, u) : n > LG.n - 0.5 ? 0 : key(c, 0, 1, 0.45, 0, 0.64, 0, 1, 1), push = key(c, 0.42, 0, 0.55, 1, 0.75, 0), w = u < 0.10 ? 1 : sm(0.88, 0.97, u), at = LG.port.map((q, i) => q + (fore[i] - q) * w);
      r.rot('head', 0.38, 0.20, 0.05); r.rot('spine', 0.12, -0.10, 0); r.curl.L = 0.5;
      r.gun(id0, LG.butt, [-0.135, 1.24, 0.13], 0.42, 0.22 + 0.04 * push, 0.55, { on: true, left: { p: at, q: FEED.clone().slerp(CUP, w), k, to: [0.20, 0.99, 0.12], pole: [0.6, -1, -0.1 - 0.9 * k] } });
      return r.end(dt, 13);
    }
    r.gun(id0, LG.butt, [-0.108, 1.412 - LG.up, 0.072 + (LG.tuck ?? 0)], 0, pit + rc * 0.13 - pk * 0.10, 0, { on: true, pole: [1, -0.10, -0.45], left: { p: fore, q: CUP, pole: [1, -0.9, 0] } });
    return r.end(dt, rc > 0.2 ? 60 : 18);
  }
  if (st.aim) {
    const pit = st.pitch * 0.55, rc = st.recoil, tw = -0.10, u = 1 - st.reload;
    r.hip.set(sin(t * 0.8) * 0.006, -0.045 + br * 0.002, -0.02 * rc); r.foot('L', 0.12, 0, 0.17); r.foot('R', -0.12, 0, -0.17, 0.05); r.rot('hips', 0.03, tw * 0.5, 0);
    r.rot('spine', 0.05 - pit * 0.4 - rc * 0.10 + br * 0.006, tw * 0.3 + sin(t * 0.9) * 0.012, 0); r.rot('chest', -pit * 0.3 - rc * 0.13, tw * 0.2, 0); r.rot('head', -pit * 0.35 + 0.04, -tw * 0.9, 0);
    const id = st.weapon ?? 'handgun', hold = [0.030, -0.046, 0.004];
    if (st.reload > 0) {                                                       // the old magazine drops, the left hand brings a fresh one from the belt and drives it home
      const k = key(u, 0.04, 0, 0.34, 1, 0.44, 1, 0.68, 0), w = u < 0.40 ? 1 : sm(0.80, 0.93, u), hit = key(u, 0.68, 0, 0.73, 1, 0.82, 0), to = id === 'magnum' ? [0.030, 0.010, 0.036] : [0, -0.104, -0.014]; r.rot('head', 0.30, 0, 0.06); r.rot('spine', 0.10, 0, 0);
      r.gun(id, [0, 0, 0], [-0.07, 1.27 + 0.025 * hit, 0.31], 0.25, 0.42 + 0.08 * hit, 0.35, { pole: [0.9, -1, -0.2], left: { p: to.map((q, i) => q + (hold[i] - q) * w), q: SLAP.clone().slerp(WRAP, w), k, to: [0.20, 0.99, 0.12], pole: [0.6, -1, -0.1 - 0.9 * k] } });
      return r.end(dt, 16);
    }
    const L = 0.46 - rc * 0.07;
    r.gun(id, [0, 0, 0], [-0.020, 1.425 + sin(pit) * L * (pit < 0 ? 1.35 : 1) + rc * 0.05, cos(pit) * L + (pit < 0 ? 0.10 : 0)], 0, pit + rc * 0.62, 0, { pole: [1, -0.6, -0.4], left: { p: hold, q: WRAP, pole: [0.5, -1, -0.1] } });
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

// ---------------------------------------------------------------- humanoid undead
/** st: {mode, speed, t (0..1 through the action, seconds when falling), len (seconds the action takes), dir (-1: hit from the front), flinch, miss, dist} */
const BIG = new Set(['brute']);
export function poseZombie(r, dt, st, kind) {
  r.begin(); r.time += dt; const t = r.time, sd = r.seed, run = kind === 'runner', brute = BIG.has(kind), fat = kind === 'bloater', mat = kind === 'matron';
  const n1 = sin(t * 0.9 + sd) * 0.5 + sin(t * 1.7 + sd * 2) * 0.5, n2 = sin(t * 1.3 + sd * 3), tw = Math.pow(max(0, sin(t * 2.3 + sd * 5)), 24), m = st.mode, u = st.t ?? 0, len = st.len ?? 1;
  const floored = m === 'dead' && r.floored; if (!floored && !(m === 'rise' && r.back)) r.back = st.dir < 0 ? -1 : 1; r.floored = floored || (m === 'down' && u > 0.6) || (m === 'rise' && u < 0.3);
  if (m === 'dead' || m === 'down' || m === 'lying') {                          // legs give way, the weight goes over, a dull bounce
    topple(r, floored || m === 'lying' ? 9 : u, r.back, brute || fat ? 0.68 : 0.50, sin(sd * 7), sin(sd * 3)); r.jaw = 0.20; r.curl.L = 0.35; r.curl.R = 0.2;
    if (m === 'down' && u > 0.9) { r.add('spine', 0, sin(t * 6) * 0.08, sin(t * 4.3) * 0.06); r.add('head', sin(t * 5) * 0.10, sin(t * 3.3) * 0.25); r.add('foreL', r.back < 0 ? -0.3 - sin(t * 5) * 0.3 : 0); r.add('armR', 0, 0, -0.15 - 0.15 * sin(t * 3.7)); }
    return r.end(dt, u > 0.9 ? 12 : 26, 26);
  }
  if (m === 'rise') { getUp(r, u, r.back, t); r.jaw = 0.1; return r.end(dt, 3 + 10 * sm(0, 0.2, u)); }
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
  if (moving) { const a = r.gait(dt, v, { run: v > 2.4 && (run || brute), back: st.speed < 0, limp, lift: run ? 0.24 : brute ? 0.09 : mat ? 0.03 : 0.035, wide: fat ? 0.05 : brute ? 0.04 : 0.012, sway: fat ? 0.05 : brute ? 0.03 : 0.02, short: mat ? 0.7 : 1, heavy: brute ? (v > 2.4 ? 1.5 : 1.15) : fat ? 1.3 : mat ? 0.35 : run ? 0.7 : 0.6 }); s = sin(a); co = cos(a); }
  else { r.stand(t * 1.3, { l: 0.10, r: -0.07, k: 2.2 }); }
  r.rot('hips', run ? 0.22 : 0.05, -co * (brute ? 0.16 : 0.12), s * (fat ? 0.12 : 0.06) + n1 * 0.03);
  r.rot('spine', (run ? 0.28 : brute ? 0.18 : fat ? -0.05 : 0.16) + n2 * 0.03, co * 0.14 + n1 * 0.06, n1 * 0.07 - s * 0.07);
  r.rot('chest', brute ? 0.16 : 0.06, co * 0.06 + n1 * 0.07, 0.03); r.rot('neck', 0.05 + (limp ? 0.06 * abs(s) : 0), 0, n1 * 0.12); r.rot('head', (run ? -0.40 : -0.10) + n2 * 0.08 + tw * 0.25, n1 * 0.22 + tw * 0.5, 0.16 * sin(sd * 7) + n1 * 0.12 - s * 0.05);
  if (!moving && !hunt && !mat && !run && m !== 'stagger' && m !== 'vomit') {        // nobody dead stands to attention: the weight hangs on one leg, a shoulder drops, the head lolls; each his own way
    const g = sin(sd * 7.3) < 0 ? -1 : 1, a = 0.65 + 0.35 * abs(sin(sd * 3.1)), b = 0.5 + 0.5 * sin(sd * 5.7), side = g > 0 ? 'L' : 'R', off = g > 0 ? 'R' : 'L';
    r.hip.x += g * 0.055 * a; r.hip.y -= 0.018 + 0.030 * b; r.hip.z -= 0.02; r.foot(side, g * 0.105, 0, 0.03); r.foot(off, -g * 0.15, 0, 0.10 + 0.09 * b, 0.18 * b);
    r.add('hips', 0, g * 0.10 * a, -g * 0.10 * a); r.add('spine', 0.12 + 0.16 * b, -g * 0.12, g * 0.17 * a); r.add('chest', 0.10 + 0.08 * b, -g * 0.10, g * 0.06); r.add('neck', 0.12, 0, -g * 0.12); r.add('head', 0.16 + 0.14 * b, g * 0.18, (b > 0.45 ? -1 : 1) * g * 0.30 * a);
  }
  const jit = run ? 0.10 : 0.05;
  if (mat && m !== 'swipe' && m !== 'stagger' && m !== 'recover') {              // she feels her way: one long arm sweeps ahead, the head tilts to listen
    const h = m === 'listen' ? 1 : 0; r.rot('spine', 0.42 - h * 0.30, sin(t * 0.8) * 0.16 * (1 - h)); r.rot('head', -0.30, sin(t * 0.7) * 0.5, h * 0.55 + sin(t * 1.1) * 0.1); r.rot('armL', -1.40 + sin(t * 1.1) * 0.18, 0, -0.10 + sin(t * 1.1) * 0.22); r.rot('foreL', -0.25 + sin(t * 1.7) * 0.10); r.rot('armR', -0.30 + co * 0.2, 0, 0.05); r.rot('foreR', -0.55 - h * 0.9); r.rot('handL', -0.35 + sin(t * 3) * 0.1);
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
    const slack = brute || run ? 0 : sin(sd * 13); if (abs(slack) > 0.25) { const s = slack > 0 ? 'R' : 'L', m = slack > 0 ? -1 : 1, g = near / 0.30, c = slack > 0 ? co : -co; r.rot('arm' + s, -0.22 - 1.10 * g - n2 * 0.12 - c * 0.20, 0, m * (0.10 + 0.06 * n1)); r.rot('fore' + s, -0.30 - 0.25 * g + n1 * 0.1); r.rot('hand' + s, -0.25 - 0.3 * g); r.add('spine', 0, -m * 0.14 * (1 - g), m * 0.07); }   // most of them reach with one arm only until they are close
    if (brute) { const c = v > 2.4 ? 1.5 : 1; r.rot('armL', -0.20 + co * 0.40 * c, 0, 0.10); r.rot('foreL', -0.6 * c); r.rot('armR', 0.05 - co * 0.34 * c, 0, -0.14); r.rot('foreR', -0.25 - 0.5 * (c - 1)); if (c > 1) { r.rot('hips', 0.16, -co * 0.18); r.rot('spine', 0.46, co * 0.22); r.rot('head', -0.50); } }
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
  if (m === 'vomit') {                                                         // the belly swells and it leans back, then everything comes up at once
    const w = sm(0, 0.42, u) * (1 - sm(0.48, 0.56, u)), h = sm(0.48, 0.58, u) * (1 - sm(0.80, 1, u)), j = sin(t * 34) * 0.03 * h; r.foot('L', 0.15, 0, 0.12 + 0.14 * h); r.foot('R', -0.15, 0, -0.12); r.hip.y -= 0.04 * w + 0.09 * h; r.rot('hips', 0.04 - 0.10 * w + 0.16 * h);
    r.rot('spine', -0.05 - 0.36 * w + 0.62 * h + j); r.rot('chest', 0.05 - 0.16 * w + 0.22 * h); r.rot('neck', 0.05 - 0.10 * w); r.rot('head', -0.10 - 0.45 * w - 0.22 * h - j); r.rot('armL', 0.35 * w + 0.45 * h, 0, 0.25 + 0.30 * w + 0.20 * h); r.rot('armR', 0.35 * w + 0.45 * h, 0, -0.25 - 0.30 * w - 0.20 * h); r.rot('foreL', -0.45); r.rot('foreR', -0.45); return r.end(dt, u > 0.46 ? 28 : 12);
  }
  if (m === 'ready') { r.rot('hips', 0.36, 0, 0); r.hip.y = -0.24 * r.h; r.hip.z = -0.06 * r.h; r.foot('L', 0.13, 0, 0.12); r.foot('R', -0.13, 0, -0.18, 0.5); r.rot('spine', 0.42 + sin(t * 40) * 0.01); r.rot('chest', 0.10); r.rot('neck', -0.15); r.rot('head', -0.62); r.rot('armL', 0.62, 0, 0.30); r.rot('armR', 0.62, 0, -0.30); r.rot('foreL', -0.7); r.rot('foreR', -0.7); return r.end(dt, 16); }
  if (m === 'leap') {                                                          // off the back leg, arms thrown ahead, down on whatever is there
    const arm = key(u, 0, 0.4, 0.30, -2.35, 0.70, -2.30, 1, brute ? -0.9 : -1.45), op = key(u, 0, 0.3, 0.4, 0.35, 0.9, -0.10); r.rot('hips', key(u, 0, 0.35, 0.4, 0.55, 1, 0.30)); r.rot('spine', key(u, 0, 0.1, 0.35, -0.05, 0.7, 0.1, 1, 0.45)); r.rot('chest', 0.05); r.rot('head', -0.60);
    r.rot('armL', arm, 0, op); r.rot('armR', arm + 0.1, 0, -op); r.rot('foreL', -0.45); r.rot('foreR', -0.45); r.ft.L.on = r.ft.R.on = false; r.rot('thighL', key(u, 0, -0.6, 0.45, -1.35, 1, -0.75)); r.rot('shinL', key(u, 0, 0.6, 0.45, 1.45, 1, 0.55)); r.rot('thighR', key(u, 0, 0.55, 0.5, 0.35, 1, -0.30)); r.rot('shinR', key(u, 0, 0.15, 0.5, 1.10, 1, 0.80)); r.rot('footR', 0.5); return r.end(dt, 30);
  }
  if (m === 'stagger') {                                                       // the blow lands at once; getting over it takes the rest of the time
    const x = u * len, d = st.dir < 0 ? -1 : 1, k = sm(0, 0.09, x) * (1 - sm(min(0.45, 0.25 / len + 0.15), 1, u)) * (brute || mat ? 0.72 : 1), o = sin(x * 8.5) * Math.exp(-x * 2.6), y = sin(sd * 5 + (r.stag ?? 0)) > 0 ? 1 : -1;
    r.rot('hips', d * 0.22 * k, y * 0.22 * k, 0.10 * o); r.rot('spine', d * 0.58 * k + 0.12 * (1 - k), y * 0.42 * k, y * 0.18 * k + 0.12 * o); r.rot('chest', d * 0.24 * k, y * 0.20 * k); r.rot('neck', d * 0.12 * k); r.rot('head', d * 0.42 * k * (x < 0.12 ? -0.4 : 1) - 0.06, y * 0.35 * k, 0.25 * o);
    r.rot('armL', (d < 0 ? -0.95 : 0.55) * k + 0.05 - 0.35 * o, 0, 0.75 * k); r.rot('armR', (d < 0 ? -0.55 : 0.75) * k + 0.35 * o, 0, -0.85 * k); r.rot('foreL', -0.35 - 0.45 * k); r.rot('foreR', -0.40 - 0.55 * k); r.hip.set(0, -0.09 * k * r.h, 0.10 * k * d * r.h); r.foot('L', 0.13, 0, 0.10 + 0.13 * d * k); r.foot('R', -0.14, 0, -0.07 + 0.13 * d * k, 0.15 * k); return r.end(dt, x < 0.16 ? 34 : 13);
  }
  r.stag = t; flinch(r, st, t, brute || mat ? 0.5 : 1);
  r.end(dt, st.flinch > 0.3 ? 30 : 9);
}
/** A bullet that does not stop it still shakes it. */
function flinch(r, st, t, k) { const q = (st.flinch ?? 0) * k, d = st.dir < 0 ? -1 : 1; if (q < 0.05) return; const y = sin(r.seed + t * 3) > 0 ? 1 : -1; r.add('spine', d * 0.42 * q, y * 0.34 * q); r.add('chest', d * 0.22 * q, y * 0.14 * q); r.add('head', d * 0.40 * q, 0, 0.25 * q); r.add('armL', 0.25 * q, 0, 0.40 * q); r.add('armR', 0.25 * q, 0, -0.40 * q); r.hip.z += d * 0.05 * q; r.hip.y -= 0.03 * q; }
/** The whole figure goes over, backwards (-1) or on its face (1): the knees give, the weight falls as a thing falls, the floor stops it. a, b in -1..1 vary where the limbs end up. */
function topple(r, u, back, T, a = 0, b = 1, wait = 0.14) {
  const x = min(1, max(0, (u - wait) / T)), kn = sm(0, wait + 0.18, u), f = Math.pow(x, 2.2), q = u - wait - T, bo = q > 0 ? Math.exp(-q * 9) * abs(sin(q * 12)) : 0, air = sin(Math.PI * min(1, x)), H0 = r.b.hips.userData.rest.y, lie = H0 - r.deep[back < 0 ? 0 : 1], g = 1 - f, pf = Math.pow(x, 1.5), sd = b > 0 ? 1 : -1; r.free = true;
  if (back < 0) {
    r.rot('hips', -0.10 * kn - 1.44 * pf + bo * 0.10, a * 0.20 * f, a * 0.10 * f); r.hip.set(a * 0.05 * f, -(0.12 * kn * r.h * g + lie * f) + bo * 0.05, (-0.12 * kn - 0.34 * Math.pow(x, 1.2)) * r.h);
    r.foot('L', 0.10 + 0.07 * f, 0.05 * air + f * 0.02, 0.06 * kn + (0.36 - 0.13 * abs(a)) * f, -1.05 * f); r.foot('R', -0.10 - 0.08 * f, 0.02 * air, -0.04 + 0.44 * f, -1.15 * f);
    r.rot('spine', 0.18 * kn * g + 0.24 * air - 0.02 * f - bo * 0.3, 0, a * 0.08); r.rot('chest', -0.10 * kn * g + 0.05 * f); r.rot('neck', 0.25 * air); r.rot('head', -0.25 * kn * g + 0.35 * air + 0.05 * f - bo * 0.9, 0.7 * f * sd, 0.12 * f);
    r.rot('armL', -0.6 * kn * g - 1.0 * air + 0.16 * f - bo, 0, 0.45 * kn + (0.45 + 0.35 * a) * f); r.rot('armR', -0.4 * kn * g - 0.7 * air + 0.16 * f - bo, 0, -0.45 * kn - (0.75 - 0.35 * a) * f); r.rot('foreL', -0.5 * g - 0.15 * f); r.rot('foreR', -0.6 * g - 0.10 * f);
  } else {
    r.rot('hips', 0.18 * kn + 1.36 * f - bo * 0.08, a * 0.20 * f, a * 0.10 * f); r.hip.set(a * 0.05 * f, -(0.42 * kn * r.h * g + lie * f) + bo * 0.04, (0.16 * kn + 0.24 * f) * r.h);
    r.foot('L', 0.10 + 0.05 * f, 0, -0.24 * kn - 0.23 * f, 1.1 * kn + 1.55 * f); r.foot('R', -0.11 - 0.06 * f, 0, -0.26 * kn - 0.21 * f, 1.1 * kn + 1.35 * f);
    r.rot('spine', 0.30 * kn * g - 0.22 * air - 0.02 * f, 0, a * 0.08); r.rot('chest', 0.10 * kn * g); r.rot('neck', -0.05 * f); r.rot('head', 0.35 * kn * g - 0.35 * air - 0.05 * f + bo * 0.5, 1.05 * f * sd, 0);
    const up = [-3.05 * f - 0.6 * air * g - 0.3 * kn * g, -0.10 * f - 0.8 * air * g - 0.3 * kn * g], [L, R] = sd > 0 ? up : [up[1], up[0]]; r.rot('armL', L, 0, (0.35 + 0.15 * a) * f); r.rot('armR', R, 0, -(0.40 - 0.15 * a) * f); r.rot('foreL', -0.4 * g - 0.05); r.rot('foreR', -0.5 * g - 0.05);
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
    r.foot('L', 0.14, 0, key(u, 0, -0.47, 0.28, -0.36, 0.50, 0.16, 1, 0.10), key(u, 0, 2.6, 0.24, 1.3, 0.48, 0)); r.foot('R', -0.13, 0, key(u, 0, -0.47, 0.50, -0.38, 0.72, -0.12, 1, -0.07), key(u, 0, 2.45, 0.30, 1.3, 0.50, 1.2, 0.85, 0));
    r.rot('spine', key(u, 0, -0.02, 0.28, -0.10, 0.52, 0.30, 0.74, 0.50, 1, 0.16)); r.rot('chest', 0.06); r.rot('head', key(u, 0, -0.05, 0.28, -0.45, 0.55, -0.10, 0.78, 0.25, 1, -0.10) + n, key(u, 0, 0.6, 0.2, 0));
    if (u < 0.50) for (const [s, m] of [['L', 1], ['R', -1]]) r.reach(s, m * 0.24, 0.09, h * key(u, 0, 0.78, 0.28, 0.62, 0.5, 0.52), [1, 0.2, -0.7], FLAT[s]); else { r.rot('armL', key(u, 0.5, -1.2, 0.75, -0.8, 1, 0.05), 0, -0.10); r.rot('armR', key(u, 0.5, -1.2, 0.75, -0.65, 1, 0), 0, 0.10); r.rot('foreL', -0.30); r.rot('foreR', -0.40); }
  }
  if (w) r.hip.x += sin(t * 0.7) * 0.02 * w;
}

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
  r.end(dt, 14);
}

/** Each paw keeps its place on the floor while it carries weight, in a turn as well. Walk: one after the other; run: the back pair, the front pair, and a moment in the air. */
const PAWS = [['BL', 0.10, -0.39, 0, 0], ['L', 0.09, 0.19, 0.25, 0.47], ['BR', -0.10, -0.39, 0.5, 0.11], ['R', -0.09, 0.19, 0.75, 0.58]];
export function poseDog(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, m = st.mode, u = st.t ?? 0, w = r.vel?.va ?? 0, v = st.speed, run = v > 1.6, go = max(abs(v), abs(w) * 0.14), k = 45;
  const paw = (s, x, y, z, p = 0) => { const B = s.length > 1; r.ik.push([s, x, max(0, y) + (B ? 0.13 : 0.07), z, B ? [0, 0, 1] : [0, 0, -1], [p, 0, 0], k]); };
  const four = (o = {}) => { for (const [s, x, z] of PAWS) { const B = s.length > 1, g = o[B ? 'back' : 'front'] ?? [0, 0, 0]; paw(s, x + Math.sign(x) * g[0], g[1], z + g[2]); } };
  if (m === 'dead') {
    const x = min(1, u / 0.42), f = x * x, d = sin(Math.PI * x); r.rot('hips', 0.10 * d, 0, 1.50 * f); r.hip.set(0.10 * f, -0.45 * Math.pow(x, 2), 0); r.rot('spine', 0.05, 0.10 * f, 0); r.rot('neck', 0.25 - 0.35 * f, 0, 0.1 * f); r.rot('head', 0.25 * f); r.rot('jaw', 0.45); r.rot('tail', 0.6 * f);
    for (const [s, q] of [['L', 1], ['R', 0.6]]) { r.rot('arm' + s, -1.5 * d - 0.45 * f * q); r.rot('fore' + s, 2.4 * d + 0.25 * f); r.rot('hand' + s, 0.5 * f); r.rot('thigh' + s, -1.1 * d + 0.35 * f * q); r.rot('shin' + s, 1.5 * d + 0.2 * f); r.rot('foot' + s, 0.3 * f); } return r.end(dt, 30);
  }
  r.rot('neck', 0.22 + sin(t * 1.3) * 0.05); r.rot('head', -0.12, sin(t * 0.8 + r.seed) * 0.25 * (run ? 0 : 1)); r.rot('jaw', m === 'chase' || m === 'ready' ? 0.30 + sin(t * 9) * 0.12 : 0.08); r.rot('tail', 0.3, sin(t * 3) * 0.3); r.rot('chest', sin(t * 5.5) * 0.012);
  if (m === 'leap') {                                                          // it leaves the back legs, hangs stretched out, and comes down on the front ones
    const g = sm(0, 0.30, u), e = sm(0.55, 1, u); r.hip.y = 0.05 * e; r.rot('hips', key(u, 0, 0.05, 0.25, -0.38, 1, 0.24)); r.rot('spine', key(u, 0, 0.20, 0.3, -0.18, 1, 0.14)); r.rot('neck', key(u, 0, 0.3, 0.3, 0.05, 0.6, 0.35, 1, 0.1)); r.rot('head', key(u, 0, -0.2, 0.4, -0.30, 1, -0.45)); r.rot('jaw', key(u, 0, 0.3, 0.3, 0.95, 0.85, 0.9, 1, 0.3));
    for (const s of ['L', 'R']) { const j = s === 'L' ? 0 : 0.18; r.rot('arm' + s, key(u, 0, -0.8, 0.3, -1.25 + j, 1, -1.35 + j)); r.rot('fore' + s, key(u, 0, 1.2, 0.2, 0.9, 0.5, 0.20, 1, 0.95)); r.rot('hand' + s, 0.35 * g * (1 - e)); r.rot('thigh' + s, key(u, 0, -0.2, 0.25, 0.95 - j, 0.7, 0.75, 1, -0.45 + j)); r.rot('shin' + s, key(u, 0, 0.3, 0.25, 0.05, 1, 0.55)); r.rot('foot' + s, 0.45 * g); } r.rot('tail', -0.4); return r.end(dt, 34);
  }
  if (m === 'howl') { const k = sm(0, 0.12, u) * (1 - sm(0.88, 1, u)); r.hip.set(0, -0.13 * k, -0.05 * k); r.rot('hips', -0.22 * k); r.rot('spine', -0.10 * k); r.rot('neck', 0.22 - 1.05 * k, sin(t * 2) * 0.08); r.rot('head', -0.12 - 0.42 * k + sin(t * 23) * 0.015); r.rot('jaw', 0.75 * k); r.rot('tail', 0.6); four({ front: [0.04 * k, 0, 0.05 * k], back: [0.03 * k, 0, 0.03 * k] }); return r.end(dt, 16); }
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
/** Four metres of sturgeon. The body is one spring from the skull to the tail: every joint does what the one before it did a moment ago. st: {mode, t 0..1, speed, turn (rad/s), dry (the water has gone)}
 *  Its nose is what the game steers; the rest lies behind it in the basin. */
const FISH = [['chest', 0.10, 0.35], ['spine', 0.16, 0], ['hips', 0, -0.35], ['tl1', 0.24, -0.75], ['tl2', 0.30, -1.2], ['tl3', 0.34, -1.7], ['tl4', 0.42, -2.2]];
export function poseFish(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, m = st.mode, u = st.t ?? 0, F = (r.fish ??= { ph: 0, amp: 0.3, bend: 0, back: -2.0 }), run = min(1, abs(st.speed ?? 0) / 2.4), up = m === 'under' ? 0 : m === 'sink' ? max(0, 1 - u * 1.6) : m === 'emerge' ? sm(0, 0.9, u) : 1; let k = 9, wag = 1, back = -1.95, pitch = 0, lift = 0, roll = 0, side = 0, tail = 0, gape = 0.05 + 0.04 * sin(t * 1.7), fin = 0;
  F.amp += ((0.30 + 0.9 * run) - F.amp) * (1 - Math.exp(-dt * 2.5)); F.ph += dt * (1.6 + 4.6 * run); F.bend += (max(-1, min(1, (st.turn ?? 0) * 0.45)) - F.bend) * (1 - Math.exp(-dt * 4));
  if (st.dry && ['under', 'chase', 'sink', 'emerge', 'stun', 'dead'].includes(m)) {                 // it lies on its belly in what is left, gasps, and every few seconds throws itself over
    const c = (t * 0.62 + r.seed) % 5.6, h = m === 'dead' ? 0 : sm(0, 0.35, c) * (1 - sm(0.8, 1.5, c)), s2 = (((t * 0.62 + r.seed) / 5.6) | 0) % 2 ? 1 : -1; wag = 0.18; side = s2 * 1.5 * h * (c < 0.62 ? 1 : -0.6); lift = 0.30 * sin(PI * sm(0.30, 1.05, c)) * (h > 0 ? 1 : 0); roll = s2 * (0.10 + 0.75 * sm(0.4, 0.9, c) * (1 - sm(1.2, 2.6, c))); gape = 0.20 + 0.40 * max(0, sin(t * 2.2)); fin = 0.5 + 0.3 * sin(t * 5); back = -1.35; k = h > 0.05 ? 20 : 7;
  }
  if (m === 'stun') { const j = sin(t * 47) * 0.05, a = max(0, sin(t * 5.2)); wag = 0.1; side = (sin(t * 5.2) > 0 ? 1 : -1) * 0.95 * a + j; roll = 0.85 + 0.22 * sin(t * 3.1); lift = 0.10 + 0.10 * a; gape = 0.75; fin = 0.9 * sin(t * 13); k = 22; back = st.dry ? -1.35 : 0.15; if (!st.dry && !st.ashore) lift += 0.42; }
  else if (m === 'dead') { const f = sm(0, 1.4, u); wag = 0.15 * (1 - f); roll = 1.35 * f; side = 0.35 * f + 0.6 * sin(u * 9) * Math.exp(-u * 2.2); gape = 0.55 * f; fin = 0.6 * f; lift = -0.03 * f; k = 8; if (!st.dry) back = -1.35; }
  else if (m === 'lash') {                                                    // the head goes out to one side, the body becomes a bow, and it comes round over the rim
    const a = sm(0, 0.42, u) * (1 - sm(0.44, 0.60, u)), h = sm(0.44, 0.58, u) * (1 - sm(0.68, 1, u)); wag = 0.3; side = -1.35 * a + 1.75 * h; pitch = 0.42 + 0.22 * a - 0.12 * h; lift = 0.18 + 0.12 * h; back = -1.75 - 0.25 * a + 0.80 * h; tail = 1.1 * a - 0.8 * h; gape = 0.25 + 0.7 * h; k = u > 0.43 && u < 0.72 ? 30 : 10;
  } else if (m === 'rush') {                                                  // away from the edge, then the whole of it over the edge
    const a = sm(0, 0.40, u) * (1 - sm(0.47, 0.56, u)), h = sm(0.47, 0.60, u); wag = 1.4 * (1 - h); F.ph += dt * 9 * a; pitch = 0.10 + 0.30 * sm(0.42, 0.52, u) * (1 - sm(0.56, 0.66, u)); back = -1.95 - 0.75 * a + 2.10 * h; lift = 0.55 * h + 0.25 * sin(PI * h); gape = 0.9 * h + 0.2 * a; k = 24;
  } else if (m === 'spit') { const a = key(u, 0, 0, 0.42, 1, 0.54, 0), h = key(u, 0.42, 0, 0.54, 1, 1, 0); wag = 0.4; pitch = 0.46 + 0.30 * a - 0.20 * h; lift = 0.16; back = -1.70 - 0.20 * a + 0.30 * h; gape = 0.15 + 0.9 * h; fin = 0.8 * a; side = 0.1 * sin(t * 20) * a; k = u > 0.4 && u < 0.75 ? 26 : 9; }
  else if (!st.dry) { pitch = 0.40 * up + 0.05 * up * sin(t * 1.3); lift = 0.15 * up; back += 0.20 * up; wag = 1 - 0.55 * up; side = 0.18 * up * sin(t * 0.9); gape += 0.10 * up * max(0, sin(t * 2.4)); }
  if (st.deep > 0 && !st.dry && ['chase', 'emerge', 'lash', 'spit'].includes(m)) { const d = st.deep * up; pitch += 0.42 * d; lift += 0.62 * d; back += 0.30 * d; }      // the lower the water, the higher it has to rear to look over the edge
  F.back += (back - F.back) * (1 - Math.exp(-dt * (k * 0.8))); r.hip.set(0, lift + (st.dry || up ? 0 : 0.012 * sin(t * 1.1)), F.back); let sum = 0;
  for (const [n, w, z] of FISH) { const y = wag * F.amp * w * sin(F.ph + z * 1.5), T = n[0] === 't'; const q = T ? -(side * 0.55 + tail) * w - F.bend * w * 1.1 : (n === 'hips' ? side * 0.10 : side * 0.34) + F.bend * w * 0.8; r.rot(n, n === 'hips' ? -pitch * 0.30 : T ? pitch * 0.10 : -pitch * 0.42, y + q, n === 'hips' ? roll : T ? -roll * 0.08 : 0); sum += T ? 0 : y + q; }
  r.rot('head', pitch * 0.62, -wag * F.amp * 0.10 * sin(F.ph + 1.2) + side * 0.22, 0); r.rot('jaw', gape * 0.75); r.rot('barb', 0.10 * sin(t * 1.9) - 0.25 * run, 0, 0.10 * sin(t * 1.3 + 1));
  const f = sin(F.ph * 0.5) * 0.16; r.rot('finL', 0.10 + f * 0.6, 0.25 * run, -0.12 + f + fin * 0.6); r.rot('finR', 0.10 - f * 0.6, -0.25 * run, 0.12 + f - fin * 0.6); r.rot('pelL', 0, 0, f * 0.8); r.rot('pelR', 0, 0, f * 0.8); r.end(dt, k, k);
}
export const poseEnemy = (r, dt, st, kind) => (kind === 'fish' ? poseFish(r, dt, st) : kind === 'dog' ? poseDog(r, dt, st) : kind === 'crawler' ? poseCrawler(r, dt, st) : poseZombie(r, dt, st, kind));
