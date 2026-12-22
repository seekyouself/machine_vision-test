// Room loading, collision, navigation, fixed cameras, pre-rendered plates and the final post pass.
import * as THREE from 'three';
import { ROOMS } from './rooms.js';
import { itemModel } from './models.js';
import streetC from '../assets/street.jpg'; import streetD from '../assets/street_depth.png'; import streetJ from '../assets/street.json';
import alleyC from '../assets/alley.jpg'; import alleyD from '../assets/alley_depth.png'; import alleyJ from '../assets/alley.json';
import cornerC from '../assets/corner.jpg'; import cornerD from '../assets/corner_depth.png'; import cornerJ from '../assets/corner.json';

import office1C from '../assets/office1.jpg'; import office1D from '../assets/office1_depth.png'; import office1J from '../assets/office1.json';
import office2C from '../assets/office2.jpg'; import office2D from '../assets/office2_depth.png'; import office2J from '../assets/office2.json';
import hall1C from '../assets/hall1.jpg'; import hall1D from '../assets/hall1_depth.png'; import hall1J from '../assets/hall1.json';
import hall2C from '../assets/hall2.jpg'; import hall2D from '../assets/hall2_depth.png'; import hall2J from '../assets/hall2.json';
import hall3C from '../assets/hall3.jpg'; import hall3D from '../assets/hall3_depth.png'; import hall3J from '../assets/hall3.json';
import storage1C from '../assets/storage1.jpg'; import storage1D from '../assets/storage1_depth.png'; import storage1J from '../assets/storage1.json';
import storage2C from '../assets/storage2.jpg'; import storage2D from '../assets/storage2_depth.png'; import storage2J from '../assets/storage2.json';
import hotel1C from '../assets/hotel1.jpg'; import hotel1D from '../assets/hotel1_depth.png'; import hotel1J from '../assets/hotel1.json';
import hotel2C from '../assets/hotel2.jpg'; import hotel2D from '../assets/hotel2_depth.png'; import hotel2J from '../assets/hotel2.json';

import garage1C from '../assets/garage1.jpg'; import garage1D from '../assets/garage1_depth.png'; import garage1J from '../assets/garage1.json';
import garage2C from '../assets/garage2.jpg'; import garage2D from '../assets/garage2_depth.png'; import garage2J from '../assets/garage2.json';
import apartment1C from '../assets/apartment1.jpg'; import apartment1D from '../assets/apartment1_depth.png'; import apartment1J from '../assets/apartment1.json';
import apartment2C from '../assets/apartment2.jpg'; import apartment2D from '../assets/apartment2_depth.png'; import apartment2J from '../assets/apartment2.json';
import hospital1C from '../assets/hospital1.jpg'; import hospital1D from '../assets/hospital1_depth.png'; import hospital1J from '../assets/hospital1.json';
import hospital2C from '../assets/hospital2.jpg'; import hospital2D from '../assets/hospital2_depth.png'; import hospital2J from '../assets/hospital2.json';
import park1C from '../assets/park1.jpg'; import park1D from '../assets/park1_depth.png'; import park1J from '../assets/park1.json';
import park2C from '../assets/park2.jpg'; import park2D from '../assets/park2_depth.png'; import park2J from '../assets/park2.json';
import subway1C from '../assets/subway1.jpg'; import subway1D from '../assets/subway1_depth.png'; import subway1J from '../assets/subway1.json';
import subway2C from '../assets/subway2.jpg'; import subway2D from '../assets/subway2_depth.png'; import subway2J from '../assets/subway2.json';
import train1C from '../assets/train1.jpg'; import train1D from '../assets/train1_depth.png'; import train1J from '../assets/train1.json';
import train2C from '../assets/train2.jpg'; import train2D from '../assets/train2_depth.png'; import train2J from '../assets/train2.json';
import sewer1C from '../assets/sewer1.jpg'; import sewer1D from '../assets/sewer1_depth.png'; import sewer1J from '../assets/sewer1.json';
import sewer2C from '../assets/sewer2.jpg'; import sewer2D from '../assets/sewer2_depth.png'; import sewer2J from '../assets/sewer2.json';
import lab1C from '../assets/lab1.jpg'; import lab1D from '../assets/lab1_depth.png'; import lab1J from '../assets/lab1.json';
import lab2C from '../assets/lab2.jpg'; import lab2D from '../assets/lab2_depth.png'; import lab2J from '../assets/lab2.json';

