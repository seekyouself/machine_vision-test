// Room loading, collision, navigation, fixed cameras, pre-rendered plates and the final post pass.
import * as THREE from 'three';
import { ROOMS, settle } from './rooms.js';
import { itemModel, propModel, trunkModel } from './models.js';
import { contact, overlay } from './fx.js';
import { ITEMS } from './data.js';
export { overlay };
import { PLATES } from './plates.js';
import VIS from './vis.json';
import { FLOW } from './campaign.js';
import { Light, Living, LIVE_GLSL, LIVE_UNIFORMS, survey } from './living.js';

export const ASPECT = 16 / 9, NEAR = 0.1, FAR = 90;
const gv = new THREE.Vector3(), loader = new THREE.TextureLoader();
const loadTex = (url, data) => new Promise((ok, no) => loader.load(url, (t) => {
  if (data) { t.colorSpace = THREE.NoColorSpace; t.minFilter = t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; t.premultiplyAlpha = false; }
  else { t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; }
  t.needsUpdate = true; ok(t);
}, undefined, no));

/** A small, very soft copy of a plate: the light a figure standing there would be bathed in. */
function ambient(img) {
  const c = document.createElement('canvas'), s = document.createElement('canvas'); s.width = 32; s.height = 18; c.width = 32; c.height = 18; const x = s.getContext('2d'), y = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.drawImage(img, 0, 0, 32, 18);
  for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) { y.globalAlpha = 1 / (1 + (i + 2) * 5 + j + 2); y.drawImage(s, i * 0.9, j * 0.9); }
  const d = y.getImageData(0, 0, 32, 18).data, m = [0, 0, 0]; let n = 0, side = 0, sum = 0; for (let k = 0; k < d.length; k += 4) { const l = Math.pow((d[k] + d[k + 1] * 2 + d[k + 2]) / 1020, 4); side += l * ((k / 4 % 32) / 15.5 - 1); sum += l; } for (let k = 0; k < d.length; k += 4) if ((k / 4 / 32 | 0) > 5) { for (let q = 0; q < 3; q++) m[q] += Math.pow(d[k + q] / 255, 2.2); n++; }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; return { tex: t, side: sum ? side / sum : 0, mean: new THREE.Vector3(...m.map((v) => v / n)) };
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
  ambient(sky, ground, i) { const l = new THREE.HemisphereLight(sky, ground, i); this.scene.add(l); return l; }
}

/** A four-pointed star, for the wink of light off something worth picking up. */
let starTex; const star = () => (starTex ??= (() => { const c = document.createElement('canvas'), n = 128, x = (c.width = c.height = n, c.getContext('2d')), d = x.createImageData(n, n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const u = Math.abs(i - n / 2 + 0.5) / (n / 2), v = Math.abs(j - n / 2 + 0.5) / (n / 2), r = Math.hypot(u, v), f = Math.max(0, 1 - r), a = f * f * (Math.exp(-v * 34) * (1 - u) + Math.exp(-u * 34) * (1 - v)) * 1.5 + Math.exp(-r * r * 60) + 0.22 * Math.exp(-r * r * 9) * f, k = (j * n + i) * 4; d.data[k] = d.data[k + 1] = d.data[k + 2] = 255; d.data[k + 3] = Math.min(1, a) * 255; } x.putImageData(d, 0, 0); return new THREE.CanvasTexture(c); })());
let chevTex; const chevron = () => (chevTex ??= (() => { const c = document.createElement('canvas'), x = (c.width = c.height = 96, c.getContext('2d')); x.strokeStyle = '#fff'; x.lineCap = x.lineJoin = 'round'; x.shadowColor = '#fff'; x.shadowBlur = 14; x.lineWidth = 7; for (const y of [30, 50]) { x.globalAlpha = y > 40 ? 1 : 0.55; x.beginPath(); x.moveTo(26, y); x.lineTo(48, y + 20); x.lineTo(70, y); x.stroke(); } return new THREE.CanvasTexture(c); })());
const spark = (map, color, k = 1) => { const m = new THREE.Sprite(overlay(new THREE.SpriteMaterial({ map, color: new THREE.Color(color).multiplyScalar(k), depthWrite: false, fog: false, opacity: 0 }), true)); m.renderOrder = 5; return m; };

