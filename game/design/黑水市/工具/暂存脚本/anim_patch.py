p='/home/user/machine_vision-test/game/web/src/anim.js'
s=open(p).read()
a=s.index("  /** Shared leg cycle."); b=s.index("// ---------------------------------------------------------------- player")
legs='''  /** Put an ankle at a model-space point (metres on a 1.0 body); pitch > 0 lifts the heel. The leg is solved after the pelvis has moved, so feet stay planted. */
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
  }
}
const sm = (a, b, x) => { const t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

'''
s=s[:a]+legs+s[b:]
s=s.replace("const e = new THREE.Euler(), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion();","const e = new THREE.Euler(), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), q3 = new THREE.Quaternion();")
s=s.replace("v4 = new THREE.Vector3();","v4 = new THREE.Vector3(), v5 = new THREE.Vector3();")
s=s.replace("this.ik = []; this.phase = Math.random() * 6;","this.ik = []; this.h = (this.b.hips.userData.rest?.y ?? 0.95) / 0.95; this.w = Math.abs(this.b.thighL?.userData.rest.x ?? 0.098) / 0.098; this.ft = Object.fromEntries(['L', 'R'].map((s) => [s, { on: false, w: 0, p: 0, pw: 0, now: new THREE.Vector3(s === 'L' ? 0.1 : -0.1, 0.085, 0), want: new THREE.Vector3() }])); this.phase = Math.random();")
s=s.replace("this.hip.set(0, 0, 0); this.ik.length = 0; }","this.hip.set(0, 0, 0); this.ik.length = 0; this.ft.L.on = this.ft.R.on = false; }")
s=s.replace("  end(dt, k = 14, hipK = k) {\n","  end(dt, k = 14, hipK = k, legK = 32) {\n")
s=s.replace("const solved = new Set(this.ik.flatMap(([s]) => ['arm' + s, 'fore' + s, 'hand' + s]));","const solved = new Set(this.ik.flatMap(([s]) => ['arm' + s, 'fore' + s, 'hand' + s])); for (const s of ['L', 'R']) if (this.ft[s].on) for (const n of ['thigh', 'shin', 'foot']) solved.add(n + s); else this.ft[s].w = 0;")
s=s.replace("add(this.hipNow);\n","add(this.hipNow);\n    if (this.ft.L.on) { const kf = 1 - Math.exp(-dt * legK); this.solveLeg('L', 1, kf); this.solveLeg('R', -1, kf); }\n")
# ---- player
a=s.index("export function posePlayer"); b=s.index("  if (st.pickup) {")
s=s[:a]+'''export function posePlayer(r, dt, st) {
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
  const mv = st.move ? 1 : 0, drift = sin(t * 0.55 + r.seed);
  r.rot('hips', run ? 0.16 : 0.02 * mv, -co * (run ? 0.16 : 0.11) * mv, -sw * 0.045 * mv + (1 - mv) * drift * 0.030);
  r.rot('spine', (run ? 0.16 : 0.03) + danger * 0.24 + br * 0.008, co * (run ? 0.18 : 0.10) * mv, danger * 0.10 + sw * 0.03 * mv - (1 - mv) * drift * 0.035);
  r.rot('chest', (run ? 0.08 : 0.01) + br * 0.014 * (1 + danger * 1.6), co * (run ? 0.18 : 0.09) * mv, 0);
  r.rot('neck', -danger * 0.10 - (run ? 0.10 : 0), 0, 0); r.rot('head', run ? -0.16 : -0.02 - danger * 0.06 + cos(2 * a) * 0.012 * mv, -co * 0.07 * mv + (1 - mv) * (sin(t * 0.4) * 0.16 + sin(t * 0.23 + 2) * 0.14), 0);
'''+s[b:]
s=s.replace('''    r.rot('hips', 0.55 * k); r.hip.y -= 0.38 * k; r.rot('thighL', -1.5 * k); r.rot('shinL', 1.75 * k); r.rot('thighR', -0.55 * k); r.rot('shinR', 1.7 * k); r.rot('footL', -0.3 * k); r.rot('spine', 0.5 * k);''','''    r.rot('hips', 0.42 * k); r.hip.y -= 0.40 * k; r.hip.z -= 0.06 * k; r.foot('L', 0.10, 0, 0.16 * k, 0); r.foot('R', -0.10, 0.07 * k, -0.20 * k, 0.9 * k); r.rot('spine', 0.55 * k); r.rot('head', -0.15 * k);''')
s=s.replace('''r.rot('hips', -0.08); r.rot('thighR', 0.3); r.rot('shinR', 0.3);''','''r.rot('hips', -0.10); r.foot('L', 0.11, 0, 0.10); r.foot('R', -0.11, 0.02, -0.26 + sin(t * 9) * 0.02, 0.35); r.hip.y -= 0.05;''')
s=s.replace('''  if (st.hurt > 0) { r.rot('spine', 0.45 * st.hurt, 0.4 * st.hurt, 0);''','''  if (st.hurt > 0) { r.foot('L', 0.11, 0, 0.12); r.foot('R', -0.12, 0, -0.22, 0.2); r.hip.set(0, -0.07 * st.hurt, -0.07 * st.hurt); r.rot('hips', -0.12 * st.hurt, 0.2 * st.hurt, 0); r.rot('spine', 0.55 * st.hurt, 0.4 * st.hurt, 0);''')
s=s.replace('''r.rot('hips', 0, -0.35, 0); r.rot('thighL', -0.38, 0.1); r.rot('shinL', 0.42); r.rot('thighR', 0.25); r.rot('shinR', 0.35); r.hip.y -= 0.06;''','''r.hip.set(0, -0.075, 0.05 * sin(min(1, s) * Math.PI)); r.foot('L', 0.10, 0, 0.24 + (s > 0 ? 0.06 : 0)); r.foot('R', -0.13, 0, -0.18, s > 0 ? 0.45 * sin(s * Math.PI) : 0.1); r.rot('hips', 0.04, -0.35, 0);''')
s=s.replace('''r.rot('hips', 0, tw * 0.5, 0); r.rot('thighL', -0.24, 0.08); r.rot('shinL', 0.22); r.rot('thighR', 0.18); r.rot('shinR', 0.16); r.rot('footR', -0.2); r.hip.y -= 0.025;''','''r.hip.set(sin(t * 0.8) * 0.006, -0.045 + br * 0.002, -0.02 * rc); r.foot('L', 0.12, 0, 0.17); r.foot('R', -0.12, 0, -0.17, 0.05); r.rot('hips', 0.03, tw * 0.5, 0);''')
s=s.replace("rc * 0.10, tw * 0.3, 0)","rc * 0.10 + br * 0.006, tw * 0.3 + sin(t * 0.9) * 0.012, 0)")
a=s.index("  // relaxed arms"); b=s.index("const H = Math.PI / 2;")
s=s[:a]+'''  // relaxed arms: the forearm trails the upper arm
  const lag = cos(a - 0.55);
  if (long) { r.reach('R', -0.16, 0.98 + sw * 0.015, 0.16 + co * 0.02 * mv, [1, -0.3, -0.8], [-1.05, 0.95, 0]); r.reach('L', 0.15, 1.16 + sw * 0.02, 0.29 + co * 0.02 * mv, [1, -1, -0.3], [-1.3, 0, 0.6]); }
  else {
    const A = run ? 0.70 : 0.36; r.rot('armL', mv ? co * A + (run ? 0.12 : 0) : 0.05, 0, run ? 0.02 : -0.10); r.rot('foreL', run ? -1.45 + lag * 0.25 : -0.24 - mv * (0.18 - lag * 0.16)); r.rot('handL', -0.05, 0, 0.05);
    r.rot('armR', mv ? -co * A * 0.9 + (run ? 0.12 : 0) : 0.07, 0, run ? -0.02 : 0.10); r.rot('foreR', run ? -1.45 - lag * 0.25 : -0.30 - (st.weapon ? 0.12 : 0) - mv * (0.16 + lag * 0.14)); r.rot('handR', -0.08);
    if (danger > 0.5 && !run) r.reach('L', 0.06, 1.10 + br * 0.008, 0.17, [1, -0.5, -0.4]);
  }
  r.end(dt, run ? 18 : 13);
}
'''+s[b:]
# ---- zombies
a=s.index("/** st: {mode, speed, t (0..1 through the action), dir} */"); b=s.index("  const jit = run")
s=s[:a]+'''/** st: {mode, speed, t (0..1 through the action), dir} */
const BIG = new Set(['brute', 'tyrant']);
export function poseZombie(r, dt, st, kind) {
  r.begin(); r.time += dt; const t = r.time, sd = r.seed, run = kind === 'runner', brute = BIG.has(kind), fat = kind === 'bloater', mat = kind === 'matron';
  const n1 = sin(t * 0.9 + sd) * 0.5 + sin(t * 1.7 + sd * 2) * 0.5, n2 = sin(t * 1.3 + sd * 3), tw = Math.pow(max(0, sin(t * 2.3 + sd * 5)), 24), m = st.mode, u = st.t ?? 0;
  if (m === 'dead' || m === 'down' || m === 'lying') {                          // legs give way, the weight goes over, a dull bounce
    const back = st.dir < 0 ? -1 : 1, kn = sm(0, 0.30, u), f = Math.pow(min(1, max(0, u - 0.18) / (brute ? 0.75 : 0.50)), 2.2), q = u - 0.18 - (brute ? 0.75 : 0.50), b = q > 0 ? Math.exp(-q * 8) * 0.12 * abs(sin(q * 13)) : 0, lean = sin(sd * 7) * 0.22;
    r.rot('hips', back * (0.15 * kn + 1.33 * f - b), lean * f, lean * 0.5 * f); r.hip.set(lean * 0.2 * f, (-0.26 * kn - 0.54 * f * (fat ? 0.86 : 1)) * (0.5 + r.h * 0.5), 0.26 * back * f);
    const kl = kn * (1 - f); r.rot('thighL', -0.75 * kl - 0.25 * f, 0, 0.12); r.rot('shinL', 1.25 * kl + (0.35 + 0.3 * abs(sin(sd))) * f); r.rot('thighR', -0.55 * kl + 0.08 * f, 0, -0.12); r.rot('shinR', 1.2 * kl + 0.12 * f); r.rot('footL', 0.5 * f); r.rot('footR', 0.6 * f);
    r.rot('spine', back * -0.12 * f + 0.2 * kl, 0, lean * 0.4); r.rot('armL', back * -0.5 * f + (back > 0 ? -1.8 * f : 0) - 0.5 * kl, 0, 0.55 * f); r.rot('armR', 0.2 - 0.4 * kl, 0, -0.80 * f); r.rot('foreL', -0.35); r.rot('foreR', -0.7 * f); r.rot('head', back * -0.25 * kl + 0.05, 0.65 * f * (sin(sd * 3) > 0 ? 1 : -1), 0.2 * f);
    if (m === 'down') { r.rot('spine', 0, sin(t * 6) * 0.1, 0); r.rot('foreL', -0.6 + sin(t * 5) * 0.3); }
    return r.end(dt, 16, 18);
  }
  if (m === 'eat') {
    r.rot('hips', 0.75); r.hip.set(0, -0.52 * r.h, 0); r.rot('thighL', -1.75, 0, 0.25); r.rot('shinL', 2.0); r.rot('thighR', -1.4, 0, -0.25); r.rot('shinR', 2.1); r.rot('footL', -0.3); r.rot('footR', -0.6);
    const tug = max(0, sin(t * 1.9 + sd)); r.rot('spine', 0.50 + sin(t * 3) * 0.06 - tug * 0.18, sin(t * 1.1) * 0.12); r.rot('head', 0.35 + sin(t * 7) * 0.12 - tug * 0.35, sin(t * 2.2) * 0.2 + tug * 0.3); r.rot('armL', -0.95 + sin(t * 4) * 0.12, 0, 0.1); r.rot('armR', -0.95 - sin(t * 4) * 0.12, 0, -0.1); r.rot('foreL', -0.4 - tug * 0.5); r.rot('foreR', -0.4 - tug * 0.4);
    return r.end(dt, 8);
  }
  const moving = st.speed > 0.05, limp = run || brute || mat ? 0 : 0.55 + 0.4 * abs(sin(sd * 11)); let s = 0, co = 0;
  if (moving) { const a = r.gait(dt, st.speed, { run: run || (brute && st.speed > 2.4), limp, lift: run ? 0.24 : brute ? 0.09 : mat ? 0.03 : 0.035, wide: fat ? 0.05 : brute ? 0.04 : 0.012, sway: fat ? 0.05 : brute ? 0.03 : 0.02, short: mat ? 0.7 : 1 }); s = sin(a); co = cos(a); }
  else { r.stand(t * 1.3, { l: 0.10, r: -0.07, k: 2.2 }); }
  r.rot('hips', run ? 0.22 : 0.05, -co * (brute ? 0.16 : 0.12), s * (fat ? 0.12 : 0.06) + n1 * 0.03);
  r.rot('spine', (run ? 0.28 : brute ? 0.18 : fat ? -0.05 : 0.16) + n2 * 0.03, co * 0.14 + n1 * 0.06, n1 * 0.07 - s * 0.07);
  r.rot('chest', brute ? 0.16 : 0.06, co * 0.06 + n1 * 0.07, 0.03); r.rot('neck', 0.05 + (limp ? 0.06 * abs(s) : 0), 0, n1 * 0.12); r.rot('head', (run ? -0.40 : -0.10) + n2 * 0.08 + tw * 0.25, n1 * 0.22 + tw * 0.5, 0.16 * sin(sd * 7) + n1 * 0.12 - s * 0.05);
'''+s[b:]
s=s.replace('''  if (m === 'chase' || m === 'grab') {
    const g = m === 'grab' ? 1 : 0;''','''  if (mat && m !== 'swipe' && m !== 'stagger') {                                 // she feels her way: one long arm sweeps ahead, the head tilts to listen
    const h = m === 'listen' ? 1 : 0; r.rot('spine', 0.42 - h * 0.30, sin(t * 0.8) * 0.16 * (1 - h)); r.rot('head', -0.30, sin(t * 0.7) * 0.5, h * 0.55 + sin(t * 1.1) * 0.1); r.rot('armL', -0.95 + sin(t * 1.1) * 0.18, 0, -0.10 + sin(t * 1.1) * 0.22); r.rot('foreL', -0.25 + sin(t * 1.7) * 0.10); r.rot('armR', -0.30 + co * 0.2, 0, 0.05); r.rot('foreR', -0.55 - h * 0.9); r.rot('handL', -0.35 + sin(t * 3) * 0.1);
    return r.end(dt, 8);
  }
  if (m === 'chase' || m === 'grab') {
    const g = m === 'grab' ? 1 : 0;''')
