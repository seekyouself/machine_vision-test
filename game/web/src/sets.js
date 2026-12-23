// The places whose pictures exist already: cameras, colliders, floor heights and the lights that stand in for the baked ones on moving
// things. What happens in them is in rooms.js, plot.js and stock.js; where things can stand is in anchors.json. Rooms delivered as
// design/黑水市/房间/<id>.json with pictures take precedence over these.
import * as THREE from 'three';
import { PI, H, D, solids, box, cam, tube, outdoors } from './kitroom.js';
import { ACTS as A } from './acts.js';

export const SETS = {
  office: {
    amb: 'safe',
    surface: 'wood',
    bounds: [-3, -2.5, 3, 2.5],
    cams: [{ plate: 'office1', zone: [-3, -2.5, 1.35, 2.5] }, { plate: 'office2', zone: [0.95, -2.5, 3, 2.5] }],
    catchers: [[-3, -2.5, 3, 2.5, 0.006]],
    build(k) {
      solids(k, [[-1.35, -1.99, 2.0, 0.95, 0.79], [-2.45, -1.32, 0.62, 0.62, 1.0], [0.52, -2.19, 1.37, 0.60, 2.0], [2.05, -2.06, 1.46, 0.62, 0.54], [2.76, -1.25, 0.4, 0.3, 0.6], [-0.18, -2.2, 0.8, 0.3, 0.5],
        [-2.47, 0.55, 0.88, 2.54, 0.9], [-2.68, 2.18, 0.4, 0.4, 0.8], [-1.42, 0.62, 0.42, 1.12, 0.34], [2.36, 2.02, 1.13, 0.71, 0.8], [1.55, 2.24, 0.4, 0.5, 0.34], [2.72, 1.30, 0.3, 0.3, 0.3]]);
      k.ambient('#8d8878', '#4a3420', 0.80); k.lamp(0.25, 2.15, 0.25, '#ffc98c', 17, { shadow: true, spot: [0.25, 0, 0.25], angle: 1.35, dist: 9 }); k.lamp(0.25, 2.0, 0.25, '#ffc08a', 3, { dist: 7 }); k.lamp(-2.05, 1.1, -2.0, '#ffb060', 5, { dist: 4 }); k.lamp(-2.6, 1.2, 2.1, '#ff9040', 2, { dist: 3 }); k.lamp(-2.7, 2.0, 0.4, '#7c9cff', 5, { dist: 5 });
    },
  },
  hall: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-7, -7, 7, 1.1],
    cams: [{ plate: 'hall1', zone: [-7, -1.2, 0.5, 1.2] }, { plate: 'hall2', zone: [-0.1, -1.15, 7, 1.2] }, { plate: 'hall3', zone: [4.6, -7, 7, -0.8] }, { plate: 'hall4' }],
    outline: [[-7, -1.1, 7, 1.1], [4.8, -7, 7, -1.1]],
    catchers: [[-7, -1.1, 7, 1.1, 0.008], [4.8, -7, 7, -1.1, 0.008]],
    build(k) {
      k.solid(-1.1, -4.2, 11.6, 6.2);
      solids(k, [[-2.9, 0.82, 1.42, 0.55, 0.87], [3.30, 0.72, 0.9, 0.74, 1.86], [-1.95, -1.0, 1.0, 0.24, 0.66], [1.10, -0.9, 0.35, 0.35, 0.6], [4.38, -0.82, 0.45, 0.5, 0.6], [-6.55, 0.82, 0.4, 0.35, 0.2], [-1.45, 0.80, 0.9, 0.5, 0.8],
        [6.45, -6.25, 0.5, 0.5, 0.9], [5.20, -5.35, 0.75, 0.75, 1.0], [6.68, -2.25, 0.5, 0.95, 0.4], [5.08, -1.72, 0.5, 0.45, 0.45]]);
      k.ambient('#77806c', '#3a2718', 0.72); k.lamp(-4.4, 2.3, 0, '#ffc080', 17, { shadow: true, spot: [-4.4, 0, 0], angle: 1.35 }); k.lamp(1.2, 2.3, 0, '#ffc080', 17, { shadow: true, spot: [1.2, 0, 0], angle: 1.35 }); k.lamp(5.9, 2.3, -4.2, '#ffc890', 11, { shadow: true, spot: [5.9, 0, -4.2], angle: 1.35 });
      k.lamp(-4.85, 1.9, -0.9, '#ffa860', 3, { dist: 5 }); k.lamp(2.35, 1.9, -0.9, '#ffa860', 3, { dist: 5 }); k.lamp(5.0, 1.9, -1.65, '#ffa860', 3, { dist: 5 }); k.lamp(5.9, 2.2, -6.6, '#3cff8a', 3, { dist: 4 }); k.lamp(6.8, 1.8, -5.1, '#86a4ff', 5, { dist: 5 }); k.lamp(6.8, 1.8, -2.6, '#86a4ff', 5, { dist: 5 });
    },
  },
  storage: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-3.5, -3, 3.5, 3],
    cams: [{ plate: 'storage1', zone: [-3.5, -0.9, 3.5, 3] }, { plate: 'storage2', zone: [-3.5, -3, 3.5, -0.5] }, { plate: 'storage3' }],
    catchers: [[-3.5, -3, 3.5, 3, 0.006]],
    build(k) {
      solids(k, [[-1.5, 0.2, 0.70, 2.24, 2.2], [-3.18, 1.30, 0.62, 0.94, 1.9], [-2.55, 2.40, 1.9, 0.9, 0.6], [-1.45, -2.65, 0.6, 0.7, 0.9], [1.42, 1.02, 1.2, 0.60, 0.8], [1.60, 0.06, 0.52, 1.1, 0.7], [0.7, -2.62, 1.76, 0.68, 0.82], [-0.60, -2.68, 0.6, 0.6, 1.4],
        [2.75, -2.0, 1.5, 1.9, 0.9], [3.10, -1.45, 0.62, 0.62, 0.9], [2.64, -1.60, 0.5, 0.6, 0.6], [2.17, -2.72, 0.7, 0.3, 0.46], [-3.28, -1.35, 0.35, 0.6, 2], [-2.98, -2.42, 0.62, 0.55, 0.6], [2.95, 1.75, 0.6, 0.72, 0.5], [2.55, 1.25, 0.32, 0.32, 0.3], [3.15, 0.95, 0.36, 0.36, 0.5]]);
      k.ambient('#7b7f70', '#33281c', 0.72); k.lamp(0, 2.3, 0.7, '#ffcb90', 24, { shadow: true, spot: [0, 0, 0.7], angle: 1.35, flicker: true }); k.lamp(-0.6, 2.25, -1.7, '#ffc488', 19, { shadow: true, spot: [-0.6, 0, -1.8], angle: 1.35 }); k.lamp(0, 2.0, 0.7, '#ffb878', 4, { dist: 7 });
    },
  },
  street: {
    amb: 'street',
    surface: 'wet',
    bounds: [-19.4, -21, 6.4, -3.7],
    outline: [[-19.4, -15.6, -6.6, -11.9], [-6.6, -21, 6.4, -3.7]],
    cams: [{ plate: 'alley', zone: [-20, -16, -7.3, -11] }, { plate: 'corner', zone: [1.6, -15.2, 7, -5.5] }, { plate: 'street', zone: [-8.2, -22, 7, -5.5] }, { plate: 'front', zone: [1.0, -6.2, 7, -3] }, { plate: 'shopside', zone: [-7, -12.8, -4.4, -8.2] }],
    catchers: [[-4, -24, 4, 0, 0], [-6.6, -24, -4, 0, 0.15], [4, -24, 6.6, 0, 0.15], [-24, -15.6, -6.6, -12, 0.10]],
    floorY: (x) => (x < -6.6 ? 0.10 : Math.abs(x) > 4.05 ? 0.15 : 0),
    build(k, st) {
      const box = (x, y, w, d, h, a = 0) => k.solid(x, -y, w, d, h, (a * PI) / 180);
      box(-13, 9, 13.2, 6.0, 9); box(-13, 18.6, 13.2, 6.0, 9); box(-13, 4.5, 13.2, 3.4, 9); box(-6.0, 4.3, 1.2, 1.5, 9); box(3.6, 4.3, 2.1, 1.6, 1.3); box(5.5, 4.4, 0.7, 1.3, 0.7); box(-5.3, 20.2, 1.1, 1.6, 1); box(-4.6, 5.4, 0.3, 0.3, 3);                                        // blocks either side of the alley
      box(1.4, 11, 1.95, 5.1, 1.0, 38); box(-2.7, 16.6, 1.95, 5.1, 1.0, 172); box(2.9, 19.4, 1.95, 5.1, 1.0, -14);
      box(-2.3, 11.15, 4.4, 0.1, 0.9, 19.5);                                                            // police tape
      box(-4.45, 10.4, 0.3, 0.3, 3); box(4.6, 14.6, 0.35, 0.35, 3); box(4.75, 7.6, 0.4, 0.4, 0.7); box(6.2, 12.4, 0.5, 0.75, 1.1); box(-5.6, 9.9, 0.9, 1.4, 0.7); box(-5.25, 8.9, 0.55, 0.6, 0.5); box(5.8, 5.9, 0.6, 0.6, 0.9);
      box(-14.9, 14.85, 2.05, 1.3, 1.25); box(-13, 12.5, 0.65, 0.65, 0.9); box(-17.9, 12.5, 0.7, 0.65, 0.9); box(-15.35, 12.45, 1.0, 0.5, 0.6); box(-16.5, 15.1, 1.0, 0.7, 0.6); box(-11.6, 12.45, 1.1, 0.7, 0.6); box(-9.6, 15.15, 1.0, 0.5, 0.5); box(-14.1, 14.1, 0.85, 0.12, 0.9);
      box(6.05, 9.0, 0.7, 0.6, 0.8); box(-6.2, 8.9, 0.7, 0.6, 0.8); box(-12.35, 15.3, 0.6, 0.6, 0.8);              // those who sat down and stayed
      box(-5.6, 7.05, 1.7, 2.0, 0.35); box(5.7, 15.95, 0.95, 1.8, 0.35); box(-17.0, 15.15, 0.5, 0.7, 0.35);      // body bags
      box(3.15, 9.45, 0.45, 1.3, 0.3, 28); box(-3.1, 11.9, 0.7, 0.7, 0.6);                                       // the officer, the wheelchair
      // lights standing in for the ones baked into the plates
      k.ambient('#6c7e98', '#3a322c', 1.35);
      for (const [x, y, z, c, i, d] of [[-2.2, 7.3, -5.4, '#ff9c4a', 75, 16], [2.2, 7.3, -14.6, '#ff9c4a', 75, 16], [2.9, 1.6, -18.7, '#ff7a2a', 34, 13], [-2.4, 1.2, -23.6, '#ff7a2a', 26, 12], [5.6, 6, -16, '#ff2a28', 26, 14], [-5.4, 5.5, -10.6, '#2aff86', 16, 11], [5.6, 2.2, -9.5, '#5a8cff', 7, 7], [-18.6, 2.3, -15.0, '#ffb066', 9, 7], [-19, 3.9, -12.6, '#a8ccff', 14, 9], [-7.5, 3.5, -13.8, '#ff5a3a', 12, 9]]) k.lamp(x, y, z, c, i, { dist: d });
      this.red = k.lamp(1.1, 1.9, -11.9, '#ff1a12', 14, { dist: 9 }); this.blue = k.lamp(1.9, 1.9, -11.2, '#2a4cff', 18, { dist: 9 });
      const s = new THREE.DirectionalLight('#8fa6c8', 0.9); s.castShadow = true; s.shadow.mapSize.set(1024, 1024); Object.assign(s.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 30 }); s.shadow.bias = -0.0005; s.shadow.normalBias = 0.02; s.shadow.radius = 5; k.scene.add(s, s.target); this.sun = s;
      const n = 900, p = new Float32Array(n * 6), g = new THREE.BufferGeometry(); for (let i = 0; i < n; i++) { const x = (Math.random() - 0.5) * 16, y = Math.random() * 9, z = (Math.random() - 0.5) * 16; p.set([x, y, z, x + 0.015, y + 0.34, z], i * 6); } g.setAttribute('position', new THREE.BufferAttribute(p, 3));
      this.rain = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: '#9db4cc', transparent: true, opacity: 0.16, depthWrite: false })); this.rain.frustumCulled = false; k.scene.add(this.rain);
    },
    tick(w, dt, t) {
      const f = t * 7 % 6.28; this.red.intensity = Math.sin(f) > 0 ? 16 : 1; this.blue.intensity = Math.sin(f) > 0 ? 1 : 20;
      const p = w.focus; if (p) { this.sun.position.set(p.x + 2.2, p.y + 14, p.z + 1.5); this.sun.target.position.copy(p); this.rain.position.set(p.x, 0, p.z); }
      const a = this.rain.geometry.attributes.position; for (let i = 0; i < a.count; i += 2) { let y = a.getY(i) - dt * 13; if (y < 0) y += 9; a.setY(i, y); a.setY(i + 1, y + 0.34); } a.needsUpdate = true;
    },
  },
  hotel: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-5.5, -4.5, 5.5, 4.5],
    cams: [{ plate: 'hotel1', zone: [-5.5, -1.3, 3.8, 4.5] }, { plate: 'hotel1', zone: [-5.5, -2.4, -3.3, 4.5] }, { plate: 'hotel1', zone: [3.3, 1.0, 5.5, 4.5] }, { plate: 'hotel2', zone: [-3.6, -4.5, 5.5, -0.8] }, { plate: 'hotel2', zone: [3.3, -4.5, 5.5, 1.5] }, { plate: 'hotel3' }],
    catchers: [[-5.5, -4.5, 5.5, 4.5, 0.010]],
    build(k) {
      solids(k, [[1.4, -2.5, 4.6, 0.74, 1.1], [1.4, -4.32, 3.75, 0.38, 0.96], [-2.4, 1.0, 0.44, 0.44, 4], [2.4, 1.0, 0.44, 0.44, 4], [-4.62, -3.2, 1.9, 2.6, 1.6], [4.52, 2.20, 0.90, 1.94, 0.8], [3.05, 3.55, 0.85, 0.80, 1.0], [0.20, 3.55, 1.16, 1.16, 0.45],
        [-1.55, -4.22, 0.70, 0.48, 2.3], [-2.50, -4.18, 1.16, 0.56, 1.2], [-5.05, 3.95, 0.5, 0.5, 1.3], [4.9, -4.0, 0.75, 0.75, 1.0], [2.35, 4.05, 0.5, 0.5, 1.3], [-1.62, 3.95, 0.5, 0.35, 0.5], [-1.05, 3.62, 0.6, 0.45, 0.2], [4.75, -2.95, 0.8, 0.9, 1.0], [0.15, 0.95, 1.0, 1.0, 0.4], [-2.98, -2.95, 0.9, 1.4, 0.3], [-2.85, -0.75, 0.8, 0.8, 0.3], [-1.30, -1.75, 0.42, 0.42, 1.4], [3.85, -1.55, 0.6, 0.5, 0.5]]);
      k.ambient('#7d6a58', '#3a2216', 0.80); k.lamp(0, 2.9, 0.8, '#ffb870', 40, { shadow: true, spot: [0, 0, 0.8], angle: 1.4, dist: 13 }); k.lamp(0, 2.5, 0.8, '#ffb870', 11, { dist: 11 }); for (const [x, y, z, c, i] of [[-0.75, 2.1, -4.1, '#ffa050', 4], [3.65, 2.1, -4.1, '#ffa050', 4], [-5.1, 2.1, 0.75, '#ffa050', 4], [5.1, 2.1, -0.1, '#ffa050', 4], [0.15, 1.5, -2.7, '#ffb060', 3], [-3, 2.0, 3.9, '#ff3a30', 6], [-4.6, 2.2, 2.0, '#86a4ff', 5]]) k.lamp(x, y, z, c, i, { dist: 6 });
    },
  },
  apartment: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-4.2, -2.9, 4.2, 2.9],
    cams: [{ plate: 'apartment1', zone: [-4.2, -2.9, 0.9, 2.9] }, { plate: 'apartment2', zone: [0.2, -2.9, 4.2, 2.9] }],
    catchers: [[-4.2, -2.9, 4.2, 2.9, 0.006]],
    build(k) {
      solids(k, [[-0.35, 0.35, 1.5, 0.95, 0.85], [-1.42, 0.4, 0.6, 0.55, 1.2], [-0.3, -0.5, 0.5, 0.5, 0.9], [0.85, 0.75, 0.75, 0.6, 0.5], [-3.55, -2.45, 0.9, 0.6, 1.6], [-3.62, -1.62, 0.75, 0.6, 1.0], [-3.75, 1.25, 0.75, 1.7, 0.8], [0.05, 2.5, 1.0, 0.6, 1.8], [3.86, -1.0, 0.68, 0.6, 0.9], [3.86, 0.55, 0.7, 2.15, 0.9], [3.75, 2.25, 0.8, 0.7, 1.6], [3.1, 2.5, 0.35, 0.6, 1.6], [2.1, 2.52, 1.0, 0.6, 0.5], [1.25, -2.5, 0.6, 0.55, 0.6], [1.95, -2.55, 0.5, 0.45, 0.4]]);
      k.ambient('#6f6a5c', '#2c2018', 0.60); k.lamp(-0.35, 2.0, 0.35, '#ffbe7a', 16, { shadow: true, spot: [-0.35, 0, 0.35], angle: 1.4, dist: 8 }); k.lamp(-0.4, 1.3, 0.3, '#ff9a48', 4, { dist: 5, flicker: true }); k.lamp(-3.2, 0.9, -1.3, '#9ab8ff', 4, { dist: 4, flicker: true }); k.lamp(-1.9, 1.5, -1.6, '#7a9cff', 6, { dist: 5 }); k.lamp(2.2, 2.2, 1.2, '#dfe8ff', 7, { dist: 6 }); k.lamp(2.7, 2.0, -1.7, '#ffc084', 6, { dist: 5 });
    },
  },
  hospital: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-6, -3.2, 6, 3.2],
    cams: [{ plate: 'hospital1', zone: [-6, -3.2, 0.9, 3.2] }, { plate: 'hospital2', zone: [-0.2, -3.2, 6, 3.2] }, { plate: 'hospital3' }],
    catchers: [[-6, -3.2, 6, 3.2, 0.006]],
    build(k) {
      solids(k, [[-4.35, -1.75, 2.75, 0.85, 1.05], [-2.75, -1.75, 0.5, 0.6, 0.8], [0.35, -2.1, 0.95, 2.0, 0.7], [2.35, -2.1, 0.95, 2.0, 0.7], [3.0, -2.9, 0.45, 0.45, 1.3], [5.35, -0.85, 0.5, 1.9, 1.0], [4.75, -2.45, 0.8, 0.6, 0.5], [-1.9, 0.15, 2.0, 0.9, 0.7, -16 * D], [0.67, 2.45, 2.6, 1.6, 0.3], [2.65, 2.45, 1.7, 0.9, 0.4], [-5.65, 1.1, 0.6, 1.8, 0.8], [-3.3, 1.75, 0.8, 0.7, 0.6], [4.9, 2.35, 0.8, 0.8, 0.9], [-5.6, -0.35, 0.5, 0.5, 0.5], [-0.42, -2.75, 0.3, 0.3, 1.6]]);
      k.ambient('#7c8a7c', '#2c302a', 0.70); k.lamp(-4.2, 2.6, 0.4, '#dff4d8', 24, { shadow: true, spot: [-4.2, 0, 0.4], angle: 1.4, dist: 9 }); k.lamp(1.9, 2.6, 0.4, '#dff4d8', 11, { shadow: true, spot: [1.9, 0, 0.4], angle: 1.4, dist: 9 }); k.lamp(4.6, 2.4, 0.6, '#cfe4cc', 5, { dist: 5, flicker: true }); k.lamp(5.7, 2.3, 0.1, '#ff2a1c', 9, { dist: 6 }); k.lamp(-4.4, 2.0, -2.4, '#ffc284', 6, { dist: 5 });
    },
  },
  park: {
    amb: 'street',
    surface: 'stone',
    bounds: [-6.7, -7.6, 8.5, 4.4],
    cams: [{ plate: 'park1', zone: [-6.7, -7.6, 1.6, 4.4] }, { plate: 'park2', zone: [0.6, -7.6, 8.5, 4.4] }, { plate: 'park3' }],
    catchers: [[-6.7, -7.6, 8.5, 4.4, 0.02]],
    build(k) {
      for (const a of [0, 45, 90, 135]) k.solid(0, -0.9, 3.2, 1.3, 0.45, a * D); k.solid(0, -0.9, 0.7, 0.7, 2.6);
      for (let i = 0; i < 9; i++) if (i !== 2) k.solid(-5.9 + (i % 5) * 1.32, -4.2 - ((i / 5) | 0) * 2.35, 0.8, 1.7, 0.3); else k.solid(-3.26, -4.3, 0.8, 1.5, 0.2);
      solids(k, [[1.15, -5.0, 1.2, 1.6, 0.6], [1.8, -4.3, 0.6, 0.7, 0.8], [3.1, -5.8, 1.9, 1.9, 0.4], [-6.35, 0.35, 0.25, 0.25, 3], [3.6, 2.6, 0.25, 0.25, 3], [3.4, -3.6, 0.25, 0.25, 3], [-3.6, 3.0, 1.9, 0.7, 0.9, -4 * D], [3.05, 1.35, 1.9, 0.7, 0.9, 30 * D], [-2.35, 3.1, 0.5, 0.5, 0.8], [0.8, 4.4, 1.4, 0.4, 1], [2.7, 4.6, 1.4, 0.4, 1], [6.6, -0.6, 3.4, 1.3, 2, 18 * D], [6.9, -6.4, 2.9, 3.2, 1, -8 * D], [-7.0, -2.0, 0.9, 0.6, 3]]);
      k.ambient('#5a6a88', '#33261c', 0.95); k.lamp(-6.35, 2.9, 0.35, '#ffb060', 34, { dist: 12 }); k.lamp(0, 0.6, 1.1, '#ff8a38', 6, { dist: 4, flicker: true }); k.lamp(5.3, 3.1, -4.2, '#ffc890', 14, { dist: 7 }); k.lamp(-9, 5, -9, '#ff6a28', 40, { dist: 18 }); k.lamp(6.7, 2.4, -3.6, '#dfe8ff', 5, { dist: 5 }); k.lamp(0.5, 7, 2, '#8fa6d8', 34, { shadow: true, spot: [0.5, 0, -1.5], angle: 1.1, dist: 16 });
    },
  },
  subway: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-10.4, -2.45, 10.4, 3.95],
    cams: [{ plate: 'subway1', zone: [-10.4, -2.45, 1.2, 3.95] }, { plate: 'subway2', zone: [0.2, -2.45, 10.4, 3.95] }, { plate: 'subway3' }, { plate: 'subway4' }],
    catchers: [[-10.4, -2.45, 10.4, 3.95, 0.006]],
    build(k) {
      for (const x of [-7, -2.4, 2.4, 7]) k.solid(x, -0.75, 0.56, 0.48, 4);
      solids(k, [[4.2, 3.3, 2.2, 0.8, 0.8], [2.25, 3.5, 0.8, 0.7, 1.0], [-1.75, 3.5, 1.1, 0.7, 0.5], [2.9, 1.5, 0.7, 0.6, 0.4], [6.1, 1.0, 0.6, 0.6, 0.4], [6.9, 2.8, 0.7, 0.8, 0.9], [6.2, 3.55, 0.5, 0.5, 0.8], [8.3, 3.55, 2.2, 0.6, 0.8], [-0.2, 2.6, 1.6, 0.6, 0.5], [0.35, 3.5, 0.6, 0.7, 0.8], [-3.35, 3.05, 0.65, 0.3, 1.7, 38 * D], [-5.7, 2.75, 3.2, 1.5, 0.3], [-6.95, -0.1, 0.6, 0.6, 0.8]]);
      k.ambient('#74807c', '#2a2c2a', 0.70); k.lamp(-5, 3.4, 1.3, '#d4ecd2', 34, { shadow: true, spot: [-5, 0, 1.3], angle: 1.4, dist: 11 }); k.lamp(4.6, 3.4, 1.3, '#d4ecd2', 34, { shadow: true, spot: [4.6, 0, 1.3], angle: 1.4, dist: 11 }); k.lamp(8.8, 3.2, 1.3, '#c8e0c8', 7, { dist: 7, flicker: true }); k.lamp(-9.8, 3, -0.75, '#ff2c1c', 8, { dist: 7 }); k.lamp(-9.8, 2.6, 2.1, '#7a9cff', 8, { dist: 6 }); for (const x of [-7, 0, 6]) k.lamp(x, 1.7, -3.2, '#cfeac8', 5, { dist: 5 });
    },
  },
  train: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-7.2, -1.3, 7.2, 1.3],
    cams: [{ plate: 'train1', zone: [-7.2, -1.3, 1.4, 1.3] }, { plate: 'train2', zone: [0.6, -1.3, 7.2, 1.3] }],
    catchers: [[-7.2, -1.3, 7.2, 1.3, 0.006]],
    build(k) {
      for (const [a, b] of [[-7.4, -5.06], [-3.74, -0.66], [0.66, 3.74], [5.06, 7.4]]) for (const z of [-1.15, 1.15]) k.solid((a + b) / 2, z, b - a, 0.46, 0.5);
      solids(k, [[-5.6, 0, 1.1, 2.6, 1.0]]);
      k.ambient('#7a8070', '#30241c', 0.68); k.lamp(-5.5, 2.0, 0, '#d8f4d8', 10, { dist: 6 }); k.lamp(4.3, 2.05, 0, '#d8f4d8', 12, { shadow: true, spot: [4.3, 0, 0], angle: 1.4, dist: 7 }); k.lamp(-4.0, 2.05, 0, '#d8f4d8', 10, { shadow: true, spot: [-4.0, 0, 0], angle: 1.4, dist: 7, flicker: true }); k.lamp(0.1, 2.0, 0, '#ff3a28', 3.5, { dist: 5 }); k.lamp(-6.8, 2.0, 0, '#ff2a1c', 8, { dist: 5 }); k.lamp(6.8, 2.0, 0, '#ff2a1c', 1.5, { dist: 4 });
    },
  },
  sewer: {
    amb: 'inside',
    surface: 'wet',
    bounds: [-8.4, -5.3, 8.4, 5.3],
    cams: [{ plate: 'sewer1', zone: [-8.4, -5.3, 1.0, 5.3] }, { plate: 'sewer2', zone: [0, -5.3, 8.4, 5.3] }],
    catchers: [[-8.4, 1.6, 8.4, 5.3, 0.006], [-8.4, -5.3, 8.4, -2.2, 0.006], [1.45, -2.2, 2.75, 1.6, 0.08]],
    floorY: (x, z) => (z < 1.65 && z > -2.25 ? 0.075 : 0),
    build(k) {
      k.solid(-3.53, -0.3, 9.95, 3.65, 0.3); k.solid(5.63, -0.3, 5.75, 3.65, 0.3);
      for (const x of [-5.8, -0.6, 5.6]) k.solid(x, -5.2, 0.6, 0.5, 4); k.solid(-0.6, 5.2, 0.6, 0.5, 4);
      solids(k, [[5.6, -4.95, 3.5, 0.95, 1.3], [-5.3, 4.5, 2.0, 1.4, 0.9], [-6.4, 3.75, 0.62, 0.62, 0.9], [-3.55, 3.7, 0.95, 0.65, 0.6], [-2.35, 2.55, 0.95, 0.65, 0.6], [2.7, 3.15, 0.8, 0.7, 0.3], [3.7, 4.9, 0.7, 0.8, 0.8], [2.7, 4.8, 0.5, 0.4, 0.3], [7.9, 4.9, 0.5, 0.5, 1], [7.55, -4.6, 0.7, 1.0, 0.8], [-7.9, 4.4, 0.8, 1.6, 0.7], [-7.4, -4.8, 0.8, 0.8, 0.8], [-1.4, -4.5, 0.7, 0.7, 0.3], [8.25, 3.4, 0.2, 0.6, 3]]);
      k.ambient('#5c6a66', '#2a2618', 0.70); for (const [x, y, z, i] of [[-6.8, 2.1, -4.9, 13], [0.6, 2.1, -4.9, 13], [-2.2, 2.3, 4.9, 12], [4.6, 2.3, 4.9, 11]]) k.lamp(x, y, z, '#ffc070', i, { dist: 8 }); k.lamp(2.7, 4.2, 3, '#88a8ff', 22, { shadow: true, spot: [2.6, 0, 3.0], angle: 0.9, dist: 9 }); k.lamp(-2.8, 0.6, 2.2, '#80ff30', 5, { dist: 5 }); k.lamp(-4.9, 2.5, -5, '#ff2c1c', 5, { dist: 5 }); k.lamp(0, 4.1, 0, '#a8c8d0', 12, { shadow: true, spot: [0, 0, 0], angle: 1.35, dist: 12 }); k.lamp(-8, 1.5, -0.3, '#6a90e0', 8, { dist: 6 });
    },
  },
  astair: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-3.2, -3.2, 3.2, 3.2],
    cams: [{ plate: 'astair1', zone: [-3.2, -3.2, 3.2, 3.2] }, { plate: 'astair2' }],
    catchers: [[-3.2, -3.2, 3.2, 3.2, 0.006]],
    build(k) {
      solids(k, [[-2.4, -1.5, 1.62, 3.5, 2.2], [2.4, -1.45, 1.66, 3.6, 0.9], [0.2, 1.4, 0.75, 0.6, 0.4, 30 * D], [-1.0, 0.9, 0.6, 0.6, 0.4], [2.85, 2.85, 0.5, 0.5, 0.9], [0.9, 2.2, 0.4, 0.4, 0.3], [1.05, -2.85, 0.5, 0.6, 0.8], [-0.7, -2.95, 0.6, 0.3, 0.3]]);
      k.ambient('#7c745c', '#33261a', 0.72); k.lamp(0, 3.9, 0.4, '#ffc684', 30, { shadow: true, spot: [0, 0, 0.4], angle: 1.3, dist: 9 }); k.lamp(-0.75, 0.5, -2.7, '#ff9a48', 4, { dist: 4, flicker: true }); k.lamp(2.4, 0.4, -2.2, '#9ec4ff', 8, { dist: 5 });
    },
  },
  squad: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-6.2, -4.2, 6.2, 4.0],
    cams: [{ plate: 'squad1', zone: [-6.2, -4.2, 0.6, 4] }, { plate: 'squad2', zone: [-0.6, -4.2, 6.2, 4] }, { plate: 'squad3' }, { plate: 'squad4' }],
    catchers: [[-6.2, -4.2, 6.2, 4, 0.006]],
    build(k) {
      solids(k, [[-0.3, -1.75, 2.6, 0.1, 3], [1.46, -1.75, 0.92, 0.1, 3], [3.19, -1.75, 0.85, 0.1, 3], [4.06, -1.75, 0.92, 0.1, 3], [5.8, -1.75, 0.83, 0.1, 3], [-1.6, -3, 0.14, 2.6, 3], [1.0, -3, 0.14, 2.6, 3], [3.6, -3, 0.14, 2.6, 3], [2.86, -2.17, 0.08, 0.85, 3], [2.3, -3.8, 1.95, 0.8, 0.5], [4.9, -3.8, 1.95, 0.8, 0.5], [3.2, -2.7, 0.4, 0.4, 0.4], [5.8, -2.7, 0.4, 0.4, 0.4],
        [-5.95, 2.07, 0.55, 2.55, 2], [-5.85, -3.55, 0.6, 0.9, 1], [-4.4, -3.85, 0.9, 0.55, 1], [-3.2, 0.55, 1.65, 0.85, 0.8, 6 * D], [-3.1, 2.7, 1.65, 0.85, 0.8, 4 * D], [-0.4, 1.9, 1.65, 0.85, 0.8, 12 * D], [2.3, 2.5, 1.65, 0.85, 0.8, -4 * D], [-0.35, 2.85, 0.55, 0.6, 1.2], [-3.1, 1.55, 0.5, 0.5, 0.8], [-1.7, 0.5, 0.6, 0.6, 0.4], [4.9, 3.4, 1.1, 0.4, 1.6, 26 * D], [5.75, -0.6, 0.5, 1.1, 1.8], [5.0, 0.4, 0.5, 0.5, 0.6], [-1.75, -1.35, 0.3, 0.3, 0.6]]);
      k.ambient('#7c8472', '#30281e', 0.72); tube(k, -3.4, 1.2, 2.7, 22); tube(k, 3.8, 1.2, 2.7, 15); k.lamp(-0.2, 2.6, -2.8, '#cfe8c8', 5, { dist: 5 }); k.lamp(2.4, 2.6, -2.8, '#cfe8c8', 7, { dist: 5, flicker: true }); k.lamp(5.0, 2.5, -1.6, '#ff2418', 8, { dist: 6 }); k.lamp(-5.2, 2.2, -0.6, '#ffc07a', 8, { dist: 6 }); k.lamp(5.9, 2.2, 2.4, '#ffc07a', 8, { dist: 6 });
    },
  },
  hstair: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-3.2, -3.6, 3.2, 3.4],
    cams: [{ plate: 'hstair1', zone: [-3.2, -3.6, 3.2, 3.4] }, { plate: 'hstair2' }],
    catchers: [[-3.2, -3.6, 1.45, 3.4, 0.006], [1.45, 0.3, 3.2, 3.4, 0.006]],
    build(k) {
      solids(k, [[-2.35, -1.5, 1.72, 3.75, 2.2], [2.35, -1.7, 1.78, 4.0, 0.9], [1.0, 2.45, 0.95, 2.05, 0.7, 80 * D], [0.9, -1.4, 0.5, 1.9, 0.3, 20 * D], [0.3, -1.6, 0.5, 1.9, 0.3, 12 * D], [0.75, -3.2, 0.5, 0.6, 0.8], [-2.8, 2.9, 0.5, 0.5, 0.5], [2.8, 2.9, 0.5, 0.5, 0.8]]);
      k.ambient('#74826f', '#2a2c28', 0.72); k.lamp(-0.2, 3.2, 1.2, '#dff4d8', 32, { shadow: true, spot: [-0.2, 0, 1.0], angle: 1.35, dist: 9 }); k.lamp(-0.1, 4.0, -3.2, '#e6ffe2', 12, { dist: 7 }); k.lamp(2.4, 0.2, -2.6, '#ff2418', 16, { dist: 6 }); k.lamp(0.3, 0.3, 0.4, '#ffe0a0', 3, { dist: 4 });
    },
  },
  ward: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-6.8, -3.4, 6.8, 3.4],
    cams: [{ plate: 'ward1', zone: [-6.8, -3.4, 0.7, 3.4] }, { plate: 'ward2', zone: [-0.6, -3.4, 6.8, 3.4] }, { plate: 'ward3' }],
    catchers: [[-6.8, -3.4, 6.8, 3.4, 0.006]],
    build(k) {
      const bed = (x, z) => k.solid(x, z, 0.98, 2.05, 0.7); for (const x of [-5.4, -3.3, -1.5, 3.0, 4.9]) bed(x, -2.2); bed(-4.6, 2.25); bed(-2.3, 2.25);
      solids(k, [[1.0, 2.05, 1.95, 0.75, 1], [4.2, 2.3, 2.95, 0.9, 1.1], [2.4, 2.55, 0.6, 0.6, 0.8], [5.6, -0.1, 0.75, 0.75, 0.9], [1.9, -0.6, 0.8, 0.6, 0.5], [1.75, -1.35, 1.2, 0.3, 0.25, -20 * D], [6.25, -2.95, 0.6, 0.4, 1.3]]);
      k.ambient('#76867a', '#2a2e2a', 0.72); tube(k, -4.8, 0.3, 2.7, 20); tube(k, 1.4, 0.3, 2.7, 24); tube(k, 4.6, 0.3, 2.7, 13, { flicker: true }); k.lamp(2.2, 2.4, -3.0, '#ff2418', 8, { dist: 6 }); k.lamp(4.2, 1.5, 1.5, '#60ffc0', 4, { dist: 4 }); k.lamp(-1.6, 2.4, 0.4, '#b8d0c8', 5, { dist: 6 }); k.lamp(-6.2, 2.4, 2.4, '#88a8ff', 8, { dist: 7 });
    },
  },
  pharm: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-3.1, -2.6, 3.1, 2.6],
    cams: [{ plate: 'pharm1', zone: [-3.1, -2.6, 3.1, 2.6] }, { plate: 'pharm2' }],
    catchers: [[-3.1, -2.6, 3.1, 2.6, 0.006]],
    build(k) {
      k.trunk(-2.55, -0.55, Math.PI / 2 - 0.08);
      solids(k, [[0.1, -0.35, 2.7, 1.0, 1], [-1.0, -2.42, 4.0, 0.4, 2.3], [2.92, -0.8, 0.4, 3.5, 2.3], [2.8, 1.85, 0.7, 1.0, 1.9], [2.15, 1.95, 0.7, 0.9, 0.9], [-1.75, 2.2, 0.6, 0.6, 0.8], [0.95, 2.2, 0.6, 0.6, 0.6], [1.4, 1.95, 0.4, 0.4, 0.4], [-2.8, 2.3, 0.35, 0.35, 1.3]]);
      k.ambient('#80907f', '#2e302a', 0.75); tube(k, -0.4, -0.2, 2.7, 26); tube(k, 1.6, 1.9, 2.7, 10); k.lamp(0.5, 1.3, -0.7, '#60ffc8', 4, { dist: 4 }); k.lamp(-2.4, 2.4, 2.0, '#88a8ff', 8, { dist: 6 }); k.lamp(2.4, 1.6, 1.8, '#c8e4ff', 5, { dist: 4 });
    },
  },
  morgue: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-3.8, -3.1, 3.8, 3.1],
    cams: [{ plate: 'morgue1', zone: [-3.8, -3.1, 3.8, 3.1] }, { plate: 'morgue2' }],
    catchers: [[-3.8, -3.1, 3.8, 3.1, 0.006]],
    build(k) {
      solids(k, [[-1.3, 0.1, 0.9, 2.12, 0.95, 4 * D], [1.5, 0.1, 0.9, 2.12, 0.95, -3 * D], [1.43, -2.25, 0.78, 1.85, 0.35], [-1.39, -2.85, 0.78, 0.6, 1.2], [0.35, -1.2, 0.3, 0.3, 1.6], [3.35, -0.75, 0.6, 0.8, 0.8], [3.35, -1.9, 0.7, 1.35, 0.75], [-2.45, 2.5, 1.95, 0.95, 0.4], [-0.4, 2.7, 1.9, 0.5, 0.3], [1.7, 2.75, 1.9, 0.5, 0.3], [3.4, 2.4, 0.6, 0.6, 0.8]]);
      k.ambient('#7c8a80', '#262a28', 0.74); tube(k, -1.3, 0.1, 2.7, 26); tube(k, 1.5, 0.1, 2.7, 14); k.lamp(-3.5, 2.4, 1.5, '#ffd890', 8, { dist: 5 }); k.lamp(3.2, 2.5, 2.6, '#88a8ff', 8, { dist: 6 }); k.lamp(0.6, 0.6, -2.0, '#b0d8ff', 4, { dist: 4 });
    },
  },
  theatre: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-5.6, -4.6, 5.6, 4.6],
    cams: [{ plate: 'theatre1', zone: [-5.6, -4.6, 0.5, 4.6] }, { plate: 'theatre2', zone: [-0.5, -4.6, 5.6, 4.6] }],
    catchers: [[-5.6, -4.6, 5.6, 4.6, 0.006]],
    build(k) {
      solids(k, [[0, -0.6, 0.85, 2.0, 0.95, 12 * D], [-4.95, -1.2, 0.62, 1.9, 0.95], [4.98, -0.9, 0.62, 1.9, 0.95], [-1.5, -2.6, 0.7, 0.6, 0.9], [2.0, 1.9, 0.9, 0.7, 0.5], [3.9, -3.9, 1.0, 0.7, 1], [1.4, -2.45, 0.5, 0.5, 1.3], [5.2, 0.9, 0.6, 0.6, 0.8]]);
      k.ambient('#7e9088', '#2c302e', 0.80); k.lamp(0, 2.65, -0.6, '#eafff0', 60, { shadow: true, spot: [0, 0, -0.5], angle: 1.35, dist: 13 }); k.lamp(0, 3.9, 2.6, '#cfe8ee', 22, { dist: 11 }); k.lamp(-3.8, 3.8, 2.4, '#dff4d8', 12, { dist: 8 }); k.lamp(3.8, 3.8, 2.4, '#dff4d8', 14, { dist: 8 }); k.lamp(0, 3.6, -4.2, '#ffc07a', 8, { dist: 7 }); k.lamp(1.7, 2.6, 4.3, '#ff2418', 7, { dist: 6 });
    },
  },
  tunnel: {
    amb: 'inside',
    surface: 'wet',
    bounds: [-8.5, -1.7, 5.9, 1.5],
    cams: [{ plate: 'tunnel1', zone: [-8.5, -1.7, 7.4, 1.5] }, { plate: 'tunnel2' }],
    catchers: [[-8.5, -1.7, 7.4, 1.5, 0.006]],
    build(k) {
      k.trunk(3.35, 1.14, Math.PI + 0.06);
      solids(k, [[-3.0, 0, 2.0, 1.05, 0.6], [-6.8, -1.2, 0.8, 0.7, 0.7], [4.75, 1.15, 0.8, 0.6, 0.6], [5.6, -1.25, 0.62, 0.62, 0.9], [1.0, -1.4, 0.5, 0.6, 0.8], [-5.8, 1.15, 0.5, 0.6, 0.8], [1.8, -1.25, 0.5, 0.35, 0.3], [-7.4, 1.25, 0.6, 0.4, 2], [-5.0, 0.9, 0.6, 0.5, 0.25]]);
      k.ambient('#687068', '#2a241a', 0.72); for (const x of [-7, -3, 1, 5]) k.lamp(x, 2.3, -0.5, '#ffc070', 13, { shadow: x === 1 || x === -3, spot: [x, 0, -0.2], angle: 1.35, dist: 8 }); for (const x of [-7, -3, 1, 5]) k.lamp(x, 2.2, -0.3, '#ffc070', 4, { dist: 6 }); k.lamp(-3.8, 0.7, 0.25, '#ff9a48', 5, { dist: 4, flicker: true });
    },
  },
  basin: {
    amb: 'inside',
    surface: 'wet',
    bounds: [-8.6, -5.6, 8.6, 5.6],
    cams: [{ plate: 'basin1', zone: [-8.6, -5.6, 0.7, 5.6] }, { plate: 'basin2', zone: [-0.7, -5.6, 8.6, 5.6] }],
    catchers: [[-8.6, 2.0, 8.6, 5.6, 0.006], [-8.6, -5.6, 8.6, -2.4, 0.006], [-8.6, -2.4, -4.8, 2.0, 0.006], [4.8, -2.4, 8.6, 2.0, 0.006]],
    build(k) {
      k.solid(0, -0.2, 9.75, 4.55, 0.3); for (const x of [-5.6, 0, 5.6]) { k.solid(x, 5.35, 0.66, 0.5, 4); if (x) k.solid(x, -5.35, 0.66, 0.5, 4); }
      solids(k, [[0, -5.35, 3.3, 0.55, 2.2], [-3.3, 2.2, 2.9, 0.12, 0.9], [3.65, -2.6, 2.2, 0.12, 0.9], [-5.0, -1.4, 0.12, 2.0, 0.9], [-7.5, 4.85, 1.3, 0.9, 0.9], [6.9, 4.8, 0.62, 0.62, 0.9], [7.6, -4.7, 0.62, 0.62, 0.9], [5.6, 4.4, 0.95, 0.65, 0.6], [-3.0, 4.9, 0.5, 0.4, 0.3], [-7.9, -4.8, 0.9, 0.8, 0.7], [8.1, 4.9, 0.4, 0.4, 0.8], [-4.6, -4.4, 0.8, 0.8, 0.4], [7.95, 3.4, 0.6, 0.5, 0.8]]);
      k.ambient('#5e7068', '#262a1c', 0.78); for (const [x, z, i] of [[-6, -5.2, 18], [4.6, -5.2, 17], [-3.2, 5.2, 16], [-8.2, 1, 12], [8.2, -0.6, 13]]) k.lamp(x, 3.0, z, '#ffc070', i, { dist: 10 }); k.lamp(0, 5.8, 0, '#a8d0d8', 40, { shadow: true, spot: [0, 0, 0], angle: 1.3, dist: 16 }); k.lamp(0, 0.2, -0.2, '#60ff50', 5, { dist: 7 }); k.lamp(-3.4, 3.4, 3.2, '#ffdcae', 34, { dist: 11 }); k.lamp(3.6, 3.2, 3.4, '#cfe4dc', 34, { dist: 11 }); k.lamp(0, 3.6, -4.2, '#9fc4d8', 18, { dist: 9 }); k.lamp(8.3, 2.7, 2, '#ff2418', 8, { dist: 6 }); this.arc = k.lamp(0, 0.4, -0.2, '#9ad8ff', 0, { dist: 14 });
    },
    tick(w, dt, t) { this.arc.intensity = w.live > 0 ? 40 + Math.random() * 90 : 0; if (w.live > 0) w.live -= dt; },
  },
  intake: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-3.9, -8.9, 3.9, 9],
    outline: [[-3.4, 4.2, 3.4, 9], [-1.2, -1, 1.2, 4.2], [-3.9, -8.9, 3.9, -1]],
    cams: [cam('intake1', -3.4, 0.6, 3.4, 9), cam('intake2', -3.9, -8.9, 3.9, 0.6)],
    build(k, s) { box(k, 'intake'); k.ambient('#8c9490', '#34302a', 0.85); k.lamp(0, 3, 6.6, '#ffb870', 22, { shadow: true, spot: [0, 0, 6.6], angle: 1.35, dist: 12 }); k.lamp(0, 2.6, 1.6, '#f2f8ff', 22, { shadow: true, spot: [0, 0, 1.6], angle: 1.35, dist: 12 }); k.lamp(0, 2.9, -4.6, '#fff0d8', 30, { shadow: true, spot: [0, 0, -4.6], angle: 1.35, dist: 12 }); k.lamp(0, 1.2, -5, '#ffb040', 10, { dist: 6 }); A.intake?.build?.call(this, k, s); },
    tick(w, dt, t) { A.intake?.tick?.call(this, w, dt, t); },
  },
  shaft: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-8.4, -8.4, 8.4, 8.4],
    outline: [[-5.9, 5.4, 5.9, 8.4], [5.4, -5.9, 8.4, 5.9], [-5.9, -8.4, 5.9, -5.4], [-8.4, -5.9, -5.4, 5.9]],
    cams: [cam('shaft1', -6, 3.2, 6, 8.4), cam('shaft2', -8.4, -3, -4.6, 8.4), cam('shaft3', 4.6, -3, 8.4, 8.4), cam('shaft4', -8.4, -8.4, 8.4, -3), { plate: 'shaft5', cine: true }],
    build(k, s) { box(k, 'shaft'); k.ambient('#8aa09c', '#2e302e', 0.88); k.lamp(0, 3, 6.9, '#dff6f0', 26, { dist: 10 }); k.lamp(0, 3, -6.9, '#dff6f0', 24, { dist: 10 }); k.lamp(6.9, 3, 0, '#dff6f0', 26, { dist: 10 }); k.lamp(-6.9, 3, 0, '#dff6f0', 26, { dist: 10 }); k.lamp(0, 2.4, 0, '#ffe6b0', 30, { dist: 9 }); A.shaft?.build?.call(this, k, s); },
    tick(w, dt, t) { A.shaft?.tick?.call(this, w, dt, t); },
  },
  lounge: {
    amb: 'safe',
    surface: 'stone',
    bounds: [-5.9, -3.9, 5.9, 3.9],
    outline: [[-5.9, -3.9, 2.5, 3.9], [2.5, -0.5, 5.9, 3.9]],
    cams: [cam('lounge1', -1.5, -3.9, 5.9, 3.9), cam('lounge2', -5.9, -3.9, -1.5, 3.9)],
    build(k, s) { box(k, 'lounge'); k.ambient('#8c9490', '#3a3026', 0.85); k.lamp(-5, 2.2, 0, '#6fc0a8', 20, { dist: 9 }); k.lamp(-1.6, 2.8, 0.6, '#ffd8a0', 26, { shadow: true, spot: [-1.6, 0, 0.6], angle: 1.35, dist: 12 }); k.lamp(3.8, 2.8, 1.6, '#ffd8a0', 20, { shadow: true, spot: [3.8, 0, 1.6], angle: 1.35, dist: 12 }); A.lounge?.build?.call(this, k, s); },
    tick(w, dt, t) { A.lounge?.tick?.call(this, w, dt, t); },
  },
  voss: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-3.9, -2.9, 3.9, 2.9],
    cams: [cam('voss1', -3.9, -2.9, 0.6, 2.9), cam('voss2', 0.6, -2.9, 3.9, 2.9)],
    build(k, s) { box(k, 'voss'); k.ambient('#8c9490', '#302c28', 0.82); k.lamp(-1.8, 2.6, -0.4, '#e8f2ff', 18, { shadow: true, spot: [-1.8, 0, -0.4], angle: 1.35, dist: 12 }); k.lamp(2.4, 1.6, -0.4, '#ffb878', 18, { dist: 7 }); k.lamp(3.3, 0.9, -0.6, '#ff9a60', 6, { dist: 4 }); A.voss?.build?.call(this, k, s); },
    tick(w, dt, t) { A.voss?.tick?.call(this, w, dt, t); },
  },
  cold: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-7.8, -3.9, 7.8, 3.9],
    outline: [[-7.8, 1.3, 7.8, 3.9], [-7.8, -3.9, -4.6, 3.9], [-7.8, -3.9, 7.8, -1.3]],
    cams: [cam('cold1', -7.8, 1.3, 7.8, 3.9), cam('cold2', -7.8, -3.9, 7.8, 1.3)],
    build(k, s) { box(k, 'cold'); k.ambient('#8098b0', '#2a3038', 0.95); k.lamp(-3, 2.7, 2.6, '#d8ecff', 22, { shadow: true, spot: [-3, 0, 2.6], angle: 1.35, dist: 12 }); k.lamp(4, 2.7, 2.6, '#d8ecff', 22, { shadow: true, spot: [4, 0, 2.6], angle: 1.35, dist: 12 }); k.lamp(4, 2.7, -2.6, '#d8ecff', 18, { shadow: true, spot: [4, 0, -2.6], angle: 1.35, dist: 12 }); k.lamp(-3, 2.7, -2.6, '#d8ecff', 18, { shadow: true, spot: [-3, 0, -2.6], angle: 1.35, dist: 12 }); k.lamp(-6.6, 1.6, -0.6, '#ff9a48', 8, { dist: 5 }); A.cold?.build?.call(this, k, s); },
    tick(w, dt, t) { A.cold?.tick?.call(this, w, dt, t); },
  },
  grow: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-5.9, -8.9, 5.9, 8.9],
    outline: [[-5.9, -6.2, 5.9, 8.9], [-5.9, -8.9, -5.2, -6.2], [-5.2, -8.9, -2.2, -7.3], [-2.2, -8.9, 5.9, -6.4]],
    cams: [cam('grow1', -5.9, 2.4, 5.9, 8.9), cam('grow2', -5.9, -6.2, 5.9, 2.4), cam('grow3', -5.9, -8.9, 5.9, -6.2)],
    floorY: (x, z) => (x >= -2.2 ? (z < -6.4 ? 1.6 : 0) : x >= -5.2 && z < -7.2 ? (x + 5.2) / 3 * 1.6 : 0),
    build(k, s) { box(k, 'grow'); k.ambient('#66786a', '#221e20', 0.7); k.lamp(4.4, 3, -7.6, '#ffb870', 16, { dist: 9 }); k.lamp(-5.2, 2.4, 8, '#60ffe0', 8, { dist: 9 }); A.grow?.build?.call(this, k, s); },
    tick(w, dt, t) { A.grow?.tick?.call(this, w, dt, t); },
  },
  control: {
    amb: 'safe',
    surface: 'stone',
    bounds: [-6.9, -2.4, 6.9, 2.4],
    outline: [[-6.9, -2.4, 4.1, 2.4], [4.1, 0.7, 6.9, 2.4]],
    cams: [cam('control1', -6.9, -2.4, 1.4, 2.4), cam('control2', 1.4, -2.4, 6.9, 2.4)],
    build(k, s) { box(k, 'control'); k.ambient('#6c7c80', '#22242a', 0.72); k.lamp(-1.6, 1.4, -1, '#8fd0ff', 16, { dist: 7 }); k.lamp(5.6, 1.6, -0.8, '#fff2d8', 22, { dist: 8 }); k.lamp(-5, 2.4, 1, '#60d8c0', 9, { dist: 9 }); k.lamp(1.4, 2.4, 1.2, '#60d8c0', 9, { dist: 9 }); A.control?.build?.call(this, k, s); },
    tick(w, dt, t) { A.control?.tick?.call(this, w, dt, t); },
  },
  lab: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-5.4, -9.9, 5.4, 9.9],
    outline: [[-3.7, -9.9, 5.4, 9.9], [-5.4, -9.9, -3.7, 2.2], [-5.4, 2.2, -3.8, 9.9]],
    cams: [cam('lab1', -3.7, 1.5, 5.4, 9.9), cam('lab2', -5.4, 2.2, -3.7, 9.9), cam('lab3', -5.4, -9.9, 5.4, 1.5)],
    floorY: (x, z) => (x < -3.75 && z >= 2.2 ? Math.min(2.6, (z - 2.2) / 2) : z < -7.5 ? 0.3 : z < -7.2 ? 0.15 : 0),
    build(k, s) { box(k, 'lab'); k.ambient('#8aa09c', '#2c302e', 0.85); k.lamp(0.4, 3.2, 5, '#dff6f0', 26, { dist: 11 }); k.lamp(0.4, 3.2, -1.4, '#dff6f0', 26, { dist: 11 }); k.lamp(0.4, 3, -7.6, '#dff6f0', 22, { dist: 9 }); k.lamp(-4.6, 4.6, 8, '#dff6f0', 14, { dist: 9 }); k.lamp(0, 2.4, -9.4, '#ff2418', 6, { dist: 9 }); A.lab?.build?.call(this, k, s); },
    tick(w, dt, t) { A.lab?.tick?.call(this, w, dt, t); },
  },
  testroom: {
    amb: 'boss',
    surface: 'stone',
    bounds: [-7, -7, 7, 7],
    cams: [cam('testroom1', -7, 0, 7, 7), cam('testroom2', -7, -7, 7, 0), { plate: 'testroom3', cine: true }],
    build(k, s) { box(k, 'testroom'); k.ambient('#98a4a4', '#363a3a', 0.95); k.lamp(0, 6, 0, '#f4fbff', 80, { shadow: true, spot: [0, 0, 0], angle: 1.35, dist: 12 }); k.lamp(-4.6, 3, -4.6, '#f4fbff', 16, { dist: 9 }); k.lamp(4.6, 3, 4.6, '#f4fbff', 16, { dist: 9 }); A.testroom?.build?.call(this, k, s); },
    tick(w, dt, t) { A.testroom?.tick?.call(this, w, dt, t); },
  },
  tramhill: {
    amb: 'street',
    surface: 'wet',
    bounds: [-4.8, -14, 8.6, 12.5],
    outline: [[-4.8, -14, 4.8, 12.5], [4.8, -3.2, 8.6, 0.6]],
    cams: [cam('tramhill1', -4.8, 1.5, 4.8, 12.5), cam('tramhill2', -4.8, -14, 8.6, 2.2)],
    floorY: (x, z) => Math.min(2.4, Math.max(0, (12.5 - z) * 0.09)),
    build(k, s) { box(k, 'tramhill'); k.ambient('#66788f', '#3a2e26', 1.1); k.lamp(-3.8, 5, 8, '#ff9c4a', 50, { dist: 14 }); k.lamp(3.8, 6, -6, '#ff9c4a', 46, { dist: 14 }); k.lamp(0.9, 2.4, -1.5, '#dcecff', 26, { dist: 9 }); k.lamp(6.6, 2.6, -1.5, '#ffb870', 10, { dist: 9 }); this.sky = outdoors(k, 0.9); A.tramhill?.build?.call(this, k, s); },
    tick(w, dt, t) { this.sky(w, dt); A.tramhill?.tick?.call(this, w, dt, t); },
  },
  police: {
    amb: 'safe',
    surface: 'stone',
    bounds: [-8.6, -7, 8.6, 6.9],
    outline: [[-5.9, -5.3, 5.9, 6.9], [-1.9, -6.9, 1.9, -4.6], [1.9, -6.9, 6.1, -5.5], [-6.1, -6.9, -1.9, -5.5], [6.1, -6.9, 8.5, 5.4], [-8.5, -6.9, -6.1, 5.4]],
    cams: [cam('police1', -5.9, -1.6, 5.9, 6.9), cam('police1', 1.9, -5.4, 5.9, -1.6), cam('police2', -1.9, -6.9, 1.9, -1.6), cam('police2', 1.9, -6.9, 6.1, -5.4), cam('police3', -5.9, -1.6, -2.2, 3), cam('police3', -5.9, -5.4, -1.9, -1.6), cam('police4', 6.1, -6.9, 8.5, 5.4), cam('police5', -8.5, -6.9, -1.9, 5.4)],
    floorY: (x, z, a = Math.abs(x)) => (a > 6 ? 4.2 : a > 2 ? (z < -5.4 ? 2.1 + (a - 2) * 0.525 : 0) : z < -4.6 ? 2.1 : z <= -1.6 ? (-1.6 - z) * 0.7 : 0),
    build(k, s) { box(k, 'police'); k.ambient('#8a8068', '#3a2a1a', 0.85); k.lamp(0, 6.5, 2.2, '#a8bcff', 60, { shadow: true, spot: [0, 0, 2.2], angle: 1.35, dist: 12 }); k.lamp(-4, 3, 3.4, '#ffb870', 24, { dist: 9 }); k.lamp(4, 3, 3.4, '#ffb870', 22, { dist: 9 }); k.lamp(0, 5, -5.8, '#ffb870', 22, { dist: 9 }); k.lamp(7.3, 6.6, 1, '#ffb870', 20, { dist: 9 }); k.lamp(-7.3, 6.6, 1, '#ffb870', 18, { dist: 9 }); k.lamp(7.3, 6.6, -5, '#ffb870', 14, { dist: 9 }); k.lamp(-7.3, 6.6, -5, '#ffb870', 12, { dist: 9 }); A.police?.build?.call(this, k, s); },
    tick(w, dt, t) { A.police?.tick?.call(this, w, dt, t); },
  },
  clockroom: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-3.5, -2.5, 3.5, 2.5],
    cams: [cam('clockroom1', -3.4, -2.4, 3.4, 2.4), cam('clockroom2', -3.4, 1, 3.4, 2.4)],
    floorY: (x, z) => (z >= 1 ? 0.5 : z >= 0.5 && Math.abs(x) <= 0.6 ? 0.25 : 0),
    build(k, s) { box(k, 'clockroom'); k.ambient('#7c705a', '#2e2418', 0.8); k.lamp(0, 1.8, 2.3, '#ffe2b0', 34, { dist: 9 }); k.lamp(2.6, 1.8, -1.9, '#ff9a48', 9, { dist: 5 }); k.lamp(0, 3.8, -0.4, '#ffc684', 14, { shadow: true, spot: [0, 0, -0.4], angle: 1.35, dist: 12 }); A.clockroom?.build?.call(this, k, s); },
    tick(w, dt, t) { A.clockroom?.tick?.call(this, w, dt, t); },
  },
  pupper: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-6.8, -1.2, 6.8, 6.4],
    outline: [[-6.8, -1.2, 6.8, 1.2], [-6.8, 1.2, -4.6, 6.4]],
    cams: [cam('pupper1', -1, -1.2, 6.8, 1.2), cam('pupper2', -6.8, -1.2, -1, 6.4)],
    build(k, s) { box(k, 'pupper'); k.ambient('#6c7468', '#2a2620', 0.78); k.lamp(4, 2.4, 0.9, '#ffc684', 14, { dist: 8 }); k.lamp(-1.5, 2.4, 1, '#ffc684', 18, { dist: 9 }); k.lamp(-5.7, 2.4, 4.6, '#ffc684', 16, { dist: 8 }); A.pupper?.build?.call(this, k, s); },
    tick(w, dt, t) { A.pupper?.tick?.call(this, w, dt, t); },
  },
  pbreak: {
    amb: 'safe',
    surface: 'wood',
    bounds: [-2.6, -2, 2.6, 2],
    cams: [cam('pbreak1', -2.6, -2, 2.6, 2)],
    build(k, s) { box(k, 'pbreak'); k.ambient('#8d8878', '#4a3420', 0.85); k.lamp(0.2, 2.3, -0.4, '#ffc98c', 18, { shadow: true, spot: [0.2, 0, -0.4], angle: 1.35, dist: 12 }); k.lamp(2.2, 1, 0, '#ff5a2a', 6, { dist: 4 }); A.pbreak?.build?.call(this, k, s); },
    tick(w, dt, t) { A.pbreak?.tick?.call(this, w, dt, t); },
  },
  diner: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-5, -3.5, 5, 3.5],
    cams: [cam('diner1', -5, -3.5, 1.6, 3.5), cam('diner2', 0.8, -3.5, 5, 3.5), cam('diner3')],
    catchers: [[-5, -3.5, 5, 3.5, 0.006]],
    build(k) {
      box(k, 'diner'); k.ambient('#7a7468', '#33241a', 0.72); k.lamp(-1.2, 2.3, 0.4, '#ffb46a', 24, { shadow: true, spot: [-1.2, 0, 0.4], angle: 1.4, dist: 10 }); k.lamp(-2.9, 2.0, -1.4, '#ffb46a', 8, { dist: 6 }); k.lamp(2.35, 1.9, 2.5, '#ffb46a', 9, { dist: 6 }); k.lamp(3.7, 2.8, -0.4, '#d8f0d0', 12, { shadow: true, spot: [3.7, 0, -0.4], angle: 1.4, dist: 8, flicker: true }); k.lamp(4.3, 0.9, 2.2, '#ff5a2a', 6, { dist: 5 }); k.lamp(-4.6, 1.9, -1.1, '#4a78ff', 9, { dist: 6 });
    },
  },
  kitchen: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-4, -3, 4, 3],
    cams: [cam('kitchen1', -1.1, -3, 4, 3), cam('kitchen2', -4, -0.6, 0.2, 3), cam('kitchen3', -4, -3, -1.1, -0.6)],
    catchers: [[-4, -3, 4, 3, 0.006]],
    build(k) { box(k, 'kitchen'); k.ambient('#7c8478', '#2c2822', 0.72); tube(k, 1.2, 0.3, 2.6, 26); tube(k, -2.4, 1.4, 2.6, 9, { flicker: true }); k.lamp(1.35, 1.7, -2.4, '#ffbe78', 9, { dist: 5 }); k.lamp(-2.6, 2.2, -1.9, '#9ac8ff', 10, { dist: 5 }); },
  },
  drug: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-4, -3.25, 4, 3.25],
    cams: [cam('drug1', -4, -3.25, 1.4, 3.25), cam('drug2', 0.4, -3.25, 4, 3.25)],
    catchers: [[-4, -3.25, 4, 3.25, 0.006]],
    build(k) { box(k, 'drug'); k.ambient('#74826f', '#2c241c', 0.70); tube(k, -2.1, 0.2, 2.7, 22); tube(k, -1.0, -2.4, 2.7, 11); k.lamp(3.4, 1.9, -0.6, '#30ff80', 12, { dist: 7 }); k.lamp(-2.15, 1.4, -1.5, '#ffd8a0', 4, { dist: 4 }); k.lamp(2.4, 2.4, 1.6, '#cfe0d0', 9, { shadow: true, spot: [2.4, 0, 1.2], angle: 1.35, dist: 7 }); },
  },
  upper: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-6, -1.2, 6, 1.2],
    cams: [cam('upper1', -6, -1.2, 0.4, 1.2), cam('upper2', -0.4, -1.2, 6, 1.2), cam('upper3')],
    catchers: [[-6, -1.2, 6, 1.2, 0.010]],
    build(k) { box(k, 'upper'); k.ambient('#7d6a58', '#33201a', 0.76); k.lamp(-4.8, 2.3, 0, '#ffb870', 12, { shadow: true, spot: [-4.8, 0, 0], angle: 1.35 }); k.lamp(-2.9, 2.6, 0.1, '#86a4ff', 14, { shadow: true, spot: [-2.9, 0, 0.1], angle: 0.8 }); k.lamp(1.0, 2.3, 0, '#ffb870', 14, { shadow: true, spot: [1.0, 0, 0], angle: 1.35 }); k.lamp(4.9, 1.9, 0, '#8fa6d8', 8, { dist: 5 }); k.lamp(-5.4, 0.4, -0.8, '#ff9a48', 3, { dist: 3, flicker: true }); },
  },
  r203a: {
    amb: 'safe',
    surface: 'wood',
    bounds: [-3.2, -2.5, 3.2, 2.5],
    cams: [cam('r203a1', -3.2, -2.5, 1.2, 2.5), cam('r203a2', 0.4, -2.5, 3.2, 2.5)],
    catchers: [[-3.2, -2.5, 3.2, 2.5, 0.010]],
    build(k) { box(k, 'r203a'); k.trunk(-0.15, 2.12, PI + 0.05); k.ambient('#7a7462', '#33261a', 0.76); k.lamp(0.4, 2.4, 0.9, '#ffc080', 22, { shadow: true, spot: [0.4, 0, 0.6], angle: 1.4, dist: 8 }); k.lamp(-2.8, 1.7, -0.4, '#ffb870', 6, { dist: 5 }); k.lamp(2.4, 1.6, -0.8, '#ffc88a', 6, { dist: 4 }); k.lamp(-0.2, 2.0, -2.2, '#86a4ff', 10, { dist: 6 }); },
  },
  r206a: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-3.2, -2.5, 3.2, 2.5],
    cams: [cam('r206a1', -3.2, -2.5, 1.2, 2.5), cam('r206a2', 0.4, -2.5, 3.2, 2.5)],
    catchers: [[-3.2, -2.5, 3.2, 2.5, 0.010]],
    build(k) { box(k, 'r206a'); k.ambient('#7d6a58', '#33201a', 0.76); k.lamp(0.6, 2.4, 0.8, '#ffba78', 22, { shadow: true, spot: [0.6, 0, 0.5], angle: 1.4, dist: 8 }); k.lamp(-1.4, 1.3, -1.1, '#c8ffd0', 4, { dist: 4 }); k.lamp(2.8, 1.8, 1.1, '#ffb870', 6, { dist: 5 }); k.lamp(-0.2, 2.0, -2.2, '#86a4ff', 9, { dist: 6 }); },
  },
  flat: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-3.4, -2.7, 3.4, 2.7],
    cams: [cam('flat1', -0.6, -2.7, 3.4, 2.7), cam('flat2', -3.4, -2.7, 0.4, 2.7)],
    catchers: [[-3.4, -2.7, 3.4, 2.7, 0.006]],
    build(k) { box(k, 'flat'); k.ambient('#7a7056', '#33261a', 0.74); k.lamp(0.75, 2.0, 0.35, '#ffc080', 20, { shadow: true, spot: [0.75, 0, 0.35], angle: 1.4, dist: 8 }); k.lamp(-2.3, 2.0, 0.4, '#ffc080', 9, { dist: 5 }); k.lamp(-1.3, 2.1, 1.4, '#ffc080', 9, { dist: 6 }); k.lamp(-1.7, 1.8, -2.4, '#86a4ff', 8, { dist: 5 }); },
  },
  chief: {
    amb: 'inside',
    surface: 'wood',
    bounds: [-3.7, -2.9, 3.7, 2.9],
    cams: [cam('chief1', -0.8, -2.9, 3.7, 2.9), cam('chief2', -3.7, -2.9, 0.6, 2.9)],
    catchers: [[-3.7, -2.9, 3.7, 2.9, 0.010]],
    build(k) { box(k, 'chief'); k.ambient('#76785e', '#33241a', 0.76); k.lamp(0.6, 2.7, 1.0, '#ffc080', 26, { shadow: true, spot: [0.6, 0, 0.8], angle: 1.4, dist: 9 }); k.lamp(-2.4, 2.5, 0.4, '#ffc080', 13, { shadow: true, spot: [-2.4, 0, 0.4], angle: 1.35, dist: 8 }); k.lamp(0.2, 1.6, -1.0, '#ffd8a0', 5, { dist: 4 }); k.lamp(1.7, 2.0, -2.5, '#9ab4ff', 9, { dist: 6 }); k.lamp(-1.7, 2.0, -2.5, '#9ab4ff', 9, { dist: 6 }); },
  },
  records: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-4, -3, 4, 3],
    cams: [cam('records1', 0.2, -3, 4, 3), cam('records2', -4, -0.3, 0.6, 3), cam('records3', -4, -3, 0.6, -0.1)],
    catchers: [[-4, -3, 4, 3, 0.006]],
    build(k) { box(k, 'records'); k.ambient('#7a8a78', '#2a2c28', 0.72); tube(k, -1.9, 0.5, 2.6, 22); tube(k, 1.7, 0.7, 2.6, 15); k.lamp(-2.85, 2.4, -1.2, '#dff4d8', 8, { dist: 5 }); k.lamp(-1.0, 2.4, -1.2, '#dff4d8', 6, { dist: 5, flicker: true }); k.lamp(2.7, 1.3, -0.6, '#60ffb0', 4, { dist: 4 }); },
  },
  pump: {
    amb: 'inside',
    surface: 'wet',
    bounds: [-3.8, -2.8, 3.8, 2.8],
    cams: [cam('pump1', -3.8, -2.8, 0.8, 2.8), cam('pump2', 0, -2.8, 3.8, 2.8)],
    catchers: [[-3.8, -2.8, 3.8, 2.8, 0.006]],
    build(k) { box(k, 'pump'); k.ambient('#66746c', '#28241a', 0.72); k.lamp(-0.9, 3.0, 0.2, '#ffc070', 26, { shadow: true, spot: [-0.9, 0, 0.2], angle: 1.4, dist: 9 }); k.lamp(2.2, 3.0, 0.2, '#ffc070', 20, { shadow: true, spot: [2.2, 0, 0.2], angle: 1.4, dist: 9 }); k.lamp(0.2, 2.2, -2.5, '#ff2c1c', 5, { dist: 5 }); k.lamp(-3.2, 2.6, 2.2, '#88a8ff', 7, { dist: 6 }); },
  },
  underpass: {
    amb: 'street',
    surface: 'wet',
    bounds: [-8.6, -14, 4.8, 12.5],
    outline: [[-4.8, -14, 4.8, 12.5], [-8.6, -4, -4.8, 2]],
    cams: [cam('underpass1', -8.6, 0, 4.8, 12.5), cam('underpass2', -8.6, -14, 4.8, 0)],
    floorY: (x, z) => Math.min(2.4, Math.max(0, (12.5 - z) * 0.09)),
    build(k) { box(k, 'underpass'); k.ambient('#66788f', '#2e2c2a', 1.05); k.lamp(-6.8, 1.9, -1.2, '#ff8a38', 34, { dist: 9, flicker: true }); k.lamp(0.4, 6, -1.4, '#dfe8ff', 60, { shadow: true, spot: [0.4, 0, -1.4], angle: 0.9, dist: 13 }); k.lamp(2.5, 4.4, 8.6, '#ffb870', 34, { dist: 12 }); k.lamp(-2, 6, -10.6, '#ffb060', 34, { dist: 12 }); this.sky = outdoors(k, 0.8); },
    tick(w, dt) { this.sky(w, dt); },
  },
  atrium: {
    amb: 'inside',
    surface: 'stone',
    bounds: [-6.9, -7.9, 6.9, 7.9],
    outline: [[-5.2, -5.4, 6.9, 7.9], [-6.9, -0.4, -5.2, 7.9], [-6.9, -7.9, -5.3, -0.4], [-6.9, -7.9, 4.5, -5.6]],
    cams: [cam('atrium1', -6.9, 2.2, 6.9, 7.9), cam('atrium1', -6.9, -0.4, -5.2, 2.2), cam('atrium2', -6.9, -7.9, 4.5, -0.4), cam('atrium3', 1.6, -5.4, 6.9, 2.2), cam('atrium4', -5.2, -5.4, 1.6, 2.2)],
    floorY: (x, z) => (z < -5.6 && x <= 4.5 ? 3.2 : x < -5.3 && z <= -0.4 ? (-0.4 - z) / 5.2 * 3.2 : 0),
    build(k, s) { box(k, 'atrium'); k.ambient('#8a968c', '#33332c', 0.88); k.lamp(0, 6.6, 0.5, '#cfdcf0', 70, { shadow: true, spot: [0, 0, 0.5], angle: 1.35, dist: 12 }); k.lamp(-5.6, 2.8, 4, '#ffb870', 16, { dist: 9 }); k.lamp(5.4, 2.8, 2, '#ff2418', 8, { dist: 9 }); k.lamp(4, 2.8, -3.6, '#dff4d8', 18, { dist: 9 }); k.lamp(-3.4, 2.8, -3, '#dff4d8', 16, { dist: 9 }); k.lamp(-1, 5.6, -6.8, '#ffb870', 20, { dist: 9 }); k.lamp(3.4, 2.8, 5.6, '#ffb870', 14, { dist: 9 }); A.atrium?.build?.call(this, k, s); },
    tick(w, dt, t) { A.atrium?.tick?.call(this, w, dt, t); },
  },
};
