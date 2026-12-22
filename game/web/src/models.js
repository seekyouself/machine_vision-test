// Character definitions (player and every enemy type), weapons and item meshes.
import * as THREE from 'three';
import { buildBody, buildFigure, instantiate } from './body.js';
import { wornMaterial } from './cloth.js';

const mirror = (p) => [-p[0], p[1], p[2]];

/** Human skeleton; h scales height, w widens shoulders and hips. */
export function humanBones(h = 1, w = 1, reach = 1) {
  const p = (x, y, z) => [x * w, y * h, z];
  const b = {
    hips: { pos: p(0, 0.95, 0) }, spine: { parent: 'hips', pos: p(0, 1.08, 0) }, chest: { parent: 'spine', pos: p(0, 1.26, -0.01) },
    neck: { parent: 'chest', pos: p(0, 1.48, -0.015) }, head: { parent: 'neck', pos: p(0, 1.565, 0.0) },
  };
  for (const [s, m] of [['L', 1], ['R', -1]]) {
    b['arm' + s] = { parent: 'chest', pos: p(0.185 * m, 1.425, -0.015) };
    b['fore' + s] = { parent: 'arm' + s, pos: p(0.285 * m, 1.425 - 0.26 * reach, -0.02) };
    b['hand' + s] = { parent: 'fore' + s, pos: p((0.285 + 0.075 * reach) * m, 1.425 - 0.50 * reach, 0.0) };
    b['thigh' + s] = { parent: 'hips', pos: p(0.098 * m, 0.92, 0) };
    b['shin' + s] = { parent: 'thigh' + s, pos: p(0.112 * m, 0.50, 0.005) };
    b['foot' + s] = { parent: 'shin' + s, pos: p(0.118 * m, 0.085, -0.02) };
  }
  return b;
}

