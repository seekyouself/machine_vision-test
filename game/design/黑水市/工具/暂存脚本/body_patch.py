W='/home/user/machine_vision-test/game/web/src/'
def edit(f,rs):
    s=open(W+f).read()
    for a,b in rs:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(W+f,'w').write(s)
edit('body.js',[
("  const geo = new THREE.BufferGeometry();\n  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));","""  // soften the saw-toothed borders between materials: every vertex drifts towards the mean of its neighbours
  const relax = (A, n) => { for (; n--;) { const S = new Float32Array(A.length), N = new Uint16Array(count); for (let i = 0; i < idx.length; i += 3) for (let e = 0; e < 3; e++) { const p = idx[i + e], q = idx[i + (e + 1) % 3]; N[p]++; for (let c = 0; c < 3; c++) S[p * 3 + c] += A[q * 3 + c]; } for (let v = 0; v < count; v++) if (N[v]) for (let c = 0; c < 3; c++) A[v * 3 + c] = (A[v * 3 + c] + S[v * 3 + c] / N[v]) / 2; } };
  relax(col, 2); if (kind) relax(kind, 2);
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));"""),
("  geo.computeVertexNormals();\n  return { geo, bones, names };","""  geo.computeVertexNormals();
  // creases darken: march a little way out along the normal and see how close the rest of the body still is
  const nor = geo.attributes.normal.array, tri = (x, y, z) => { x = Math.min(nx - 2, Math.max(0, (x - lo.x) / cell)); y = Math.min(ny - 2, Math.max(0, (y - lo.y) / cell)); z = Math.min(nz - 2, Math.max(0, (z - lo.z) / cell)); const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), u = x - i, v = y - j, w = z - k, o = at(i, j, k), L = (o) => (field[o] * (1 - u) + field[o + 1] * u) * (1 - v) + (field[o + nx] * (1 - u) + field[o + nx + 1] * u) * v; return L(o) * (1 - w) + L(o + nx * ny) * w; };
  for (let v = 0; v < count; v++) { const q = v * 3; let a = 0; for (const [d, g] of [[0.018, 0.5], [0.045, 0.32], [0.09, 0.18]]) a += g * Math.min(1, Math.max(0, tri(pos[q] + nor[q] * d, pos[q + 1] + nor[q + 1] * d, pos[q + 2] + nor[q + 2] * d) / d)); a = 0.30 + 0.70 * Math.min(1, a * 1.12); for (let c = 0; c < 3; c++) col[q + c] *= a; }
  return { geo, bones, names };"""),
("export function buildFigure(o, fine = 0.0058)","export function buildFigure(o, fine = o.fine ?? 0.0055)"),
])
s=open(W+'models.js').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# hanging cloth is laid down before the legs and cut off flat, so it has an open edge
i=s.index("    if (o.skirt) {  "); j=s.index("    add('thigh' + s, off(hp, 0, 0.0, 0), off(hp, (kn[0]",i); s=s[:i]+s[j:]
i=s.index("  if (o.hem) for (const m of [1, -1])"); j=s.index("\n",i); s=s[:i]+s[j+1:]
r("  // limbs\n","""  // hanging cloth goes on before the legs and is cut off flat, so that it has an open edge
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
""")
# a mouth and a brow that follow the curve of the face
i=s.index("  add('head', H(-0.017, 0.040, o.gape"); j=s.index("  if (o.gape) add('head', H(-0.012, 0.030",i)
s=s[:i]+"""  if (o.gape) add('head', H(-0.017, 0.040, 0.104), H(0.017, 0.040, 0.104), 0.007, 0.007, o.lips ?? o.skin, { sub: true, k: 0.012, ...hr });
  else for (const m of [1, -1]) {
    add('head', H(0, 0.0435, 0.0965), H(0.019 * m, 0.0425, 0.0870), 0.0042, 0.0022, o.lips, { k: 0.004, over: 0.0012, ...hr }); add('head', H(0, 0.0355, 0.0960), H(0.016 * m, 0.0385, 0.0870), 0.0050, 0.0022, o.lips, { k: 0.004, over: 0.0012, ...hr });
    add('head', H(0.016 * m, 0.1325, 0.1025), H(0.048 * m, 0.1345, 0.0880), 0.0030, 0.0018, o.brow ?? o.hair, { k: 0.004, over: 0.0004, ...hr }); add('head', H(0.022 * m, 0.1165, 0.0930), H(0.046 * m, 0.1165, 0.0850), 0.0056, 0.0050, o.skin, { k: 0.004, ...hr });
  }
"""+s[j:]
r("lips: '#8f5a4e'","lips: '#9c6656', brow: '#5a4030'"); r("socket: '#8c6656'","socket: '#a07a66'")
r("cell: def.cell ?? 0.0135,","cell: def.cell ?? 0.0115, fine: kind === 'player' ? 0.0044 : undefined,"); r("player: { bones: [1, 0.94], cell: 0.0105","player: { bones: [1, 0.94], cell: 0.0095")
# the core: wet, veined, half sunk in the chest
i=s.index("  if (kind === 'tyrant') { const o"); j=s.index("\n",i)
s=s[:i]+"""  if (kind === 'tyrant') {
    const g2 = new THREE.IcosahedronGeometry(0.085, 5), P = g2.attributes.position, C2 = []; for (let i = 0; i < P.count; i++) { const [x, y, z] = [P.getX(i), P.getY(i), P.getZ(i)], n = Math.sin(x * 70 + Math.sin(y * 55) * 2) * Math.sin(y * 62 + z * 40), v = Math.max(0, 1 - Math.abs(n) * 5); P.setXYZ(i, x * (1 + n * 0.07 + v * 0.05), y * (1.2 + n * 0.07), z * (0.72 + n * 0.05)); C2.push(0.55 - v * 0.42, 0.10 - v * 0.08, 0.03 - v * 0.02); }
    g2.setAttribute('color', new THREE.Float32BufferAttribute(C2, 3)); g2.computeVertexNormals(); const m2 = new THREE.MeshStandardMaterial({ vertexColors: true, emissive: '#ff4a10', emissiveIntensity: 0.35, roughness: 0.18 }); m2.onBeforeCompile = (q) => { q.fragmentShader = q.fragmentShader.replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance *= vColor.rgb * vColor.rgb * 5.0;'); };
    const o = new THREE.Mesh(g2, m2); o.position.set(0.03, 0.09, 0.185); c.b.chest.add(o); c.core = o;
  }"""+s[j:]
open(W+'models.js','w').write(s)
edit('anim.js',[("0.05, 0, run ? 0.02 : -0.10)","0.05, 0, run ? 0.02 : -0.19)"),("0.07, 0, run ? -0.02 : 0.10)","0.07, 0, run ? -0.02 : 0.19)"),("co * 0.14, 0, 0.04)","co * 0.14, 0, -0.14)"),("co * 0.14, 0, -0.04)","co * 0.14, 0, 0.12)")])