const plateVert = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
const plateMat = () => new THREE.ShaderMaterial({
  uniforms: { map: { value: null }, depth: { value: null }, zn: { value: 0.5 }, near: { value: NEAR }, far: { value: FAR }, gain: { value: 1 }, eye: { value: new THREE.Vector3() }, rx: { value: new THREE.Vector3() }, ry: { value: new THREE.Vector3() }, rz: { value: new THREE.Vector3() }, bed: { value: [0, 1, 2, 3].map(() => new THREE.Vector2()) }, lit: { value: new THREE.Vector4() }, ...LIVE_UNIFORMS() }, vertexShader: plateVert, depthFunc: THREE.AlwaysDepth,
  fragmentShader: `uniform sampler2D map, depth; uniform float zn, near, far, gain; uniform vec3 eye, rx, ry, rz; uniform vec2 bed[4]; uniform vec4 lit; varying vec2 vUv;
    ${LIVE_GLSL}
    void main(){ vec2 d = texture2D(depth, vUv).rg; float inv = max((d.r * 255.0 * 256.0 + d.g * 255.0) / 65535.0 / zn, 1.0 / far);
      gl_FragDepth = (inv - 1.0 / near) / (1.0 / far - 1.0 / near); vec2 q = vUv * 2.0 - 1.0; vec3 at = eye + (rz + rx * q.x + ry * q.y) / inv, c = alive(texture2D(map, vUv + shimmer(at, vUv)).rgb, at) * gain;
      if (dot(lit, lit) > 0.0) { float z = at.z, k = 0.0; for (int i = 0; i < 4; i++) k += lit[i] * smoothstep(bed[i].x - 0.35, bed[i].x + 0.35, z) * (1.0 - smoothstep(bed[i].y - 0.35, bed[i].y + 0.35, z)); c *= mix(vec3(1.0), vec3(3.0, 2.5, 3.5), k); }   // grow lights, laid over a picture taken in the dark
      gl_FragColor = vec4(c, 0.0); }`,
});
/** What shines sees the room: its colour all round and its lamps where they hang. */
let pmrem; function mirror(r, lamps, mean, at) {
  const s = new THREE.Scene(), g = new THREE.SphereGeometry(20, 24, 16), p = g.attributes.position, C = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const k = 0.7 + 0.6 * p.getY(i) / 20; C[i * 3] = mean.x * k * 0.45; C[i * 3 + 1] = mean.y * k * 0.45; C[i * 3 + 2] = mean.z * k * 0.45; }
  g.setAttribute('color', new THREE.BufferAttribute(C, 3)); s.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide }))); const b = new THREE.SphereGeometry(1, 12, 8);
  for (const l of lamps.slice(0, 8)) { const d = l.p.clone().sub(at), n = Math.max(0.8, d.length()), m = new THREE.Mesh(b, new THREE.MeshBasicMaterial({ color: new THREE.Color(...l.c).multiplyScalar(Math.min(26, 9 + l.power * 10)) })); m.position.copy(d.multiplyScalar(12 / n)); m.scale.setScalar(Math.max(0.5, Math.min(3.2, 12 / n * Math.sqrt(Math.min(l.area, 2)) * 0.9))); s.add(m); }
  pmrem ??= new THREE.PMREMGenerator(r); const t = pmrem.fromScene(s, 0.015, 0.1, 50); s.traverse((o) => { o.geometry?.dispose(); o.material?.dispose(); }); return t;
}
const toThree = new THREE.Matrix4().makeRotationX(-Math.PI / 2);       // Blender z-up to three y-up

