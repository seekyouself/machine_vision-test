// Blood, smoke, muzzle flash, acid and gas.
import * as THREE from 'three';
const radial = (stops) => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); stops.forEach(([o, s]) => g.addColorStop(o, s)); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); };
const splat = () => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#fff'; for (let i = 0; i < 46; i++) { const a = Math.random() * 6.28, r = Math.pow(Math.random(), 1.6) * 52, s = (1 - r / 62) * 17 * (0.4 + Math.random() * 0.7) + 1.5; x.globalAlpha = 0.9; x.beginPath(); x.arc(64 + Math.cos(a) * r, 64 + Math.sin(a) * r, s, 0, 7); x.fill(); } return new THREE.CanvasTexture(c); };

export class Fx {
  constructor() { this.soft = radial([[0, 'rgba(255,255,255,1)'], [0.4, 'rgba(255,255,255,.45)'], [1, 'rgba(255,255,255,0)']]); this.splat = splat(); this.list = []; }
  reset(scene) { this.scene = scene; this.list = []; this.flashL = new THREE.PointLight('#ffc070', 0, 9); scene.add(this.flashL); }
  sprite(p, o) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.soft, color: o.c, transparent: true, opacity: o.a ?? 1, depthWrite: false, blending: o.add ? THREE.AdditiveBlending : THREE.NormalBlending })); s.position.copy(p); s.scale.setScalar(o.s); this.scene.add(s); this.list.push({ m: s, v: o.v ?? new THREE.Vector3(), g: o.g ?? 0, life: o.life, t: 0, a: o.a ?? 1, s: o.s, grow: o.grow ?? 0, floor: o.floor }); return s; }
  blood(p, dir, n = 10, c = '#4a0503') { for (let i = 0; i < n; i++) this.sprite(p, { c, s: 0.03 + Math.random() * 0.055, life: 0.45 + Math.random() * 0.3, g: 7, a: 0.95, v: new THREE.Vector3(dir.x * (1 + Math.random() * 2) + (Math.random() - 0.5) * 1.6, Math.random() * 2.2, dir.z * (1 + Math.random() * 2) + (Math.random() - 0.5) * 1.6) }); this.sprite(p, { c, s: 0.18, life: 0.22, a: 0.5, grow: 1.4 }); }
  pool(x, y, z, s, c = '#2a0302', slow = true) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ map: this.splat, alphaMap: this.splat, color: c, transparent: true, roughness: 0.15, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -60 })); m.rotation.set(-Math.PI / 2, 0, Math.random() * 6); m.position.set(x, y + 0.02 + Math.random() * 0.006, z); m.scale.setScalar(slow ? 0.05 : s); m.receiveShadow = true; this.scene.add(m); if (slow) this.list.push({ m, pool: s, t: 0, life: 1e9 }); return m; }
  flash(p) { this.sprite(p, { c: '#ffd9a0', s: 0.34, life: 0.05, add: true }); this.sprite(p, { c: '#ff9a40', s: 0.6, life: 0.06, add: true, a: 0.6 }); this.sprite(p, { c: '#8a8a88', s: 0.12, life: 0.7, a: 0.22, grow: 0.7, v: new THREE.Vector3(0, 0.3, 0) }); this.flashL.position.copy(p); this.flashL.intensity = 16; }
  spark(p) { for (let i = 0; i < 6; i++) this.sprite(p, { c: '#ffc070', s: 0.03, life: 0.2, g: 6, add: true, v: new THREE.Vector3((Math.random() - 0.5) * 3, Math.random() * 2, (Math.random() - 0.5) * 3) }); this.sprite(p, { c: '#77726a', s: 0.1, life: 0.4, a: 0.4, grow: 0.8 }); }
  gas(p, r) { for (let i = 0; i < 16; i++) this.sprite(new THREE.Vector3(p.x + (Math.random() - 0.5) * r, p.y + 0.2 + Math.random() * 0.8, p.z + (Math.random() - 0.5) * r), { c: '#8c9a3a', s: 0.7, life: 3.5 + Math.random(), a: 0.28, grow: 0.35, v: new THREE.Vector3((Math.random() - 0.5) * 0.3, 0.08, (Math.random() - 0.5) * 0.3) }); }
  tick(dt) {
    this.flashL.intensity *= Math.exp(-dt * 34);
    this.list = this.list.filter((q) => {
      q.t += dt;
      if (q.pool) { const s = q.m.scale.x + (q.pool - q.m.scale.x) * (1 - Math.exp(-dt * 0.9)); q.m.scale.setScalar(s); return q.t < 6; }
      if (q.t > q.life) { q.m.removeFromParent(); q.m.material.dispose(); return false; }
      q.v.y -= q.g * dt; q.m.position.addScaledVector(q.v, dt); q.m.scale.setScalar(q.s + q.grow * q.t); q.m.material.opacity = q.a * (1 - q.t / q.life); return true;
    });
  }
}
