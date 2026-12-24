import re
W='/home/user/machine_vision-test/game/web/'
s=open(W+'src/world.js').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("import streetC from"); j=s.index("export const ASPECT")
s=s[:i]+"import { PLATES } from './plates.js';\n\n"+s[j:]
r("gl_FragColor = vec4(texture2D(map, vUv).rgb * gain, 1.0); }`","gl_FragColor = vec4(texture2D(map, vUv).rgb * gain, 0.0); }`")
r("/** Helpers handed to a room's build()","""/** The alpha channel marks what was drawn live over the photograph. See-through things (shadows, blood, smoke) must leave it alone. */
export function overlay(m, add) { Object.assign(m, { transparent: true, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.SrcAlphaFactor, blendDst: add ? THREE.OneFactor : THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor }); return m; }
/** A small, very soft copy of a plate: the light a figure standing there would be bathed in. */
function ambient(img) {
  const c = document.createElement('canvas'), s = document.createElement('canvas'); s.width = 32; s.height = 18; c.width = 32; c.height = 18; const x = s.getContext('2d'), y = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.drawImage(img, 0, 0, 32, 18);
  for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) { y.globalAlpha = 1 / (1 + (i + 2) * 5 + j + 2); y.drawImage(s, i * 0.9, j * 0.9); }
  const d = y.getImageData(0, 0, 32, 18).data, m = [0, 0, 0]; let n = 0; for (let k = 0; k < d.length; k += 4) if ((k / 4 / 32 | 0) > 5) { for (let q = 0; q < 3; q++) m[q] += Math.pow(d[k + q] / 255, 2.2); n++; }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; return { tex: t, mean: new THREE.Vector3(...m.map((v) => v / n)) };
}

/** Helpers handed to a room's build()""")
r("new THREE.ShadowMaterial({ opacity: 0.62, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -40 })","overlay(new THREE.ShadowMaterial({ opacity: 0.68, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -40 }))")
r("this.scene.background = new THREE.Color('#000');","this.scene.background = new THREE.Color('#000'); this.scene.fog = new THREE.Fog('#000', 3, 50); this.live = 0;")
r("    this.buildNav();\n  }\n  addItem","""    this.props = {}; for (const p of this.def.props ?? []) if (!state?.rooms?.[id]?.props?.[p.id]) this.addProp(p);
    this.buildNav();
  }
  addProp(p) { const m = propModel(p.kind), y = this.floorY(...p.pos); m.position.set(p.pos[0], y, p.pos[1]); m.rotation.y = p.pos[0] * 3; this.scene.add(m, contact(p.pos[0], y, p.pos[1], 0.42)); const col = { x: p.pos[0], z: p.pos[1], hw: 0.13, hd: 0.13, h: 1.2, c: 1, s: 0 }; this.cols.push(col); this.props[p.id] = { ...p, m, col, r: p.kind === 'gas' ? 0.20 : 0.15 }; }
  removeProp(id) { const p = this.props[id]; if (!p) return; p.m.removeFromParent(); this.cols.splice(this.cols.indexOf(p.col), 1); delete this.props[id]; this.buildNav(); }
  addItem""")
