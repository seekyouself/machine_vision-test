// Measures how the player holds each weapon, on the bare skeleton: node test/hands.mjs [state filter]
// Left palm to the pump (to the gripping hand for pistols), butt to the shoulder, the bend of both wrists and how deep forearms and hands sink into the trunk. Fails when the left hand leaves the pump by more than 1.5 cm once it has settled there.
import * as THREE from 'three'; import { readFileSync } from 'node:fs'; import * as A1 from '../src/anim.js'; import * as A2 from '../src/anim2.js'; const A = { ...A1, ...A2 }; import { play, state, WEAPON } from './states.mjs';
const only = process.argv[2], raw = readFileSync('assets/people/player.bin'), { bones } = JSON.parse(raw.subarray(4, 4 + raw.readUInt32LE(0)).toString());
function skeleton() { const b = {}, at = {}, root = new THREE.Group(); for (const [n, up, p] of bones) { const o = (b[n] = new THREE.Bone()), q = up ? at[up] : [0, 0, 0]; at[n] = p; o.position.set(p[0] - q[0], p[1] - q[1], p[2] - q[2]); o.userData.rest = o.position.clone(); (up ? b[up] : root).add(o); } return { root, b, kind: 'player' }; }
const V = (...a) => new THREE.Vector3(...a), deg = (r) => (r * 57.3).toFixed(0), cm = (m) => (m * 100).toFixed(1);
const free = /reload|pick/, S = {}; for (const n of ['stand', 'walk', 'run', 'back', 'turn', 'limp', 'limprun', 'hurtstand', 'hurt', 'grabbed', 'shove', 'aim', 'up', 'down', 'raise', 'lower', 'aimturn', 'fire', 'reload', 'picklow', 'pickhigh']) S['shot' + n] = 1; for (const w of ['smg', 'spear']) for (const n of ['stand', 'walk', 'run', 'aim', 'up', 'down', 'fire', 'reload', 'gstand', 'gwalk', 'gaim']) S[w + n] = 1; for (const w of ['gun', 'mag']) for (const n of ['aim', 'up', 'down', 'raise', 'fire', 'reload']) S[w + n] = 1; for (const n of ['stand', 'walk', 'run', 'aim', 'slash', 'slashlow']) S['knife' + n] = 1;
let bad = 0;
for (const name of Object.keys(S).filter((n) => !only || n.match(only))) {
  const rig = new A.Rig(skeleton()), W = A.HOLD[state(name).id], LG = A.LONGS[state(name).id], long = !!LG, b = rig.b, at = (o, p) => rig.root.worldToLocal(o.localToWorld(p)); let gap = 0, all = 0, butt = 0, wr = 0, wl = 0, deep = 0, where = '';
  rig.seed = 5; play(A, rig, 'player', name, (x) => {
    const inv = rig.root.matrixWorld.clone().invert(), hand = inv.clone().multiply(b.handR.matrixWorld), gun = hand.multiply(new THREE.Matrix4().compose(W.p, W.q, V(1, 1, 1))), L = rig.arm?.left;
    if (L && !L.k) { const g = at(b.handL, A.PALM.clone()).distanceTo(V(...L.p).applyMatrix4(gun)); all = Math.max(all, g); if (rig.lw >= 1) gap = Math.max(gap, g); }
    if (long && /aim|up|down|fire/.test(name)) butt = Math.max(butt, V(...LG.butt).applyMatrix4(gun).distanceTo(at(b.armR, V(0.045, 0.02, 0.10))));
    for (const [s, k] of [['R', 'R'], ['L', 'L']]) { const f = b['hand' + s].userData.rest.clone().normalize(), a = f.clone().applyQuaternion(b['hand' + s].quaternion).angleTo(f); if (k === 'R') wr = Math.max(wr, a); else wl = Math.max(wl, a); }
    for (const s of ['R', 'L']) for (const [n, p, r] of [['hand', V(0, -0.05, 0), 0.03], ['fore', b['hand' + s].userData.rest.clone().multiplyScalar(0.5), 0.035], ['hand', V(0, 0, 0), 0.028]]) for (const [t, y0, y1, w, d, z] of [['chest', -0.06, 0.13, 0.150, 0.125, 0.018], ['hips', 0.0, 0.10, 0.165, 0.13, 0]]) { const q = b[t].worldToLocal(b[n + s].localToWorld(p.clone())); if (q.y < y0 || q.y > y1) continue; const e = Math.hypot(q.x / (w + r), (q.z - z) / (d + r)), h = (1 - e) * (d + r); if (h > deep) { deep = h; where = `${n}${s} in ${t} @${(x / 60).toFixed(2)}`; } }
  });
  const ok = !long || gap <= 0.015; if (!ok) bad++; console.log(ok ? '✓' : '✗', name.padEnd(14), `left palm off by ${cm(gap)} cm (${cm(all)} while taking hold)`, long && butt ? `butt ${cm(butt)} cm from the shoulder` : '', `wrists R ${deg(wr)}° L ${deg(wl)}°`, deep > 0.01 ? `${where} ${cm(deep)} cm deep` : '');
}
console.log(bad ? `${bad} 项失败` : '全部通过'); process.exit(bad ? 1 : 0);
