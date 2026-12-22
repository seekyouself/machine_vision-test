import * as THREE from 'three';
import { character, itemModel, CHARACTER_KINDS } from '../src/models.js';
import { Rig, posePlayer, poseEnemy } from '../src/anim.js';
const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(innerWidth, innerHeight); document.body.append(R.domElement); R.shadowMap.enabled = true;
const S = new THREE.Scene(); S.background = new THREE.Color('#3a3d40'); S.add(new THREE.HemisphereLight('#b8c6d8', '#40362c', 1.4));
const L = new THREE.DirectionalLight('#ffe4c0', 3); L.position.set(3, 5, 4); L.castShadow = true; L.shadow.camera.left = -8; L.shadow.camera.right = 8; L.shadow.mapSize.set(2048, 2048); S.add(L);
const f = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.MeshStandardMaterial({ color: '#555' })); f.rotation.x = -Math.PI / 2; f.receiveShadow = true; S.add(f);
window.show = (list, cam) => {
  const t0 = performance.now();
  list.forEach(([kind, st, x, ry, z = 0, w]) => {
    const r = new Rig(character(kind)); r.root.position.set(x, 0, z); r.root.rotation.y = ry; S.add(r.root);
    if (w) { const g = itemModel(w); g.rotation.x = Math.PI / 2; g.position.set(0, -0.07, 0.012); r.b.handR.add(g); }
    r.phase = 1.0;
    for (let i = 0; i < 80; i++) { const s = { move: null, speed: 0, turn: 0, pitch: 0, recoil: 0, reload: 0, slash: 0, hurt: 0, danger: 0, dir: 1, t: 1, weapon: w, ...st }; const v = s.speed; if (i > 0) s.speed = v * 0.0001 + (v ? 0.051 : 0); kind === 'player' ? posePlayer(r, 1 / 30, s) : poseEnemy(r, 1 / 30, s, kind); }
  });
  const c = new THREE.PerspectiveCamera(30, innerWidth / innerHeight, 0.1, 50); c.position.set(...cam[0]); c.lookAt(...cam[1]); R.render(S, c); return performance.now() - t0;
};
window.items = (ids) => { ids.forEach((id, i) => { const g = itemModel(id); g.position.set((i % 7) * 0.32 - 0.96, 0.02, Math.floor(i / 7) * 0.42 - 0.4); g.rotation.y = 0.6; S.add(g); }); const c = new THREE.PerspectiveCamera(28, innerWidth / innerHeight, 0.05, 50); c.position.set(0, 1.9, 2.2); c.lookAt(0, 0, 0); R.render(S, c); };
window.kinds = CHARACTER_KINDS; window.ready = true;
