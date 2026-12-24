// Blood, smoke, muzzle flash, acid and gas.
import * as THREE from 'three';
const radial = (stops) => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); stops.forEach(([o, s]) => g.addColorStop(o, s)); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); };
const splat = () => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#fff'; for (let i = 0; i < 46; i++) { const a = Math.random() * 6.28, r = Math.pow(Math.random(), 1.6) * 52, s = (1 - r / 62) * 17 * (0.4 + Math.random() * 0.7) + 1.5; x.globalAlpha = 0.9; x.beginPath(); x.arc(64 + Math.cos(a) * r, 64 + Math.sin(a) * r, s, 0, 7); x.fill(); } return new THREE.CanvasTexture(c); };

/** The floor in the photographs is only known to a centimetre or two: what lies on it is compared as if it were 5 cm closer, or it shows in stripes. */
const nearer = (s) => { s.vertexShader = s.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n{ vec4 q = projectionMatrix * vec4(mvPosition.xyz * (1.0 - 0.05 / length(mvPosition.xyz)), 1.0); gl_Position.z = q.z / q.w * gl_Position.w; }'); };
/** The alpha channel marks what was drawn live over the photograph. See-through things (shadows, blood, smoke) must leave it alone. */
export function overlay(m, add) { Object.assign(m, { transparent: true, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.SrcAlphaFactor, blendDst: add ? THREE.OneFactor : THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor }); if (m.polygonOffset) { m.onBeforeCompile = nearer; m.customProgramCacheKey = () => 'nearer'; } return m; }
let blob; const blobMat = {};
/** Soft dark patch where something rests on the floor: the part of the shadow no lamp explains. */
export function contact(x, y, z, r, a = 0.62) {
  blob ??= radial([[0, 'rgba(0,0,0,1)'], [0.40, 'rgba(0,0,0,.80)'], [0.72, 'rgba(0,0,0,.26)'], [1, 'rgba(0,0,0,0)']]);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), overlay(new THREE.MeshBasicMaterial({ map: blob, color: '#000', opacity: a, depthWrite: false, fog: false, polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -50 }))); m.rotation.x = -Math.PI / 2; m.position.set(x, y + 0.012, z); m.scale.setScalar(r * 2); m.renderOrder = 1; return m;
}
const cv = new THREE.Vector3();
/** Contact shadows that follow a skeleton: one under each foot, a wide one under the body. */
export class Grounding {
  constructor(rig, names, r = 0.3) { this.rig = rig; this.list = names.filter((n) => rig.b[n]).map((n) => { const f = /foot|hand/.test(n), m = contact(0, 0, 0, f ? 0.19 : r, 0); rig.root.add(m); return { n, f, r, m }; }); }
  update(floor) { const R = this.rig.root; for (const { n, f, r, m } of this.list) { this.rig.b[n].getWorldPosition(cv); const h = Math.max(0, cv.y - floor - (f ? 0.08 : 0.12)); R.worldToLocal(cv); m.position.set(cv.x, floor - R.position.y + 0.012, cv.z + (f ? 0.05 : 0)); m.material.opacity = f ? 0.96 * Math.max(0, 1 - h / 0.22) : 0.46 + 0.34 * Math.max(0, 1 - h / 0.7); if (!f) m.scale.setScalar(r * 2 * (1 + h * 0.4)); } }
}

