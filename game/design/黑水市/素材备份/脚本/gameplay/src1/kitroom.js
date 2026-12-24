// Small vocabulary shared by the room files.
import * as THREE from 'three';
import { overlay } from './fx.js';
import SOLIDS from './solids.json';
export const PI = Math.PI, H = PI / 2, D = PI / 180;
/** Furniture as [x, z, w, d, h, ry]. */
export const solids = (k, list) => list.forEach((c) => k.solid(...c));
/** Colliders measured off the sets by tools/cover.py. */
export const box = (k, id) => SOLIDS[id].forEach((c) => k.solid(...c));
/** A fixed camera and the part of the floor it is meant for. */
export const cam = (plate, ...zone) => (zone.length ? { plate, zone } : { plate });
export const say = (...t) => async (g) => g.ui.say(t);
/** A plain thing to look at: id, place, reach, and what it says. */
export const look = (id, x, z, r, ...t) => ({ id, at: [x, z], r, run: say(...t) });
export const type = (at, r = 0.7) => ({ id: 'type', at, r, run: (g) => g.typewriter() }), chest = (at, r = 0.7) => ({ id: 'box', at, r, run: (g) => g.itemBox() });
export const tube = (k, x, z, y, i, o = {}) => k.lamp(x, y, z, o.c ?? '#dff4d8', i, { shadow: true, spot: [x, 0, z], angle: 1.4, dist: 10, ...o });
/** Moonlight with a shadow that follows the player, and rain falling through it. */
export function outdoors(k, sun = 0.9, drops = 900) {
  const s = new THREE.DirectionalLight('#8fa6c8', sun); s.castShadow = true; s.shadow.mapSize.set(1024, 1024); Object.assign(s.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 30 }); s.shadow.bias = -0.0005; s.shadow.normalBias = 0.02; s.shadow.radius = 5; k.scene.add(s, s.target);
  const p = new Float32Array(drops * 6), g = new THREE.BufferGeometry(); for (let i = 0; i < drops; i++) { const x = (Math.random() - 0.5) * 16, y = Math.random() * 9, z = (Math.random() - 0.5) * 16; p.set([x, y, z, x + 0.015, y + 0.34, z], i * 6); } g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const rain = new THREE.LineSegments(g, overlay(new THREE.LineBasicMaterial({ color: '#9db4cc', opacity: 0.16, depthWrite: false, fog: false }))); rain.frustumCulled = false; k.scene.add(rain);
  return (w, dt) => {
    const f = w.focus; if (f) { s.position.set(f.x + 2.2, f.y + 14, f.z + 1.5); s.target.position.copy(f); rain.position.set(f.x, 0, f.z); }
    const a = g.attributes.position; for (let i = 0; i < a.count; i += 2) { let y = a.getY(i) - dt * 13; if (y < 0) y += 9; a.setY(i, y); a.setY(i + 1, y + 0.34); } a.needsUpdate = true;
  };
}