export class World {
  constructor(renderer) { this.r = renderer; this.camera = new THREE.PerspectiveCamera(45, ASPECT, NEAR, FAR); this.plate = null; this.cols = []; this.flicker = []; }
  plates = Object.fromEntries(Object.entries(PLATES).map(([k, [, , j]]) => [k, { j }]));
  /** One background, picture and depth, decoded and ready. */
  fetch(k) { const p = this.plates[k]; return (p.job ??= Promise.all([loadTex(PLATES[k][0]), loadTex(PLATES[k][1], true)]).then(([c, d]) => { p.c = c; p.d = d; return p; })); }
  /** The backgrounds of a room. The rooms next door follow in the background, and whatever is further off is let go. */
  async need(id) {
    const of = (r) => [...new Set(ROOMS[r].cams.map((c) => c.plate))].filter((k) => PLATES[k]), next = ROOMS[id].doors.filter((d) => d.to).map((d) => d.to.room), keep = new Set([id, ...next].flatMap(of));
    const now = ROOMS[this.id]?.cams.map((c) => c.plate) ?? []; for (const [k, p] of Object.entries(this.plates)) if (p.c && !keep.has(k) && !this.hold && !now.includes(k)) { p.c.dispose(); p.d.dispose(); p.amb?.tex.dispose(); p.c = p.d = p.job = p.amb = null; }
    await Promise.all(of(id).map((k) => this.fetch(k))); for (const k of of(id)) { this.r.initTexture(this.plates[k].c); this.r.initTexture(this.plates[k].d); }
    (async () => { for (const r of next) for (const k of of(r)) { if (this.id !== id && this.id !== undefined && !this.hold) { await new Promise((q) => setTimeout(q, 60)); } await this.fetch(k); } })();
  }
  load(id, state) {
    this.id = id; this.def = ROOMS[id]; this.scene = new THREE.Scene(); this.scene.background = new THREE.Color('#000'); this.scene.fog = new THREE.Fog('#000', 3, 50); this.live = 0; this.cols = []; this.flicker = []; this.items = {}; this.cam = null; this.camAge = 9; this.guide = null; this.pin = null; this.stock = null; this.look = null; this.was = null;
    const k = (this.kit = new Kit(this, this.scene)); this.def.build(k, state);
    const q = (this.plate = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), plateMat())); q.frustumCulled = false; q.renderOrder = -1000; this.scene.add(q);
    if (!this.def.catchers) this.floorCatcher(...this.def.bounds); for (const [x0, z0, x1, z1, y] of this.def.catchers ?? []) { const s = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), overlay(new THREE.ShadowMaterial({ opacity: 0.80, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -40 }))); s.rotation.x = -Math.PI / 2; s.position.set((x0 + x1) / 2, y + 0.015, (z0 + z1) / 2); s.receiveShadow = true; this.scene.add(s); }
    const [x0, z0, x1, z1] = this.def.bounds, t = 1; if (this.def.live) this.scene.fog.far = 90;   // outer limits
    for (const [x, z, w, d] of [[x0 - t / 2, (z0 + z1) / 2, t, z1 - z0 + 2], [x1 + t / 2, (z0 + z1) / 2, t, z1 - z0 + 2], [(x0 + x1) / 2, z0 - t / 2, x1 - x0 + 2, t], [(x0 + x1) / 2, z1 + t / 2, x1 - x0 + 2, t]]) k.solid(x, z, w, d);
    this.fill = new THREE.DirectionalLight('#c8d4e0', (this.def.fill ?? 0.55) * 1.7); this.scene.add(this.fill, this.fill.target);   // keeps figures readable from the camera side
    this.props = {}; for (const p of this.def.props ?? []) if (!state?.rooms?.[id]?.props?.[p.id]) this.addProp(p);
    this.buildNav(); settle(this, this.def); if (this.def.live) this.mock();
    this.own = []; this.scene.traverse((o) => { if (o.isLight && o !== this.fill) this.own.push([o, o.intensity, o.castShadow]); }); this.light = new Light(this, this.scene); this.living = new Living(this, this.scene, this.def); this.known = null; this.dimmed = false;
  }
  /** A room nobody has photographed yet: floor, walls, furniture and door frames as plain solids. */
  /** The height of the ground, down to the bed of a sunk basin. */
  bedY(x, z) { const C = this.def.basin; if (C?.rect) return Math.abs(x - C.x) < C.a + 0.5 && Math.abs(z - C.z) < C.b + 0.5 ? Math.min(this.floorY(x, z), C.open ? 0 : C.bed) : this.floorY(x, z); return C && Math.hypot((x - C.x) / (C.a + 0.45), (z - C.z) / (C.b + 0.45)) < 1 ? C.bed - 0.02 : this.floorY(x, z); }
  mock() {
    const d = this.def, [x0, z0, x1, z1] = d.bounds, tone = ['#6b5a44', '#4c5560', '#7a7466', '#5e4a3a', '#4e564c', '#46523c', '#3c5a66', '#74807a', '#8c9494'][d.zone], m = (c, r = 0.9) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: 0.02 }), wall = m(tone), low = m('#5a4c3a'), add = (g, q, x, y, z, ry = 0) => { const s = new THREE.Mesh(g, q); s.position.set(x, y, z); s.rotation.y = ry; s.receiveShadow = true; this.scene.add(s); return s; };
    const n = Math.ceil((x1 - x0) / 0.5), k = Math.ceil((z1 - z0) / 0.5), g = new THREE.PlaneGeometry(x1 - x0, z1 - z0, n, k); g.rotateX(-Math.PI / 2); g.translate((x0 + x1) / 2, 0, (z0 + z1) / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, this.bedY(p.getX(i), p.getZ(i))); g.computeVertexNormals(); add(g, m(new THREE.Color(tone).multiplyScalar(0.55)), 0, 0, 0); const grid = new THREE.GridHelper(Math.max(x1 - x0, z1 - z0) + 1, Math.ceil(Math.max(x1 - x0, z1 - z0)) + 1, '#1c1c1c', '#1c1c1c'); grid.position.set((x0 + x1) / 2, 0.012, (z0 + z1) / 2); grid.material.transparent = true; grid.material.opacity = 0.35; if (d.open) this.scene.add(grid);
    for (const c of this.cols.slice(0, -4)) { if (d.basin && Math.abs(c.x - d.basin.x) < c.hw && Math.abs(c.z - d.basin.z) < c.hd) continue; const h = Math.min(c.h, 2.7), y = this.floorY(c.x, c.z); add(new THREE.BoxGeometry(c.hw * 2, h, c.hd * 2), c.h > 1.3 ? wall : low, c.x, y + h / 2, c.z, Math.atan2(c.s, c.c)); }
    for (const [x, z, w, l] of [[(x0 + x1) / 2, z0 - 0.06, x1 - x0 + 0.2, 0.1], [x0 - 0.06, (z0 + z1) / 2, 0.1, z1 - z0], [x1 + 0.06, (z0 + z1) / 2, 0.1, z1 - z0]]) add(new THREE.BoxGeometry(w, 2.7, l), wall, x, 1.35, z);
    const door = m('#3a2616', 0.6), frame = m('#b09a6c', 0.5); for (const q of d.doors) { const s = q.at[1] > z1 - 0.4 && d.open, y = this.floorY(...q.at); if (s) add(new THREE.BoxGeometry(1.1, 0.02, 0.3), frame, q.at[0], y + 0.02, q.at[1]); else { add(new THREE.BoxGeometry(1.2, 2.15, 0.1), frame, q.at[0], y + 1.07, q.at[1], q.yaw); add(new THREE.BoxGeometry(1.0, 2.02, 0.16), door, q.at[0], y + 1.01, q.at[1], q.yaw); } }
    const mark = m('#6f7f86', 0.4); for (const s of d.spots) if (!s.x && s.x !== 0 && !s.bare) add(new THREE.BoxGeometry(0.34, 0.8, 0.24), mark, s.at[0], this.floorY(...s.at) + 0.4, s.at[1], Math.atan2((x0 + x1) / 2 - s.at[0], (z0 + z1) / 2 - s.at[1]));
  }
  /** Shadows on a floor with steps and slopes: a fine sheet laid over floorY. */
  floorCatcher(x0, z0, x1, z1) {
    const n = Math.ceil((x1 - x0) / 0.2), m = Math.ceil((z1 - z0) / 0.2), g = new THREE.PlaneGeometry(x1 - x0, z1 - z0, n, m); g.rotateX(-Math.PI / 2); g.translate((x0 + x1) / 2, 0, (z0 + z1) / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, this.bedY(p.getX(i), p.getZ(i)) + 0.02); g.computeVertexNormals();
    const s = new THREE.Mesh(g, overlay(new THREE.ShadowMaterial({ opacity: 0.80, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -40 }))); s.receiveShadow = true; this.scene.add(s);
  }
  /** Dim or restore the picture; light parts of it by depth (four strips along z). */
  gain(v) { this.plate.material.uniforms.gain.value = v; if (this.look) this.look.gain = v; }
  beds(at, lit) { const u = this.plate.material.uniforms; at.forEach((b, i) => u.bed.value[i].set(...b)); u.lit.value.set(...lit); }
  addProp(p) { const m = propModel(p.kind), y = this.floorY(...p.pos); m.position.set(p.pos[0], y, p.pos[1]); m.rotation.y = p.pos[0] * 3; this.scene.add(m, contact(p.pos[0], y, p.pos[1], 0.42)); const col = { x: p.pos[0], z: p.pos[1], hw: 0.13, hd: 0.13, h: 1.2, c: 1, s: 0 }; this.cols.push(col); this.props[p.id] = { ...p, m, col, r: p.kind === 'gas' ? 0.20 : 0.15 }; }
  removeProp(id) { const p = this.props[id]; if (!p) return; p.m.removeFromParent(); this.cols.splice(this.cols.indexOf(p.col), 1); delete this.props[id]; this.buildNav(); }
  addItem(it) { if (this.items[it.id]) return; const m = itemModel(it.file ? 'file' : it.item); const g = new THREE.Group(); g.add(m); g.position.set(...it.pos); g.rotation.y = it.ry ?? 0; if (it.lay) m.rotation.z = Math.PI / 2; const s = it.scale ?? 1.25; m.scale.setScalar(s); this.scene.add(g); if (!it.lay) { const c = contact(0, 0.004, 0, 0.22 * s / 1.25 * (it.file ? 1.1 : 1), 0.5); g.add(c); }
    const key = !it.file && (it.item && ITEMS[it.item]?.type === 'key') || it.item === 'pouch', top = new THREE.Box3().setFromObject(m).max.y - it.pos[1], w = spark(star(), key ? '#ffcf6a' : it.file ? '#bcd6ff' : '#fff4dc', key ? 1.7 : 1.35); w.position.set(0, Math.max(0.05, Math.min(0.30, top * 0.8)), 0); g.add(w); w.userData = { t: Math.random() * 2, key }; g.userData.glint = w; this.items[it.id] = g; }
  /** Every item winks now and then: a slow glow, and a quick star that turns as it opens. */
  glints(dt) {
    for (const g of Object.values(this.items)) { const w = g.userData.glint; if (!w) continue; const u = w.userData, P = u.key ? 1.7 : 2.3; u.t = (u.t + dt) % P; const k = Math.min(1, u.t / 0.62), f = Math.sin(k * Math.PI), d = Math.max(1, w.getWorldPosition(gv).distanceTo(this.camera.position)), s = (0.10 + 0.26 * f) * Math.min(2.1, 0.55 + d * 0.17); w.scale.setScalar(s * (u.key ? 1.25 : 1)); w.material.opacity = 0.26 + 0.74 * f; w.material.rotation = k * 0.9;
      w.position.x = w.position.z = 0; g.worldToLocal(gv.lerp(this.camera.position, 0.12 / d)); w.position.x = gv.x; w.position.z = gv.z; }
    if (this.guide) { const m = this.guide; m.t = (m.t + dt) % 1.6; const k = m.t / 1.6; m.s.position.y = m.y + 0.07 * Math.sin(k * 6.283); m.s.material.opacity = 0.34 + 0.3 * Math.sin(k * 6.283 + 1); m.s.scale.setScalar(0.34 * Math.min(2, 0.6 + m.s.position.distanceTo(this.camera.position) * 0.13)); }
  }
  /** A pale arrow over the next thing to go to: a door on the way, or the thing itself. */
  mark(at, y = 2.25) { if (!at) { this.guide?.s.removeFromParent(); this.guide = null; return; } if (this.guide?.at === at) return; this.mark(null); const s = spark(chevron(), '#ffd88a', 1.2), Y = this.floorY(...at) + y, c = this.def.bounds, mx = (c[0] + c[2]) / 2, mz = (c[1] + c[3]) / 2, d = Math.hypot(mx - at[0], mz - at[1]) || 1, k = Math.min(0.35, d); s.position.set(at[0] + (mx - at[0]) / d * k, Y, at[1] + (mz - at[1]) / d * k); this.scene.add(s); this.guide = { s, at, y: Y, t: 0 }; }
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
    // the piece of floor everything happens on: the largest one that hangs together
    const seen = new Int32Array(w * h), size = [0]; for (let c = 0; c < g.length; c++) if (!g[c] && !seen[c]) { const id = size.length, st = [c]; let k = 0; seen[c] = id; while (st.length) { const q = st.pop(), i = q % w, j = q / w | 0; k++; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const u = i + a, v = j + b, m = v * w + u; if (u >= 0 && v >= 0 && u < w && v < h && !g[m] && !seen[m]) { seen[m] = id; st.push(m); } } } size.push(k); }
    const top = size.indexOf(Math.max(...size)); this.nav = { x0, z0, s, w, h, g, main: Uint8Array.from(seen, (v) => +(v === top && v > 0)) };
  }
  cell(p) { const n = this.nav; return [Math.max(0, Math.min(n.w - 1, Math.floor((p.x - n.x0) / n.s))), Math.max(0, Math.min(n.h - 1, Math.floor((p.z - n.z0) / n.s)))]; }
  /** The nearest piece of floor that hangs together with the rest. */
  nearest(x, z) { const n = this.nav; let b = [x, z], bd = 1e9; for (let c = 0; c < n.main.length; c++) if (n.main[c]) { const u = n.x0 + (c % n.w + 0.5) * n.s, v = n.z0 + ((c / n.w | 0) + 0.5) * n.s, d = Math.hypot(u - x, v - z); if (d < bd) { bd = d; b = [u, v]; } } return b; }
  /** Floor she can walk to from the doors, give or take a step? */
  floor(x, z) { const [a, b] = this.nearest(x, z); return Math.hypot(a - x, b - z) < 0.3; }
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
  /** How well a camera shows someone standing there: what the pre-computed grid says (0 to 8 parts of the body visible), a bonus where the
   *  camera is meant to be used, and a bonus for the one already running so that the picture does not flicker between two. */
  /** Lamps and figures' light from the photographs: the lamps the room was built with step back, and only the key throws a shadow. */
  relight(plate, p) {
    const cams = [...new Set(this.def.cams.map((c) => c.plate))]; for (const k of cams) { const q = this.plates[k]; if (!q?.c) continue; q.known ??= survey(q.c.image, q.d.image, q.j.near, this.basis(q.j)); this.living.learn(k, q.known); } this.known = p.known;
    if (!this.dimmed) { this.dimmed = true; for (const [l, i] of this.own) { if (l.intensity === i) l.intensity = i * 0.10; l.castShadow = false; } for (const f of this.flicker) f.base *= 0.10; this.light.visible(true); }
    this.light.update(this.living.lamps, this.known, p.amb, 0);
    if (!this.shine || this.shine.id !== this.id) { this.shine?.t.dispose(); const c = this.focus ?? this.fill.target.position; this.shine = { id: this.id, t: mirror(this.r, this.living.lamps, p.amb.mean, new THREE.Vector3(c.x, this.floorY(c.x, c.z) + 1.2, c.z)) }; } this.scene.environment = this.shine.t.texture; this.scene.environmentIntensity = 0.6;
  }
  /** Eye and picture plane of a photograph, the way the plate shader wants them. */
  basis(j) { const s = new THREE.Vector3(), q = new THREE.Quaternion(), o = { eye: new THREE.Vector3(), rx: new THREE.Vector3(), ry: new THREE.Vector3(), rz: new THREE.Vector3() }, t = Math.tan(j.fovX * Math.PI / 360); new THREE.Matrix4().set(...j.matrix.flat()).premultiply(toThree).decompose(o.eye, q, s); new THREE.Matrix4().makeRotationFromQuaternion(q).extractBasis(o.rx, o.ry, o.rz); o.rx.multiplyScalar(t); o.ry.multiplyScalar(t / ASPECT); o.rz.negate(); return o; }
  camScore(c, p, at) { if (c.eye && !c.zone) return this.frames(c, p) + (c === this.cam ? 1.2 : 0); const v = VIS[FLOW.rooms[this.id].old]?.[c.plate], z = c.zone, home = z && p.x >= z[0] && p.z >= z[1] && p.x <= z[2] && p.z <= z[3]; return (v ? +v[at] || 0 : home ? 8 : 0) + (home ? 3 : 0) + (c === this.cam ? 2.5 : 0); }
  /** The same judgement worked out on the spot, for rooms without a grid: head and feet in the frame, nothing tall in between, not too far. */
  frames(c, p) {
    const e = (c.view ??= (() => { const f = new THREE.Vector3(...c.eye.look).sub(new THREE.Vector3(...c.eye.pos)).normalize(), r = f.clone().cross(new THREE.Vector3(0, 1, 0)).normalize(); return { f, r, u: r.clone().cross(f), tx: Math.tan(c.eye.fovX * Math.PI / 360) }; })()), o = c.eye.pos, y0 = this.floorY(p.x, p.z); let s = 0, d = 0;
    for (const y of [0.1, 0.9, 1.65]) { gv.set(p.x - o[0], y0 + y - o[1], p.z - o[2]); d = gv.dot(e.f); if (d > 0.7 && Math.abs(gv.dot(e.r) / d) < e.tx * 0.94 && Math.abs(gv.dot(e.u) / d) < e.tx / ASPECT * 0.94) s += 2; }
    if (!s) return 0; const x = p.x - o[0], z = p.z - o[2], n = Math.hypot(x, z) || 1; if (this.cols.length && this.ray(p.x, p.z, -x / n, -z / n, 2.2) > Math.min(n, 60) - 0.1) s += 3; return s + Math.max(0, 3 - d / 5);
  }
  updateCamera(p, force, dt = 0) {
    if (this.pin) { const c = this.def.cams.find((q) => q.plate === this.pin); return this.cam !== c && this.setCam(c); }   // a scene, or the second half of a fight, holds the camera
    this.camAge += dt; const [i, j] = this.cell(p), at = j * this.nav.w + i, cams = this.def.cams.filter((c) => !c.cine), now = this.cam ? this.camScore(this.cam, p, at) : -1, back = this.was?.t > 0 ? this.was.c : null; if (this.was) this.was.t -= dt; let c = null, best = -1;
    for (const q of cams) { const s = this.camScore(q, p, at) - (q === back && !force ? 3 : 0); if (s > best + 1e-6) { best = s; c = q; } }
    if (!force && this.cam && (c === this.cam || (this.camAge < 0.8 && now > 5))) return false;                        // and the one just left does not come straight back
    return this.setCam(c ?? cams[0]);
  }
  setCam(c) {
    if (this.cam && c !== this.cam) this.was = { c: this.cam, t: 2 }; this.cam = c; this.camAge = 0;
    const p1 = this.plates[c.plate], { c: col, d, j } = PLATES[c.plate] && !(c.eye && this.def.live) ? p1 : { j: c.eye }; this.aim(j); if (!col && j === c.eye) { this.plate.visible = false; this.look = null; this.scene.fog.color.set('#07090a'); return true; } if (!col) { this.plate.visible = false; this.look = null; this.fetch(c.plate).then(() => this.cam === c && this.setCam(c)); return true; }
    const u = this.plate.material.uniforms; this.plate.visible = true; u.map.value = col; u.depth.value = d; u.zn.value = j.near; p1.amb ??= ambient(col.image); this.look = { plate: col, ...p1.amb, wash: j.wash, gain: this.plate.material.uniforms.gain.value }; this.scene.fog.color.setRGB(p1.amb.mean.x * 1.1, p1.amb.mean.y * 1.1, p1.amb.mean.z * 1.1); this.relight(c.plate, p1);
    return true;
  }
  /** Put the live camera where the photograph was taken from. */
  aim(j) {
    this.camera.fov = 2 * Math.atan(Math.tan((j.fovX * Math.PI) / 360) / ASPECT) * 180 / Math.PI;
    if (j.pos) { this.camera.position.set(...j.pos); this.camera.up.set(0, 1, 0); this.camera.lookAt(...j.look); this.camera.scale.set(1, 1, 1); } else new THREE.Matrix4().set(...j.matrix.flat()).premultiply(toThree).decompose(this.camera.position, this.camera.quaternion, this.camera.scale);
    this.camera.updateProjectionMatrix(); this.camera.updateMatrixWorld(true);
    const u = this.plate?.material.uniforms; if (u) { const t = Math.tan(this.camera.fov * Math.PI / 360); this.camera.matrixWorld.extractBasis(u.rx.value, u.ry.value, u.rz.value); u.rx.value.multiplyScalar(t * ASPECT); u.ry.value.multiplyScalar(t); u.rz.value.negate(); u.eye.value.copy(this.camera.position); }
    this.fill.position.copy(this.camera.position); this.camera.getWorldDirection(this.fill.target.position).add(this.camera.position);
  }
  tick(dt, t) { this.glints(dt); if (this.living) { const lit = this.look && this.plate.visible; this.living.tick(dt, lit ? this.plate.material.uniforms : null, this.look); if (lit && this.known) { this.light.update(this.living.lamps, this.known, this.look, dt); this.look.expo = this.light.expo; this.look.here = this.light.here; } } for (const f of this.flicker) { f.t -= dt; if (f.t < 0) { f.t = Math.random() < 0.85 ? 0.05 + Math.random() * 0.1 : 1 + Math.random() * 3; f.l.intensity = f.base * (f.t > 0.5 ? 1 : 0.25 + Math.random() * 0.8); } } this.def.tick?.(this, dt, t); }
}

