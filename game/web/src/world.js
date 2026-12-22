// Room loading, collision, navigation, fixed cameras, pre-rendered plates and the final post pass.
import * as THREE from 'three';
import { ROOMS } from './rooms.js';
import { M, B, C, part, itemModel } from './models.js';
import woodUrl from '../assets/wood.jpg'; import plasterUrl from '../assets/plaster.jpg'; import concreteUrl from '../assets/concrete.jpg'; import tileUrl from '../assets/tile.jpg'; import metalUrl from '../assets/metal.jpg';
import streetC from '../assets/street.jpg'; import streetD from '../assets/street_depth.png'; import streetJ from '../assets/street.json';
import alleyC from '../assets/alley.jpg'; import alleyD from '../assets/alley_depth.png'; import alleyJ from '../assets/alley.json';
import cornerC from '../assets/corner.jpg'; import cornerD from '../assets/corner_depth.png'; import cornerJ from '../assets/corner.json';

const PLATES = { street: [streetC, streetD, streetJ], alley: [alleyC, alleyD, alleyJ], corner: [cornerC, cornerD, cornerJ] };
const TEX = { wood: woodUrl, plaster: plasterUrl, concrete: concreteUrl, tile: tileUrl, metal: metalUrl };
export const ASPECT = 16 / 9, NEAR = 0.1, FAR = 90;
const loader = new THREE.TextureLoader(), cache = {};
const loadTex = (url, data) => (cache[url] ??= new Promise((ok, no) => loader.load(url, (t) => {
  if (data) { t.colorSpace = THREE.NoColorSpace; t.minFilter = t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; t.premultiplyAlpha = false; }
  else { t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; }
  t.needsUpdate = true; ok(t);
}, undefined, no)));

/** Box with UVs measured in metres so textures keep their scale. */
function uvBox(w, h, d, s) {
  const g = new THREE.BoxGeometry(w, h, d), u = g.attributes.uv, n = g.attributes.normal;
  for (let i = 0; i < u.count; i++) { const ax = Math.abs(n.getX(i)) > 0.5, ay = Math.abs(n.getY(i)) > 0.5; u.setXY(i, u.getX(i) * (ax ? d : w) / s, u.getY(i) * (ay ? d : h) / s); }
  return g;
}

