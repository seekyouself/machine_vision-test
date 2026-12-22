// Bakes posed victims out of the game's body generator for the pre-rendered sets.
//   cd game/web && node scripts/bodies.mjs <asset_dir>/bodies.json
import { build } from 'esbuild';
import { rmSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const out = process.argv[2];
{
  const r = await build({ stdin: { contents: `
    import * as THREE from 'three'; import { buildBody, instantiate } from './src/body.js'; import { humanBones, humanParts } from './src/models.js'; import { Rig } from './src/anim.js';
    export { THREE, buildBody, instantiate, humanBones, humanParts, Rig };`, resolveDir: process.cwd() }, bundle: true, format: 'esm', write: false });
  const tmp = out + '.lib.mjs'; writeFileSync(tmp, r.outputFiles[0].text);
  const L = await import(pathToFileURL(tmp)); const { THREE } = L; rmSync(tmp);
  const skin = '#8d8778', B = {
    man: { b: [1, 1], o: { skin, hair: '#1d1712', top: '#3c4148', legs: '#23262e', boot: '#15110e', belt: '#15110e' } },
    woman: { b: [0.95, 0.88], o: { skin: '#968c7e', hair: '#2a1a10', hairLong: true, fringe: true, bust: true, girth: 0.88, arm: 0.82, leg: 0.9, top: '#5d4a3c', legs: '#30313a', boot: '#1b1512' } },
    cop: { b: [1.03, 1.05], o: { skin, hair: '#15110d', top: '#1c2433', legs: '#141a26', boot: '#0c0b0a', belt: '#0b0a09', vest: '#14171b', pouch: '#0e1012', holster: '#0b0a09' } },
    medic: { b: [1, 0.97], o: { skin, hair: '#332417', top: '#8c8c84', legs: '#4b5f60', boot: '#5d5a52', apron: '#8f8f87' } },
    patient: { b: [0.98, 0.92], o: { skin: '#928a7a', hair: '#4b4236', girth: 0.9, arm: 0.8, leg: 0.85, top: '#6d8084', shortSleeve: true, legs: '#6d8084', boot: '#8d8778', apron: '#6f8286' } },
    hazmat: { b: [1.03, 1.08], o: { skin: '#8d6f1e', girth: 1.14, arm: 1.25, leg: 1.2, top: '#8d6f1e', legs: '#8d6f1e', boot: '#15130f', highBoot: true, glove: '#15130f', collar: '#6f5716', lips: '#15130f' } },
    worker: { b: [1.02, 1.03], o: { skin, hair: '#24201a', top: '#7c4a18', legs: '#26313b', boot: '#1a130d', highBoot: true, belt: '#15110e' } },
    subject: { b: [1.16, 1.18], o: { skin: '#8f887c', girth: 1.25, arm: 1.3, leg: 1.2, top: '#8f887c', legs: '#857d72', boot: '#857d72', claw: 'R', boils: [['armR', -0.05, 0.03, 0.02, 0.10, '#6b1f1a'], ['chest', -0.14, 0.12, 0.10, 0.06, '#701d18']] } },
    kid: { b: [0.70, 0.74], o: { skin, hair: '#1d1712', top: '#5d2320', legs: '#262b38', boot: '#5d5a52', arm: 0.8, leg: 0.85 } },
  };
  const P = {
    sit: (r) => { r.rot('hips', -0.22, 0, 0.04); r.hip.set(0, -0.80, 0); r.rot('spine', 0.14, 0, 0.05); r.rot('chest', 0.16, 0.05, 0.06); r.rot('neck', 0.35); r.rot('head', 0.42, 0.25, 0.28); r.rot('thighL', -1.36, 0, 0.20); r.rot('shinL', 0.12); r.rot('footL', 0.1, 0, 0.35); r.rot('thighR', -1.72, 0, -0.12); r.rot('shinR', 0.95); r.rot('footR', 0.1, 0, -0.2); r.rot('armL', 0.18, 0, 0.34); r.rot('foreL', -0.35); r.rot('armR', -0.30, 0, 0.02); r.rot('foreR', -1.05, 0.5, 0.3); },
    prone: (r) => { r.rot('hips', 1.52, 0.1, 0); r.hip.set(0, -0.83, 0); r.rot('spine', -0.02, 0.05, 0); r.rot('neck', -0.05); r.rot('head', -0.1, 1.05, 0); r.rot('armL', -2.75, 0, 0.35); r.rot('foreL', -0.25); r.rot('armR', 0.1, 0, -0.45); r.rot('foreR', -0.35); r.rot('thighL', -0.05, 0, 0.18); r.rot('shinL', 0.12); r.rot('footL', 0.9); r.rot('thighR', -0.28, 0, -0.30); r.rot('shinR', 0.75); r.rot('footR', 0.9); },
    supine: (r) => { r.rot('hips', -1.55, 0, 0); r.hip.set(0, -0.82, 0); r.rot('spine', 0.03, 0.06, 0); r.rot('head', 0.05, 0.65, 0.15); r.rot('armL', 0.02, 0, 1.0); r.rot('foreL', -0.4); r.rot('armR', -0.25, 0, -0.25); r.rot('foreR', -1.25, 0.6, 0.6); r.rot('thighL', -0.05, 0, 0.20); r.rot('shinL', 0.12); r.rot('thighR', -0.35, 0, -0.22); r.rot('shinR', 0.75); r.rot('footL', 0.45, 0, 0.3); r.rot('footR', 0.4, 0, -0.3); },
    curl: (r) => { r.rot('hips', 0, 0, 1.52); r.hip.set(0, -0.80, 0); r.rot('spine', 0.42); r.rot('chest', 0.35); r.rot('neck', 0.3); r.rot('head', 0.45); r.rot('thighL', -1.75); r.rot('shinL', 1.9); r.rot('thighR', -1.45); r.rot('shinR', 1.6); r.rot('footL', 0.4); r.rot('footR', 0.4); r.rot('armL', -1.2, 0, -0.2); r.rot('foreL', -1.7); r.rot('armR', -1.35, 0, 0.1); r.rot('foreR', -1.4); },
    slump: (r) => { r.rot('hips', 0.18); r.hip.set(0, -0.44, 0); r.rot('spine', 0.55); r.rot('chest', 0.45, 0, 0.1); r.rot('neck', 0.35); r.rot('head', 0.25, 0.7, 0.2); r.rot('thighL', -1.72, 0, 0.12); r.rot('shinL', 1.5); r.rot('thighR', -1.70, 0, -0.10); r.rot('shinR', 1.62); r.rot('armL', -1.35, 0, 0.35); r.rot('foreL', -0.7); r.rot('armR', 0.15 - 0.9, 0, -0.10); r.rot('foreR', -0.15); },
    float: (r) => { r.rot('hips', 0.06); r.hip.set(0, 0.0, 0); r.rot('spine', 0.18); r.rot('neck', 0.35); r.rot('head', 0.40, 0.15, 0.1); r.rot('thighL', -0.42, 0, 0.06); r.rot('shinL', 0.75); r.rot('footL', 0.7); r.rot('thighR', -0.18, 0, -0.05); r.rot('shinR', 0.42); r.rot('footR', 0.7); r.rot('armL', -0.30, 0, 0.12); r.rot('foreL', -0.45); r.rot('armR', -0.18, 0, -0.10); r.rot('foreR', -0.35); },
    chair: (r) => { r.rot('hips', -0.10); r.hip.set(0, -0.44, 0); r.rot('spine', 0.0); r.rot('chest', -0.05, 0, 0.08); r.rot('neck', -0.35); r.rot('head', -0.40, 0.3, 0.2); r.rot('thighL', -1.50, 0, 0.18); r.rot('shinL', 1.25); r.rot('thighR', -1.46, 0, -0.14); r.rot('shinR', 1.5); r.rot('armL', 0.05, 0, 0.22); r.rot('foreL', -0.15); r.rot('armR', 0.05, 0, -0.20); r.rot('foreR', -0.2); },
  };
  const jobs = { sit_man: 1, sit_woman: 1, sit_cop: 1, sit_medic: 1, sit_worker: 1, prone_man: 1, prone_woman: 1, prone_cop: 1, prone_hazmat: 1, prone_medic: 1, supine_man: 1, supine_hazmat: 1, supine_patient: 1, supine_worker: 1, curl_woman: 1, curl_patient: 1, slump_man: 1, slump_woman: 1, slump_medic: 1, chair_man: 1, chair_woman: 1, sit_hazmat: 1, prone_worker: 1, float_subject: 1, float_man: 1, supine_medic: 1 };
  const res = {}, blood = new THREE.Color(0.055, 0.005, 0.003);
  for (const key in jobs) {
    const [pose, kind] = key.split('_'), d = B[kind], bones = L.humanBones(...d.b);
    const paint = (c, x, y, z, p, smooth) => { const s = smooth(x * 1.2 + 2, y * 0.9 + pose.length, z * 1.6) + 0.5 * smooth(x * 3 + 1, y * 2.7, z * 3) + (Math.abs(x) < 0.2 && y > 0.95 * d.b[0] && y < 1.45 * d.b[0] ? 0.32 : 0); if (s > 0.62) c.lerp(blood, Math.min(1, (s - 0.62) * 7) * 0.92); };
    const c = L.instantiate(L.buildBody({ bones, parts: L.humanParts(bones, d.o), cell: 0.0105, paint }), new THREE.MeshBasicMaterial());
    const r = new L.Rig(c); r.begin(); P[pose](r); r.hip.y *= d.b[0]; r.end(10, 14); c.root.updateMatrixWorld(true); c.mesh.skeleton.update();
    const n = c.mesh.geometry.attributes.position.count, v = new THREE.Vector3(), pos = [], col = [], ca = c.mesh.geometry.attributes.color; let lo = 9;
    for (let i = 0; i < n; i++) { c.mesh.getVertexPosition(i, v); lo = Math.min(lo, v.y); pos.push(v.x, v.y, v.z); col.push(ca.getX(i), ca.getY(i), ca.getZ(i)); }
    const seated = pose === 'slump' || pose === 'chair', k = (a, m) => a.map((x) => Math.round(x * m) / m);
    if (!seated) for (let i = 1; i < pos.length; i += 3) pos[i] = Math.max(0, pos[i] - lo - 0.018);
    res[key] = { pos: k(pos, 1e4), col: k(col, 1e3), idx: Array.from(c.mesh.geometry.index.array) };
    console.log(key, n);
  }
  writeFileSync(out, JSON.stringify(res));
}
