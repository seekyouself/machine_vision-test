// Loads the baked figures from assets/people (written by tools/people) and puts them on a live skeleton.
import * as THREE from 'three';
import { PEOPLE, HAIR } from './cast.js';
import DETAIL from '../assets/people/detail.webp';

const loader = new THREE.TextureLoader(), sheet = (url, srgb) => { const t = loader.load(url); t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; };
let hairTex; const cache = {}; export const built = (k) => !!cache[k];

const store = {}, sheets = (kind) => (store[kind] ??= (([, c, n, s]) => ({ c: sheet(c, true), n: sheet(n), s: sheet(s) }))(PEOPLE[kind]));
/** Decodes every picture at start-up: a figure that appears before its paint has arrived would be a black shape. */
export async function paint() {
  hairTex ??= sheet(HAIR, true); const all = [hairTex, ...Object.keys(PEOPLE).flatMap((k) => Object.values(sheets(k)))];
  await grain();
  await Promise.all(all.map(async (t) => { for (let i = 0; i < 400 && !(t.image?.complete && t.image.naturalWidth); i++) await new Promise((r) => setTimeout(r, 10)); await t.image?.decode?.().catch(() => 0); }));
}

// ---- the close-up surface: one tile per material (tools/people/detail.py), laid on in the pose the figure was sculpted in, so that it stays put on the cloth
const TILES = 8, one = new THREE.DataArrayTexture(new Uint8Array(TILES * 4).fill(128), 1, 1, TILES), detail = { value: one }; one.needsUpdate = true;
let job; export const grain = () => (job ??= (async () => {
  const im = new Image(); im.src = DETAIL; await im.decode(); const n = im.width, c = document.createElement('canvas'); c.width = n; c.height = n * TILES; const x = c.getContext('2d', { willReadFrequently: true, colorSpace: 'srgb' }); x.drawImage(im, 0, 0);
  const t = new THREE.DataArrayTexture(new Uint8Array(x.getImageData(0, 0, n, n * TILES).data.buffer), n, n, TILES); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; detail.value = t;
})());
//                 none  skin   plain  denim  knit   canvas leather metal
const LIST = (a) => `float[${TILES}](${a.map((v) => v.toFixed(4)).join(', ')})`, SPEC = {
  SIZE: [1, 0.060, 0.42, 0.46, 0.34, 0.40, 0.26, 0.22],      // metres one tile covers
  BUMP: [0, 0.00016, 0.00075, 0.00085, 0.00080, 0.00090, 0.00075, 0.00008],
  SHADE: [0, 0.07, 0.42, 0.52, 0.42, 0.46, 0.26, 0.24],      // how much threads and pores show in the colour
  ROUGH: [0, 0.46, 0.88, 0.84, 0.94, 0.86, 0.31, 0.28],      // the material's own gloss, mixed with the painted one
  OWN: [0, 0.65, 0.35, 0.35, 0.35, 0.35, 0.60, 0.80],
  MATT: [0, 0.34, 0.16, 0.16, 0.10, 0.18, 0.40, 0.45] };

function decode(bytes) {
  const buf = bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength), hl = new DataView(buf).getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, hl)));
  const geos = head.meshes.map(({ n, i, lo, hi, at, tag, mat }, no) => {
    let o = 4 + hl + at; const take = (C, len) => { const a = new C(buf, o, len); o += Math.ceil(a.byteLength / 4) * 4; return a; };
    const p = take(Uint16Array, n * 3), uv = take(Uint16Array, n * 2), nor = take(Int8Array, n * 3), si = take(Uint8Array, n * 4), sw = take(Uint8Array, n * 4), idx = take(n < 65536 ? Uint16Array : Uint32Array, i), mt = mat ? take(Uint8Array, n) : new Uint8Array(n), pos = new Float32Array(n * 3);
    for (let k = 0; k < p.length; k++) pos[k] = lo[k % 3] + (hi[k % 3] - lo[k % 3]) * p[k] / 65535;
    const g = new THREE.BufferGeometry(); g.userData.tag = tag ?? (no ? 'hair' : ''); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3, true)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2, true)); g.setAttribute('mat', new THREE.BufferAttribute(mt, 1)); g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4, true)); g.setIndex(new THREE.BufferAttribute(idx, 1)); return g;
  });
  return { head, geos };
}