/** Helpers handed to a room's build(). Everything solid also registers a collider. */
class Kit {
  constructor(world, scene, tex) { this.w = world; this.scene = scene; this.tex = tex; this.mats = {}; }
  mat(t, tint = '#fff', rough = 0.85, metal = 0) { return (this.mats[[t, tint, rough]] ??= t[0] === '#' ? M(t, rough, metal) : new THREE.MeshStandardMaterial({ map: this.tex[t], color: tint, roughness: rough, metalness: metal })); }
  solid(x, z, w, d, h = 3, ry = 0) { this.w.cols.push({ x, z, hw: w / 2, hd: d / 2, h, c: Math.cos(ry), s: Math.sin(ry) }); }
  box(x, y, z, w, h, d, mat, o = {}) {
    const m = new THREE.Mesh(uvBox(w, h, d, o.scale ?? 1.5), typeof mat === 'string' ? this.mat(mat, o.tint, o.rough, o.metal) : mat);
    m.position.set(x, y + h / 2, z); m.rotation.y = o.ry ?? 0; m.castShadow = o.cast ?? true; m.receiveShadow = true; this.scene.add(m);
    if (o.solid) this.solid(x, z, w, d, y + h, o.ry ?? 0);
    return m;
  }
  floor(x0, z0, x1, z1, mat, o = {}) { return this.box((x0 + x1) / 2, -0.1, (z0 + z1) / 2, x1 - x0, 0.1, z1 - z0, mat, { cast: false, ...o }); }
  ceiling(x0, z0, x1, z1, h, mat, o = {}) { return this.box((x0 + x1) / 2, h, (z0 + z1) / 2, x1 - x0, 0.1, z1 - z0, mat, { cast: false, ...o }); }
  /** Straight wall along x or z with optional door gaps [{at, w}], wainscot and skirting. */
  wall(x0, z0, x1, z1, h, mat, o = {}) {
    const along = Math.abs(x1 - x0) > Math.abs(z1 - z0), a = along ? Math.min(x0, x1) : Math.min(z0, z1), b = along ? Math.max(x0, x1) : Math.max(z0, z1), f = along ? z0 : x0, t = 0.16, n = o.out ?? 1;
    const put = (p, q, y, hh, thick, off, m, oo) => { const c = (p + q) / 2, k = f + n * off; return along ? this.box(c, y, k, q - p, hh, thick, m, oo) : this.box(k, y, c, thick, hh, q - p, m, oo); };
    let s = a;
    for (const g of [...(o.gaps ?? []), null]) {
      const e = g ? g.at - g.w / 2 : b;
      if (e > s) {
        put(s, e, 0, h, t, t / 2, mat, { solid: true, cast: false, tint: o.tint, scale: o.scale });
        if (o.dado) put(s, e, 0, 0.95, 0.03, -0.012, o.dado, { cast: false, tint: o.dadoTint, scale: 1 });
        if (o.dado) put(s, e, 0.95, 0.05, 0.05, -0.022, o.dado, { cast: false, tint: '#6b5a48' });
        put(s, e, 0, 0.12, 0.04, -0.03, '#1d1712', { cast: false });
      }
      if (g) { put(e, e + g.w, g.h ?? 2.1, h - (g.h ?? 2.1), t, t / 2, mat, { cast: false, tint: o.tint }); this.doorLeaf(along, g.at, f, n, g); s = g.at + g.w / 2; }
    }
  }
  doorLeaf(along, at, f, n, g) {
    const grp = new THREE.Group(), w = g.w, h = g.h ?? 2.1; grp.position.set(along ? at : f, 0, along ? f : at); grp.rotation.y = along ? (n > 0 ? Math.PI : 0) : (n > 0 ? -Math.PI / 2 : Math.PI / 2);
    doorMesh(grp, w, h, g.style); this.scene.add(grp); along ? this.solid(at, f + n * 0.08, w, 0.16) : this.solid(f + n * 0.08, at, 0.16, w);
  }
  lamp(x, y, z, c, i, o = {}) {
    const l = o.spot ? new THREE.SpotLight(c, i, o.dist ?? 12, o.angle ?? 1.1, 0.7) : new THREE.PointLight(c, i, o.dist ?? 9);
    l.position.set(x, y, z); if (o.spot) { l.target.position.set(...o.spot); this.scene.add(l.target); }
    if (o.shadow) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.0008; l.shadow.normalBias = 0.03; l.shadow.radius = 4; l.shadow.camera.near = 0.15; }
    this.scene.add(l); if (o.flicker) this.w.flicker.push({ l, base: i, t: 0 }); return l;
  }
  ambient(sky, ground, i) { this.scene.add(new THREE.HemisphereLight(sky, ground, i)); }
  group(x, y, z, ry = 0, f) { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; f(g); this.scene.add(g); return g; }
}
export function doorMesh(g, w, h, style = 'wood') {
  const m = style === 'metal' ? M('#4b5a50', 0.55, 0.4) : style === 'glass' ? M('#2b2f33', 0.4, 0.6) : M('#4a2e1c', 0.55), tr = style === 'wood' ? M('#33200f', 0.6) : M('#2b2d2e', 0.5, 0.5);
  part(g, B(w - 0.08, h - 0.03, 0.05), m, 0, h / 2 - 0.02, 0.0);
  for (const s of [-1, 1]) part(g, B(0.09, h + 0.09, 0.12), tr, s * (w / 2 + 0.005), h / 2 + 0.04, 0.02);
  part(g, B(w + 0.19, 0.1, 0.12), tr, 0, h + 0.05, 0.02);
  if (style === 'wood') for (const [y, hh] of [[0.55, 0.75], [1.45, 0.85]]) for (const s of [-1, 1]) { part(g, B(w * 0.34, hh, 0.02), M('#5a3a24', 0.5), s * w * 0.22, y, 0.028); part(g, B(w * 0.26, hh - 0.09, 0.02), m, s * w * 0.22, y, 0.036); }
  else if (style === 'glass') for (const s of [-1, 1]) part(g, B(w * 0.4, h * 0.8, 0.02), M('#0c1216', 0.08, 0.3), s * w * 0.23, h * 0.52, 0.024);
  else { part(g, B(w * 0.75, 0.3, 0.015), M('#777a76', 0.4, 0.7), 0, 0.22, 0.03); part(g, B(w * 0.6, 0.035, 0.05), M('#8f9290', 0.3, 0.8), 0, 1.02, 0.06); }
  part(g, new THREE.SphereGeometry(0.032, 12, 8), M('#b39250', 0.25, 0.9), w * 0.37, 1.0, 0.075); part(g, C(0.012, 0.05), M('#b39250', 0.25, 0.9), w * 0.37, 1.0, 0.045, Math.PI / 2);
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
    const jobs = [...Object.values(TEX).map((u) => loadTex(u)), ...Object.values(PLATES).flatMap(([c, d]) => [loadTex(c), loadTex(d, true)])]; let n = 0;
    await Promise.all(jobs.map((j) => j.then(() => progress?.(++n / jobs.length))));
    this.tex = Object.fromEntries(await Promise.all(Object.entries(TEX).map(async ([k, u]) => [k, await loadTex(u)])));
    this.plates = Object.fromEntries(await Promise.all(Object.entries(PLATES).map(async ([k, [c, d, j]]) => [k, { c: await loadTex(c), d: await loadTex(d, true), j }])));
  }
  load(id, state) {
    this.id = id; this.def = ROOMS[id]; this.scene = new THREE.Scene(); this.scene.background = new THREE.Color('#000'); this.cols = []; this.flicker = []; this.items = {}; this.cam = null;
    const k = (this.kit = new Kit(this, this.scene, this.tex)); this.def.build(k, state);
    if (this.def.plates) {
      const q = (this.plate = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), plateMat())); q.frustumCulled = false; q.renderOrder = -1000; this.scene.add(q);
      for (const [x0, z0, x1, z1, y] of this.def.catchers) { const s = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), new THREE.ShadowMaterial({ opacity: 0.62, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -40 })); s.rotation.x = -Math.PI / 2; s.position.set((x0 + x1) / 2, y + 0.015, (z0 + z1) / 2); s.receiveShadow = true; this.scene.add(s); }
    } else this.plate = null;
    const [x0, z0, x1, z1] = this.def.bounds, t = 1;                 // outer limits
    for (const [x, z, w, d] of [[x0 - t / 2, (z0 + z1) / 2, t, z1 - z0 + 2], [x1 + t / 2, (z0 + z1) / 2, t, z1 - z0 + 2], [(x0 + x1) / 2, z0 - t / 2, x1 - x0 + 2, t], [(x0 + x1) / 2, z1 + t / 2, x1 - x0 + 2, t]]) k.solid(x, z, w, d);
    this.fill = new THREE.DirectionalLight('#c8d4e0', this.def.plates ? 0.55 : 0.32); this.scene.add(this.fill, this.fill.target);   // keeps figures readable from the camera side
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
    if (c.plate) {
      const { c: col, d, j } = this.plates[c.plate], u = this.plate.material.uniforms; u.map.value = col; u.depth.value = d; u.zn.value = j.near;
      this.camera.fov = 2 * Math.atan(Math.tan((j.fovX * Math.PI) / 360) / ASPECT) * 180 / Math.PI;
      new THREE.Matrix4().set(...j.matrix.flat()).premultiply(toThree).decompose(this.camera.position, this.camera.quaternion, this.camera.scale);
    } else { this.camera.fov = c.fov ?? 50; this.camera.position.set(...c.pos); this.camera.lookAt(...c.look); }
    this.camera.updateProjectionMatrix(); this.camera.updateMatrixWorld(true); this.fill.position.copy(this.camera.position); this.camera.getWorldDirection(this.fill.target.position).add(this.camera.position); return true;
  }
  tick(dt, t) { for (const f of this.flicker) { f.t -= dt; if (f.t < 0) { f.t = Math.random() < 0.85 ? 0.05 + Math.random() * 0.1 : 1 + Math.random() * 3; f.l.intensity = f.base * (f.t > 0.5 ? 1 : 0.25 + Math.random() * 0.8); } } this.def.tick?.(this, dt, t); }
}