export class Fx {
  constructor() { this.soft = radial([[0, 'rgba(255,255,255,1)'], [0.4, 'rgba(255,255,255,.45)'], [1, 'rgba(255,255,255,0)']]); this.splat = splat(); this.list = []; }
  reset(scene) { this.scene = scene; this.list = []; this.flashL = new THREE.PointLight('#ffc070', 0, 9); scene.add(this.flashL); }
  sprite(p, o) { const s = new THREE.Sprite(overlay(new THREE.SpriteMaterial({ map: this.soft, color: o.c, opacity: o.a ?? 1, depthWrite: false, fog: false }), o.add)); s.position.copy(p); s.scale.setScalar(o.s); this.scene.add(s); this.list.push({ m: s, v: o.v ?? new THREE.Vector3(), g: o.g ?? 0, life: o.life, t: 0, a: o.a ?? 1, s: o.s, grow: o.grow ?? 0, floor: o.floor }); return s; }
  blood(p, dir, n = 10, c = '#4a0503') { for (let i = 0; i < n; i++) this.sprite(p, { c, s: 0.03 + Math.random() * 0.055, life: 0.45 + Math.random() * 0.3, g: 7, a: 0.95, v: new THREE.Vector3(dir.x * (1 + Math.random() * 2) + (Math.random() - 0.5) * 1.6, Math.random() * 2.2, dir.z * (1 + Math.random() * 2) + (Math.random() - 0.5) * 1.6) }); this.sprite(p, { c, s: 0.18, life: 0.22, a: 0.5, grow: 1.4 }); }
  pool(x, y, z, s, c = '#2a0302', slow = true) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), overlay(new THREE.MeshStandardMaterial({ map: this.splat, alphaMap: this.splat, color: c, roughness: 0.15, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -60 }))); m.rotation.set(-Math.PI / 2, 0, Math.random() * 6); m.position.set(x, y + 0.02 + Math.random() * 0.006, z); m.scale.setScalar(slow ? 0.05 : s); m.receiveShadow = true; this.scene.add(m); if (slow) this.list.push({ m, pool: s, t: 0, life: 1e9 }); return m; }
  flash(p) { this.sprite(p, { c: '#ffd9a0', s: 0.34, life: 0.05, add: true }); this.sprite(p, { c: '#ff9a40', s: 0.6, life: 0.06, add: true, a: 0.6 }); this.sprite(p, { c: '#8a8a88', s: 0.12, life: 0.7, a: 0.22, grow: 0.7, v: new THREE.Vector3(0, 0.3, 0) }); this.flashL.position.copy(p); this.flashL.intensity = 16; }
  spark(p) { for (let i = 0; i < 6; i++) this.sprite(p, { c: '#ffc070', s: 0.03, life: 0.2, g: 6, add: true, v: new THREE.Vector3((Math.random() - 0.5) * 3, Math.random() * 2, (Math.random() - 0.5) * 3) }); this.sprite(p, { c: '#77726a', s: 0.1, life: 0.4, a: 0.4, grow: 0.8 }); }
  /** A pressure bottle going up. */
  blast(p) {
    const q = () => (Math.random() - 0.5); for (let i = 0; i < 14; i++) this.sprite(cv.set(p.x + q() * 0.6, p.y + 0.3 + Math.random() * 0.7, p.z + q() * 0.6).clone(), { c: i % 3 ? '#ff8a30' : '#ffe0a0', s: 0.8 + Math.random() * 0.8, life: 0.34 + Math.random() * 0.3, add: true, grow: 4.4, v: new THREE.Vector3(q() * 3, 1 + Math.random() * 2, q() * 3) });
    for (let i = 0; i < 16; i++) this.sprite(cv.set(p.x + q(), p.y + 0.4 + Math.random(), p.z + q()).clone(), { c: '#2a2624', s: 0.5, life: 1.4 + Math.random() * 1.4, a: 0.42, grow: 0.9, v: new THREE.Vector3(q() * 1.2, 0.7 + Math.random() * 0.8, q() * 1.2) });
    for (let i = 0; i < 26; i++) this.sprite(cv.set(p.x, p.y + 0.5, p.z).clone(), { c: '#ffb050', s: 0.035, life: 0.5 + Math.random() * 0.5, g: 8, add: true, v: new THREE.Vector3(q() * 9, Math.random() * 6, q() * 9) });
    this.flashL.position.set(p.x, p.y + 1, p.z); this.flashL.intensity = 200; this.glow = 0.45; const m = this.pool(p.x, p.y, p.z, 1.5, '#050403', false); m.material.opacity = 0.75; m.material.roughness = 1;
  }
  splashUp(p, n = 26) { for (let i = 0; i < n; i++) this.sprite(p, { c: '#7d9a86', s: 0.05 + Math.random() * 0.10, life: 0.6 + Math.random() * 0.4, g: 8, a: 0.55, v: new THREE.Vector3((Math.random() - 0.5) * 3.2, 2 + Math.random() * 3.4, (Math.random() - 0.5) * 3.2) }); this.sprite(p, { c: '#9ab4a4', s: 0.8, life: 0.7, a: 0.35, grow: 1.8 }); }
  arc(p) { for (let i = 0; i < 9; i++) this.sprite(cv.set(p.x + (Math.random() - 0.5) * 1.4, p.y + Math.random() * 1.6, p.z + (Math.random() - 0.5) * 1.4).clone(), { c: '#a8dcff', s: 0.07 + Math.random() * 0.12, life: 0.09 + Math.random() * 0.08, add: true }); }
  gas(p, r) { for (let i = 0; i < 16; i++) this.sprite(new THREE.Vector3(p.x + (Math.random() - 0.5) * r, p.y + 0.2 + Math.random() * 0.8, p.z + (Math.random() - 0.5) * r), { c: '#8c9a3a', s: 0.7, life: 3.5 + Math.random(), a: 0.28, grow: 0.35, v: new THREE.Vector3((Math.random() - 0.5) * 0.3, 0.08, (Math.random() - 0.5) * 0.3) }); }
  tick(dt) {
    this.glow = Math.max(0, (this.glow ?? 0) - dt); this.flashL.intensity *= Math.exp(-dt * (this.glow > 0 ? 3 : 34));
    this.list = this.list.filter((q) => {
      q.t += dt;
      if (q.pool) { const s = q.m.scale.x + (q.pool - q.m.scale.x) * (1 - Math.exp(-dt * 0.9)); q.m.scale.setScalar(s); return q.t < 6; }
      if (q.t > q.life) { q.m.removeFromParent(); q.m.material.dispose(); return false; }
      q.v.y -= q.g * dt; q.m.position.addScaledVector(q.v, dt); q.m.scale.setScalar(q.s + q.grow * q.t); q.m.material.opacity = q.a * (1 - q.t / q.life); return true;
    });
  }
}