const PLATES = { garage1: [garage1C, garage1D, garage1J], garage2: [garage2C, garage2D, garage2J], apartment1: [apartment1C, apartment1D, apartment1J], apartment2: [apartment2C, apartment2D, apartment2J], hospital1: [hospital1C, hospital1D, hospital1J], hospital2: [hospital2C, hospital2D, hospital2J], park1: [park1C, park1D, park1J], park2: [park2C, park2D, park2J], subway1: [subway1C, subway1D, subway1J], subway2: [subway2C, subway2D, subway2J], train1: [train1C, train1D, train1J], train2: [train2C, train2D, train2J], sewer1: [sewer1C, sewer1D, sewer1J], sewer2: [sewer2C, sewer2D, sewer2J], lab1: [lab1C, lab1D, lab1J], lab2: [lab2C, lab2D, lab2J], office1: [office1C, office1D, office1J], office2: [office2C, office2D, office2J], hall1: [hall1C, hall1D, hall1J], hall2: [hall2C, hall2D, hall2J], hall3: [hall3C, hall3D, hall3J], storage1: [storage1C, storage1D, storage1J], storage2: [storage2C, storage2D, storage2J], hotel1: [hotel1C, hotel1D, hotel1J], hotel2: [hotel2C, hotel2D, hotel2J], street: [streetC, streetD, streetJ], alley: [alleyC, alleyD, alleyJ], corner: [cornerC, cornerD, cornerJ] };
export const ASPECT = 16 / 9, NEAR = 0.1, FAR = 90;
const loader = new THREE.TextureLoader(), cache = {};
const loadTex = (url, data) => (cache[url] ??= new Promise((ok, no) => loader.load(url, (t) => {
  if (data) { t.colorSpace = THREE.NoColorSpace; t.minFilter = t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; t.premultiplyAlpha = false; }
  else { t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; }
  t.needsUpdate = true; ok(t);
}, undefined, no)));

/** Helpers handed to a room's build(). Everything solid also registers a collider. */
class Kit {
  constructor(world, scene) { this.w = world; this.scene = scene; }
  solid(x, z, w, d, h = 3, ry = 0) { this.w.cols.push({ x, z, hw: w / 2, hd: d / 2, h, c: Math.cos(ry), s: Math.sin(ry) }); }
  lamp(x, y, z, c, i, o = {}) {
    const l = o.spot ? new THREE.SpotLight(c, i, o.dist ?? 12, o.angle ?? 1.1, 0.7) : new THREE.PointLight(c, i, o.dist ?? 9);
    l.position.set(x, y, z); if (o.spot) { l.target.position.set(...o.spot); this.scene.add(l.target); }
    if (o.shadow) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.0008; l.shadow.normalBias = 0.03; l.shadow.radius = 4; l.shadow.camera.near = 0.15; }
    this.scene.add(l); if (o.flicker) this.w.flicker.push({ l, base: i, t: 0 }); return l;
  }
  ambient(sky, ground, i) { this.scene.add(new THREE.HemisphereLight(sky, ground, i)); }
}

const plateVert = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
const plateMat = () => new THREE.ShaderMaterial({
  uniforms: { map: { value: null }, depth: { value: null }, zn: { value: 0.5 }, near: { value: NEAR }, far: { value: FAR }, gain: { value: 1 } }, vertexShader: plateVert, depthFunc: THREE.AlwaysDepth,
  fragmentShader: `uniform sampler2D map, depth; uniform float zn, near, far, gain; varying vec2 vUv;
    void main(){ vec2 d = texture2D(depth, vUv).rg; float inv = max((d.r * 255.0 * 256.0 + d.g * 255.0) / 65535.0 / zn, 1.0 / far);
      gl_FragDepth = (inv - 1.0 / near) / (1.0 / far - 1.0 / near); gl_FragColor = vec4(texture2D(map, vUv).rgb * gain, 1.0); }`,
});
const toThree = new THREE.Matrix4().makeRotationX(-Math.PI / 2);       // Blender z-up to three y-up

