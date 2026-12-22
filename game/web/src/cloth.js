// Ages the generated bodies: folds and weave on cloth, veins and mottling on skin, strands in hair, torn holes, dirt, blood.
// Everything is driven by the rest-pose position, so it stays put while the body moves.
import * as THREE from 'three';

const NOISE = `
varying vec3 vRest, vStuff; uniform float blood, dead; uniform vec3 fleshCol;
float h31(vec3 p){ p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
float vn(vec3 p){ vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(mix(h31(i), h31(i + vec3(1,0,0)), f.x), mix(h31(i + vec3(0,1,0)), h31(i + vec3(1,1,0)), f.x), f.y), mix(mix(h31(i + vec3(0,0,1)), h31(i + vec3(1,0,1)), f.x), mix(h31(i + vec3(0,1,1)), h31(i + 1.0), f.x), f.y), f.z); }
const mat3 R = mat3(0.00, 0.80, 0.60, -0.80, 0.36, -0.48, -0.60, -0.48, 0.64);                    // turned between octaves so the lattice never shows
float fbm(vec3 p){ p = R * p; float a = vn(p) * 0.5; p = R * p * 2.1 + 7.0; a += vn(p) * 0.28; p = R * p * 2.05 + 3.0; a += vn(p) * 0.15; p = R * p * 2.1; return a + vn(p) * 0.07; }
float ridge(vec3 p){ return 1.0 - abs(vn(R * p) * 1.2 + vn(R * (R * p) * 2.0 + 9.0) * 0.8 - 1.0); }
struct Worn { vec3 col; float rough, h; };
Worn worn(vec3 base){
  Worn w; vec3 p = vRest + 20.0; float skin = smoothstep(0.35, 0.65, vStuff.x), hair = smoothstep(0.35, 0.65, vStuff.y), hide = smoothstep(0.35, 0.65, vStuff.z), cloth = clamp(1.0 - skin - hair - hide, 0.0, 1.0);
  float big = fbm(p * 5.0), mid = fbm(p * 17.0);
  // cloth: long soft folds that gather, a visible weave, threadbare patches
  vec3 q = p + 0.035 * vec3(vn(p * 9.0), vn(p * 7.0 + 4.0), vn(p * 9.0 + 8.0));
  float fold = pow(ridge(q * vec3(19.0, 6.5, 19.0)), 2.0) * 0.6 + pow(ridge(q * vec3(11.0, 23.0, 11.0) + 5.0), 3.0) * 0.4;
  float px = length(fwidth(vRest)), weave = (sin(p.y * 1500.0) * sin((p.x + p.z) * 1500.0)) * smoothstep(0.0022, 0.0006, px);
  vec3 cc = base * (0.52 + 0.62 * fold) * (0.80 + 0.40 * mid) * (1.0 + 0.10 * weave); cc = mix(cc, vec3(dot(cc, vec3(0.33))) * vec3(1.05, 0.98, 0.84), 0.30 + 0.25 * dead * big);
  float grime = smoothstep(0.42, 0.72, fbm(p * 4.0 + 11.0)) * (0.35 + 0.40 * dead); cc = mix(cc, vec3(0.050, 0.038, 0.024), grime);
  // torn holes with a dark, frayed edge
  float tear = fbm(p * vec3(8.0, 5.5, 8.0) + 31.0) + 0.10 * vn(p * 60.0), open = dead * smoothstep(0.675, 0.687, tear), edge = dead * smoothstep(0.635, 0.675, tear) * (1.0 - open);
  cc = mix(cc * (1.0 - 0.65 * edge), fleshCol * (0.45 + 0.4 * mid), open);
  // skin: uneven colour, veins under the surface, sunken shadows on the dead
  float vein = smoothstep(0.90, 0.985, ridge(q * 13.0)) * smoothstep(0.40, 0.60, big);
  vec3 sc = base * (0.80 + 0.40 * mid); sc = mix(sc, sc * vec3(1.18, 0.86, 0.80), (1.0 - dead) * smoothstep(0.45, 0.7, big) * 0.5);
  sc = mix(sc, vec3(0.105, 0.075, 0.095), dead * smoothstep(0.46, 0.70, fbm(p * 7.0 + 3.0)) * 0.62); sc = mix(sc, vec3(0.045, 0.030, 0.060), dead * vein * 0.65); sc = mix(sc, vec3(0.085, 0.050, 0.022), dead * smoothstep(0.55, 0.75, fbm(p * 12.0 + 40.0)) * 0.6);
  float strand = vn(p * vec3(230.0, 16.0, 230.0)) * 0.6 + vn(p * vec3(90.0, 9.0, 90.0)) * 0.4; vec3 hc = base * (0.35 + 1.5 * strand * strand);
  vec3 lc = base * (0.65 + 0.7 * mid); lc = mix(lc, lc + 0.035, smoothstep(0.60, 0.78, fbm(p * 30.0))); lc = mix(lc, vec3(0.055, 0.044, 0.030), grime * 0.7);
  w.col = cc * cloth + sc * skin + hc * hair + lc * hide; w.rough = 0.93 * cloth + mix(0.52, 0.60, dead) * skin + 0.46 * hair + (0.48 + 0.3 * grime) * hide;
  w.h = (fold * 0.0085 + weave * 0.00012 - open * 0.004) * cloth + (mid * 0.0030 + vein * 0.0012) * skin * (0.35 + 0.65 * dead) + strand * 0.0030 * hair + (mid * 0.0022 + fbm(p * 60.0) * 0.0006) * hide;
  // blood: ran down from the mouth and chest, dark where it dried, wet in the middle
  float run = vn(vec3(p.x * 34.0, p.y * 2.6, p.z * 34.0)), b = fbm(p * vec3(7.0, 4.0, 7.0) + 50.0) + 0.24 * (run - 0.5) + 0.16 * vn(p * 48.0) - 0.08 + smoothstep(-0.02, 0.10, vRest.z) * 0.10 * smoothstep(0.7, 1.3, vRest.y);
  float cut = 0.86 - 0.46 * blood, wetb = step(0.001, blood) * smoothstep(cut, cut + 0.035, b); w.col = mix(w.col, mix(vec3(0.055, 0.009, 0.006), vec3(0.115, 0.006, 0.004), smoothstep(cut + 0.05, cut + 0.16, b)), wetb * 0.93); w.rough = mix(w.rough, mix(0.62, 0.24, smoothstep(cut + 0.05, cut + 0.15, b)), wetb); w.h += wetb * 0.0006;
  return w; }
vec3 bumped(vec3 pos, vec3 n, float h){ vec3 sx = dFdx(pos), sy = dFdy(pos), r1 = cross(sy, n), r2 = cross(n, sx); float det = dot(sx, r1); vec3 g = sign(det) * (dFdx(h) * r1 + dFdy(h) * r2); return normalize(abs(det) * n - g); }
`;

export function wornMaterial({ blood = 0, dead = 1, skin = '#807a68' }) {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8 });
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, { blood: { value: blood }, dead: { value: dead }, fleshCol: { value: new THREE.Color(skin) } });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 stuff; varying vec3 vRest, vStuff;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRest = position; vStuff = stuff;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + NOISE).replace('#include <color_fragment>', '#include <color_fragment>\nWorn W = worn(diffuseColor.rgb); diffuseColor.rgb = W.col;')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = W.rough;').replace('#include <normal_fragment_maps>', 'normal = bumped(-vViewPosition, normal, W.h);');
  };
  m.customProgramCacheKey = () => 'worn'; return m;
}
