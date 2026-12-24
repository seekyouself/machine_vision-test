// What the photographs know about their own light, and what moves in them. survey() finds the lamps and flames of a plate (place in the room from the
// depth picture); Light turns the ones near the player into a key light, a rim and an exposure for everybody live; Living makes flames, tubes, screens,
// dust, drips, steam, rain and mist out of them and out of the "fx" list of a room's json.
import * as THREE from 'three';
import { overlay } from './fx.js';

const W = 96, H = 54, v3 = () => new THREE.Vector3(), a = v3(), b = v3(), lin = (v) => Math.pow(v / 255, 2.2), lum = (r, g, q) => 0.2126 * r + 0.7152 * g + 0.0722 * q;
const read = (img, smooth) => { const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d', { willReadFrequently: true, colorSpace: 'srgb' }); x.imageSmoothingEnabled = smooth; if (smooth) x.imageSmoothingQuality = 'medium'; x.drawImage(img, 0, 0, W, H); return x.getImageData(0, 0, W, H).data; };

/** cam: {eye, rx, ry, rz} as in the plate shader. Returns the lamps, brightest first, and a small brightness picture. */
export function survey(col, dep, zn, cam) {
  const C = read(col, true), D = read(dep, false), n = W * H, L = new Float32Array(n), far = new Float32Array(n); let mean = 0; for (let i = 0; i < n; i++) { L[i] = lum(lin(C[i * 4]), lin(C[i * 4 + 1]), lin(C[i * 4 + 2])); mean += L[i] / n; far[i] = Math.min(60, zn * 65535 / Math.max(1, D[i * 4] * 256 + D[i * 4 + 1])); }
  const hot = Math.max(0.24, mean * 4.5), seen = new Uint8Array(n), lamps = [], at = (i, d) => { const x = ((i % W) + 0.5) / W * 2 - 1, y = 1 - ((i / W | 0) + 0.5) / H * 2; return v3().copy(cam.rz).addScaledVector(cam.rx, x).addScaledVector(cam.ry, y).multiplyScalar(d).add(cam.eye); };
  for (let s = 0; s < n; s++) { if (seen[s] || L[s] < hot) continue; const st = [s], c = [0, 0, 0], p = v3(); let k = 0, area = 0, top = 0; seen[s] = 1;
    while (st.length) { const i = st.pop(), w = L[i], d = far[i], x = i % W; k += w; p.addScaledVector(at(i, d), w); for (let q = 0; q < 3; q++) c[q] += lin(C[i * 4 + q]) * w; area += (2 * d * cam.ry.length() / H) ** 2; top = Math.max(top, L[i]); for (const j of [x ? i - 1 : -1, x < W - 1 ? i + 1 : -1, i - W, i + W]) if (j >= 0 && j < n && !seen[j] && L[j] >= hot && Math.abs(far[j] / d - 1) < 0.35) { seen[j] = 1; st.push(j); } }
    p.divideScalar(k); const m = Math.max(...c); lamps.push({ p, c: c.map((q) => q / m), power: top * Math.sqrt(Math.min(area, 2.5)), area, warm: c[0] / Math.max(1e-6, c[2]) }); }
  return { lamps: lamps.sort((x, y) => y.power - x.power).slice(0, 10), L, mean };
}
/** The mean of the picture around a point of the screen (-1..1). */
const around = (s, x, y) => { const i0 = Math.round((x + 1) / 2 * W), j0 = Math.round((1 - y) / 2 * H); let t = 0, n = 0; for (let j = j0 - 2; j <= j0 + 2; j++) for (let i = i0 - 5; i <= i0 + 5; i++) if (i >= 0 && j >= 0 && i < W && j < H) { t += Math.min(0.5, s.L[j * W + i]); n++; } return n ? t / n : s.mean; };

export class Light {
  constructor(world, scene) {
    const k = (this.key = new THREE.DirectionalLight('#fff', 1)); k.castShadow = true; k.shadow.mapSize.set(1536, 1536); k.shadow.bias = -0.0006; k.shadow.normalBias = 0.03; k.shadow.radius = 4; Object.assign(k.shadow.camera, { left: -7.5, right: 7.5, top: 7.5, bottom: -7.5, near: 0.5, far: 24 });
    this.w = world; this.rim = new THREE.DirectionalLight('#fff', 1); this.from = v3().set(0.5, 0.7, 0.5).normalize(); this.back = v3(); this.expo = 1.3; this.here = 0.05; this.color = new THREE.Color('#fff'); scene.add(k, k.target, this.rim, this.rim.target); this.visible(false);
  }
  visible(v) { this.key.visible = this.rim.visible = v; }
  /** lamps of the whole room, the survey of the running plate, dt = 0 right after a cut. */
  update(lamps, s, amb, dt) {
    const w = this.w, cam = w.camera, P = a.copy(w.focus ?? w.fill.target.position), foot = b.copy(P).project(cam), floor = around(s, Math.max(-0.95, Math.min(0.95, foot.x)), Math.max(-0.95, Math.min(0.95, foot.y))), y = P.y + 1.2, dir = v3(), col = [0, 0, 0]; let sum = 0, gain = 0, best = 0;
    for (const l of lamps) { const dx = l.p.x - P.x, dy = l.p.y - y, dz = l.p.z - P.z, d2 = dx * dx + dy * dy + dz * dz, d = Math.sqrt(d2) || 1, h = Math.hypot(dx, dz) || 1; let k = l.power / (d2 + 1.5) * (l.low ? 0.35 : 1); if (h > 1 && w.ray(P.x, P.z, dx / h, dz / h, 2.2) < h - 0.6) k *= 0.25; dir.x += dx / d * k; dir.y += dy / d * k; dir.z += dz / d * k; for (let q = 0; q < 3; q++) col[q] += l.c[q] * k; sum += k; gain += k * (l.now ?? 1); best = Math.max(best, k); }
    const e = cam.matrixWorld.elements, bx = e[8], bz = e[10], bl = Math.hypot(bx, bz) || 1, base = Math.atan2(bx / bl, bz / bl); let az = dir.x || dir.z ? Math.atan2(dir.x, dir.z) - base : (amb.side < 0 ? -1 : 1) * 1.1; az = Math.atan2(Math.sin(az), Math.cos(az)); const sd = Math.abs(az) < 0.05 ? (amb.side < 0 ? -1 : 1) : Math.sign(az); az = sd * Math.max(1.0, Math.min(1.75, Math.abs(az)));       // never flat from the camera, never wholly from behind
    const el = Math.max(0.78, Math.min(1.08, sum ? Math.atan2(dir.y, Math.hypot(dir.x, dir.z)) : 0.7)), t = v3().set(Math.sin(base + az) * Math.cos(el), Math.sin(el), Math.cos(base + az) * Math.cos(el)), q = dt ? 1 - Math.exp(-dt * 3) : 1; this.from.lerp(t, q).normalize();
    const m = amb.mean, mt = Math.max(m.x, m.y, m.z, 1e-4), tone = new THREE.Color(m.x / mt, m.y / mt, m.z / mt), key = sum ? new THREE.Color(col[0] / sum, col[1] / sum, col[2] / sum).lerp(tone, 0.25) : tone.clone(); const kt = Math.max(key.r, key.g, key.b, 1e-4); key.multiplyScalar(1 / kt).lerp(new THREE.Color('#fff'), 0.30); this.color.lerp(key, q);
    this.key.color.copy(this.color); this.key.intensity = 4.2 * (sum ? 0.35 + 0.65 * gain / sum : 1); this.key.target.position.copy(P); this.key.position.copy(P).addScaledVector(this.from, 11);
    this.back.set(Math.sin(base - sd * 2.7) * 0.8, 0.50, Math.cos(base - sd * 2.7) * 0.8); this.rim.color.copy(tone).lerp(new THREE.Color('#cfe0ff'), 0.45); this.rim.intensity = 8; this.rim.target.position.copy(P); this.rim.position.copy(P).addScaledVector(this.back, 8);
    w.fill.color.copy(tone).lerp(new THREE.Color('#fff'), 0.4); { const dark = 1 - Math.min(1, Math.max(0, (this.here - 0.02) / 0.10)); w.fill.intensity = 0.26 - 0.12 * dark; w.scene.environmentIntensity = 0.42 - 0.18 * dark; }      // key to fill about 4:1 where it is dark, 2.5:1 in lit rooms (test/ratio.mjs)
    // half a stop above the floor, and never below what can be read
    const want = Math.max(0.078, Math.min(0.20, floor * 1.41 + 0.020)); this.want = want; let lo = 0, hi = 4; for (let i = 0; i < 18; i++) { const x = (lo + hi) / 2; (x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14) < want ? (lo = x) : (hi = x); } this.expo += (Math.max(0.80, Math.min(5.0, lo / Light.MEAN)) - this.expo) * (dt ? 1 - Math.exp(-dt * 2.5) : 1); const g = around(s, foot.x, foot.y); this.here += (g - this.here) * q;
  }
}
Light.MEAN = 0.066;                                                      // linear brightness of a dressed figure under these lamps, measured with test/ratio.mjs

// ---- things that move
const N = 8, KIND = { flame: 1, flicker: 2, screen: 3, swing: 4 };
export const LIVE_UNIFORMS = () => ({ time: { value: 0 }, src: { value: Array.from({ length: N }, () => new THREE.Vector4()) }, amp: { value: Array.from({ length: N }, () => new THREE.Vector2()) }, mist: { value: new THREE.Vector4() } });
export const LIVE_GLSL = `uniform float time; uniform vec4 src[${N}]; uniform vec2 amp[${N}]; uniform vec4 mist;
  float h2(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); } float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h2(i), h2(i + vec2(1.0, 0.0)), f.x), mix(h2(i + vec2(0.0, 1.0)), h2(i + vec2(1.0, 1.0)), f.x), f.y); }
  vec2 shimmer(vec3 w, vec2 uv){ vec2 o = vec2(0.0); for (int i = 0; i < ${N}; i++) if (amp[i].y > 0.5) { vec3 d = w - src[i].xyz; float k = smoothstep(-0.10, 0.12, d.y) * smoothstep(amp[i].y, 0.0, length(d * vec3(1.0, 0.6, 1.0))); o += k * vec2(vn(vec2(uv.y * 90.0 - time * 7.0, float(i) * 9.0)) - 0.5, (vn(vec2(uv.x * 70.0, time * 6.0 + float(i))) - 0.5) * 1.4) * 0.0028; } return o; }
  vec3 alive(vec3 c, vec3 w){ float g = 1.0; for (int i = 0; i < ${N}; i++) if (src[i].w > 0.0) { vec3 d = w - src[i].xyz; g += amp[i].x / (1.0 + dot(d, d) / (src[i].w * src[i].w)); } c *= max(g, 0.12);
    if (mist.w > 0.0) { float far = length(w - eye), k = mist.w * exp(-max(w.y, 0.0) * 1.1) * smoothstep(1.0, 9.0, far) * smoothstep(0.25, 0.85, vn(w.xz * 0.55 + vec2(time * 0.10, time * 0.04)) * 0.6 + vn(w.xz * 1.3 - vec2(time * 0.07, 0.0)) * 0.4); c = mix(c, mist.rgb, k); } return c; }`;
const soft = (() => { let t; return () => (t ??= (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.4, 'rgba(255,255,255,.42)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })()); })();
const noise = (t, s) => { const f = (n) => { const x = Math.sin(n * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); }, i = Math.floor(t), u = t - i; return f(i) + (f(i + 1) - f(i)) * u * u * (3 - 2 * u); };
const WET = { under: 3, metro: 3, aqua: 1, river: 0 }, MIST = { park: 0.62, river: 0.62, street: 0.40, metro: 0.20, under: 0.24 };

export class Living {
  constructor(world, scene, def) {
    this.w = world; this.scene = scene; this.def = def; this.lamps = []; this.src = []; this.t = 0; this.done = new Set(); this.drips = []; this.puffs = []; let seed = 7; for (const c of def.id ?? '') seed = (seed * 31 + c.charCodeAt(0)) % 9973; this.rnd = () => ((seed = (seed * 1103 + 377) % 9973) / 9973);
    for (const f of def.raw?.fx ?? def.fx ?? []) this.add(f);
    if (!(def.raw?.fx ?? def.fx)?.some((f) => f.type === 'drip')) for (let i = 0; i < (WET[def.amb] ?? 0); i++) { const n = world.nav, open = []; for (let c = 0; c < n.main.length; c++) if (n.main[c]) open.push(c); if (!open.length) break; const c = open[(this.rnd() * open.length) | 0]; this.add({ type: 'drip', x: n.x0 + ((c % n.w) + 0.5) * n.s, z: n.z0 + ((c / n.w | 0) + 0.5) * n.s }); }
    this.mist = MIST[def.amb] ?? 0;
  }
  add(f) {
    const h = f.h ?? { flame: 1, flicker: 2.6, screen: 1.1, swing: 2.4, drip: 2.9, steam: 0.2, shaft: 2.8, dust: 1.5, rain: 3 }[f.type], p = v3().set(f.x, this.w.floorY(f.x, f.z) + h, f.z), s = this.rnd() * 99;
    if (KIND[f.type]) this.src.push({ type: f.type, p, r: f.r ?? { flame: 1.5, flicker: 2.2, screen: 0.9, swing: 2.2 }[f.type], size: f.size ?? 0.30, k: f.k ?? 1, s, sure: true });
    else if (f.type === 'drip') { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.010, 0.16), overlay(new THREE.MeshBasicMaterial({ color: '#b9cdd6', opacity: 0.55, depthWrite: false, fog: false }), true)), r = new THREE.Mesh(new THREE.RingGeometry(0.86, 1, 28), overlay(new THREE.MeshBasicMaterial({ color: '#b9cdd6', opacity: 0, depthWrite: false, fog: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -60 }), true)); r.rotation.x = -Math.PI / 2; r.position.set(f.x, p.y - h + 0.02, f.z); m.visible = false; this.scene.add(m, r); this.drips.push({ m, r, top: p.y, y: p.y - h, x: f.x, z: f.z, t: -this.rnd() * 3, every: f.every ?? 1.6 + this.rnd() * 3 }); }
    else if (f.type === 'steam') for (let i = 0; i < 9; i++) { const m = new THREE.Sprite(overlay(new THREE.SpriteMaterial({ map: soft(), color: f.color ?? '#9aa6aa', opacity: 0, depthWrite: false, fog: false }))); this.scene.add(m); this.puffs.push({ m, p, t: i / 9, s: this.rnd() * 9, size: f.size ?? 0.5, a: 0.13 * (f.k ?? 1), up: f.up ?? 1.6 }); }
    else if (f.type === 'rain') this.rain(f, p, h);
    else if (f.type === 'shaft') { const g = new THREE.CylinderGeometry(f.r0 ?? 0.14, f.r ?? 0.9, h, 28, 1, true), m = new THREE.Mesh(g, overlay(new THREE.ShaderMaterial({ uniforms: { c: { value: new THREE.Color(f.color ?? '#ffe2b0') }, k: { value: 0.10 * (f.k ?? 1) } }, side: THREE.DoubleSide, depthWrite: false, vertexShader: 'varying float y; varying float e; void main(){ y = uv.y; vec4 p = modelViewMatrix * vec4(position, 1.0); e = abs(normalize(normalMatrix * normal).z); gl_Position = projectionMatrix * p; }', fragmentShader: 'uniform vec3 c; uniform float k; varying float y, e; void main(){ gl_FragColor = vec4(c, k * e * e * smoothstep(0.0, 0.9, y)); }' }), true)); m.position.set(f.x, p.y - h / 2, f.z); this.scene.add(m); this.dust(v3().set(f.x, p.y - h / 2, f.z), f.r ?? 0.9, 46, f.color ?? '#ffe2b0'); }
    else if (f.type === 'dust') this.dust(p, f.r ?? 1.5, 50, f.color ?? '#ffe2b0');
  }
  dust(c, r, n, color) { const g = new THREE.BufferGeometry(), P = new Float32Array(n * 3), S = []; for (let i = 0; i < n; i++) S.push([this.rnd(), this.rnd(), this.rnd(), this.rnd() * 60]); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); const m = new THREE.Points(g, overlay(new THREE.PointsMaterial({ map: soft(), size: 0.032, color, opacity: 0.62, depthWrite: false, fog: false }), true)); m.frustumCulled = false; this.scene.add(m); (this.motes ??= []).push({ m, S, c, r }); }
  rain(f, p, h) { const n = f.n ?? 160, P = new Float32Array(n * 6), g = new THREE.BufferGeometry(), S = Array.from({ length: n }, () => [this.rnd() - 0.5, this.rnd(), this.rnd() - 0.5]); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); const m = new THREE.LineSegments(g, overlay(new THREE.LineBasicMaterial({ color: '#8fa6b4', opacity: 0.24, depthWrite: false, fog: false }), true)); m.frustumCulled = false; this.scene.add(m); (this.wet ??= []).push({ m, S, x: f.x, z: f.z, y: p.y - h, h, w: f.w ?? 4, d: f.d ?? 1 }); }
  /** The lamps a plate has shown us, added to those of the room. */
  learn(plate, s) {
    if (this.done.has(plate)) return; this.done.add(plate); const floor = (p) => this.w.floorY(p.x, p.z), own = this.def.raw?.fx ?? this.def.fx;
    for (const l of s.lamps) { if (this.lamps.some((q) => q.p.distanceTo(l.p) < 0.8)) continue; const h = l.p.y - floor(l.p), near = this.src.find((q) => q.p.distanceTo(l.p) < 0.9); l.low = h < 0.25; this.lamps.push(l); if (near) { near.lamp = l; continue; } if (own) continue;
      const orange = l.warm > 5 && l.c[1] < 0.72 && l.c[1] > 0.2; if (orange && l.area < 0.25 && h > 0.05 && h < 1.7) this.src.push({ type: 'flame', p: l.p, r: 1.3, size: 0.26, k: 0.8, s: this.rnd() * 99, lamp: l });
      else if (!orange && h > 2 && l.area < 0.7 && !this.src.some((q) => q.type === 'flicker') && this.rnd() < 0.6) this.src.push({ type: 'flicker', p: l.p, r: 1.7, k: 1, s: this.rnd() * 99, lamp: l });
    }
    if (!own && !this.motes) { const l = this.lamps.find((q) => q.p.y - floor(q.p) > 1.4); if (l) this.dust(v3().set(l.p.x, Math.max(floor(l.p) + 0.9, l.p.y - 0.9), l.p.z), 1.3, 42, '#' + new THREE.Color(...l.c).getHexString()); }
  }
  tick(dt, u, amb) {
    const t = (this.t += dt), eye = this.w.camera.position; for (const q of this.src) { let g = 0; const T = t + q.s; if (q.type === 'flame') g = (noise(T * 7, 1) * 0.55 + noise(T * 17, 2) * 0.30 + noise(T * 1.7, 3) * 0.35 - 0.62) * 1.5; else if (q.type === 'screen') g = (noise(T * 9, 4) - 0.5) * 0.45 + (noise(T * 0.9, 5) > 0.7 ? 0.25 : 0); else if (q.type === 'swing') g = Math.sin(T * 1.9) * 0.28; else { const m = noise(T * 0.23, 6); g = m > 0.66 ? (noise(T * 21, 7) > 0.52 ? -0.72 : 0) : -0.04 * noise(T * 30, 8); } q.g = g * q.k; if (q.lamp) q.lamp.now = Math.max(0.1, 1 + q.g); }
    if (u) { u.time.value = t % 600; const L = this.src.length > N ? [...this.src].sort((x, y) => x.p.distanceToSquared(eye) - y.p.distanceToSquared(eye)) : this.src; for (let i = 0; i < N; i++) { const q = L[i]; if (q) { u.src.value[i].set(q.p.x, q.p.y, q.p.z, q.r); u.amp.value[i].set(q.g * 1.0, q.type === 'flame' ? 0.5 + q.size : 0); } else { u.src.value[i].w = 0; u.amp.value[i].set(0, 0); } } if (amb) u.mist.value.set(amb.mean.x * 1.9 + 0.020, amb.mean.y * 1.9 + 0.022, amb.mean.z * 1.9 + 0.026, this.mist); }
    for (const q of this.drips) { q.t += dt; if (q.t < 0) continue; const y = q.top - 4.9 * q.t * q.t; if (y > q.y + 0.08) { q.m.visible = true; q.m.position.set(q.x, y, q.z); q.m.rotation.y = Math.atan2(eye.x - q.x, eye.z - q.z); q.land = q.t; } else { q.m.visible = false; const k = (q.t - (q.land ?? 0)) / 0.8; q.r.material.opacity = k < 1 ? 0.30 * (1 - k) : 0; q.r.scale.setScalar(0.03 + 0.30 * Math.sqrt(Math.max(0, k))); if (k > 1) q.t = -q.every * (0.7 + Math.random() * 0.6); } }
    for (const q of this.puffs) { q.t = (q.t + dt * 0.16) % 1; const k = q.t; q.m.position.set(q.p.x + Math.sin(q.s + t * 0.5 + k * 3) * 0.16 * k, q.p.y + q.up * k, q.p.z + Math.cos(q.s * 2 + t * 0.4) * 0.12 * k); q.m.scale.setScalar(q.size * (0.35 + 1.5 * k)); q.m.material.opacity = q.a * Math.sin(Math.PI * Math.min(1, k * 1.05)); }
    for (const { m, S, c, r } of this.motes ?? []) { const p = m.geometry.attributes.position; for (let i = 0; i < S.length; i++) { const [x, y, z, s] = S[i]; p.setXYZ(i, c.x + (((x + t * 0.008 + 0.03 * Math.sin(t * 0.3 + s)) % 1 + 1) % 1 - 0.5) * 2 * r, c.y + ((((y - t * 0.006 + 0.02 * Math.sin(t * 0.5 + s)) % 1) + 1) % 1 - 0.5) * 1.8, c.z + (z - 0.5 + 0.04 * Math.sin(t * 0.21 + s)) * 2 * r); } p.needsUpdate = true; }
    for (const { m, S, x, z, y, h, w, d } of this.wet ?? []) { const p = m.geometry.attributes.position; for (let i = 0; i < S.length; i++) { const q = S[i], Y = y + h * (1 - ((q[1] + t * 1.9) % 1)), X = x + q[0] * w, Z = z + q[2] * d; p.setXYZ(i * 2, X, Y, Z); p.setXYZ(i * 2 + 1, X + 0.02, Y + 0.28, Z); } p.needsUpdate = true; }
  }
}