export class World {
  constructor(renderer) { this.r = renderer; this.camera = new THREE.PerspectiveCamera(45, ASPECT, NEAR, FAR); this.plate = null; this.cols = []; this.flicker = []; }
  async preload(progress) {
    const jobs = [...Object.values(PLATES).flatMap(([c, d]) => [loadTex(c), loadTex(d, true)])]; let n = 0;
    await Promise.all(jobs.map((j) => j.then(() => progress?.(++n / jobs.length))));
    this.plates = Object.fromEntries(await Promise.all(Object.entries(PLATES).map(async ([k, [c, d, j]]) => [k, { c: await loadTex(c), d: await loadTex(d, true), j }])));
  }
  load(id, state) {
    this.id = id; this.def = ROOMS[id]; this.scene = new THREE.Scene(); this.scene.background = new THREE.Color('#000'); this.cols = []; this.flicker = []; this.items = {}; this.cam = null;
    const k = (this.kit = new Kit(this, this.scene)); this.def.build(k, state);
    const q = (this.plate = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), plateMat())); q.frustumCulled = false; q.renderOrder = -1000; this.scene.add(q);
    for (const [x0, z0, x1, z1, y] of this.def.catchers) { const s = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), new THREE.ShadowMaterial({ opacity: 0.62, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -40 })); s.rotation.x = -Math.PI / 2; s.position.set((x0 + x1) / 2, y + 0.015, (z0 + z1) / 2); s.receiveShadow = true; this.scene.add(s); }
    const [x0, z0, x1, z1] = this.def.bounds, t = 1;                 // outer limits
    for (const [x, z, w, d] of [[x0 - t / 2, (z0 + z1) / 2, t, z1 - z0 + 2], [x1 + t / 2, (z0 + z1) / 2, t, z1 - z0 + 2], [(x0 + x1) / 2, z0 - t / 2, x1 - x0 + 2, t], [(x0 + x1) / 2, z1 + t / 2, x1 - x0 + 2, t]]) k.solid(x, z, w, d);
    this.fill = new THREE.DirectionalLight('#c8d4e0', this.def.fill ?? 0.55); this.scene.add(this.fill, this.fill.target);   // keeps figures readable from the camera side
    this.buildNav();
  }
  addItem(it) { const m = itemModel(it.file ? 'file' : it.item); const g = new THREE.Group(); g.add(m); g.position.set(...it.pos); g.rotation.y = it.ry ?? 0; if (it.lay) m.rotation.z = Math.PI / 2; const s = it.scale ?? 1.25; m.scale.setScalar(s); this.scene.add(g); this.items[it.id] = g; }
  removeItem(id) { this.items[id]?.removeFromParent(); delete this.items[id]; }
  floorY(x, z) { return this.def.floorY?.(x, z) ?? 0; }

  // ---- collision
  resolve(p, r) {
    for (let it = 0; it < 3; it++) for (const c of this.cols) {
      const dx = p.x - c.x, dz = p.z - c.z, lx = dx * c.c - dz * c.s, lz = dx * c.s + dz * c.c;
      const qx = Math.max(-c.hw, Math.min(c.hw, lx)), qz = Math.max(-c.hd, Math.min(c.hd, lz)); let ex = lx - qx, ez = lz - qz, d = Math.hypot(ex, ez);
      if (d >= r) continue;
      let ox, oz;
      if (d > 1e-5) { ox = ex / d * (r - d); oz = ez / d * (r - d); }
      else { const px = c.hw - Math.abs(lx), pz = c.hd - Math.abs(lz); if (px < pz) { ox = Math.sign(lx || 1) * (px + r); oz = 0; } else { ox = 0; oz = Math.sign(lz || 1) * (pz + r); } }
      p.x += ox * c.c + oz * c.s; p.z += -ox * c.s + oz * c.c;
    }
  }
  /** Distance along a ray to the first collider taller than h, or Infinity. */
  ray(x, z, dx, dz, h) {
    let best = Infinity;
    for (const c of this.cols) {
      if (c.h < h) continue;
      const ax = x - c.x, az = z - c.z, ox = ax * c.c - az * c.s, oz = ax * c.s + az * c.c, vx = dx * c.c - dz * c.s, vz = dx * c.s + dz * c.c;
      let t0 = 0, t1 = best;
      for (const [o, v, e] of [[ox, vx, c.hw], [oz, vz, c.hd]]) { if (Math.abs(v) < 1e-9) { if (Math.abs(o) > e) { t1 = -1; break; } } else { let a = (-e - o) / v, b = (e - o) / v; if (a > b) [a, b] = [b, a]; t0 = Math.max(t0, a); t1 = Math.min(t1, b); } }
      if (t1 >= t0) best = t0;
    }
    return best;
  }
  sees(a, b, h = 1.3) { const dx = b.x - a.x, dz = b.z - a.z, d = Math.hypot(dx, dz) || 1e-6; return this.ray(a.x, a.z, dx / d, dz / d, h) >= d - 0.05; }

  // ---- navigation grid
  buildNav() {
    const [x0, z0, x1, z1] = this.def.bounds, s = 0.25, w = Math.ceil((x1 - x0) / s), h = Math.ceil((z1 - z0) / s), g = new Uint8Array(w * h), p = new THREE.Vector3();
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { p.set(x0 + (i + 0.5) * s, 0, z0 + (j + 0.5) * s); const X = p.x, Z = p.z; for (const c of this.cols) { const dx = X - c.x, dz = Z - c.z, lx = Math.abs(dx * c.c - dz * c.s) - c.hw, lz = Math.abs(dx * c.s + dz * c.c) - c.hd; if (Math.hypot(Math.max(0, lx), Math.max(0, lz)) < 0.27) { g[j * w + i] = 1; break; } } }
    this.nav = { x0, z0, s, w, h, g };
  }
  cell(p) { const n = this.nav; return [Math.max(0, Math.min(n.w - 1, Math.floor((p.x - n.x0) / n.s))), Math.max(0, Math.min(n.h - 1, Math.floor((p.z - n.z0) / n.s)))]; }
  open(p) { const [i, j] = this.cell(p); return !this.nav.g[j * this.nav.w + i]; }
  clear(a, b) { const d = Math.hypot(b.x - a.x, b.z - a.z), n = Math.ceil(d / 0.12), p = { x: 0, z: 0 }; for (let i = 1; i < n; i++) { p.x = a.x + (b.x - a.x) * i / n; p.z = a.z + (b.z - a.z) * i / n; if (!this.open(p)) return false; } return true; }
  nearestOpen(i, j) { const { w, h, g } = this.nav; if (!g[j * w + i]) return [i, j]; for (let r = 1; r < 9; r++) for (let y = -r; y <= r; y++) for (let x = -r; x <= r; x++) { const a = i + x, b = j + y; if (Math.max(Math.abs(x), Math.abs(y)) === r && a >= 0 && b >= 0 && a < w && b < h && !g[b * w + a]) return [a, b]; } return [i, j]; }
  /** Next point to walk to on the way from a to b, or null when unreachable. */
  route(a, b) {
    if (this.clear(a, b)) return { x: b.x, z: b.z };
    const { w, h, g, s, x0, z0 } = this.nav, [si, sj] = this.nearestOpen(...this.cell(a)), [ti, tj] = this.nearestOpen(...this.cell(b)), S = sj * w + si, T = tj * w + ti;
    if (S === T) return { x: b.x, z: b.z };
    const cost = new Float32Array(w * h).fill(Infinity), from = new Int32Array(w * h).fill(-1), heap = [[0, S]]; cost[S] = 0;
    const push = (e) => { let i = heap.push(e) - 1; while (i) { const p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; [heap[p], heap[i]] = [heap[i], heap[p]]; i = p; } };
    const pop = () => { const top = heap[0], l = heap.pop(); if (heap.length) { heap[0] = l; let i = 0; for (;;) { let c = 2 * i + 1; if (c >= heap.length) break; if (c + 1 < heap.length && heap[c + 1][0] < heap[c][0]) c++; if (heap[i][0] <= heap[c][0]) break; [heap[i], heap[c]] = [heap[c], heap[i]]; i = c; } } return top; };
    while (heap.length) {
      const [, n] = pop(); if (n === T) break; const i = n % w, j = (n / w) | 0;
      for (let y = -1; y <= 1; y++) for (let x = -1; x <= 1; x++) { const a1 = i + x, b1 = j + y, m = b1 * w + a1; if ((!x && !y) || a1 < 0 || b1 < 0 || a1 >= w || b1 >= h || g[m] || (x && y && (g[j * w + a1] || g[b1 * w + i]))) continue; const c = cost[n] + (x && y ? 1.414 : 1); if (c < cost[m]) { cost[m] = c; from[m] = n; push([c + Math.hypot(a1 - ti, b1 - tj), m]); } }
    }
    if (from[T] < 0) return null;
    const pts = []; for (let n = T; n !== S && n >= 0; n = from[n]) pts.push({ x: x0 + (n % w + 0.5) * s, z: z0 + (((n / w) | 0) + 0.5) * s });
    for (const p of pts) if (this.clear(a, p)) return p;
    return pts[pts.length - 1];
  }

  // ---- cameras
  updateCamera(p, force) {
    const inside = (c) => p.x >= c.zone[0] && p.z >= c.zone[1] && p.x <= c.zone[2] && p.z <= c.zone[3];
    if (!force && this.cam && inside(this.cam)) return false;
    const c = this.def.cams.find(inside) ?? this.cam ?? this.def.cams[0];
    if (c === this.cam && !force) return false;
    this.cam = c;
    const { c: col, d, j } = this.plates[c.plate], u = this.plate.material.uniforms; u.map.value = col; u.depth.value = d; u.zn.value = j.near;
    this.camera.fov = 2 * Math.atan(Math.tan((j.fovX * Math.PI) / 360) / ASPECT) * 180 / Math.PI;
    new THREE.Matrix4().set(...j.matrix.flat()).premultiply(toThree).decompose(this.camera.position, this.camera.quaternion, this.camera.scale);
    this.camera.updateProjectionMatrix(); this.camera.updateMatrixWorld(true); this.fill.position.copy(this.camera.position); this.camera.getWorldDirection(this.fill.target.position).add(this.camera.position); return true;
  }
  tick(dt, t) { for (const f of this.flicker) { f.t -= dt; if (f.t < 0) { f.t = Math.random() < 0.85 ? 0.05 + Math.random() * 0.1 : 1 + Math.random() * 3; f.l.intensity = f.base * (f.t > 0.5 ? 1 : 0.25 + Math.random() * 0.8); } } this.def.tick?.(this, dt, t); }
}