s=s.replace("+ s * (run ? 0.6 : 0.06), 0, -0.20)","+ co * (run ? 0.6 : 0.08), 0, -0.20)").replace("- s * (run ? 0.6 : 0.06), 0, 0.20)","- co * (run ? 0.6 : 0.08), 0, 0.20)")
s=s.replace("if (brute) { r.rot('armL', -0.35 - s * 0.35, 0, -0.05); r.rot('foreL', -0.6); r.rot('armR', 0.05 + s * 0.3, 0, 0.0);","if (brute) { r.rot('armL', -0.20 + co * 0.40, 0, 0.06); r.rot('foreL', -0.6); r.rot('armR', 0.05 - co * 0.34, 0, -0.10);")
s=s.replace("r.rot('armL', 0.05 + n1 * 0.08 - s * 0.12, 0, 0.04)","r.rot('armL', 0.05 + n1 * 0.08 + co * 0.14, 0, 0.04)").replace("r.rot('armR', 0.0 - n1 * 0.08 + s * 0.12, 0, -0.04)","r.rot('armR', 0.0 - n1 * 0.08 - co * 0.14, 0, -0.04)")
s=s.replace("r.rot('foreR', -0.9 * w + 0.7 * h); r.rot('thighL', -0.4 * h - 0.1); r.rot('shinL', 0.35 * h);","r.rot('foreR', -0.9 * w + 0.7 * h); if (mat) { r.rot('armL', -0.6 * w - 0.9 * h, 0, 1.5 * w - 1.5 * h); r.rot('foreL', -0.8 * w + 0.6 * h); } r.foot('L', 0.13, 0, 0.12 + 0.20 * h); r.foot('R', -0.13, 0, -0.16, 0.5 * h); r.hip.y -= 0.06 * h; r.hip.z += 0.10 * h; r.rot('hips', 0.05 + 0.12 * h, -0.2 * w + 0.45 * h, 0);")
s=s.replace("r.rot('thighL', -0.9); r.rot('shinL', 1.2); r.rot('thighR', 0.6); r.rot('shinR', 0.5); return r.end(dt, 20); }","r.ft.L.on = r.ft.R.on = false; r.rot('thighL', -0.9); r.rot('shinL', 1.2); r.rot('thighR', 0.6); r.rot('shinR', 0.5); return r.end(dt, 20); }")
s=s.replace("r.rot('thighR', 0.35 * k); return r.end(dt, 22); }","r.foot('L', 0.12, 0, 0.10 - 0.10 * k * st.dir); r.foot('R', -0.13, 0.05 * sin(k * 3.1), -0.05 - 0.30 * k * (st.dir > 0 ? 1 : -1), 0.2 * k); r.hip.set(0, -0.06 * k, -0.10 * k * st.dir); return r.end(dt, 22); }")
s=s.replace("export const poseEnemy = (r, dt, st, kind) => (kind","""/** The thing in the basin: a trunk standing out of the water. */
export function poseLeech(r, dt, st) {
  r.begin(); r.time += dt; const t = r.time, m = st.mode, u = st.t ?? 0, w = sin(t * 1.6), w2 = sin(t * 2.3 + 1); r.hip.y = st.rise;
  r.rot('hips', 0.05 + w * 0.05, w2 * 0.10, w * 0.10); r.rot('spine', 0.10 + w2 * 0.06, 0, -w * 0.12); r.rot('chest', 0.12 + w * 0.05); r.rot('neck', 0.2); r.rot('head', -0.35 + w * 0.10, w2 * 0.25, w * 0.2);
  r.rot('armL', -0.9 + w * 0.25, 0, 0.35); r.rot('foreL', -0.7 + w2 * 0.25); r.rot('armR', -0.8 - w * 0.25, 0, -0.35); r.rot('foreR', -0.8 - w2 * 0.2);
  if (m === 'lash') { const a = u < 0.45 ? u / 0.45 : 1, h = u < 0.45 ? 0 : min(1, (u - 0.45) / 0.16); r.rot('spine', -0.40 * a + 1.05 * h); r.rot('chest', -0.2 * a + 0.5 * h); r.rot('armL', -2.4 * a + 1.1 * h, 0, 0.3); r.rot('armR', -2.4 * a + 1.1 * h, 0, -0.3); r.rot('foreL', -0.9 * a + 0.8 * h); r.rot('foreR', -0.9 * a + 0.8 * h); r.rot('head', -0.4); return r.end(dt, h && u < 0.8 ? 26 : 9); }
  if (m === 'spit') { const a = u < 0.5 ? u * 2 : 2 - u * 2; r.rot('spine', u < 0.5 ? -0.4 * a : 0.4 * a); r.rot('head', u < 0.5 ? -0.6 * a : 0); }
  if (m === 'stun') { r.rot('spine', 0.75 + sin(t * 31) * 0.05); r.rot('head', 0.5 + sin(t * 27) * 0.1, 0.3); r.rot('armL', -1.3 + sin(t * 37) * 0.08, 0, 0.2); r.rot('armR', -1.2 + sin(t * 33) * 0.08, 0, -0.2); return r.end(dt, 20); }
  if (m === 'dead') { const f = min(1, u); r.rot('spine', 0.8 * f, 0, 0.4 * f); r.rot('head', 0.6 * f); r.rot('armL', -1.6, 0, 0.5); r.rot('armR', -1.0, 0, -0.6); }
  r.end(dt, 9);
}
export const poseEnemy = (r, dt, st, kind) => (kind === 'leech' ? poseLeech(r, dt, st) : kind""")
open(p,'w').write(s)