export function humanParts(B, o) {
  const P = [], J = (n) => B[n].pos, add = (bone, a, b, ra, rb, c, x = {}) => P.push({ bone, a, b, ra, rb, c, ...x });
  const off = (p, x, y, z) => [p[0] + x, p[1] + y, p[2] + z];
  const f = o.fat ?? 0, g = o.girth ?? 1, hd = J('head');
  // trunk
  add('hips', off(J('hips'), 0, 0.02, 0), off(J('hips'), 0, -0.05, 0), 0.118 * g + f * 0.5, 0.120 * g + f * 0.4, o.legs, { s: [1.32, 0.95], k: 0.05 });
  add('spine', off(J('spine'), 0, -0.02, 0.005 + f * 0.6), off(J('spine'), 0, 0.10, 0.004 + f * 0.5), 0.112 * g + f, 0.118 * g + f * 0.9, o.top, { s: [1.28, 0.95], k: 0.06, blend: 0.12 });
  add('chest', off(J('chest'), 0, 0.0, 0.005 + f * 0.2), off(J('chest'), 0, 0.12, -0.005), 0.125 * g + f * 0.6, 0.128 * g + f * 0.3, o.top, { s: [1.36, 0.92], k: 0.06, blend: 0.12 });
  if (o.bust) for (const m of [1, -1]) add('chest', off(J('chest'), 0.062 * m, 0.035, 0.066), off(J('chest'), 0.062 * m, 0.045, 0.068), 0.060, 0.056, o.vest ?? o.top, { k: 0.08, over: 0.02 });
  if (o.belt) add('hips', off(J('hips'), 0, 0.055, 0), off(J('hips'), 0, 0.075, 0), 0.123 * g, 0.123 * g, o.belt, { s: [1.30, 0.96], k: 0.01, over: 0.004 });
  add('neck', off(J('neck'), 0, -0.05, -0.005), off(hd, 0, 0.02, 0.0), 0.058 * g, 0.052 * g, o.skin, { k: 0.04, blend: 0.05 });
  for (const m of [1, -1]) add('chest', off(J('neck'), 0.03 * m, -0.06, -0.02), off(J(m > 0 ? 'armL' : 'armR'), -0.01 * m, 0.0, 0), 0.055 * g, 0.066 * g, o.top, { k: 0.05, blend: 0.10 });
  if (o.collar) add('chest', off(J('neck'), 0, -0.035, -0.005), off(J('neck'), 0, -0.01, -0.005), 0.078, 0.074, o.collar, { k: 0.012, over: 0.004 });
  // head: skull, jaw, features
  const H = (x, y, z) => off(hd, x, y, z), hr = { rigid: true };
  add('head', H(0, 0.125, -0.012), H(0, 0.135, 0.012), 0.094, 0.090, o.skin, { s: [0.88, 1.06], k: 0.03, ...hr });
  add('head', H(0, 0.045, 0.040), H(0, 0.026, 0.060), 0.056, 0.037, o.skin, { s: [1.08, 1], k: 0.045, ...hr });
  add('head', H(0, 0.116, 0.088), H(0, 0.082, 0.104), 0.0085, 0.0125, o.skin, { k: 0.014, ...hr });
  for (const m of [1, -1]) add('head', H(0.009 * m, 0.079, 0.099), H(0.010 * m, 0.079, 0.101), 0.0075, 0.007, o.skin, { k: 0.008, ...hr });
  add('head', H(0, 0.135, 0.078), H(0, 0.136, 0.080), 0.030, 0.030, o.skin, { s: [1.9, 0.7], k: 0.02, ...hr });
  for (const m of [1, -1]) {
    add('head', H(0.036 * m, 0.110, 0.104), H(0.036 * m, 0.110, 0.106), 0.017, 0.017, o.socket ?? o.skin, { sub: true, k: 0.018, ...hr });
    add('head', H(0.052 * m, 0.082, 0.052), H(0.044 * m, 0.088, 0.066), 0.020, 0.016, o.skin, { k: 0.035, ...hr });
    add('head', H(0.083 * m, 0.105, 0.0), H(0.086 * m, 0.085, -0.002), 0.017, 0.013, o.skin, { s: [0.5, 1], k: 0.01, ...hr });
  }
  if (o.gape) add('head', H(-0.017, 0.040, 0.104), H(0.017, 0.040, 0.104), 0.007, 0.007, o.lips ?? o.skin, { sub: true, k: 0.012, ...hr });
  else for (const m of [1, -1]) {
    add('head', H(0, 0.0435, 0.0955), H(0.021 * m, 0.0420, 0.0880), 0.0048, 0.0030, o.lips, { k: 0.004, over: 0.004, ...hr }); add('head', H(0, 0.0355, 0.0950), H(0.018 * m, 0.0385, 0.0880), 0.0055, 0.0030, o.lips, { k: 0.004, over: 0.004, ...hr });
    add('head', H(0.016 * m, 0.1325, 0.1025), H(0.048 * m, 0.1345, 0.0880), 0.0030, 0.0018, o.brow ?? o.hair, { k: 0.004, over: 0.0004, ...hr }); add('head', H(0.022 * m, 0.1165, 0.0930), H(0.046 * m, 0.1165, 0.0850), 0.0056, 0.0050, o.skin, { k: 0.004, ...hr });
  }
  if (o.gape) add('head', H(-0.012, 0.030, 0.100), H(0.012, 0.030, 0.100), 0.020, 0.020, '#1a0505', { sub: true, k: 0.012, ...hr });
  if (o.hair) {
    add('head', H(0, 0.140, -0.026), H(0, 0.158, 0.006), 0.101, 0.092, o.hair, { s: [0.92, 1.04], k: 0.012, over: 0.003, ...hr });
    if (o.hairLong) add('head', H(0, 0.10, -0.075), H(0, -0.03, -0.075), 0.062, 0.040, o.hair, { s: [1.25, 0.7], k: 0.03, ...hr });
    if (o.fringe) add('head', H(-0.045, 0.172, 0.068), H(0.05, 0.160, 0.078), 0.024, 0.020, o.hair, { k: 0.02, ...hr });
  }
  // hanging cloth goes on before the legs and is cut off flat, so that it has an open edge
  const cut = (y, w) => add('hips', [-0.02, y - 0.035, 0.0], [0.02, y - 0.035, 0.0], 0.035, 0.035, null, { sub: true, s: [w / 0.035, w / 0.035], k: 0.006 });
  if (o.skirt) {
    const [len, c, fl] = o.skirt; let y = 0;
    for (const s of ['L', 'R']) {
      const m = s === 'L' ? 1 : -1, hp = J('thigh' + s), kn = J('shin' + s), e = (t) => off(hp, (kn[0] - hp[0]) * t - 0.018 * m, (kn[1] - hp[1]) * t, 0.004);
      add('thigh' + s, off(hp, -0.02 * m, 0.04, 0), e(Math.min(1, len)), 0.112 * g, (0.100 + fl) * g, c, { s: [1.05, 1.12], k: 0.05, blend: 0.10, over: 0.012 }); y = e(Math.min(1, len))[1];
      if (len > 1.2) { const q = off(kn, -0.012 * m, -(len - 1) * 0.40, 0); add('shin' + s, off(kn, -0.015 * m, 0.02, 0), q, (0.100 + fl) * g, (0.105 + fl * 1.6) * g, c, { s: [1.05, 1.1], k: 0.05, blend: 0.08, over: 0.012 }); y = q[1]; }
      for (let i = 0; i < 5; i++) { const a = 0.35 + i * 0.6, x = Math.sin(a) * m, z = Math.cos(a), R = (0.108 + fl) * g; add((len > 1.2 ? 'shin' : 'thigh') + s, off(hp, x * R * 0.75 - 0.01 * m, -0.10, z * R * 0.85), [hp[0] + x * R * 1.10 - 0.01 * m, y - 0.02, hp[2] + z * R * 1.22], 0.012, 0.026, c, { k: 0.03, blend: 0.10, over: 0.012 }); }   // pleats
    }
    cut(y, 0.32);
  }
  if (o.hem) { for (const m of [1, -1]) add('hips', off(J('hips'), 0.055 * m, 0.09, 0.004), off(J('hips'), 0.064 * m, -0.075, 0.006), 0.106 * g + f * 0.7, 0.114 * g + f * 0.6, o.top, { s: [1.06, 1.06], k: 0.045, over: 0.012, blend: 0.10 }); cut(J('hips')[1] - 0.115, 0.34 + f); }
  // limbs
  for (const s of ['L', 'R']) {
    const m = s === 'L' ? 1 : -1, sh = J('arm' + s), el = J('fore' + s), wr = J('hand' + s), hp = J('thigh' + s), kn = J('shin' + s), an = J('foot' + s);
    const ag = o.arm ?? 1, big = o.claw?.includes(s) ? 1.7 : 1;
    if (o.lostArm === s) { add('arm' + s, sh, off(sh, 0.05 * m, -0.13, 0), 0.056, 0.044, '#4a0a08', { k: 0.03 }); } else {
      add('arm' + s, sh, off(sh, (el[0] - sh[0]) * 0.55, (el[1] - sh[1]) * 0.55, 0), 0.060 * ag * big, 0.050 * ag * big, o.top, { k: 0.025 });
      add('arm' + s, off(sh, (el[0] - sh[0]) * 0.45, (el[1] - sh[1]) * 0.45, 0), el, 0.050 * ag * big, 0.042 * ag * big, o.shortSleeve ? o.skin : o.top, { k: 0.018 });
      add('fore' + s, el, off(el, (wr[0] - el[0]) * 0.4, (wr[1] - el[1]) * 0.4, 0.004), 0.044 * ag * big, 0.044 * ag * big, o.sleeve ?? (o.shortSleeve ? o.skin : o.top), { k: 0.018 });
      add('fore' + s, off(el, (wr[0] - el[0]) * 0.35, (wr[1] - el[1]) * 0.35, 0.004), wr, 0.042 * ag * big, 0.029 * ag * big, o.sleeve ?? (o.shortSleeve ? o.skin : o.top), { k: 0.015 });
      const hc = o.glove ?? o.skin;
      add('hand' + s, wr, off(wr, 0.018 * m, -0.075, 0.012), 0.027 * big, 0.036 * big, hc, { s: [0.72, 1.1], k: 0.015, blend: 0.03 });
      for (let i = 0; i < 4; i++) {
        const z = -0.022 + i * 0.019, L = [0.052, 0.062, 0.06, 0.048][i] * (big > 1 ? 3.4 : 1);
        const base = off(wr, 0.022 * m, -0.09 * (big > 1 ? 1.25 : 1), 0.012 + z * big);
        add('hand' + s, base, off(base, 0.006 * m, -L, 0.012 + (big > 1 ? 0.05 : 0)), 0.0105 * big, (big > 1 ? 0.004 : 0.0085), big > 1 ? '#6b5a48' : hc, { k: 0.006, blend: 0.02 });
      }
      add('hand' + s, off(wr, 0.006 * m, -0.035, 0.035), off(wr, 0.004 * m, -0.082, 0.062), 0.0125 * big, 0.010 * big, hc, { k: 0.01, blend: 0.02 });
    }
    if (o.legless) {
      add('thigh' + s, hp, off(hp, 0.02 * m, -0.20 - (m > 0 ? 0.12 : 0), 0), 0.088 * g, 0.060, o.legs, { k: 0.03 });
      add('thigh' + s, off(hp, 0.02 * m, -0.20 - (m > 0 ? 0.12 : 0), 0), off(hp, 0.02 * m, -0.27 - (m > 0 ? 0.14 : 0), 0.01), 0.052, 0.030, '#5a0c08', { k: 0.02 });
      continue;
    }
    const lg = (o.leg ?? 1) * (1 + f);
    add('thigh' + s, off(hp, 0, 0.0, 0), off(hp, (kn[0] - hp[0]) * 0.6, (kn[1] - hp[1]) * 0.6, 0.004), 0.090 * lg, 0.071 * lg, o.legs, { k: 0.022, blend: 0.09 });
    add('thigh' + s, off(hp, (kn[0] - hp[0]) * 0.5, (kn[1] - hp[1]) * 0.5, 0.004), kn, 0.074 * lg, 0.056 * lg, o.legs, { k: 0.02 });
    add('shin' + s, kn, off(kn, 0, -0.16, -0.012), 0.056 * lg, 0.057 * lg, o.legs, { k: 0.018 });
    add('shin' + s, off(kn, 0, -0.14, -0.012), off(an, 0, 0.03, 0), 0.057 * lg, 0.045 * lg, o.legs, { k: 0.018 });
    const bc = o.boot;
    if (o.highBoot) add('shin' + s, off(an, 0, 0.17, -0.004), off(an, 0, 0.0, 0), 0.056, 0.050, bc, { k: 0.01, over: 0.012 });
    add('foot' + s, off(an, 0, -0.01, 0), off(an, 0, -0.040, -0.022), 0.043, 0.044, bc, { k: 0.02, blend: 0.03 });
    add('foot' + s, off(an, 0, -0.045, 0.02), off(an, 0.008 * m, -0.054, 0.135), 0.038, 0.032, bc, { s: [1.12, 1], k: 0.03, blend: 0.03 });
  }
  if (o.cuff) for (const s of ['L', 'R']) if (o.lostArm !== s) { const w = J('hand' + s), e = J('fore' + s); add('fore' + s, off(w, (e[0] - w[0]) * 0.16, (e[1] - w[1]) * 0.16, 0), off(w, (e[0] - w[0]) * 0.05, (e[1] - w[1]) * 0.05, 0), 0.041 * (o.arm ?? 1), 0.040 * (o.arm ?? 1), o.top, { k: 0.006, over: 0.004 }); }
  if (o.trouser && !o.legless) for (const s of ['L', 'R']) { const a = J('foot' + s); add('shin' + s, off(a, 0, 0.13, -0.008), off(a, 0, 0.005, -0.012), 0.054, 0.060, o.legs, { s: [1, 1.1], k: 0.012, over: 0.006 }); }
  if (o.lapel) for (const m of [1, -1]) add('chest', off(J('chest'), 0.045 * m, 0.17, 0.085), off(J('chest'), 0.020 * m, 0.02, 0.122), 0.020, 0.012, o.lapel, { s: [1.3, 0.5], k: 0.006, over: 0.02 });
  if (o.vest) {
    add('chest', off(J('chest'), 0, -0.10, 0.004), off(J('chest'), 0, 0.10, -0.002), 0.137, 0.136, o.vest, { s: [1.30, 0.98], k: 0.012, over: 0.02, blend: 0.12 });
    for (const x of [-0.10, 0.0, 0.10]) add('spine', off(J('chest'), x, -0.115, 0.125), off(J('chest'), x, -0.065, 0.128), 0.024, 0.024, o.pouch, { s: [1.3, 0.8], k: 0.006, over: 0.03, blend: 0.12 });
  }
  o.extra?.(add, J, off);
  if (o.holster) add('thighR', off(J('thighR'), -0.085, -0.10, 0.005), off(J('thighR'), -0.082, -0.22, 0.01), 0.032, 0.026, o.holster, { s: [0.8, 1.2], k: 0.008, over: 0.02 });
  if (o.apron) add('spine', off(J('spine'), 0, 0.12, 0.05 + f), off(J('hips'), 0, -0.05, 0.05 + f), 0.115 + f * 0.7, 0.13 + f * 0.7, o.apron, { s: [1.2, 0.8], k: 0.01, over: 0.012, blend: 0.14 });
  for (const w of o.wounds ?? []) {
    const c = off(J(w[0]), w[1], w[2], w[3]);
    add(w[0], c, off(c, 0, 0.02, 0), w[4], w[4] * 0.8, '#3c0604', { sub: true, k: 0.02 });
  }
  for (const w of o.boils ?? []) { const c = off(J(w[0]), w[1], w[2], w[3]); add(w[0], c, c, w[4], w[4], w[5] ?? '#7d7a3a', { k: 0.02, over: 0.01 }); }
  return P;
}