/** Painted surface; the blue channel of the surface sheet marks the cloth that `tint` may recolour. */
function skinMaterial(P, tint, live) {
  const m = new THREE.MeshStandardMaterial({ map: P.c, normalMap: P.n, roughnessMap: P.s, aoMap: P.s, aoMapIntensity: 1.2, normalScale: new THREE.Vector2(1.25, 1.25), roughness: 1, side: THREE.DoubleSide }), u = { tintC: { value: new THREE.Color(tint ?? '#ffffff') }, detail };
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float mat; varying vec3 vRest, vRestN; flat varying int vMat;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRest = position; vRestN = normal; vMat = int(mat + 0.5);');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
uniform vec3 tintC; uniform mediump sampler2DArray detail; varying vec3 vRest, vRestN; flat varying int vMat;
${Object.entries(SPEC).map(([k, v]) => `const float ${k}[${TILES}] = ${LIST(v)};`).join('\n')}
vec3 fine(vec3 at){ vec3 w = abs(normalize(vRestN)); w = pow(w, vec3(5.0)); w /= w.x + w.y + w.z; vec3 p = at / SIZE[vMat]; float l = float(vMat); return texture(detail, vec3(p.zy, l)).rgb * w.x + texture(detail, vec3(p.xz, l)).rgb * w.y + texture(detail, vec3(p.xy, l)).rgb * w.z - 0.5; }
float h3(vec3 p){ return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float vn3(vec3 p){ vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); vec2 o = vec2(0.0, 1.0); return mix(mix(mix(h3(i), h3(i + o.yxx), f.x), mix(h3(i + o.xyx), h3(i + o.yyx), f.x), f.y), mix(mix(h3(i + o.xxy), h3(i + o.yxy), f.x), mix(h3(i + o.xyy), h3(i + o.yyy), f.x), f.y), f.z); }
vec3 relief(vec3 pos, vec3 n, float h, float k0){ vec2 d = k0 * vec2(fine(vRest + dFdx(vRest)).r - h, fine(vRest + dFdy(vRest)).r - h); vec3 sx = dFdx(pos), sy = dFdy(pos), r1 = cross(sy, n), r2 = cross(n, sx); float det = dot(sx, r1); vec3 g = sign(det) * (d.x * r1 + d.y * r2); vec3 k = abs(det) * n - g; float L = length(g), M = abs(det); if (L > M * 0.7) k = abs(det) * n - g * (M * 0.7 / L); return normalize(k); }`)
      .replace('#include <map_fragment>', `#include <map_fragment>
diffuseColor.rgb *= mix(vec3(1.0), tintC, texture2D(roughnessMap, vRoughnessMapUv).b); vec3 fn = fine(vRest); float worn = 0.0; if (vMat > 1 && vMat < 7) { float big = vn3(vRest * 11.0) * 0.6 + vn3(vRest * 29.0) * 0.4, rub = texture2D(roughnessMap, vRoughnessMapUv).r; worn = smoothstep(0.50, 0.74, big) * smoothstep(0.55, 0.95, rub); vec3 wide = fine(vRest * 0.21 + 0.37); diffuseColor.rgb *= (0.80 + 0.40 * big) * (1.0 + 0.9 * SHADE[vMat] * wide.g); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(dot(diffuseColor.rgb, vec3(0.3, 0.6, 0.1))) * 1.5 + 0.006, worn * (vMat == 6 ? 0.28 : 0.34)); }      // seen from across the room: faded patches, rubbed folds, uneven yarn
diffuseColor.rgb *= max(0.0, 1.0 + SHADE[vMat] * 2.0 * fn.g + (vMat == 1 ? 0.0 : SHADE[vMat] * 0.7 * fn.r));
float wet = smoothstep(0.55, 0.80, (diffuseColor.r - max(diffuseColor.g, diffuseColor.b)) / (diffuseColor.r + 0.004)) * smoothstep(0.012, 0.045, diffuseColor.r) * (1.0 - smoothstep(0.30, 0.45, diffuseColor.r));   // blood is the only dark, pure red on them`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
if (vMat > 0) roughnessFactor = clamp(mix(roughnessFactor, ROUGH[vMat], OWN[vMat]) + fn.b * MATT[vMat] * 2.0 + worn * 0.22, 0.12, 1.0); roughnessFactor = mix(roughnessFactor, 0.20 + 0.3 * abs(fn.r), wet * 0.85);`)
      .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>
if (vMat == 7) { metalnessFactor = 0.92; diffuseColor.rgb = diffuseColor.rgb * 1.5 + 0.06; }`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
normal = relief(-vViewPosition, normal, fn.r, BUMP[vMat] * (1.0 - 0.6 * wet));`);
  };
  m.customProgramCacheKey = () => 'people3'; return m;
}
function hairMaterial(c) { hairTex ??= sheet(HAIR, true); return new THREE.MeshStandardMaterial({ map: hairTex, color: c, alphaTest: 0.42, side: THREE.DoubleSide, roughness: 0.46, bumpMap: hairTex, bumpScale: 1.6 }); }

/** A fresh figure of a kind; geometry and textures are shared. */
export function figure(kind, tint) {
  const P = (cache[kind] ??= (() => { const [bin] = PEOPLE[kind]; const q = sheets(kind); return { ...decode(bin), ...q, mats: {} }; })());
  const { bones, hair } = P.head, at = Object.fromEntries(bones.map(([n, , p]) => [n, p])), objs = bones.map(([n]) => { const b = new THREE.Bone(); b.name = n; return b; }), idx = Object.fromEntries(bones.map(([n], i) => [n, i])), root = new THREE.Group(), map = {};
  bones.forEach(([n, parent, p], i) => { const q = parent ? at[parent] : [0, 0, 0], o = objs[i]; o.position.set(p[0] - q[0], p[1] - q[1], p[2] - q[2]); o.userData.rest = o.position.clone(); map[n] = o; (parent ? objs[idx[parent]] : root).add(o); });
  const mats = [(P.mats[tint ?? ''] ??= skinMaterial(P, tint)), (P.hair ??= hairMaterial(hair ?? '#2a2018'))], layers = {}, meshes = P.geos.map((g) => { const k = g.userData.tag, m = new THREE.SkinnedMesh(g, mats[k === 'hair' ? 1 : 0]); if (k && k !== 'hair') layers[k] = m; root.add(m); return m; });   // a layer is a part that can come off
  root.updateMatrixWorld(true); const sk = new THREE.Skeleton(objs); for (const m of meshes) { m.bind(sk); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; }
  return { root, mesh: meshes[0], layers, b: map, kind, meta: P.head };
}
