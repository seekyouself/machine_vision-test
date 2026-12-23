// Room loading, collision, navigation, fixed cameras, pre-rendered plates and the final post pass.
import * as THREE from 'three';
import { ROOMS } from './rooms.js';
import { itemModel, propModel, trunkModel } from './models.js';
import { contact, overlay } from './fx.js';
export { overlay };
import { PLATES } from './plates.js';

export const ASPECT = 16 / 9, NEAR = 0.1, FAR = 90;
const loader = new THREE.TextureLoader(), cache = {};
const loadTex = (url, data) => (cache[url] ??= new Promise((ok, no) => loader.load(url, (t) => {
  if (data) { t.colorSpace = THREE.NoColorSpace; t.minFilter = t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; t.premultiplyAlpha = false; }
  else { t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; }
  t.needsUpdate = true; ok(t);
}, undefined, no)));

/** A small, very soft copy of a plate: the light a figure standing there would be bathed in. */
function ambient(img) {
  const c = document.createElement('canvas'), s = document.createElement('canvas'); s.width = 32; s.height = 18; c.width = 32; c.height = 18; const x = s.getContext('2d'), y = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.drawImage(img, 0, 0, 32, 18);
  for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) { y.globalAlpha = 1 / (1 + (i + 2) * 5 + j + 2); y.drawImage(s, i * 0.9, j * 0.9); }
  const d = y.getImageData(0, 0, 32, 18).data, m = [0, 0, 0]; let n = 0; for (let k = 0; k < d.length; k += 4) if ((k / 4 / 32 | 0) > 5) { for (let q = 0; q < 3; q++) m[q] += Math.pow(d[k + q] / 255, 2.2); n++; }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; return { tex: t, mean: new THREE.Vector3(...m.map((v) => v / n)) };
}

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
  /** Trunk and typewriter: item box on the right, save on the left. */
  trunk(x, z, ry = 0) { const m = trunkModel(); m.position.set(x, this.w.floorY(x, z), z); m.rotation.y = ry; this.scene.add(m, contact(x, m.position.y, z, 0.95)); this.solid(x, z, 0.92, 0.50, 0.7, ry); }
  ambient(sky, ground, i) { this.scene.add(new THREE.HemisphereLight(sky, ground, i)); }
}

