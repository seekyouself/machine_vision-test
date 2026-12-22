// Generates skinned characters from capsule "flesh" parts using naive surface nets.
import * as THREE from 'three';

const V = (a) => new THREE.Vector3(...a);

/**
 * parts: [{ bone, a, b, ra, rb, s:[x,z] squash, k smoothness, c colour, sub }]
 * bones: { name: { parent, pos } } rest positions in model space, identity rest rotation.
 */
export function buildBody({ bones, parts, cell = 0.016, paint, stuff }) {
  const lo = new THREE.Vector3(1e9, 1e9, 1e9), hi = lo.clone().negate();
  for (const p of parts) {
    if (p.sub) continue;
    const r = Math.max(p.ra, p.rb) * 1.6 + cell * 3;
    for (const e of [p.a, p.b]) { lo.min(V(e).subScalar(r)); hi.max(V(e).addScalar(r)); }
  }
  const nx = Math.ceil((hi.x - lo.x) / cell) + 1, ny = Math.ceil((hi.y - lo.y) / cell) + 1, nz = Math.ceil((hi.z - lo.z) / cell) + 1;
  const field = new Float32Array(nx * ny * nz).fill(1), raw = new Float32Array(nx * ny * nz).fill(1e3), owner = new Int16Array(nx * ny * nz).fill(-1);
  const at = (x, y, z) => x + nx * (y + ny * z);

  parts.forEach((p, pi) => {
    const [ax, ay, az] = p.a, [bx, by, bz] = p.b, sx = p.s?.[0] ?? 1, sz = p.s?.[1] ?? 1, k = p.k ?? 0.03;
    const dx = bx - ax, dy = by - ay, dz = bz - az, dd = dx * dx + dy * dy + dz * dz || 1e-9;
    const R = Math.max(p.ra, p.rb), mx = R * Math.max(1, sx) + k + cell * 2, my = R + k + cell * 2, mz = R * Math.max(1, sz) + k + cell * 2;
    const x0 = Math.max(0, Math.floor((Math.min(ax, bx) - mx - lo.x) / cell)), x1 = Math.min(nx - 1, Math.ceil((Math.max(ax, bx) + mx - lo.x) / cell));
    const y0 = Math.max(0, Math.floor((Math.min(ay, by) - my - lo.y) / cell)), y1 = Math.min(ny - 1, Math.ceil((Math.max(ay, by) + my - lo.y) / cell));
    const z0 = Math.max(0, Math.floor((Math.min(az, bz) - mz - lo.z) / cell)), z1 = Math.min(nz - 1, Math.ceil((Math.max(az, bz) + mz - lo.z) / cell));
    for (let z = z0; z <= z1; z++) for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
      const px = lo.x + x * cell - ax, py = lo.y + y * cell - ay, pz = lo.z + z * cell - az;
      const t = Math.min(1, Math.max(0, (px * dx + py * dy + pz * dz) / dd));
      const ex = (px - dx * t) / sx, ey = py - dy * t, ez = (pz - dz * t) / sz;
      const d = (Math.sqrt(ex * ex + ey * ey + ez * ez) - (p.ra + (p.rb - p.ra) * t)) * Math.min(1, sx, sz);
      const i = at(x, y, z);
      if (p.sub) {
        const h = Math.max(k - Math.abs(field[i] + d), 0) / k;
        field[i] = Math.max(field[i], -d) + h * h * k * 0.25;
        if (d < cell && p.c) owner[i] = pi;
        continue;
      }
      const h = Math.max(k - Math.abs(field[i] - d), 0) / k;
      field[i] = Math.min(field[i], d) - h * h * k * 0.25;
      const bias = d - (p.over ?? 0);
      if (bias < raw[i]) { raw[i] = bias; owner[i] = pi; }
    }
  });

  // surface nets
  const vid = new Int32Array(nx * ny * nz).fill(-1), pos = [], own = [], idx = [];
  const corner = [0, 1, nx, nx + 1, nx * ny, nx * ny + 1, nx * ny + nx, nx * ny + nx + 1];
  const edges = [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
  for (let z = 0; z < nz - 1; z++) for (let y = 0; y < ny - 1; y++) for (let x = 0; x < nx - 1; x++) {
    const i = at(x, y, z);
    let mask = 0;
    for (let c = 0; c < 8; c++) if (field[i + corner[c]] < 0) mask |= 1 << c;
    if (mask === 0 || mask === 255) continue;
    let sx = 0, sy = 0, sz = 0, n = 0;
    for (const [a, b] of edges) {
      const fa = field[i + corner[a]], fb = field[i + corner[b]];
      if ((fa < 0) === (fb < 0)) continue;
      const t = fa / (fa - fb);
      sx += (a & 1) + ((b & 1) - (a & 1)) * t;
      sy += (a >> 1 & 1) + ((b >> 1 & 1) - (a >> 1 & 1)) * t;
      sz += (a >> 2 & 1) + ((b >> 2 & 1) - (a >> 2 & 1)) * t;
      n++;
    }
    vid[i] = pos.length / 3;
    pos.push(lo.x + (x + sx / n) * cell, lo.y + (y + sy / n) * cell, lo.z + (z + sz / n) * cell);
    let o = -1, best = 1e9;
    for (let c = 0; c < 8; c++) { const j = i + corner[c]; if (owner[j] >= 0 && Math.abs(field[j]) < best) { best = Math.abs(field[j]); o = owner[j]; } }
    own.push(o);
  }
  const quad = (a, b, c, d, flip) => { if (a < 0 || b < 0 || c < 0 || d < 0) return; flip ? idx.push(a, c, b, a, d, c) : idx.push(a, b, c, a, c, d); };
  for (let z = 1; z < nz - 1; z++) for (let y = 1; y < ny - 1; y++) for (let x = 1; x < nx - 1; x++) {
    const i = at(x, y, z), s = field[i] < 0;
    if (s !== field[i + 1] < 0) quad(vid[i - nx - nx * ny], vid[i - nx * ny], vid[i], vid[i - nx], !s);
    if (s !== field[i + nx] < 0) quad(vid[i - 1 - nx * ny], vid[i - nx * ny], vid[i], vid[i - 1], s);
    if (s !== field[i + nx * ny] < 0) quad(vid[i - 1 - nx], vid[i - nx], vid[i], vid[i - 1], !s);
  }

  // skeleton
  const names = Object.keys(bones), index = Object.fromEntries(names.map((n, i) => [n, i]));
  const boneObjs = names.map((n) => { const b = new THREE.Bone(); b.name = n; return b; });
  names.forEach((n, i) => {
    const { parent, pos: p } = bones[n], q = parent ? bones[parent].pos : [0, 0, 0];
    boneObjs[i].position.set(p[0] - q[0], p[1] - q[1], p[2] - q[2]);
    if (parent) boneObjs[index[parent]].add(boneObjs[i]);
  });
  const kids = names.map((n) => names.filter((m) => bones[m].parent === n).map((m) => index[m]));

  // weights: the owning bone blends into its parent and children near the joints
  const count = pos.length / 3, si = new Uint16Array(count * 4), sw = new Float32Array(count * 4), col = new Float32Array(count * 3), kind = stuff && new Float32Array(count * 3);
  const c0 = new THREE.Color(), noise = (x, y, z) => { const n = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return n - Math.floor(n); };
  const smooth = (x, y, z) => (Math.sin(x * 23 + 1.3) * Math.sin(y * 19 + z * 11) + Math.sin(y * 41 + x * 13) * Math.sin(z * 37 + 2)) * 0.5;
  for (let v = 0; v < count; v++) {
    const p = parts[Math.max(0, own[v])], b = index[p.bone], x = pos[v * 3], y = pos[v * 3 + 1], z = pos[v * 3 + 2];
    const inf = [[b, 1]];
    const blend = p.blend ?? 0.07;
    const near = (j) => { const q = bones[names[j]].pos; return Math.hypot(x - q[0], y - q[1], z - q[2]); };
    if (!p.rigid) {
      const par = bones[p.bone].parent;
      if (par) { const w = 0.5 * Math.max(0, 1 - near(b) / (blend * 2)); if (w > 0) inf.push([index[par], w / (1 - w)]); }
      for (const j of kids[b]) { const w = 0.5 * Math.max(0, 1 - near(j) / (blend * 2)); if (w > 0) inf.push([j, w / (1 - w)]); }
    }
    inf.sort((m, n) => n[1] - m[1]).length = Math.min(4, inf.length);
    const sum = inf.reduce((s, e) => s + e[1], 0);
    inf.forEach(([j, w], n) => { si[v * 4 + n] = j; sw[v * 4 + n] = w / sum; });
    if (stuff) kind.set(stuff(p), v * 3);
    c0.set(p.c ?? '#888');
    const g = 1 + 0.16 * smooth(x, y, z) + 0.10 * (noise(x, y, z) - 0.5);
    c0.multiplyScalar(g);
    paint?.(c0, x, y, z, p, smooth, noise);
    col.set([c0.r, c0.g, c0.b], v * 3);
  }
  // soften the saw-toothed borders between materials: every vertex drifts towards the mean of its neighbours
  const relax = (A, n) => { for (; n--;) { const S = new Float32Array(A.length), N = new Uint16Array(count); for (let i = 0; i < idx.length; i += 3) for (let e = 0; e < 3; e++) { const p = idx[i + e], q = idx[i + (e + 1) % 3]; N[p]++; for (let c = 0; c < 3; c++) S[p * 3 + c] += A[q * 3 + c]; } for (let v = 0; v < count; v++) if (N[v]) for (let c = 0; c < 3; c++) A[v * 3 + c] = (A[v * 3 + c] + S[v * 3 + c] / N[v]) / 2; } };
  if (cell > 0.005) { relax(col, 1); if (kind) relax(kind, 1); }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  geo.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4));
  geo.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4));
  if (stuff) geo.setAttribute('stuff', new THREE.BufferAttribute(kind, 3));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  // creases darken: march a little way out along the normal and see how close the rest of the body still is
  const nor = geo.attributes.normal.array, tri = (x, y, z) => { x = Math.min(nx - 2, Math.max(0, (x - lo.x) / cell)); y = Math.min(ny - 2, Math.max(0, (y - lo.y) / cell)); z = Math.min(nz - 2, Math.max(0, (z - lo.z) / cell)); const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), u = x - i, v = y - j, w = z - k, o = at(i, j, k), L = (o) => (field[o] * (1 - u) + field[o + 1] * u) * (1 - v) + (field[o + nx] * (1 - u) + field[o + nx + 1] * u) * v; return L(o) * (1 - w) + L(o + nx * ny) * w; };
  for (let v = 0; v < count; v++) { const q = v * 3; let a = 0; for (const [d, g] of [[0.018, 0.5], [0.045, 0.32], [0.09, 0.18]]) a += g * Math.min(1, Math.max(0, tri(pos[q] + nor[q] * d, pos[q + 1] + nor[q + 1] * d, pos[q + 2] + nor[q + 2] * d) / d)); a = 0.30 + 0.70 * Math.min(1, a * 1.12); for (let c = 0; c < 3; c++) col[q + c] *= a; }
  return { geo, bones, names };
}