/** Offscreen render plus a grading pass: vignette, grain, slight fringe, damage tint. */
export class Post {
  constructor(renderer) {
    this.r = renderer; this.rt = new THREE.WebGLRenderTarget(16, 9, { type: THREE.HalfFloatType, samples: 4 });
    this.mat = new THREE.ShaderMaterial({ uniforms: { map: { value: this.rt.texture }, t: { value: 0 }, hurt: { value: 0 }, bright: { value: 1 }, grain: { value: 0.045 } }, vertexShader: plateVert, depthTest: false, depthWrite: false,
      fragmentShader: `uniform sampler2D map; uniform float t, hurt, bright, grain; varying vec2 vUv;
        float n(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233)) + t) * 43758.5453); }
        void main(){ vec2 c = vUv - 0.5; float r2 = dot(c, c); vec2 o = c * r2 * 0.006; vec3 k = vec3(texture2D(map, vUv + o).r, texture2D(map, vUv).g, texture2D(map, vUv - o).b);
          k *= 1.0 - 0.35 * r2; k = mix(k, k * vec3(1.0, 0.25, 0.2) + vec3(0.10, 0.0, 0.0), hurt * smoothstep(0.05, 0.5, r2) );
          gl_FragColor = vec4(k * bright, 1.0);
          #include <colorspace_fragment>
          gl_FragColor.rgb += (n(floor(vUv * vec2(960.0, 540.0))) - 0.5) * grain; }` });
    this.scene = new THREE.Scene(); const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat); q.frustumCulled = false; this.scene.add(q); this.cam = new THREE.Camera();
  }
  size(w, h) { this.rt.setSize(w, h); }
  render(scene, camera) { this.r.setRenderTarget(this.rt); this.r.clear(); this.r.render(scene, camera); this.r.setRenderTarget(null); this.r.render(this.scene, this.cam); }
}
