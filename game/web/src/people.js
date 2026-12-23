// Loads the baked figures from assets/people (written by tools/people) and puts them on a live skeleton.
import * as THREE from 'three';
import { PEOPLE, HAIR } from './cast.js';

const loader = new THREE.TextureLoader(), sheet = (url, srgb) => { const t = loader.load(url); t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; };
let hairTex; const cache = {}; export const built = (k) => !!cache[k];

const store = {}, sheets = (kind) => (store[kind] ??= (([, c, n, s]) => ({ c: sheet(c, true), n: sheet(n), s: sheet(s) }))(PEOPLE[kind]));
/** Decodes every picture at start-up: a figure that appears before its paint has arrived would be a black shape. */
export async function paint() {
  hairTex ??= sheet(HAIR, true); const all = [hairTex, ...Object.keys(PEOPLE).flatMap((k) => Object.values(sheets(k)))];
  await Promise.all(all.map(async (t) => { for (let i = 0; i < 400 && !(t.image?.complete && t.image.naturalWidth); i++) await new Promise((r) => setTimeout(r, 10)); await t.image?.decode?.().catch(() => 0); }));
}

function decode(bytes) {
  const buf = bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength), hl = new DataView(buf).getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, hl)));
  const geos = head.meshes.map(({ n, i, lo, hi, at, tag }, no) => {
    let o = 4 + hl + at; const take = (C, len) => { const a = new C(buf, o, len); o += Math.ceil(a.byteLength / 4) * 4; return a; };
    const p = take(Uint16Array, n * 3), uv = take(Uint16Array, n * 2), nor = take(Int8Array, n * 3), si = take(Uint8Array, n * 4), sw = take(Uint8Array, n * 4), idx = take(n < 65536 ? Uint16Array : Uint32Array, i), pos = new Float32Array(n * 3);
    for (let k = 0; k < p.length; k++) pos[k] = lo[k % 3] + (hi[k % 3] - lo[k % 3]) * p[k] / 65535;
    const g = new THREE.BufferGeometry(); g.userData.tag = tag ?? (no ? 'hair' : ''); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3, true)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2, true)); g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4, true)); g.setIndex(new THREE.BufferAttribute(idx, 1)); return g;
  });
  return { head, geos };
}

/** Painted surface; the blue channel of the surface sheet marks the cloth that `tint` may recolour. */
function skinMaterial(P, tint, live) {
  const m = new THREE.MeshStandardMaterial({ map: P.c, normalMap: P.n, roughnessMap: P.s, aoMap: P.s, roughness: 1, side: THREE.DoubleSide }), u = { tintC: { value: new THREE.Color(tint ?? '#ffffff') } };
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 tintC;')
      .replace('#include <map_fragment>', '#include <map_fragment>\ndiffuseColor.rgb *= mix(vec3(1.0), tintC, texture2D(roughnessMap, vRoughnessMapUv).b);');
  };
  m.customProgramCacheKey = () => 'people'; return m;
}
function hairMaterial(c) { hairTex ??= sheet(HAIR, true); return new THREE.MeshStandardMaterial({ map: hairTex, color: c, alphaTest: 0.42, side: THREE.DoubleSide, roughness: 0.72 }); }

/** A fresh figure of a kind; geometry and textures are shared. */
export function figure(kind, tint) {
  const P = (cache[kind] ??= (() => { const [bin] = PEOPLE[kind]; const q = sheets(kind); return { ...decode(bin), ...q, mats: {} }; })());
  const { bones, hair } = P.head, at = Object.fromEntries(bones.map(([n, , p]) => [n, p])), objs = bones.map(([n]) => { const b = new THREE.Bone(); b.name = n; return b; }), idx = Object.fromEntries(bones.map(([n], i) => [n, i])), root = new THREE.Group(), map = {};
  bones.forEach(([n, parent, p], i) => { const q = parent ? at[parent] : [0, 0, 0], o = objs[i]; o.position.set(p[0] - q[0], p[1] - q[1], p[2] - q[2]); o.userData.rest = o.position.clone(); map[n] = o; (parent ? objs[idx[parent]] : root).add(o); });
  const mats = [(P.mats[tint ?? ''] ??= skinMaterial(P, tint)), (P.hair ??= hairMaterial(hair ?? '#2a2018'))], layers = {}, meshes = P.geos.map((g) => { const k = g.userData.tag, m = new THREE.SkinnedMesh(g, mats[k === 'hair' ? 1 : 0]); if (k && k !== 'hair') layers[k] = m; root.add(m); return m; });   // a layer is a part that can come off
  root.updateMatrixWorld(true); const sk = new THREE.Skeleton(objs); for (const m of meshes) { m.bind(sk); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; }
  return { root, mesh: meshes[0], layers, b: map, kind, meta: P.head };
}