/** Offscreen render, then one pass that puts the live figures through the same film as the photograph behind them (tools/grade.py):
 *  local light, haze, the filmic curve, plate sharpness, light spilling round their edges; then vignette, grain, damage tint for all. */
export class Post {
  constructor(renderer) {
    this.r = renderer; this.rt = new THREE.WebGLRenderTarget(16, 9, { type: THREE.HalfFloatType, samples: 4 });
    this.mat = new THREE.ShaderMaterial({ uniforms: { map: { value: this.rt.texture }, plate: { value: null }, amb: { value: null }, mean: { value: new THREE.Vector3() }, expo: { value: 1.3 }, here: { value: 0.05 }, wash: { value: new THREE.Vector4(1, 1, 1, 0) }, comp: { value: 1 }, t: { value: 0 }, hurt: { value: 0 }, bright: { value: 1 }, grain: { value: 0.026 } }, vertexShader: plateVert, depthTest: false, depthWrite: false,
      fragmentShader: `uniform sampler2D map, plate, amb; uniform vec3 mean; uniform float t, hurt, bright, grain, comp, expo, here; uniform vec4 wash; varying vec2 vUv;
        const vec3 LU = vec3(0.2126, 0.7152, 0.0722);
        float n(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233)) + t) * 43758.5453); }
        vec3 film(vec3 x){ x = max(mix(vec3(dot(x, LU)), x, 0.88), 0.0); x = x * (2.51 * x + 0.03) / (x * (2.43 * x + 0.59) + 0.14); float l = clamp(dot(x, LU), 0.0, 1.0), d = 1.0 - l; return clamp(x + d * d * d * vec3(-0.002, 0.004, 0.009) + l * vec3(0.010, 0.003, -0.012), 0.0, 1.0); }
        // the old print the plates were copied to (tools/grade.py film()): one colour in everything, most of all in the dark; soft highlights, lifted blacks. Blood, fire and skin keep theirs. wash.w = 0 for plates from before
        vec3 print(vec3 x){ if (wash.w <= 0.0) return x; x = pow(max(x, 0.0), vec3(1.0 / 2.2)); float l = dot(x, LU), hi = max(x.r, max(x.g, x.b)), lo = min(x.r, min(x.g, x.b)), sat = (hi - lo) / max(hi, 0.02), red = x.r / max(max(x.g, x.b), 0.008);
          float m = 0.36 * (1.0 - 0.65 * smoothstep(0.55, 0.90, sat) * smoothstep(0.10, 0.35, l)); m += (1.0 - m) * (1.0 - smoothstep(0.0, 0.16, l)) * 0.48;
          m *= 1.0 - 0.35 * smoothstep(1.12, 1.30, x.r / max(x.g, 0.004)) * smoothstep(1.05, 1.25, x.g / max(x.b, 0.004)) * smoothstep(0.03, 0.10, l);
          m *= 1.0 - 0.85 * smoothstep(1.45, 2.1, red) * smoothstep(0.03, 0.08, x.r); x = mix(x, l * wash.rgb, m);
          float q = sqrt(max(l, 0.0)), k = q > 0.65 ? 0.65 + (1.0 - exp(-(q - 0.65) * 2.6)) * 0.20 : q; return pow(max(0.030 * wash.rgb + x * (k * k / max(l, 1e-4)) * 0.97, 0.0), vec3(2.2)); }
        vec4 shot(vec2 uv){
          vec4 m = texture2D(map, uv); if (comp < 0.5) return vec4(m.rgb, 1.0);
          vec2 px = 1.0 / vec2(textureSize(plate, 0)); vec2 o = px * 0.42;
          vec4 s = (m * 2.0 + texture2D(map, uv + vec2(o.x, o.y)) + texture2D(map, uv + vec2(-o.x, o.y)) + texture2D(map, uv + vec2(o.x, -o.y)) + texture2D(map, uv - o)) / 6.0;
          if (s.a < 0.004) return vec4(m.rgb, 0.0);
          vec3 bg = texture2D(plate, uv).rgb, A = texture2D(amb, uv).rgb; float a = clamp(s.a, 0.0, 1.0), la = dot(A, LU), lm = dot(mean, LU);
          vec3 fg = max((s.rgb - bg * (1.0 - a)) / a, 0.0);
          if (a < 0.985) { vec4 q = vec4(0.0); for (int i = 0; i < 9; i++) { vec2 v = uv + px * 1.1 * vec2(float(i % 3 - 1), float(i / 3 - 1)); vec4 e = texture2D(map, v); q += vec4(clamp(e.rgb - texture2D(plate, v).rgb * (1.0 - e.a), 0.0, 0.55 * e.a / expo), e.a) * e.a * e.a * e.a; } fg = q.rgb / max(q.a, 0.002); }   // an edge takes its colour from the whole pixels beside it: divided by its own thin share it would sparkle
          vec3 under = m.a < 0.004 ? m.rgb : m.a > 0.98 ? bg : clamp((m.rgb - fg * m.a) / (1.0 - m.a), bg * 0.30, bg * 1.02 + 0.02);      // the plate behind an edge, with any shadow on it
          fg *= clamp(pow((la + 0.012) / (here + 0.012), 0.30), 0.72, 1.30); fg *= mix(vec3(1.0), clamp(A / (la + 0.004), 0.55, 1.45), 0.14);
          fg = film(fg * expo);
          float w = 0.0; for (int i = 0; i < 8; i++) { float k = float(i) * 0.785398; w += texture2D(map, uv + vec2(cos(k), sin(k)) * px * 5.0 * float(textureSize(plate, 0).x) / 1280.0).a; } w = 1.0 - w / 8.0;
          fg = mix(fg, A * 1.15, 0.02) + A * w * 0.14; vec2 q = uv * 2.0 - 1.0; fg *= 1.0 - 0.32 * pow(clamp(dot(q, q) * 0.5, 0.0, 1.0), 1.3);
          return vec4(mix(under, print(fg), a), a); }
        void main(){ vec2 c = vUv - 0.5; float r2 = dot(c, c); vec4 s = shot(vUv); vec3 k = s.rgb; if (s.a < 0.004) { vec2 o = c * r2 * 0.0035; k.r = texture2D(map, vUv + o).r; k.b = texture2D(map, vUv - o).b;
            if (wash.w > 0.0) { vec3 P = texture2D(plate, vUv).rgb, D = k - P; float g = dot(max(D, 0.0), LU); k = P + min(D, 0.0) + mix(max(D, 0.0), g * wash.rgb, 0.45 * (1.0 - smoothstep(0.5, 0.85, (max(D.r, max(D.g, D.b)) - max(min(D.r, min(D.g, D.b)), 0.0)) / max(max(D.r, max(D.g, D.b)), 0.004)))); k = max(k, min(P, pow(0.028 * wash.rgb, vec3(2.2))) * wash.w); } }                        // light laid over the plate is dyed too; no shadow is blacker than the print
          k *= 1.0 - 0.35 * r2; k = mix(k, k * vec3(1.0, 0.25, 0.2) + vec3(0.10, 0.0, 0.0), hurt * smoothstep(0.05, 0.5, r2) );
          gl_FragColor = vec4(k * bright, 1.0);
          #include <colorspace_fragment>
          gl_FragColor.rgb += (n(floor(gl_FragCoord.xy)) - 0.5) * grain * (wash.w > 0.0 ? 0.35 : 1.0) + (n(floor(gl_FragCoord.xy) + 3.0) - 0.5) * (wash.w > 0.0 ? 0.022 : 0.012) * s.a; }` });
    this.scene = new THREE.Scene(); const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat); q.frustumCulled = false; this.scene.add(q); this.cam = new THREE.Camera();
  }
  size(w, h) { this.rt.setSize(w, h); }
  render(scene, camera, look) { const u = this.mat.uniforms; u.comp.value = look ? 1 : 0; if (look) { u.plate.value = look.plate; u.amb.value = look.tex; u.mean.value.copy(look.mean); u.expo.value = look.expo ?? 1.3; u.here.value = look.here ?? 0.05; const w = look.wash; w ? u.wash.value.set(w[0], w[1], w[2], look.gain ?? 1) : u.wash.value.set(1, 1, 1, 0); } this.r.setRenderTarget(this.rt); this.r.clear(); this.r.render(scene, camera); this.r.setRenderTarget(null); this.r.render(this.scene, this.cam); }
}
