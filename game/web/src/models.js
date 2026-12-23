// Character definitions (player and every enemy type), weapons and item meshes.
import * as THREE from 'three';
import { figure, built, paint } from './people.js';
export { built, paint };

/** Everything that walks, in the order the loading bar warms them up. */
export const CHARACTER_KINDS = ['player', 'shambler', 'worker', 'runner', 'bloater', 'crawler', 'cop', 'nurse', 'patient', 'matron', 'leech', 'brute', 'knocker', 'dog'];
const GLOW = { brute: '#ff2a10', runner: '#d02010', dog: '#e07a18', knocker: '#ff2a10', leech: '#c8c030' };

/** A figure from the workshop (tools/people), plus the parts that shine by themselves. */
export function character(kind, tint) {
  const c = figure(kind, tint), { eyes = [], eye = 0.012 } = c.meta;
  if (GLOW[kind]) for (const [x, y, z] of eyes) { const e = new THREE.Mesh(new THREE.SphereGeometry(eye * 0.55, 10, 8), new THREE.MeshStandardMaterial({ color: '#1a0804', emissive: GLOW[kind], emissiveIntensity: 1.1, roughness: 0.2 })); e.position.set(x + (kind === 'dog' ? Math.sign(x) * eye * 0.35 : 0), y, z + eye * 0.5); c.b.head.add(e); }
  if (kind !== 'dog') { const k = eye / 0.0121, m = new THREE.Mesh(new THREE.SphereGeometry(1, 12, 10), M('#160405', 0.7)); m.scale.set(0.034 * k, 0.034 * k, 0.026 * k); m.position.set(0, 0.026 * k, 0.026 * k); c.b.head.add(m); }     // the back of the throat
  if (kind === 'knocker') coreOf(c);
  return c;
}
/** The exposed heart in the last one's chest: its weak spot, animated by enemies.js. */
function coreOf(c) {
  const g2 = new THREE.IcosahedronGeometry(0.085, 5), P = g2.attributes.position, C2 = []; for (let i = 0; i < P.count; i++) { const [x, y, z] = [P.getX(i), P.getY(i), P.getZ(i)], n = Math.sin(x * 70 + Math.sin(y * 55) * 2) * Math.sin(y * 62 + z * 40), v = Math.max(0, 1 - Math.abs(n) * 5); P.setXYZ(i, x * (1 + n * 0.07 + v * 0.05), y * (1.2 + n * 0.07), z * (0.72 + n * 0.05)); C2.push(0.55 - v * 0.42, 0.10 - v * 0.08, 0.03 - v * 0.02); }
  g2.setAttribute('color', new THREE.Float32BufferAttribute(C2, 3)); g2.computeVertexNormals(); const m2 = new THREE.MeshStandardMaterial({ vertexColors: true, emissive: '#ff4a10', emissiveIntensity: 0.35, roughness: 0.18 }); m2.onBeforeCompile = (q) => { q.fragmentShader = q.fragmentShader.replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance *= vColor.rgb * vColor.rgb * 5.0;'); };
  const o = new THREE.Mesh(g2, m2); o.position.set(0.03, 0.10, 0.225); c.b.chest.add(o); c.core = o;
}

// ---------------------------------------------------------------- hard-surface models
const mats = {};
export const M = (c, rough = 0.5, metal = 0, emissive) => (mats[[c, rough, metal, emissive]] ??= new THREE.MeshStandardMaterial({ color: c, roughness: rough, metalness: metal, ...(emissive ? { emissive, emissiveIntensity: 1 } : {}) }));
export function part(g, geo, mat, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.castShadow = m.receiveShadow = true; g.add(m); return m;
}
export const B = (x, y, z) => new THREE.BoxGeometry(x, y, z);
export const C = (r, h, r2 = r, n = 16) => new THREE.CylinderGeometry(r2, r, h, n);
const gun = () => M('#1b1d20', 0.35, 0.8), grip = () => M('#2a1a10', 0.6), steel = () => M('#9aa0a4', 0.28, 0.9);
const H90 = Math.PI / 2;

/** A side profile given as [z, y] points, cut from a plate `w` thick with its edges broken. */
export function plate(g, pts, w, mat, bevel = 0.0018, x = 0, holes = []) {
  const sh = new THREE.Shape(pts.map(([z, y]) => new THREE.Vector2(z, y))); for (const h of holes) sh.holes.push(new THREE.Path(h.map(([z, y]) => new THREE.Vector2(z, y))));
  const b = Math.min(bevel, w * 0.45), q = new THREE.ExtrudeGeometry(sh, { depth: w - 2 * b, bevelThickness: b, bevelSize: b, bevelOffset: -b, bevelSegments: 2, curveSegments: 4 }); q.translate(0, 0, -(w - 2 * b) / 2); q.rotateY(-H90);
  return part(g, q, mat, x);
}
const round = (z0, y0, z1, y1, r, n = 4) => { const o = []; for (const [cz, cy, a] of [[z1 - r, y1 - r, 0], [z0 + r, y1 - r, 1], [z0 + r, y0 + r, 2], [z1 - r, y0 + r, 3]]) for (let i = 0; i <= n; i++) { const t = (a + i / n) * H90; o.push([cz + Math.cos(t) * r, cy + Math.sin(t) * r]); } return o; };
const guard = (g, z, y, r, mat, w = 0.008) => { const t = new THREE.TorusGeometry(r, 0.0026, 6, 20, Math.PI * 1.15); t.rotateZ(Math.PI * 0.95); t.rotateY(-H90); const m = part(g, t, mat, 0, y, z); m.scale.set(w / 0.0052, 0.92, 1.12); const k = new THREE.TorusGeometry(0.011, 0.0022, 6, 8, 1.5); k.rotateZ(2.5); k.rotateY(-H90); part(g, k, steel(), 0, y - 0.001, z + 0.002); };
const black = () => M('#17191c', 0.42, 0.75), worn = () => M('#2b2e32', 0.34, 0.85), rubber = () => M('#141312', 0.85), walnut = () => M('#4a2814', 0.48);

/** Weapons point along +Z with the grip at the origin. */
export const WEAPON_MODELS = {
  knife(g) {
    plate(g, [[0.062, 0.017], [0.150, 0.018], [0.196, 0.013], [0.238, -0.003], [0.246, -0.010], [0.222, -0.015], [0.170, -0.017], [0.084, -0.014], [0.078, -0.010], [0.062, -0.010]], 0.0046, M('#8d9296', 0.30, 0.95), 0.0016);
    plate(g, [[0.080, 0.0125], [0.182, 0.0120], [0.206, 0.007], [0.086, 0.008]], 0.0052, M('#3c4043', 0.5, 0.8), 0.0004); for (let i = 0; i < 7; i++) part(g, B(0.0049, 0.0040, 0.0035), M('#55595c', 0.4, 0.8), 0, 0.0165, 0.090 + i * 0.0068, 0.6);
    plate(g, round(0.052, -0.026, 0.062, 0.027, 0.004), 0.026, black(), 0.002); const h = new THREE.CapsuleGeometry(0.0135, 0.088, 5, 14); h.rotateX(H90); h.scale(0.82, 1.12, 1); part(g, h, rubber(), 0, 0, 0); for (let i = 0; i < 6; i++) { const t = new THREE.TorusGeometry(0.0138, 0.0016, 5, 16); t.scale(0.84, 1.13, 1); part(g, t, M('#0d0c0c', 0.9), 0, 0, -0.036 + i * 0.0145); } part(g, C(0.0125, 0.010), black(), 0, 0, -0.060, H90);
  },
  handgun(g) {
    plate(g, [[-0.040, 0.014], [-0.040, 0.040], [-0.034, 0.047], [0.146, 0.047], [0.150, 0.042], [0.150, 0.018], [0.146, 0.014]], 0.0265, black(), 0.0028);
    plate(g, [[-0.030, 0.014], [0.140, 0.014], [0.140, 0.002], [0.134, -0.001], [0.066, -0.002], [0.030, -0.004], [0.020, -0.012], [0.013, -0.040], [0.010, -0.082], [-0.036, -0.088], [-0.034, -0.060], [-0.026, -0.030], [-0.024, -0.010], [-0.044, 0.002], [-0.046, 0.008]], 0.0225, worn(), 0.0025);
    for (const m of [1, -1]) { plate(g, [[-0.021, -0.012], [0.015, -0.014], [0.008, -0.040], [0.005, -0.076], [-0.031, -0.080], [-0.029, -0.056], [-0.022, -0.030]], 0.0055, rubber(), 0.0016, m * 0.0120); for (let i = 0; i < 7; i++) part(g, B(0.0008, 0.0010, 0.032), M('#26231f', 0.9), m * 0.0150, -0.022 - i * 0.0078, -0.006 - i * 0.0022, 0.05); for (let i = 0; i < 6; i++) part(g, B(0.0010, 0.022, 0.0019), M('#0a0b0c', 0.6, 0.5), m * 0.0131, 0.030, -0.032 + i * 0.0045, 0.12); part(g, C(0.0030, 0.0290), steel(), 0, 0.006, 0.048, 0, 0, H90); }
    part(g, B(0.0015, 0.013, 0.034), steel(), -0.0130, 0.036, 0.052); part(g, B(0.0060, 0.0050, 0.020), black(), 0.0135, 0.010, -0.002); guard(g, 0.044, -0.003, 0.019, worn()); plate(g, [[-0.045, 0.014], [-0.040, 0.030], [-0.050, 0.036], [-0.054, 0.030], [-0.049, 0.024]], 0.008, worn(), 0.001);
    part(g, C(0.0066, 0.004), steel(), 0, 0.034, 0.151, H90); part(g, C(0.0046, 0.0052), M('#000', 1), 0, 0.034, 0.1512, H90); part(g, B(0.0040, 0.0060, 0.0100), black(), 0, 0.050, 0.140); part(g, B(0.0170, 0.0060, 0.0085), black(), 0, 0.050, -0.030); part(g, B(0.0038, 0.0062, 0.0092), M('#000', 1), 0, 0.0515, -0.0302); part(g, B(0.0245, 0.0060, 0.044), black(), 0, -0.089, -0.013, 0.12); g.userData.muzzle = [0, 0.034, 0.16];
  },
  shotgun(g) {
    plate(g, [[-0.040, 0.034], [-0.040, -0.006], [-0.062, -0.030], [-0.110, -0.046], [-0.262, -0.092], [-0.272, -0.086], [-0.260, 0.022], [-0.252, 0.026], [-0.110, 0.010], [-0.070, 0.016]], 0.036, walnut(), 0.009); plate(g, [[-0.260, 0.022], [-0.272, -0.088], [-0.286, -0.087], [-0.276, 0.022]], 0.037, rubber(), 0.004);
    plate(g, [[-0.045, 0.034], [-0.034, 0.041], [0.140, 0.041], [0.146, 0.036], [0.146, -0.014], [0.020, -0.018], [-0.044, -0.010]], 0.036, worn(), 0.0035); part(g, B(0.0015, 0.018, 0.066), M('#0c0d0e', 0.6, 0.4), -0.0182, 0.020, 0.075); part(g, B(0.012, 0.007, 0.010), steel(), -0.022, 0.020, 0.088); guard(g, 0.028, -0.016, 0.024, worn(), 0.011);
    part(g, C(0.0118, 0.60, 0.0112, 20), black(), 0, 0.028, 0.462, H90); part(g, C(0.0115, 0.44, 0.0115, 18), black(), 0, 0.000, 0.382, H90); part(g, C(0.0135, 0.022, 0.0125, 18), worn(), 0, 0.000, 0.608, H90); part(g, B(0.010, 0.036, 0.012), worn(), 0, 0.014, 0.585); part(g, C(0.0092, 0.004), M('#000', 1), 0, 0.028, 0.7625, H90); part(g, new THREE.SphereGeometry(0.0028, 10, 8), M('#b9a25a', 0.3, 0.9), 0, 0.0415, 0.752);
    const pump = new THREE.Group(); pump.position.z = 0.285; g.add(pump); const p = part(pump, C(0.0215, 0.150, 0.0215, 20), walnut(), 0, 0, 0, H90); p.scale.set(1, 1, 1.08); for (let i = 0; i < 8; i++) { const t = new THREE.TorusGeometry(0.0214, 0.0016, 5, 20); t.scale(1, 1.08, 1); part(pump, t, M('#331a0c', 0.6), 0, 0, -0.056 + i * 0.016); }
    g.userData.muzzle = [0, 0.028, 0.78]; g.userData.pump = pump; g.userData.stroke = 0.07;
  },
  magnum(g) {
    plate(g, [[-0.022, 0.010], [-0.030, 0.022], [-0.026, 0.044], [-0.016, 0.050], [0.082, 0.050], [0.086, 0.046], [0.086, 0.002], [0.052, -0.004], [0.020, -0.006], [0.006, -0.016], [-0.014, -0.016]], 0.021, steel(), 0.0026, 0, [round(0.012, 0.006, 0.060, 0.042, 0.003)]);
    const cy = part(g, C(0.0205, 0.046, 0.0205, 24), steel(), 0, 0.023, 0.036, H90); for (let i = 0; i < 6; i++) { const a = (i + 0.5) * Math.PI / 3; part(g, C(0.0052, 0.032, 0.0052, 8), M('#4c5053', 0.45, 0.9), Math.sin(a) * 0.0212, 0.023 + Math.cos(a) * 0.0212, 0.044, H90); } cy.castShadow = true;
    part(g, C(0.0098, 0.180, 0.0098, 20), steel(), 0, 0.036, 0.174, H90); plate(g, [[0.084, 0.030], [0.264, 0.030], [0.264, 0.016], [0.256, 0.010], [0.090, 0.006]], 0.0145, steel(), 0.003); plate(g, [[0.080, 0.046], [0.080, 0.054], [0.262, 0.054], [0.264, 0.046]], 0.0085, steel(), 0.001, 0, [0, 1, 2, 3].map((i) => round(0.104 + i * 0.038, 0.0468, 0.128 + i * 0.038, 0.0512, 0.0015)));
    part(g, C(0.0062, 0.003), M('#000', 1), 0, 0.036, 0.2645, H90); plate(g, [[0.236, 0.053], [0.254, 0.063], [0.258, 0.062], [0.258, 0.053]], 0.0036, M('#a02812', 0.5), 0.0004); part(g, B(0.014, 0.007, 0.008), black(), 0, 0.053, -0.012);
    plate(g, [[-0.026, 0.024], [-0.044, 0.038], [-0.050, 0.034], [-0.040, 0.022], [-0.030, 0.010]], 0.0075, worn(), 0.001); guard(g, 0.034, -0.005, 0.020, steel());
    plate(g, [[-0.030, 0.014], [-0.014, 0.006], [0.006, -0.012], [0.006, -0.030], [0.000, -0.050], [0.004, -0.078], [0.006, -0.098], [-0.040, -0.106], [-0.046, -0.088], [-0.036, -0.050], [-0.028, -0.018], [-0.036, 0.004]], 0.031, walnut(), 0.008); for (const m of [1, -1]) part(g, C(0.0040, 0.0325), steel(), 0, -0.045, -0.016, 0, 0, H90);
    g.userData.muzzle = [0, 0.036, 0.28];
  },
  /** The squad's short gun: a pressed box with the magazine ahead of the grip and a wire stock folded out. */
  smg(g) {
    plate(g, [[-0.062, 0.016], [-0.062, 0.050], [-0.054, 0.060], [0.166, 0.060], [0.172, 0.054], [0.172, 0.006], [0.112, 0.002], [0.108, -0.034], [0.066, -0.034], [0.062, 0.000], [0.020, -0.004], [-0.040, 0.002]], 0.032, worn(), 0.0035);
    plate(g, [[-0.026, 0.004], [0.020, 0.002], [0.013, -0.040], [0.008, -0.086], [-0.038, -0.092], [-0.034, -0.050]], 0.027, rubber(), 0.006); guard(g, 0.042, -0.007, 0.019, worn());
    plate(g, [[0.070, -0.020], [0.104, -0.020], [0.112, -0.150], [0.076, -0.154]], 0.021, black(), 0.003); part(g, B(0.0235, 0.006, 0.042), black(), 0, -0.155, 0.094, 0.10);                                                                        // the magazine and its floor plate
    plate(g, round(0.170, 0.004, 0.300, 0.056, 0.010), 0.036, rubber(), 0.005); for (let i = 0; i < 6; i++) for (const m of [1, -1]) part(g, B(0.0012, 0.026, 0.006), M('#08090a', 0.9), m * 0.0182, 0.032, 0.188 + i * 0.019);
    part(g, C(0.0085, 0.110, 0.0085, 16), black(), 0, 0.036, 0.350, H90); part(g, C(0.0125, 0.040, 0.0125, 16), worn(), 0, 0.036, 0.400, H90); part(g, C(0.0055, 0.004), M('#000', 1), 0, 0.036, 0.4215, H90);
    for (const m of [1, -1]) { const r = part(g, C(0.0045, 0.176, 0.0045, 10), steel(), m * 0.0125, 0.038, -0.150, H90); r.castShadow = true; part(g, C(0.0045, 0.070, 0.0045, 10), steel(), m * 0.0125, 0.004, -0.236); } plate(g, round(-0.262, -0.050, -0.240, 0.052, 0.006), 0.036, rubber(), 0.004);
    part(g, B(0.0016, 0.014, 0.052), M('#0c0d0e', 0.6, 0.4), -0.0165, 0.042, 0.060); part(g, B(0.016, 0.006, 0.008), steel(), -0.020, 0.048, 0.120); part(g, B(0.0050, 0.016, 0.0050), black(), 0, 0.067, 0.285); plate(g, round(-0.040, 0.058, -0.022, 0.076, 0.003), 0.020, black(), 0.002); part(g, B(0.0050, 0.008, 0.022), M('#000', 1), 0, 0.074, -0.031);
    g.userData.muzzle = [0, 0.036, 0.43];
  },
  /** A diver's gun: rubber bands, an open track, one steel shaft. */
  spear(g) {
    const teal = M('#1f4a4c', 0.45, 0.35), band = M('#8a5a20', 0.75), shaft = M('#b8bec0', 0.22, 0.95);
    part(g, C(0.0150, 0.640, 0.0150, 18), teal, 0, 0.022, 0.290, H90); part(g, B(0.010, 0.006, 0.600), black(), 0, 0.038, 0.290); plate(g, round(0.596, 0.000, 0.640, 0.056, 0.012), 0.050, rubber(), 0.006);
    plate(g, [[-0.050, 0.046], [0.076, 0.042], [0.076, 0.004], [0.022, 0.000], [0.014, -0.040], [0.010, -0.086], [-0.036, -0.092], [-0.032, -0.050], [-0.028, -0.006], [-0.050, 0.006]], 0.030, rubber(), 0.006); guard(g, 0.042, -0.005, 0.020, black());
    part(g, C(0.0110, 0.170, 0.0110, 14), teal, 0, 0.022, -0.140, H90); plate(g, [[-0.222, 0.050], [-0.222, -0.046], [-0.245, -0.050], [-0.245, 0.052]], 0.034, rubber(), 0.006);
    for (const m of [1, -1]) for (const y of [0.030, 0.014]) { const q = part(g, C(0.0050, 0.400, 0.0050, 8), band, m * 0.0215, y + 0.006, 0.400, H90, 0, 0); q.rotation.z = m * 0.02; } part(g, B(0.050, 0.006, 0.006), steel(), 0, 0.044, 0.200); part(g, C(0.0230, 0.030), black(), 0, 0.000, 0.470, 0, 0, H90);
    const s = new THREE.Group(); g.add(s); part(s, C(0.0040, 0.760, 0.0040, 10), shaft, 0, 0.0455, 0.400, H90); part(s, new THREE.ConeGeometry(0.0075, 0.040, 8), shaft, 0, 0.0455, 0.800, H90); for (const m of [1, -1]) part(s, B(0.0020, 0.004, 0.050), shaft, m * 0.0075, 0.0455, 0.752, 0, m * -0.22); g.userData.load = s;
    g.userData.muzzle = [0, 0.0455, 0.80];
  },
};
const label = (text, bg, fg = '#e8e0cc', w = 128, h = 64) => {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d');
  x.fillStyle = bg; x.fillRect(0, 0, w, h); x.fillStyle = fg; x.font = `bold ${h * 0.34}px sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle';
  text.split('\n').forEach((t, i, a) => x.fillText(t, w / 2, h * (0.5 + (i - (a.length - 1) / 2) * 0.4)));
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshStandardMaterial({ map: t, roughness: 0.7 });
};
const herb = (cols) => (g) => {
  cols.forEach((c, i) => {
    const o = new THREE.Group(); o.position.x = (i - (cols.length - 1) / 2) * 0.10; g.add(o);
    part(o, C(0.038, 0.06, 0.05), M('#7a4326', 0.9), 0, 0.03, 0); part(o, C(0.045, 0.005, 0.045), M('#1c120a', 1), 0, 0.058, 0);
    const leaf = new THREE.SphereGeometry(0.03, 8, 6); leaf.scale(0.55, 0.12, 1.5);
    for (let k = 0; k < 11; k++) { const a = k * 2.4, r = 0.02 + (k % 3) * 0.012; part(o, leaf, M(c, 0.7), Math.sin(a) * r, 0.085 + k * 0.007, Math.cos(a) * r, -0.5 - (k % 3) * 0.2, a, 0, 0); }
  });
};
const ammo = (text, bg, bullet) => (g) => { part(g, B(0.11, 0.06, 0.07), label(text, bg), 0, 0.03, 0); for (let i = 0; i < 3; i++) part(g, C(0.008, 0.035), bullet, -0.03 + i * 0.03, 0.0175, 0.055); };
const key = (c, tag) => (g) => { const m = M(c, 0.35, 0.9); part(g, new THREE.TorusGeometry(0.022, 0.006, 8, 20), m, 0, 0.012, -0.045, H90); part(g, B(0.009, 0.006, 0.075), m, 0, 0.012, 0.012); part(g, B(0.022, 0.006, 0.008), m, 0.012, 0.012, 0.035); part(g, B(0.018, 0.006, 0.008), m, 0.010, 0.012, 0.02); part(g, B(0.05, 0.004, 0.028), label(tag, '#7a2018'), 0.03, 0.008, -0.075, 0, 0.5); };
export const ITEM_MODELS = {
  ...WEAPON_MODELS,
  ammo9: ammo('9mm', '#24466a', M('#b98a3a', 0.3, 0.9)), shells: ammo('12 GA', '#7a1c18', M('#a32018', 0.5)), ammo44: ammo('.44 MAG', '#222', M('#c9a050', 0.3, 0.9)),
  herbG: herb(['#3f8a35']), herbR: herb(['#a02a1e']), herbB: herb(['#2f5fa8']), herbGG: herb(['#3f8a35', '#3f8a35']), herbGR: herb(['#3f8a35', '#a02a1e']), herbGB: herb(['#3f8a35', '#2f5fa8']), herbGRB: herb(['#3f8a35', '#a02a1e', '#2f5fa8']),
  spray(g) { part(g, C(0.028, 0.15), M('#d8d8d4', 0.35, 0.3), 0, 0.075, 0); part(g, C(0.0285, 0.05), label('急救', '#a01c1c'), 0, 0.075, 0); part(g, C(0.022, 0.025, 0.014), M('#ddd'), 0, 0.162, 0); part(g, C(0.009, 0.02), M('#a01c1c'), 0, 0.183, 0); },
  ribbon(g) { for (const x of [-0.035, 0.035]) { part(g, C(0.03, 0.014), M('#222', 0.4, 0.6), x, 0.012, 0); part(g, C(0.022, 0.017), M('#090909'), x, 0.012, 0); } part(g, B(0.07, 0.012, 0.004), M('#0b0b0b'), 0, 0.012, 0.027); },
  storageKey: key('#b08d3c', '仓库'), dinerKey: key('#9a9a9a', '餐馆'),
  fuse(g) { part(g, C(0.018, 0.09), M('#cfc6a0', 0.3), 0, 0.02, 0, 0, 0, H90); for (const x of [-0.045, 0.045]) part(g, C(0.02, 0.022), M('#b5762c', 0.3, 0.9), x, 0.02, 0, 0, 0, H90); },
  boltCutter(g) { for (const s of [-1, 1]) { part(g, C(0.009, 0.36), M('#7a1c14', 0.4, 0.3), -0.08, 0.02, s * 0.03, H90, 0, H90 + s * 0.08); part(g, C(0.014, 0.12), M('#111'), -0.22, 0.02, s * 0.045, H90, 0, H90 + s * 0.08); part(g, B(0.10, 0.018, 0.022), M('#8a8a88', 0.3, 0.9), 0.14, 0.02, s * 0.013, 0, s * 0.15, 0); } },
  staffCard(g) { part(g, B(0.086, 0.003, 0.054), M('#ced0c6', 0.4), 0, 0.004, 0); part(g, B(0.086, 0.001, 0.012), M('#1c4a34', 0.4), 0, 0.006, -0.021); part(g, B(0.022, 0.001, 0.028), M('#5a5e5a', 0.4), -0.026, 0.006, 0.006); },
  radio(g) { part(g, B(0.065, 0.15, 0.035), M('#1d2320', 0.6), 0, 0.075, 0); part(g, C(0.006, 0.12), M('#111'), 0.022, 0.21, 0); part(g, B(0.045, 0.03, 0.004), M('#335', 0.2, 0, '#2a6b45'), 0, 0.115, 0.018); for (let i = 0; i < 5; i++) part(g, B(0.042, 0.004, 0.003), M('#000'), 0, 0.04 + i * 0.01, 0.018); },
  carKey: key('#8f979c', '17'), key203: key('#b08d3c', '203'), serviceKey: key('#5c5f66', '员工'), key301: key('#b08d3c', '301'), chiefKey: key('#c2c6c8', '局长'), recordsKey: key('#c2c6c8', '病案'), pumpKey: key('#6f6a5c', '泵房'),
  crank(g) { const m = M('#8a8a88', 0.3, 0.9); part(g, C(0.022, 0.04, 0.022, 6), m, -0.09, 0.02, 0); part(g, B(0.19, 0.010, 0.022), M('#3a3d42', 0.4, 0.8), 0, 0.016, 0); part(g, C(0.013, 0.085), M('#8a1c14', 0.4), 0.09, 0.06, 0); },
  valveWheel(g) { const m = M('#c79a22', 0.45, 0.35); part(g, new THREE.TorusGeometry(0.15, 0.016, 10, 36), m, 0, 0.018, 0, H90); for (let i = 0; i < 3; i++) part(g, B(0.29, 0.014, 0.018), m, 0, 0.018, 0, 0, i * 1.0472); part(g, C(0.034, 0.045), m, 0, 0.022, 0); },
  parkKey: key('#6f7a5c', '公园'), theatreKey: key('#c2c6c8', '手术室'),
  serum(g) { part(g, C(0.016, 0.10), M('#cfd8d4', 0.12, 0.1), 0, 0.02, 0, 0, 0, H90); part(g, C(0.0125, 0.07), M('#e9e2c4', 0.2, 0, '#4a4630'), -0.005, 0.021, 0, 0, 0, H90); part(g, C(0.019, 0.012), M('#9aa0a4', 0.28, 0.9), -0.055, 0.02, 0, 0, 0, H90); part(g, C(0.004, 0.05), M('#9aa0a4', 0.28, 0.9), -0.082, 0.02, 0, 0, 0, H90); part(g, C(0.014, 0.006), M('#9aa0a4', 0.28, 0.9), -0.107, 0.02, 0, 0, 0, H90); part(g, C(0.0012, 0.05), M('#c0c4c8', 0.2, 1), 0.076, 0.02, 0, 0, 0, H90); part(g, B(0.05, 0.001, 0.016), label('04', '#e6e0cc', '#7a1a12'), 0, 0.0365, 0); },
  file(g) { part(g, B(0.15, 0.004, 0.21), M('#cdbf98', 0.9), 0, 0.004, 0); for (let i = 0; i < 9; i++) part(g, B(0.10 - (i % 3) * 0.02, 0.001, 0.004), M('#3a342a'), -(i % 3) * 0.01, 0.0068, -0.075 + i * 0.018); },
};
/** Things that go off when shot: the theatre's oxygen, the pier's gas bottles. */
export const PROP_MODELS = {
  oxygen(g) { const m = M('#2f5a44', 0.42, 0.35), w = M('#c9c6b6', 0.5, 0.2); part(g, C(0.112, 1.10, 0.112, 24), m, 0, 0.55, 0); const dome = new THREE.SphereGeometry(0.112, 24, 10, 0, 6.2832, 0, H90); part(g, dome, w, 0, 1.10, 0); part(g, C(0.026, 0.09), M('#8a7a4a', 0.35, 0.9), 0, 1.25, 0); part(g, C(0.042, 0.018), M('#3a3a38', 0.4, 0.8), 0, 1.30, 0); part(g, C(0.1135, 0.10, 0.1135, 24), label('O₂', '#c9c6b6', '#23352c', 256, 64), 0, 0.82, 0); part(g, C(0.118, 0.03, 0.118, 24), M('#3a3a38', 0.6, 0.6), 0, 0.015, 0); },
  gas(g) { const m = M('#8a2218', 0.45, 0.3), d = M('#26221e', 0.6, 0.6); part(g, C(0.17, 0.42, 0.17, 24), m, 0, 0.31, 0); const dome = new THREE.SphereGeometry(0.17, 24, 10, 0, 6.2832, 0, H90); dome.scale(1, 0.55, 1); part(g, dome, m, 0, 0.52, 0); part(g, C(0.13, 0.10, 0.17, 24), d, 0, 0.05, 0); part(g, C(0.11, 0.10, 0.11, 20), d, 0, 0.665, 0).material.side = 2; part(g, C(0.02, 0.08), M('#8a7a4a', 0.35, 0.9), 0, 0.64, 0); part(g, C(0.1715, 0.09, 0.1715, 24), label('易燃', '#d9c9a0', '#7a1a12', 256, 64), 0, 0.33, 0); },
};
/** A steamer trunk with somebody's typewriter on the lid: the only furniture that is not painted into a plate. */
export function trunkModel() {
  const g = new THREE.Group(), L = M('#33251a', 0.62, 0.05), W = M('#6a4a2a', 0.6), I = M('#5a5246', 0.42, 0.8), K = M('#14130f', 0.45, 0.35), P = M('#b9b09a', 0.9), Y = M('#8a7a58', 0.5, 0.4);
  part(g, B(0.92, 0.30, 0.50), L, 0, 0.17, 0); part(g, B(0.94, 0.14, 0.52), L, 0, 0.40, 0); part(g, B(0.945, 0.012, 0.525), K, 0, 0.326, 0);
  for (const x of [-0.30, 0.30]) { part(g, B(0.055, 0.475, 0.535), W, x, 0.235, 0); part(g, B(0.05, 0.07, 0.02), I, x, 0.33, 0.27); }
  for (const x of [-0.455, 0.455]) for (const z of [-0.245, 0.245]) for (const y of [0.05, 0.445]) part(g, B(0.07, 0.07, 0.07), I, x, y, z);
  part(g, B(0.10, 0.09, 0.02), I, 0, 0.33, 0.268); for (const s of [-1, 1]) part(g, C(0.012, 0.16), K, 0.475 * s, 0.30, 0, H90, 0, 0);
  const t = new THREE.Group(); t.position.set(-0.05, 0.47, 0.0); t.rotation.y = 0.16; g.add(t);                         // the typewriter
  part(t, B(0.32, 0.035, 0.32), K, 0, 0.03, 0); part(t, B(0.30, 0.11, 0.15), K, 0, 0.09, -0.07); part(t, B(0.22, 0.03, 0.09), K, 0, 0.145, -0.05, 0.5); part(t, C(0.022, 0.38, 0.022, 18), K, 0, 0.165, -0.12, 0, 0, H90);
  for (const s of [-1, 1]) { part(t, C(0.028, 0.02, 0.028, 16), Y, 0.20 * s, 0.165, -0.12, 0, 0, H90); part(t, C(0.034, 0.012, 0.034, 18), I, 0.065 * s, 0.156, -0.045); }
  for (let r = 0; r < 4; r++) for (let i = 0; i < 10; i++) part(t, C(0.0105, 0.008, 0.0105, 10), i % 9 && r ? Y : I, -0.122 + i * 0.026 + r * 0.006, 0.060 + (3 - r) * 0.014, 0.135 - (3 - r) * 0.034);
  part(t, B(0.20, 0.16, 0.002), P, 0, 0.245, -0.135, -0.22); part(g, B(0.15, 0.022, 0.21), P, 0.32, 0.482, 0.06, 0, -0.3);
  g.traverse((o) => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }); return g;
}
export function propModel(k) { const g = new THREE.Group(); PROP_MODELS[k](g); return g; }
export function itemModel(id) { const g = new THREE.Group(); (ITEM_MODELS[id] ?? ITEM_MODELS.file)(g); return g; }