/** Heads need more detail than a torso: build them on a finer grid and join both meshes on one skeleton. */
export function buildFigure(o, fine = o.fine ?? 0.0055) {
  const head = o.parts.filter((p) => p.bone === 'head'), neck = o.parts.filter((p) => p.bone === 'neck'), a = buildBody({ ...o, parts: o.parts.filter((p) => p.bone !== 'head') }), b = buildBody({ ...o, parts: [...neck, ...head], cell: fine });
  const geo = new THREE.BufferGeometry(), n = a.geo.attributes.position.count;
  for (const [k, A] of Object.entries(a.geo.attributes)) { const B = b.geo.attributes[k], v = new A.array.constructor(A.array.length + B.array.length); v.set(A.array); v.set(B.array, A.array.length); geo.setAttribute(k, new THREE.BufferAttribute(v, A.itemSize)); }
  geo.setIndex([...a.geo.index.array, ...Array.from(b.geo.index.array, (i) => i + n)]); return { ...a, geo };
}

/** Instantiate a built body: fresh skeleton, shared geometry. */
export function instantiate(proto, material) {
  const { bones, names, geo } = proto, index = Object.fromEntries(names.map((n, i) => [n, i]));
  const objs = names.map((n) => { const b = new THREE.Bone(); b.name = n; return b; });
  const root = new THREE.Group(), map = {};
  names.forEach((n, i) => {
    const { parent, pos: p } = bones[n], q = parent ? bones[parent].pos : [0, 0, 0];
    objs[i].position.set(p[0] - q[0], p[1] - q[1], p[2] - q[2]);
    objs[i].userData.rest = objs[i].position.clone();
    map[n] = objs[i];
    parent ? objs[index[parent]].add(objs[i]) : root.add(objs[i]);
  });
  const mesh = new THREE.SkinnedMesh(geo, material);
  root.add(mesh);
  root.updateMatrixWorld(true);
  mesh.bind(new THREE.Skeleton(objs));
  mesh.castShadow = mesh.receiveShadow = true;
  mesh.frustumCulled = false;
  return { root, mesh, b: map };
}