const bloody = (amount, dirt = 0.4) => (c, x, y, z, p, smooth, noise) => {
  if (amount <= 0) { if (y < 0.55) c.multiplyScalar(1 - dirt * (0.55 - y) * 1.4); return; }
  const s = smooth(x * 1.3 + 4, y * 1.1, z * 1.7), t = smooth(x * 3.1, y * 2.3 + 7, z * 2.9);
  const front = z > 0 ? 0.18 : 0;
  if (s + t * 0.5 + front > 1 - amount) c.lerp(new THREE.Color(0.075, 0.006, 0.004), Math.min(1, (s + t * 0.5 + front - 1 + amount) * 4) * 0.9);
  if (y < 0.55) c.multiplyScalar(1 - dirt * (0.55 - y) * 1.4);
  c.multiplyScalar(1 - 0.2 * noise(x * 3, y * 3, z * 3));
};

const DEAD = '#7f8470', SOCKET = '#2a1512';
const badge = (add, J, off, c = '#a08a3a') => add('chest', off(J('chest'), 0.075, 0.075, 0.108), off(J('chest'), 0.075, 0.095, 0.107), 0.014, 0.012, c, { s: [1, 0.5], k: 0.003, over: 0.03 });
const HUMANS = {
  player: { bones: [1, 0.94], cell: 0.0095, o: { skin: '#c39a80', lips: '#9c6656', brow: '#5a4030', hair: '#2b1a12', bust: true, girth: 0.88, arm: 0.84, leg: 0.95, fringe: true, top: '#33505c', shortSleeve: true, glove: '#1d1b1a', legs: '#2c2d33',
    belt: '#3a2618', boot: '#1f1712', highBoot: true, vest: '#23282b', pouch: '#343a35', holster: '#191512', socket: '#a07a66', extra(add, J, off) {
      const h = J('head'), c = '#2b1a12'; add('head', off(h, 0, 0.150, -0.085), off(h, 0, 0.135, -0.118), 0.040, 0.030, c, { k: 0.02, rigid: true }); add('head', off(h, 0, 0.125, -0.118), off(h, 0.006, -0.050, -0.112), 0.030, 0.012, c, { k: 0.02, rigid: true });   // tied back
      for (const m of [1, -1]) { add('head', off(h, 0.072 * m, 0.150, 0.045), off(h, 0.080 * m, 0.060, 0.044), 0.014, 0.006, c, { k: 0.012, rigid: true }); add('arm' + (m > 0 ? 'L' : 'R'), off(J('arm' + (m > 0 ? 'L' : 'R')), 0.012 * m, -0.085, 0), off(J('arm' + (m > 0 ? 'L' : 'R')), 0.020 * m, -0.115, 0), 0.053, 0.054, '#33505c', { k: 0.004, over: 0.006 }); add('chest', off(J('chest'), 0.062 * m, 0.165, 0.075), off(J('chest'), 0.066 * m, 0.165, -0.085), 0.020, 0.020, '#191d1f', { s: [1.5, 1], k: 0.01, over: 0.03 }); }
      add('chest', off(J('chest'), 0.080, 0.110, 0.112), off(J('chest'), 0.080, 0.165, 0.098), 0.017, 0.014, '#14181a', { k: 0.004, over: 0.03 }); add('hips', off(J('hips'), 0.135, 0.02, 0.03), off(J('hips'), 0.138, -0.03, 0.03), 0.030, 0.028, '#2a2119', { s: [0.8, 1.3], k: 0.006, over: 0.03 }); add('hips', off(J('hips'), 0, 0.065, 0.112), off(J('hips'), 0, 0.066, 0.114), 0.012, 0.012, '#8a7a4a', { s: [1.3, 0.4], k: 0.003, over: 0.03 });
      for (const s of ['L', 'R']) add('shin' + s, off(J('shin' + s), 0, 0.02, 0.040), off(J('shin' + s), 0, -0.045, 0.040), 0.030, 0.026, '#202326', { s: [1.2, 0.7], k: 0.008, over: 0.03 }); } }, blood: 0 },
  shambler: { bones: [1, 1], o: { skin: DEAD, socket: SOCKET, gape: true, hair: '#2a2620', top: '#5d5a55', cuff: true, hem: true, lapel: '#4a4744', collar: '#a49c88', legs: '#2f3542', trouser: true, belt: '#1b1512', boot: '#17130f', wounds: [['chest', 0.09, 0.02, 0.13, 0.035], ['head', 0.05, 0.05, 0.08, 0.022]] }, blood: 0.45 },
  worker: { bones: [1.03, 1.04], o: { skin: '#87866f', socket: SOCKET, gape: true, top: '#8a5a24', hem: true, cuff: true, legs: '#31424f', trouser: true, boot: '#241a12', highBoot: true, girth: 1.08, lostArm: 'L', collar: '#5d3c18', wounds: [['spine', -0.08, 0.02, 0.12, 0.045]], extra(add, J, off) { for (const m of [1, -1]) add('chest', off(J('chest'), 0.075 * m, 0.17, 0.082), off(J('chest'), 0.070 * m, -0.12, 0.115), 0.016, 0.016, '#a8a58c', { s: [1.4, 0.6], k: 0.004, over: 0.03 }); } }, blood: 0.5 },
  runner: { bones: [1.02, 0.92], o: { skin: '#8d6b5e', socket: '#170606', gape: true, girth: 0.80, arm: 0.76, leg: 0.80, hair: '#120d0b', hairLong: true, top: '#7c2f2a', shortSleeve: true, legs: '#4a4a44', boot: '#5a5048', wounds: [['chest', -0.06, 0.03, 0.11, 0.03], ['spine', 0.05, 0.03, 0.11, 0.03]] }, blood: 0.6 },
  bloater: { bones: [1.03, 1.22], o: { skin: '#8b8f62', socket: SOCKET, gape: true, fat: 0.10, girth: 1.25, arm: 1.45, leg: 1.12, top: '#8f8a78', shortSleeve: true, legs: '#4b4438', boot: '#1c1713', apron: '#9c9a88',
    boils: [['chest', 0.13, 0.10, 0.10, 0.045], ['spine', -0.17, 0.02, 0.13, 0.055], ['neck', 0.07, 0.02, 0.03, 0.045], ['head', -0.07, 0.10, 0.05, 0.03], ['armL', 0.05, -0.08, 0.05, 0.04], ['spine', 0.10, 0.09, 0.22, 0.04]] }, blood: 0.35 },
  crawler: { bones: [1, 0.98], o: { skin: '#7b7763', socket: SOCKET, gape: true, girth: 0.92, top: '#4c5a46', cuff: true, legs: '#33302a', boot: '#17130f', legless: true, hair: '#4b4236', wounds: [['spine', 0.05, 0.0, 0.12, 0.05]] }, blood: 0.7 },
  cop: { bones: [1.03, 1.05], o: { skin: '#838673', socket: SOCKET, gape: true, hair: '#231b14', girth: 1.04, top: '#27364e', cuff: true, legs: '#1c212c', trouser: true, belt: '#0f0e0d', boot: '#0f0d0c', holster: '#0f0e0d', collar: '#1d2a3e', wounds: [['neck', 0.04, 0.0, 0.03, 0.03], ['chest', -0.08, -0.02, 0.12, 0.035]],
    extra(add, J, off) { badge(add, J, off); add('chest', off(J('chest'), 0, 0.165, 0.092), off(J('chest'), 0.006, -0.05, 0.128), 0.010, 0.016, '#0f1116', { s: [1.5, 0.5], k: 0.003, over: 0.03 }); const h = J('head'); add('head', off(h, 0, 0.180, -0.012), off(h, 0, 0.212, 0.0), 0.104, 0.112, '#182233', { s: [1, 1.05], k: 0.008, over: 0.01, rigid: true }); add('head', off(h, -0.04, 0.166, 0.095), off(h, 0.04, 0.166, 0.095), 0.022, 0.022, '#0c0d10', { s: [1, 1.7], k: 0.004, over: 0.02, rigid: true }); add('head', off(h, 0, 0.198, 0.100), off(h, 0, 0.206, 0.102), 0.014, 0.012, '#a08a3a', { k: 0.003, over: 0.03, rigid: true }); for (const x of [-0.10, 0.10]) add('hips', off(J('hips'), x, 0.06, 0.09), off(J('hips'), x, 0.02, 0.094), 0.024, 0.024, '#12110f', { k: 0.006, over: 0.03 }); } }, blood: 0.45 },
  nurse: { bones: [0.97, 0.93], o: { skin: '#8d8c78', socket: SOCKET, gape: true, hair: '#3a2416', bust: true, girth: 0.88, arm: 0.84, leg: 0.92, top: '#b4b1a2', shortSleeve: true, legs: '#8a8574', boot: '#8d897c', collar: '#c4c0b0', skirt: [1.02, '#b4b1a2', 0.012], belt: '#4a5a5c', wounds: [['neck', -0.03, 0.0, 0.03, 0.028]],
    extra(add, J, off) { const h = J('head'); add('head', off(h, 0, 0.12, -0.105), off(h, 0, 0.14, -0.110), 0.044, 0.040, '#3a2416', { k: 0.015, rigid: true }); add('head', off(h, -0.050, 0.205, 0.020), off(h, 0.050, 0.205, 0.020), 0.034, 0.034, '#c4c0b0', { s: [1, 0.7], k: 0.006, over: 0.02, rigid: true }); add('spine', off(J('spine'), 0, 0.10, 0.100), off(J('hips'), 0, -0.10, 0.098), 0.040, 0.060, '#a7a493', { s: [1.7, 0.5], k: 0.01, over: 0.02 }); } }, blood: 0.62 },
  patient: { bones: [1, 0.96], o: { skin: '#86877a', socket: '#1d0f0f', gape: true, girth: 0.84, arm: 0.76, leg: 0.80, top: '#7f938c', shortSleeve: true, legs: '#86877a', boot: '#7d7c6d', skirt: [0.86, '#7f938c', 0.016], wounds: [['armL', 0.02, -0.2, 0.03, 0.02]],
    extra(add, J, off) { const h = J('head'), c = '#9c927c'; add('head', off(h, -0.02, 0.150, -0.02), off(h, 0.03, 0.165, 0.03), 0.096, 0.088, c, { s: [0.95, 1.05], k: 0.006, over: 0.004, rigid: true }); add('head', off(h, 0.03, 0.115, 0.085), off(h, 0.07, 0.10, 0.045), 0.026, 0.024, c, { k: 0.006, over: 0.02, rigid: true }); for (const s of ['L', 'R']) add('fore' + s, off(J('hand' + s), 0, 0.05, 0), off(J('hand' + s), 0, 0.015, 0), 0.031, 0.031, '#5a4630', { k: 0.003, over: 0.01 }); } }, blood: 0.5 },
  matron: { bones: [1.16, 0.98, 1.42], cell: 0.0155, o: { skin: '#9a9688', socket: '#0c0303', gape: true, girth: 0.86, arm: 0.80, leg: 0.95, bust: true, top: '#8f9290', legs: '#8f9290', boot: '#2a2522', collar: '#b9b5a6', skirt: [1.86, '#8f9290', 0.030], apron: '#a9a592', claw: 'LR', hair: '#575049', wounds: [['chest', 0.08, 0.02, 0.12, 0.03]],
    extra(add, J, off) { const h = J('head'); add('head', off(h, -0.055, 0.112, 0.070), off(h, 0.055, 0.112, 0.070), 0.036, 0.036, '#8d8472', { s: [1, 1.25], k: 0.006, over: 0.03, rigid: true }); add('head', off(h, 0, 0.115, -0.02), off(h, 0, 0.118, -0.02), 0.106, 0.106, '#8d8472', { s: [0.96, 1.02], k: 0.004, over: -0.004, rigid: true }); add('head', off(h, -0.060, 0.215, 0.010), off(h, 0.060, 0.215, 0.010), 0.045, 0.045, '#b9b5a6', { s: [1, 0.8], k: 0.006, over: 0.02, rigid: true }); add('head', off(h, 0, 0.012, 0.085), off(h, 0, -0.030, 0.080), 0.024, 0.018, '#160404', { sub: true, k: 0.01, rigid: true }); } }, blood: 0.66 },
  leech: { bones: [1.70, 1.62], cell: 0.022, o: { skin: '#7f866c', socket: '#0a0404', gape: true, fat: 0.06, girth: 1.55, arm: 1.7, leg: 1.2, top: '#7f866c', legs: '#626a52', boot: '#7f866c', shortSleeve: true, legless: true, claw: 'LR', boils: [['chest', 0.20, 0.10, 0.12, 0.09, '#7f7a3c'], ['spine', -0.22, 0.05, 0.14, 0.12, '#6f7238'], ['neck', 0.14, 0.02, 0.05, 0.09, '#80803e'], ['chest', -0.16, 0.16, 0.10, 0.07, '#7f7a3c'], ['spine', 0.16, -0.08, 0.20, 0.10, '#62663a']], wounds: [['chest', 0, -0.06, 0.24, 0.07], ['spine', 0, 0.04, 0.27, 0.06]],
    extra(add, J, off) { for (let i = 0; i < 9; i++) { const a = i * 0.7 - 2.8, y = -0.10 + (i % 3) * 0.13; add('chest', off(J('chest'), Math.sin(a) * 0.26, y, -0.05 - Math.abs(Math.cos(a)) * 0.12), off(J('chest'), Math.sin(a) * 0.42, y + 0.20, -0.18 - Math.abs(Math.cos(a)) * 0.18), 0.030, 0.006, '#4f5542', { k: 0.03, blend: 0.1 }); } const h = J('head'); add('head', off(h, 0, 0.03, 0.09), off(h, 0, -0.03, 0.08), 0.050, 0.030, '#200707', { sub: true, k: 0.01, rigid: true }); add('hips', off(J('hips'), 0, -0.1, 0), off(J('hips'), 0, -0.75, -0.05), 0.26, 0.34, '#626a52', { k: 0.1 }); } }, blood: 0.3 },
  brute: { bones: [1.24, 1.30], cell: 0.0165, o: { skin: '#6f665c', socket: '#0c0202', gape: true, girth: 1.42, arm: 1.55, leg: 1.35, top: '#2c2f2c', shortSleeve: true, hem: true, legs: '#26241f', trouser: true, boot: '#12100e', highBoot: true, claw: 'R', collar: '#4e1512',
    boils: [['armR', -0.05, 0.03, 0.02, 0.10, '#6b1f1a'], ['chest', -0.14, 0.12, 0.10, 0.075, '#701d18'], ['armR', -0.08, -0.14, 0.04, 0.07, '#5b1a16'], ['neck', -0.09, -0.02, 0.0, 0.07, '#6b1f1a']] }, blood: 0.4 },
  tyrant: { bones: [1.38, 1.44, 1.12], cell: 0.019, o: { skin: '#74584e', socket: '#0c0202', gape: true, girth: 1.62, arm: 1.75, leg: 1.40, top: '#74584e', shortSleeve: true, legs: '#26241f', trouser: true, boot: '#12100e', highBoot: true, claw: 'LR',
    boils: [['armR', -0.06, 0.04, 0.02, 0.13, '#6b1f1a'], ['armL', 0.06, 0.04, 0.02, 0.12, '#6b1f1a'], ['chest', -0.17, 0.12, 0.12, 0.09, '#701d18'], ['chest', 0.15, 0.03, 0.14, 0.08, '#701d18'], ['neck', -0.12, -0.02, 0.0, 0.10, '#6b1f1a'], ['neck', 0.11, -0.03, -0.02, 0.09, '#5b1a16'], ['spine', 0.14, 0.02, 0.15, 0.08, '#5b1a16'], ['foreR', -0.02, -0.1, 0, 0.09, '#6b1f1a'], ['foreL', 0.02, -0.12, 0, 0.09, '#6b1f1a']],
    extra(add, J, off) { for (const [x, y, z, l] of [[-0.24, 0.25, -0.10, 0.20], [0.22, 0.24, -0.12, 0.17], [-0.14, 0.30, -0.16, 0.24], [0.10, 0.30, -0.17, 0.22], [0, 0.18, -0.22, 0.20]]) add('chest', off(J('chest'), x, y - 0.06, z), off(J('chest'), x * 1.4, y + l, z - 0.10), 0.034, 0.006, '#8d7a62', { k: 0.02, over: 0.01 }); } }, blood: 0.55 },
};