/** Offscreen render plus a grading pass: vignette, grain, slight fringe, damage tint. */
export class Post {
  constructor(renderer) {
    this.r = renderer; this.rt = new THREE.WebGLRenderTarget(16, 9, { type: THREE.HalfFloatType, samples: 4 });
    this.mat = new THREE.ShaderMaterial({ uniforms: { map: { value: this.rt.texture }, t: { value: 0 }, hurt: { value: 0 }, bright: { value: 1 }, film: { value: 0 }, grain: { value: 0.045 } }, vertexShader: plateVert, depthTest: false, depthWrite: false,
      fragmentShader: `uniform sampler2D map; uniform float t, hurt, bright, film, grain; varying vec2 vUv;
        float n(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233)) + t) * 43758.5453); }
        vec3 aces(vec3 x){ return clamp((x*(2.51*x+0.03))/(x*(2.43*x+0.59)+0.14), 0.0, 1.0); }
        void main(){ vec2 c = vUv - 0.5; float r2 = dot(c, c); vec2 o = c * r2 * 0.006; vec3 k = vec3(texture2D(map, vUv + o).r, texture2D(map, vUv).g, texture2D(map, vUv - o).b);
          vec3 f = aces(k * 1.9); float l = dot(f, vec3(0.3, 0.6, 0.1)); f = mix(vec3(l), f, 0.86); f *= mix(vec3(0.92, 1.0, 1.05), vec3(1.05, 1.0, 0.92), smoothstep(0.0, 0.6, l)); k = mix(k, f, film);
          k *= 1.0 - mix(0.35, 0.75, film) * r2; k = mix(k, k * vec3(1.0, 0.25, 0.2) + vec3(0.10, 0.0, 0.0), hurt * smoothstep(0.05, 0.5, r2) );
          gl_FragColor = vec4(k * bright, 1.0);
          #include <colorspace_fragment>
          gl_FragColor.rgb += (n(floor(vUv * vec2(960.0, 540.0))) - 0.5) * grain; }` });
    this.scene = new THREE.Scene(); const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat); q.frustumCulled = false; this.scene.add(q); this.cam = new THREE.Camera();
  }
  size(w, h) { this.rt.setSize(w, h); }
  render(scene, camera) { this.r.setRenderTarget(this.rt); this.r.clear(); this.r.render(scene, camera); this.r.setRenderTarget(null); this.r.render(this.scene, this.cam); }
}