const plateVert = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
const plateMat = () => new THREE.ShaderMaterial({
  uniforms: { map: { value: null }, depth: { value: null }, zn: { value: 0.5 }, near: { value: NEAR }, far: { value: FAR }, gain: { value: 1 } }, vertexShader: plateVert, depthFunc: THREE.AlwaysDepth,
  fragmentShader: `uniform sampler2D map, depth; uniform float zn, near, far, gain; varying vec2 vUv;
    void main(){ vec2 d = texture2D(depth, vUv).rg; float inv = max((d.r * 255.0 * 256.0 + d.g * 255.0) / 65535.0 / zn, 1.0 / far);
      gl_FragDepth = (inv - 1.0 / near) / (1.0 / far - 1.0 / near); gl_FragColor = vec4(texture2D(map, vUv).rgb * gain, 0.0); }`,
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
    this.id = id; this.def = ROOMS[id]; this.scene = new THREE.Scene(); this.scene.background = new THREE.Color('#000'); this.scene.fog = new THREE.Fog('#000', 3, 50); this.live = 0; this.cols = []; this.flicker = []; this.items = {}; this.cam = null;
    const k = (this.kit = new Kit(this, this.scene)); this.def.build(k, state);
    const q = (this.plate = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), plateMat())); q.frustumCulled = false; q.renderOrder = -1000; this.scene.add(q);
    for (const [x0, z0, x1, z1, y] of this.def.catchers) { const s = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), overlay(new THREE.ShadowMaterial({ opacity: 0.68, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -40 }))); s.rotation.x = -Math.PI / 2; s.position.set((x0 + x1) / 2, y + 0.015, (z0 + z1) / 2); s.receiveShadow = true; this.scene.add(s); }
    const [x0, z0, x1, z1] = this.def.bounds, t = 1;                 // outer limits
    for (const [x, z, w, d] of [[x0 - t / 2, (z0 + z1) / 2, t, z1 - z0 + 2], [x1 + t / 2, (z0 + z1) / 2, t, z1 - z0 + 2], [(x0 + x1) / 2, z0 - t / 2, x1 - x0 + 2, t], [(x0 + x1) / 2, z1 + t / 2, x1 - x0 + 2, t]]) k.solid(x, z, w, d);
    this.fill = new THREE.DirectionalLight('#c8d4e0', (this.def.fill ?? 0.55) * 1.7); this.scene.add(this.fill, this.fill.target);   // keeps figures readable from the camera side
    this.props = {}; for (const p of this.def.props ?? []) if (!state?.rooms?.[id]?.props?.[p.id]) this.addProp(p);
    this.buildNav();
  }
  addProp(p) { const m = propModel(p.kind), y = this.floorY(...p.pos); m.position.set(p.pos[0], y, p.pos[1]); m.rotation.y = p.pos[0] * 3; this.scene.add(m, contact(p.pos[0], y, p.pos[1], 0.42)); const col = { x: p.pos[0], z: p.pos[1], hw: 0.13, hd: 0.13, h: 1.2, c: 1, s: 0 }; this.cols.push(col); this.props[p.id] = { ...p, m, col, r: p.kind === 'gas' ? 0.20 : 0.15 }; }
  removeProp(id) { const p = this.props[id]; if (!p) return; p.m.removeFromParent(); this.cols.splice(this.cols.indexOf(p.col), 1); delete this.props[id]; this.buildNav(); }
  addItem(it) { const m = itemModel(it.file ? 'file' : it.item); const g = new THREE.Group(); g.add(m); g.position.set(...it.pos); g.rotation.y = it.ry ?? 0; if (it.lay) m.rotation.z = Math.PI / 2; const s = it.scale ?? 1.25; m.scale.setScalar(s); this.scene.add(g); if (!it.lay) { const c = contact(0, 0.004, 0, 0.22 * s / 1.25 * (it.file ? 1.1 : 1), 0.5); g.add(c); } this.items[it.id] = g; }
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
    const p1 = this.plates[c.plate]; p1.amb ??= ambient(col.image); this.look = { plate: col, ...p1.amb }; this.scene.fog.color.setRGB(p1.amb.mean.x * 1.1, p1.amb.mean.y * 1.1, p1.amb.mean.z * 1.1);
    this.camera.fov = 2 * Math.atan(Math.tan((j.fovX * Math.PI) / 360) / ASPECT) * 180 / Math.PI;
    new THREE.Matrix4().set(...j.matrix.flat()).premultiply(toThree).decompose(this.camera.position, this.camera.quaternion, this.camera.scale);
    this.camera.updateProjectionMatrix(); this.camera.updateMatrixWorld(true); this.fill.position.copy(this.camera.position); this.camera.getWorldDirection(this.fill.target.position).add(this.camera.position); return true;
  }
  tick(dt, t) { for (const f of this.flicker) { f.t -= dt; if (f.t < 0) { f.t = Math.random() < 0.85 ? 0.05 + Math.random() * 0.1 : 1 + Math.random() * 3; f.l.intensity = f.base * (f.t > 0.5 ? 1 : 0.25 + Math.random() * 0.8); } } this.def.tick?.(this, dt, t); }
}

/** Offscreen render, then one pass that puts the live figures through the same film as the photograph behind them (tools/grade.py):
 *  local light, haze, the filmic curve, plate sharpness, light spilling round their edges; then vignette, grain, damage tint for all. */