function dogProto() {
  const B = {
    hips: { pos: [0, 0.56, -0.30] }, spine: { parent: 'hips', pos: [0, 0.57, -0.08] }, chest: { parent: 'spine', pos: [0, 0.56, 0.16] },
    neck: { parent: 'chest', pos: [0, 0.62, 0.32] }, head: { parent: 'neck', pos: [0, 0.75, 0.44] }, jaw: { parent: 'head', pos: [0, 0.71, 0.48] },
    tail: { parent: 'hips', pos: [0, 0.60, -0.42] },
  };
  for (const [s, m] of [['L', 1], ['R', -1]]) {
    B['arm' + s] = { parent: 'chest', pos: [0.085 * m, 0.50, 0.20] }; B['fore' + s] = { parent: 'arm' + s, pos: [0.09 * m, 0.30, 0.17] }; B['hand' + s] = { parent: 'fore' + s, pos: [0.09 * m, 0.07, 0.19] };
    B['thigh' + s] = { parent: 'hips', pos: [0.085 * m, 0.52, -0.32] }; B['shin' + s] = { parent: 'thigh' + s, pos: [0.095 * m, 0.33, -0.27] }; B['foot' + s] = { parent: 'shin' + s, pos: [0.095 * m, 0.13, -0.39] };
  }
  const P = [], add = (bone, a, b, ra, rb, c, x = {}) => P.push({ bone, a, b, ra, rb, c, blend: 0.05, ...x }), fur = '#2b211b', flesh = '#6a1a14';
  add('chest', [0, 0.55, 0.20], [0, 0.55, 0.04], 0.118, 0.115, fur, { s: [0.88, 1], k: 0.05 });
  add('spine', [0, 0.57, 0.0], [0, 0.585, -0.16], 0.098, 0.078, fur, { s: [0.85, 1], k: 0.05 });
  add('hips', [0, 0.575, -0.22], [0, 0.56, -0.36], 0.085, 0.088, fur, { s: [0.95, 1], k: 0.05 });
  add('neck', [0, 0.60, 0.27], [0, 0.74, 0.42], 0.082, 0.060, fur, { k: 0.05 });
  add('head', [0, 0.765, 0.45], [0, 0.765, 0.50], 0.066, 0.058, fur, { k: 0.03, rigid: true });
  add('head', [0, 0.755, 0.54], [0, 0.735, 0.655], 0.038, 0.026, flesh, { k: 0.025, rigid: true });
  add('jaw', [0, 0.715, 0.50], [0, 0.690, 0.63], 0.026, 0.017, flesh, { k: 0.008, rigid: true });
  add('tail', [0, 0.60, -0.42], [0, 0.46, -0.60], 0.022, 0.010, fur, { k: 0.02 });
  for (const [s, m] of [['L', 1], ['R', -1]]) {
    add('head', [0.045 * m, 0.815, 0.44], [0.055 * m, 0.875, 0.42], 0.022, 0.007, fur, { k: 0.012, rigid: true });
    for (const [u, l, f, ru] of [['arm', 'fore', 'hand', 0.052], ['thigh', 'shin', 'foot', 0.066]]) {
      const a = B[u + s].pos, b = B[l + s].pos, c = B[f + s].pos;
      add(u + s, a, b, ru, ru * 0.6, fur, { k: 0.03 }); add(l + s, b, c, ru * 0.58, 0.021, fur, { k: 0.015 });
      add(f + s, c, [c[0], 0.035, c[2] + 0.015], 0.021, 0.024, fur, { k: 0.015 }); add(f + s, [c[0], 0.028, c[2] + 0.02], [c[0], 0.024, c[2] + 0.06], 0.025, 0.019, fur, { k: 0.015 });
    }
  }
  add('chest', [0.09, 0.56, 0.08], [0.09, 0.56, 0.12], 0.045, 0.04, flesh, { sub: true, k: 0.02 });
  add('hips', [-0.08, 0.58, -0.28], [-0.08, 0.58, -0.26], 0.04, 0.04, flesh, { sub: true, k: 0.02 });
  return buildBody({ bones: B, parts: P, cell: 0.0125, paint: bloody(0, 0.1), stuff: (p) => (p.c === fur ? [0, 1, 0] : [1, 0, 0]) });
}