r("import { itemModel } from './models.js';","import { itemModel, propModel } from './models.js';\nimport { contact, overlay } from './fx.js';\nexport { overlay };")
i=s.index("export function overlay(m, add)"); j=s.index("\n",i); ov=s[i:j+1]; s=s[:i]+s[j+1:]
s=s.replace("/** The alpha channel marks what was drawn live over the photograph. See-through things (shadows, blood, smoke) must leave it alone. */\n","")
r("this.scene.add(g); this.items[it.id] = g; }","this.scene.add(g); if (!it.lay) { const c = contact(0, 0.004, 0, 0.22 * s / 1.25 * (it.file ? 1.1 : 1), 0.5); g.add(c); } this.items[it.id] = g; }")
r("    this.camera.fov = 2 *","    const p1 = this.plates[c.plate]; p1.amb ??= ambient(col.image); this.look = { plate: col, ...p1.amb }; this.scene.fog.color.setRGB(p1.amb.mean.x * 1.1, p1.amb.mean.y * 1.1, p1.amb.mean.z * 1.1);\n    this.camera.fov = 2 *")
i=s.index("/** Offscreen render plus")
s=s[:i]+'''/** Offscreen render, then one pass that puts the live figures through the same film as the photograph behind them (tools/grade.py):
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
          fg *= clamp(pow((la + 0.012) / (lm + 0.012), 0.38), 0.62, 1.45); fg *= mix(vec3(1.0), clamp(A / (la + 0.004), 0.45, 1.7), 0.34);
          fg = film(fg * 0.92);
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
'''
open(W+'src/world.js','w').write(s)
f=open(W+'src/fx.js').read()
f=f.replace("export class Fx {","""/** The alpha channel marks what was drawn live over the photograph. See-through things (shadows, blood, smoke) must leave it alone. */
"""+ov+"""let blob; const blobMat = {};
/** Soft dark patch where something rests on the floor: the part of the shadow no lamp explains. */
export function contact(x, y, z, r, a = 0.62) {
  blob ??= radial([[0, 'rgba(0,0,0,1)'], [0.35, 'rgba(0,0,0,.62)'], [0.7, 'rgba(0,0,0,.18)'], [1, 'rgba(0,0,0,0)']]);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), overlay(new THREE.MeshBasicMaterial({ map: blob, color: '#000', opacity: a, depthWrite: false, fog: false, polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -50 }))); m.rotation.x = -Math.PI / 2; m.position.set(x, y + 0.012, z); m.scale.setScalar(r * 2); m.renderOrder = 1; return m;
}
const cv = new THREE.Vector3();
/** Contact shadows that follow a skeleton: one under each foot, a wide one under the body. */
export class Grounding {
  constructor(rig, names, r = 0.3) { this.rig = rig; this.list = names.filter((n) => rig.b[n]).map((n) => { const f = /foot|hand/.test(n), m = contact(0, 0, 0, f ? 0.17 : r, 0); rig.root.add(m); return { n, f, r, m }; }); }
  update(floor) { const R = this.rig.root; for (const { n, f, r, m } of this.list) { this.rig.b[n].getWorldPosition(cv); const h = Math.max(0, cv.y - floor - (f ? 0.08 : 0.12)); R.worldToLocal(cv); m.position.set(cv.x, floor - R.position.y + 0.012, cv.z + (f ? 0.05 : 0)); m.material.opacity = f ? 0.72 * Math.max(0, 1 - h / 0.22) : 0.34 + 0.34 * Math.max(0, 1 - h / 0.7); if (!f) m.scale.setScalar(r * 2 * (1 + h * 0.4)); } }
}

export class Fx {""")
f=f.replace("const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.soft, color: o.c, transparent: true, opacity: o.a ?? 1, depthWrite: false, blending: o.add ? THREE.AdditiveBlending : THREE.NormalBlending }));","const s = new THREE.Sprite(overlay(new THREE.SpriteMaterial({ map: this.soft, color: o.c, opacity: o.a ?? 1, depthWrite: false, fog: false }), o.add));")
f=f.replace("new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ map: this.splat, alphaMap: this.splat, color: c, transparent: true, roughness: 0.15, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -60 }))","new THREE.Mesh(new THREE.PlaneGeometry(1, 1), overlay(new THREE.MeshStandardMaterial({ map: this.splat, alphaMap: this.splat, color: c, roughness: 0.15, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6, polygonOffsetUnits: -60 })))")
f=f.replace("  gas(p, r) {","""  /** A pressure bottle going up. */
  blast(p) {
    const q = () => (Math.random() - 0.5); for (let i = 0; i < 14; i++) this.sprite(cv.set(p.x + q() * 0.6, p.y + 0.3 + Math.random() * 0.7, p.z + q() * 0.6).clone(), { c: i % 3 ? '#ff8a30' : '#ffe0a0', s: 0.5 + Math.random() * 0.5, life: 0.28 + Math.random() * 0.25, add: true, grow: 3.2, v: new THREE.Vector3(q() * 3, 1 + Math.random() * 2, q() * 3) });
    for (let i = 0; i < 16; i++) this.sprite(cv.set(p.x + q(), p.y + 0.4 + Math.random(), p.z + q()).clone(), { c: '#2a2624', s: 0.5, life: 1.4 + Math.random() * 1.4, a: 0.42, grow: 0.9, v: new THREE.Vector3(q() * 1.2, 0.7 + Math.random() * 0.8, q() * 1.2) });
    for (let i = 0; i < 26; i++) this.sprite(cv.set(p.x, p.y + 0.5, p.z).clone(), { c: '#ffb050', s: 0.035, life: 0.5 + Math.random() * 0.5, g: 8, add: true, v: new THREE.Vector3(q() * 9, Math.random() * 6, q() * 9) });
    this.flashL.position.set(p.x, p.y + 1, p.z); this.flashL.intensity = 160; const m = this.pool(p.x, p.y, p.z, 1.5, '#050403', false); m.material.opacity = 0.75; m.material.roughness = 1;
  }
  splashUp(p, n = 26) { for (let i = 0; i < n; i++) this.sprite(p, { c: '#7d9a86', s: 0.05 + Math.random() * 0.10, life: 0.6 + Math.random() * 0.4, g: 8, a: 0.55, v: new THREE.Vector3((Math.random() - 0.5) * 3.2, 2 + Math.random() * 3.4, (Math.random() - 0.5) * 3.2) }); this.sprite(p, { c: '#9ab4a4', s: 0.8, life: 0.7, a: 0.35, grow: 1.8 }); }
  arc(p) { for (let i = 0; i < 9; i++) this.sprite(cv.set(p.x + (Math.random() - 0.5) * 1.4, p.y + Math.random() * 1.6, p.z + (Math.random() - 0.5) * 1.4).clone(), { c: '#a8dcff', s: 0.07 + Math.random() * 0.12, life: 0.09 + Math.random() * 0.08, add: true }); }
  gas(p, r) {""")
open(W+'src/fx.js','w').write(f)
b=open(W+'build.mjs').read()
if 'plates.js' not in b:
    b=b.replace("import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';","""import { readFileSync, writeFileSync, mkdirSync, readdirSync } from 'node:fs';
// every background in assets/ (picture, depth, camera) becomes an entry of src/plates.js
const plates = readdirSync('assets').filter((f) => f.endsWith('_depth.png')).map((f) => f.slice(0, -10)).sort();
writeFileSync('src/plates.js', '// Written by build.mjs from the files in assets/.\\n' + plates.map((p) => `import ${p}C from '../assets/${p}.jpg'; import ${p}D from '../assets/${p}_depth.png'; import ${p}J from '../assets/${p}.json';\\n`).join('') + `export const PLATES = { ${plates.map((p) => `${p}: [${p}C, ${p}D, ${p}J]`).join(', ')} };\\n`);""")
    open(W+'build.mjs','w').write(b)
k=open(W+'src/kitroom.js').read()
k=k.replace("import * as THREE from 'three';","import * as THREE from 'three';\nimport { overlay } from './fx.js';").replace("new THREE.LineBasicMaterial({ color: '#9db4cc', transparent: true, opacity: 0.16, depthWrite: false })","overlay(new THREE.LineBasicMaterial({ color: '#9db4cc', opacity: 0.16, depthWrite: false, fog: false }))")
open(W+'src/kitroom.js','w').write(k)