export class Post {
  constructor(renderer) {
    this.r = renderer; this.rt = new THREE.WebGLRenderTarget(16, 9, { type: THREE.HalfFloatType, samples: 4 });
    this.mat = new THREE.ShaderMaterial({ uniforms: { map: { value: this.rt.texture }, plate: { value: null }, amb: { value: null }, mean: { value: new THREE.Vector3() }, comp: { value: 1 }, t: { value: 0 }, hurt: { value: 0 }, bright: { value: 1 }, grain: { value: 0.045 } }, vertexShader: plateVert, depthTest: false, depthWrite: false,
      fragmentShader: `uniform sampler2D map, plate, amb; uniform vec3 mean; uniform float t, hurt, bright, grain, comp; varying vec2 vUv;
        const vec3 LU = vec3(0.2126, 0.7152, 0.0722);
        float n(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233)) + t) * 43758.5453); }
        vec3 film(vec3 x){ x = max(mix(vec3(dot(x, LU)), x, 0.88), 0.0); x = x * (2.51 * x + 0.03) / (x * (2.43 * x + 0.59) + 0.14); float l = clamp(dot(x, LU), 0.0, 1.0), d = 1.0 - l; return clamp(x + d * d * d * vec3(-0.002, 0.004, 0.009) + l * vec3(0.010, 0.003, -0.012), 0.0, 1.0); }
        vec4 shot(vec2 uv){
          vec4 m = texture2D(map, uv); if (comp < 0.5) return vec4(m.rgb, 1.0);
          vec2 px = vec2(1.0 / 1280.0, 1.0 / 720.0); vec2 o = px * 0.62;
          vec4 s = (m * 2.0 + texture2D(map, uv + vec2(o.x, o.y)) + texture2D(map, uv + vec2(-o.x, o.y)) + texture2D(map, uv + vec2(o.x, -o.y)) + texture2D(map, uv - o)) / 6.0;
          if (s.a < 0.004) return vec4(m.rgb, 0.0);
          vec3 bg = texture2D(plate, uv).rgb, A = texture2D(amb, uv).rgb; float a = clamp(s.a, 0.0, 1.0), la = dot(A, LU), lm = dot(mean, LU);
          vec3 fg = max((s.rgb - bg * (1.0 - a)) / a, 0.0); if (a < 0.35) fg = mix(s.rgb, fg, a / 0.35);
          fg *= clamp(pow((la + 0.012) / (lm + 0.012), 0.38), 0.62, 1.45); fg *= mix(vec3(1.0), clamp(A / (la + 0.004), 0.55, 1.45), 0.24); fg = mix(vec3(dot(fg, LU)), fg, 0.84);
          fg = film(fg * 1.34);
          float w = 0.0; for (int i = 0; i < 8; i++) { float k = float(i) * 0.785398; w += texture2D(map, uv + vec2(cos(k), sin(k)) * px * 5.0).a; } w = 1.0 - w / 8.0;
          fg = mix(fg, A * 1.15, 0.045) + A * w * 0.55; vec2 q = uv * 2.0 - 1.0; fg *= 1.0 - 0.32 * pow(clamp(dot(q, q) * 0.5, 0.0, 1.0), 1.3);
          return vec4(mix(min(m.rgb, bg * 1.02 + 0.02), fg, a), a); }
        void main(){ vec2 c = vUv - 0.5; float r2 = dot(c, c); vec4 s = shot(vUv); vec3 k = s.rgb; if (s.a < 0.004) { vec2 o = c * r2 * 0.006; k.r = texture2D(map, vUv + o).r; k.b = texture2D(map, vUv - o).b; }
          k *= 1.0 - 0.35 * r2; k = mix(k, k * vec3(1.0, 0.25, 0.2) + vec3(0.10, 0.0, 0.0), hurt * smoothstep(0.05, 0.5, r2) );
          gl_FragColor = vec4(k * bright, 1.0);
          #include <colorspace_fragment>
          gl_FragColor.rgb += (n(floor(vUv * vec2(960.0, 540.0))) - 0.5) * grain + (n(floor(vUv * vec2(1280.0, 720.0)) + 3.0) - 0.5) * 0.030 * s.a; }` });
    this.scene = new THREE.Scene(); const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat); q.frustumCulled = false; this.scene.add(q); this.cam = new THREE.Camera();
  }
  size(w, h) { this.rt.setSize(w, h); }
  render(scene, camera, look) { const u = this.mat.uniforms; u.comp.value = look ? 1 : 0; if (look) { u.plate.value = look.plate; u.amb.value = look.tex; u.mean.value.copy(look.mean); } this.r.setRenderTarget(this.rt); this.r.clear(); this.r.render(scene, camera); this.r.setRenderTarget(null); this.r.render(this.scene, this.cam); }
}