const protos = {}, mats3 = {}; export const built = (k) => !!protos[k];
/** What a part is made of decides how the shader ages it: skin, hair, leather, or cloth when none of them. */
const stuff = (o) => (p) => (p.c === o.skin || p.c === o.lips || p.c === o.socket ? [1, 0, 0] : p.c === o.hair ? [0, 1, 0] : (p.c !== o.skin && [o.boot, o.belt, o.glove, o.holster, o.pouch].includes(p.c)) ? [0, 0, 1] : p.sub || p.over === 0.01 ? [1, 0, 0] : [0, 0, 0]);
export function character(kind) {
  const def = HUMANS[kind];
  if (!protos[kind]) {
    if (kind === 'dog') protos[kind] = dogProto();
    else { const B = humanBones(...def.bones); protos[kind] = buildFigure({ bones: B, parts: humanParts(B, def.o), cell: def.cell ?? 0.0115, fine: kind === 'player' ? 0.0044 : undefined, paint: bloody(0, kind === 'player' ? 0.25 : 0.4), stuff: stuff(def.o) }); }
  }
  const c = instantiate(protos[kind], (mats3[kind] ??= wornMaterial(kind === 'dog' ? { blood: 0.5, dead: 1, skin: '#6a1a14' } : { blood: def.blood, dead: kind === 'player' ? 0 : 1, skin: def.o.skin })));
  c.kind = kind;
  // eyes
  const dog = kind === 'dog', dead = kind !== 'player';
  const em = new THREE.MeshStandardMaterial({ color: dead ? '#a39a7c' : '#e8e4dc', emissive: dead ? (kind === 'brute' || kind === 'runner' ? '#a01208' : dog ? '#a8480a' : kind === 'tyrant' ? '#c01808' : kind === 'leech' ? '#a0a020' : '#4a4632') : '#000', emissiveIntensity: 0.7, roughness: 0.2 });
  const geo = new THREE.SphereGeometry(dog ? 0.010 : dead ? 0.0135 : 0.0122, 10, 8);
  if (kind === 'tyrant') {
    const g2 = new THREE.IcosahedronGeometry(0.085, 5), P = g2.attributes.position, C2 = []; for (let i = 0; i < P.count; i++) { const [x, y, z] = [P.getX(i), P.getY(i), P.getZ(i)], n = Math.sin(x * 70 + Math.sin(y * 55) * 2) * Math.sin(y * 62 + z * 40), v = Math.max(0, 1 - Math.abs(n) * 5); P.setXYZ(i, x * (1 + n * 0.07 + v * 0.05), y * (1.2 + n * 0.07), z * (0.72 + n * 0.05)); C2.push(0.55 - v * 0.42, 0.10 - v * 0.08, 0.03 - v * 0.02); }
    g2.setAttribute('color', new THREE.Float32BufferAttribute(C2, 3)); g2.computeVertexNormals(); const m2 = new THREE.MeshStandardMaterial({ vertexColors: true, emissive: '#ff4a10', emissiveIntensity: 0.35, roughness: 0.18 }); m2.onBeforeCompile = (q) => { q.fragmentShader = q.fragmentShader.replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance *= vColor.rgb * vColor.rgb * 5.0;'); };
    const o = new THREE.Mesh(g2, m2); o.position.set(0.03, 0.09, 0.185); c.b.chest.add(o); c.core = o;
  }
  if (kind === 'matron') return c;
  for (const m of [1, -1]) {
    const e = new THREE.Mesh(geo, em); if (def?.bones[0] > 1.1) e.scale.setScalar(def.bones[0]);
    dog ? e.position.set(0.036 * m, 0.035, 0.085) : e.position.set(0.034 * m * (def?.bones[1] > 1.2 ? 1 : 1), 0.109, dead ? 0.0775 : 0.0800);
    c.b.head.add(e);
    if (!dead) { const i = new THREE.Mesh(new THREE.SphereGeometry(0.0072, 10, 8), new THREE.MeshStandardMaterial({ color: '#2a1c12', roughness: 0.1 })); i.position.set(0.0335 * m, 0.1085, 0.0862); c.b.head.add(i); }
  }
  return c;
}
export const CHARACTER_KINDS = [...Object.keys(HUMANS), 'dog'];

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

/** Weapons point along +Z with the grip at the origin. */
export const WEAPON_MODELS = {
  knife(g) { part(g, B(0.022, 0.03, 0.11), grip()); part(g, B(0.034, 0.045, 0.012), gun(), 0, 0, 0.06); part(g, B(0.005, 0.030, 0.17), steel(), 0, 0.002, 0.15); part(g, B(0.004, 0.021, 0.021), steel(), 0, 0.002, 0.236, H90 / 2); },
  handgun(g) { part(g, B(0.028, 0.095, 0.045), grip(), 0, -0.035, -0.012, 0.22); part(g, B(0.027, 0.034, 0.185), gun(), 0, 0.028, 0.055); part(g, B(0.024, 0.018, 0.15), M('#33363a', 0.4, 0.7), 0, 0.006, 0.05); part(g, C(0.007, 0.02), M('#000'), 0, 0.03, 0.15, H90); part(g, B(0.006, 0.009, 0.01), gun(), 0, 0.049, 0.135); part(g, B(0.010, 0.03, 0.045), gun(), 0, -0.012, 0.045); g.userData.muzzle = [0, 0.03, 0.16]; },
  shotgun(g) { part(g, B(0.036, 0.055, 0.30), M('#3a2212', 0.5), 0, -0.03, -0.17, 0.12); part(g, B(0.036, 0.055, 0.20), gun(), 0, 0.012, 0.06); part(g, C(0.0125, 0.62), gun(), 0, 0.03, 0.45, H90); part(g, C(0.0125, 0.52), gun(), 0, 0.002, 0.40, H90); part(g, C(0.024, 0.17), M('#3a2212', 0.5), 0, 0.002, 0.37, H90); part(g, B(0.008, 0.035, 0.05), gun(), 0, -0.028, 0.03); g.userData.muzzle = [0, 0.03, 0.78]; g.userData.fore = [0, -0.01, 0.36]; },
  magnum(g) { part(g, B(0.03, 0.105, 0.045), grip(), 0, -0.04, -0.018, 0.3); part(g, B(0.024, 0.042, 0.11), steel(), 0, 0.022, 0.03); part(g, C(0.024, 0.048), steel(), 0, 0.022, 0.045, H90); part(g, C(0.011, 0.21), steel(), 0, 0.034, 0.17, H90); part(g, B(0.014, 0.02, 0.20), steel(), 0, 0.016, 0.165); part(g, B(0.005, 0.013, 0.02), M('#a02010'), 0, 0.052, 0.265); g.userData.muzzle = [0, 0.034, 0.28]; },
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
