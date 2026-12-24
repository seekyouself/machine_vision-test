"""Turns sculpted parts into one game figure: skin weights, low mesh, atlas, baked colour / normal / surface maps, binary export."""
import json, struct, time, numpy as np, bpy
from scipy.spatial import cKDTree
from scipy.ndimage import distance_transform_edt, map_coordinates
from geo import *
from cloth import bmesh, arrays, decimate, clip, compact, biggest

def subdivide(v, f, lv=1, extra=None, smooth_=True):
    """Loop-like refinement through Blender; `extra` (n,3) arrays ride along."""
    out = []
    for a in [v] + ([extra] if extra is not None else []):
        o = bmesh('s', a, f); m = o.modifiers.new('s', 'SUBSURF'); m.levels = lv; m.subdivision_type = 'CATMULL_CLARK' if smooth_ else 'SIMPLE'; m.boundary_smooth = 'PRESERVE_CORNERS'; r = arrays(o); out.append(r[0]); F = r[1]; bpy.data.objects.remove(o)
    return (out[0], F, out[1]) if extra is not None else (out[0], F)

def bvh(parts):
    from mathutils.bvhtree import BVHTree; V, F, n = [], [], 0
    for v, f in parts: V.append(v); F.append(f + n); n += len(v)
    return BVHTree.FromPolygons(np.concatenate(V).tolist(), np.concatenate(F).tolist())

class Figure:
    def __init__(s, name, B, body, sex='m'):
        s.name, s.B, s.parts, s.sex, s.t0 = name, B, [], sex, time.time(); s.body = body; s.h = B['hips'][1][1] / .95; s.w = B['armL'][1][0] / .178 if 'armL' in B else 1; s.weight_fields()
    def log(s, *a): print(s.name, *a, round(time.time() - s.t0, 1), flush=True)
    def add(s, name, v, f, tris, paint, dens=1.0, rest=None, bone=None, attrs=None, lo=None, hair=False, spread=None):
        """One part. dens = texture share relative to the body; bone pins it rigidly; spread softens left/right for skirts."""
        s.parts.append(dict(name=name, v=v, f=f, tris=tris, paint=paint, dens=dens, rest=v if rest is None else rest, bone=bone, attrs=attrs or {}, lo=lo, hair=hair, spread=spread))
    # ---- weights
    def weight_fields(s):
        from body import torso, part_arms; B = s.B; lo, hi = s.body['lo'], s.body['hi']; s.ft = Field(lo, hi, .012); torso(s.ft, B, s.sex, **s.body.get('torso', {})); s.fa = {}; t = s.body.get('torso', {}); from body import side; ar = s.body.get('limbs', {}).get('arm', 1); l_ = s.body.get('limbs', {}).get('leg', 1); g_ = 1
        if t.get('fat', 0) or t.get('bulk', 1) > 1.2: part_arms(s.ft, B, s.body.get('limbs', {}).get('arm', 1.0))
        for k in 'LR': s.ft.cap(B['thigh' + k][1], B['shin' + k][1], .075 * l_, .055 * l_, k=0)
        for m, k in ((1, 'L'), (-1, 'R')):
            f = Field(lo, hi, .012); a_ = max(1, side(ar, k)); g_ = max(1, side(s.body.get('hand', 1), k))
            for a, b, r in (('arm', 'fore', .045 * a_), ('fore', 'hand', .036 * a_), ('hand', 'tip', .036 * g_)):
                if a + k in B: f.cap(B[a + k][1], B[b + k][1], r, r * .8, k=0)
            s.fa[k] = f
    def weights(s, P, spread=None):
        B = {k: b for k, (a, b) in s.B.items()}; h = s.h; n = len(P); W = {}; y = P[:, 1] / h; x = P[:, 0]
        c = lambda a, b, v: ss(a, b, v); hip = 1 - c(1.00, 1.10, y); spi = c(1.00, 1.10, y) * (1 - c(1.16, 1.30, y)); che = c(1.16, 1.30, y) * (1 - c(1.435, 1.485, y)); nec = c(1.435, 1.485, y) * (1 - c(1.505, 1.575, y)); hea = c(1.505, 1.575, y)
        T = dict(hips=hip, spine=spi, chest=che, neck=nec, head=hea); arm_total = np.zeros(n)
        for k, m in (('L', 1), ('R', -1)):
            A, E, H = B['arm' + k], B['fore' + k], B['hand' + k]; G, Q, TH = B['fing' + k], B['tip' + k], B['thum' + k]; u = unit(E - A); al = (P - A) @ u; dA, dT = s.fa[k].at(P), s.ft.at(P)
            near = c(-.020, .026, dT - dA) * (x * m > .02) * c(.049, .036, dA); reach = c(-.055, .060, al); mem = near * reach; mem = np.where(al > .16, c(-.006, .006, dT - dA) * c(.040, .030, dA) * (x * m > .10 * s.w), mem); mem = mem * 0 + 1 if getattr(s, 'only', '') == k else mem
            u2 = unit(H - E); bis = unit(u + u2); e = c(-.034, .034, (P - E) @ bis); w = c(-.022, .022, (P - H) @ u2); g = c(-.009, .009, (P - G) @ u2); q = c(-.008, .008, (P - Q) @ u2)
            thax = unit(TH + u2 * .06 + [0, 0, .03] - TH); th = c(-.004, .014, (P - TH) @ unit(np.array([0, 0, 1.0]) * .8 + u2 * .5)) * c(.018, .030, (P - H)[:, 2] - ((P - H) @ u2) * .10) * (1 - c(.085, .11, (P - H) @ u2)); th = th * w
            W['arm' + k] = mem * (1 - e); W['fore' + k] = mem * e * (1 - w); r = mem * e * w; W['thum' + k] = r * th; r = r * (1 - th); W['hand' + k] = r * (1 - g); W['fing' + k] = r * g * (1 - q); W['tip' + k] = r * g * q; arm_total += mem
            cl = c(.045, .150 * s.w, x * m) * c(1.26, 1.40, y) * .75 * (1 - mem); W['clav' + k] = cl * (che > 0); arm_total += W['clav' + k]
            Th, K, F, To = B['thigh' + k], B['shin' + k], B['foot' + k], B['toe' + k]; sp = spread or .022; side = c(-sp, sp, x * m); l = c(.055, -.075, (P[:, 1] - Th[1]) / h + .10 * np.clip(.09 - x * m, 0, .09)) * side; ax = unit(F - K); kn = c(-.052, .052, (P - K) @ unit(unit(K - Th) + ax)); an = c(-.030, .030, (P - F) @ unit(ax + [0, 0, .35])); to = c(-.02, .02, P[:, 2] - To[2]) * (P[:, 1] < .09 * h)
            W['thigh' + k] = l * (1 - kn); W['shin' + k] = l * kn * (1 - an); W['foot' + k] = l * kn * an * (1 - to); W['toe' + k] = l * kn * an * to
        leg = sum(W[k + z] for k in ('thigh', 'shin', 'foot', 'toe') for z in 'LR'); arm_total = np.clip(arm_total, 0, 1)
        for k in W: W[k] = W[k] * (1 - arm_total) if k[:-1] in ('thigh', 'shin', 'foot', 'toe') else W[k]
        rest = np.clip(1 - arm_total - leg * (1 - arm_total), 0, 1)
        for k in T: W[k] = W.get(k, 0) + T[k] * rest
        if 'jaw' in B:
            J = B['jaw']; d = P - B['head']; W['jaw'] = np.zeros(n)
        N = list(s.B); M = np.stack([np.broadcast_to(W.get(k, 0), n) for k in N], 1).astype(f32); return M
    def finish(s, out, res=1024, ss_=2, quality=82, hair_rgb=None):
        from paint import AO; names = list(s.B)
        # ambient occlusion on the sculpt
        hi = [p for p in s.parts if not p['hair']]; AO(hi); s.log('ao')
        lows = []
        for p in hi:
            v, f = p['lo'] if p['lo'] is not None else (decimate(p['v'], p['f'], p['tris']) if p['tris'] < len(p['f']) else (p['v'], p['f'])); p['lv'], p['lf'] = v, f
        s.log('low', sum(len(p['lf']) for p in hi)); U = atlas(hi); s.log('uv')
        R = res * ss_; C = np.zeros((R, R, 3), f32); N = np.zeros((R, R, 3), f32); N[..., 2] = 1; S = np.zeros((R, R, 3), f32); S[..., 1] = .8; mask = np.zeros((R, R), bool); Hm = np.zeros((R, R), f32)
        geo = []; layers = {}                                                                  # a layer is a mesh of its own that the game can take off
        for p, uv in zip(hi, U):
            v, f = p['lv'], p['lf']; ln = normals(v, f); idx, bary, tri = raster(uv, R)
            if not len(idx): continue
            Fv = f[tri]; P = (v[Fv] * bary[..., None]).sum(1); Ln = unit((ln[Fv] * bary[..., None]).sum(1)); hn = p['n'] if 'n' in p else normals(p['v'], p['f']); D, I = cKDTree(p['v']).query(P + 0 * Ln, k=4, workers=-1); wt = 1 / (D ** 2 + 2.5e-7) * np.maximum((hn[I] * Ln[:, None]).sum(2), .02); wt /= wt.sum(1, keepdims=True); pick = lambda a: (a[I] * (wt[..., None] if a.ndim > 1 else wt)).sum(1)
            Hn = unit(pick(hn)); Hp = pick(p['v']); slide = P - Hp; slide = slide - Ln * (slide * Ln).sum(1)[:, None]; slide *= np.minimum(1, .02 / np.maximum(np.linalg.norm(slide, axis=1), 1e-9))[:, None]; q = dict(P=Hp + slide, N=Hn, rest=pick(p['rest']) + slide, ao=pick(p['ao']), **{k: pick(a) for k, a in p['attrs'].items()}); r = p['paint'](q)
            from paint import mat_of; mt = r.get('mat', mat_of(p['name'])); mv = np.broadcast_to(mt, len(P))[cKDTree(P).query(v)[1]] if np.ndim(mt) else np.full(len(v), mt)
            iy, ix = idx // R, idx % R; C[iy, ix] = np.clip(r['col'], 0, 1); S[iy, ix, 0] = q['ao']; S[iy, ix, 1] = r.get('rough', .8); S[iy, ix, 2] = r.get('tint', 0); mask[iy, ix] = True
            # tangent frame exactly as the renderer rebuilds it from uv derivatives
            a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; ua, ub, uc = uv[:, 0], uv[:, 1], uv[:, 2]; du = np.stack([ub - ua, uc - ua], 2); det = du[:, 0, 0] * du[:, 1, 1] - du[:, 0, 1] * du[:, 1, 0]; det = np.where(np.abs(det) < 1e-14, 1e-14, det); e1, e2 = b - a, c - a
            gu = (e1 * du[:, 1, 1][:, None] - e2 * du[:, 1, 0][:, None]) / det[:, None]; gv = (e2 * du[:, 0, 0][:, None] - e1 * du[:, 0, 1][:, None]) / det[:, None]; Tn = gu[tri]; Bn = gv[tri]; Tn = unit(Tn - Ln * (Tn * Ln).sum(1)[:, None]); Bo = unit(Bn - Ln * (Bn * Ln).sum(1)[:, None])
            G = np.stack([(Tn * Ln).sum(1) * 0 + (Hn * Tn).sum(1), (Hn * Bo).sum(1), (Hn * Ln).sum(1)], 1); sk = (Tn * Bo).sum(1); k = 1 / np.maximum(1 - sk ** 2, .05); G = np.stack([(G[:, 0] - sk * G[:, 1]) * k, (G[:, 1] - sk * G[:, 0]) * k, np.maximum(G[:, 2], .15)], 1); N[iy, ix] = unit(G)
            if 'h' in r: Hm[iy, ix] = r['h'] * R / np.maximum(np.linalg.norm(gu[tri], axis=1), 1e-6)             # height in texels
            s.only = p['name'][-1] if p['name'] in ('handL', 'handR') else ''; M = s.weights(s.bare[1][s.bare[0].query(v)[1]] if p['name'] == 'body' and hasattr(s, 'bare') else p['rest'][cKDTree(p['v']).query(v)[1]] if len(p['rest']) == len(p['v']) and not s.only else v, p['spread']); s.only = ''
            hand_ = p['name'].startswith('hand'); ban = [i for i, n in enumerate(names) if (not n.startswith(('fore', 'hand', 'fing', 'tip', 'thum')) if hand_ else (p.get('noarm') or p['name'].startswith(('trousers', 'belt', 'boot', 'knee'))) and n.startswith(('arm', 'fore', 'hand', 'fing', 'tip', 'thum')))]
            if hand_: M[:, names.index('hand' + p['name'][-1])] += .02
            elif ban: M[:, names.index('chest')] += .001
            M[:, ban] = 0; M /= np.maximum(M.sum(1, keepdims=True), 1e-6)
            if p['bone']: M[:] = 0; M[:, names.index(p['bone'])] = 1
            if p.get('wfix'): p['wfix'](v, M, names)
            (layers.setdefault(p['layer'], []) if p.get('layer') else geo).append((v, ln, uv, f, M, mv))
        s.log('baked')
        di, (jy, jx) = distance_transform_edt(~mask, return_indices=True); Hf = Hm[jy, jx]; gx = (np.roll(Hf, -1, 1) - np.roll(Hf, 1, 1)) * .5; gy = (np.roll(Hf, -1, 0) - np.roll(Hf, 1, 0)) * .5; same = mask & np.roll(mask, 1, 0) & np.roll(mask, -1, 0) & np.roll(mask, 1, 1) & np.roll(mask, -1, 1); N[..., 0] -= gx * same; N[..., 1] -= gy * same; N = unit(N); C, N, S = C[jy, jx], N[jy, jx], S[jy, jx]
        from PIL import Image; down = lambda A: A.reshape(res, ss_, res, ss_, 3).mean((1, 3)); img = lambda A: Image.fromarray((np.clip(A[::-1], 0, 1) * 255 + .5).astype(np.uint8)); N = unit(down(N)) * .5 + .5
        img(down(C)).save(f'{out}/{s.name}_c.webp', quality=quality, method=6); img(N).save(f'{out}/{s.name}_n.webp', quality=quality + 4, method=6); img(down(S)).save(f'{out}/{s.name}_s.webp', quality=quality - 8, method=6)
        meshes = [weld(geo)]; s.tags = ['']
        hp = [p for p in s.parts if p['hair']]
        if hp:
            g = []
            for p in hp:
                M = s.weights(p['v']); 
                if p['bone']: M[:] = 0; M[:, names.index(p['bone'])] = 1
                if p.get('wfix'): p['wfix'](p['v'], M, names)
                g.append((p['v'], p['attrs']['n'], p['attrs']['uv'][p['f']], p['f'], M, np.zeros(len(p['v']))))
            meshes.append(weld(g)); s.tags.append('hair')
        for k, g in layers.items(): meshes.append(weld(g)); s.tags.append(k)
        write(f'{out}/{s.name}.bin', s, names, meshes); s.log('written', [len(m[0]) for m in meshes], [len(m[4]) // 3 for m in meshes])

def raster(uv, R):
    """Texel index, barycentric weights and triangle for every texel centre covered by the uv triangles (n,3,2)."""
    T = uv * R - .5; lo = np.maximum(np.ceil(T.min(1) - .01).astype(int), 0); hi = np.minimum(np.floor(T.max(1) + .01).astype(int), R - 1); I, B, K = [], [], []
    for t in range(len(T)):
        x0, y0 = lo[t]; x1, y1 = hi[t]
        if x1 < x0 or y1 < y0: continue
        (ax, ay), (bx, by), (cx, cy) = T[t]; d = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
        if abs(d) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); X, Y = X.ravel(), Y.ravel(); w1 = ((X - ax) * (cy - ay) - (cx - ax) * (Y - ay)) / d; w2 = ((bx - ax) * (Y - ay) - (X - ax) * (by - ay)) / d; w0 = 1 - w1 - w2; k = (w0 > -.02) & (w1 > -.02) & (w2 > -.02)
        if k.any(): I.append(Y[k] * R + X[k]); B.append(np.stack([w0[k], w1[k], w2[k]], 1)); K.append(np.full(k.sum(), t))
    if not I: return np.zeros(0, int), np.zeros((0, 3)), np.zeros(0, int)
    return np.concatenate(I), np.concatenate(B), np.concatenate(K)

def atlas(parts, margin=.0035):
    """Unwrap every low mesh, weight islands by the part's texture share, pack all together. Returns per part (tris,3,2)."""
    obs = []
    for p in parts: o = bmesh(p['name'], p['lv'], p['lf']); o.data.uv_layers.new(name='uv'); obs.append(o)
    for o in bpy.context.scene.objects: o.select_set(False)
    for o, p in zip(obs, parts):
        o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.25, island_margin=0, area_weight=.3); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
        u = np.empty(len(o.data.loops) * 2); L = o.data.uv_layers[0].data; L.foreach_get('uv', u); q = u.reshape(-1, 3, 2); v = p['lv'][p['lf']]; A = np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1).sum(); a = np.abs(np.cross(np.c_[q[:, 1] - q[:, 0], np.zeros(len(q))], np.c_[q[:, 2] - q[:, 0], np.zeros(len(q))])[:, 2]).sum(); L.foreach_set('uv', (u * np.sqrt(A / max(a, 1e-9)) * p['dens']))
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True, margin=margin, margin_method='ADD', shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT'); out = []
    for o in obs: u = np.empty(len(o.data.loops) * 2); o.data.uv_layers[0].data.foreach_get('uv', u); vi = np.empty(len(o.data.loops), int); o.data.loops.foreach_get('vertex_index', vi); out.append(u.reshape(-1, 3, 2))
    for o, p in zip(obs, parts): vi = np.empty(len(o.data.loops), int); o.data.loops.foreach_get('vertex_index', vi); p['lf'] = vi.reshape(-1, 3); bpy.data.objects.remove(o)
    return out

def weld(geo):
    """Corners -> unique vertices (position, normal, uv, 4 strongest weights)."""
    P, N, U, J, Wt, I, K, n = [], [], [], [], [], [], [], 0
    for v, ln, uv, f, M, mv in geo:
        c = f.ravel(); key = np.c_[c, np.round(uv.reshape(-1, 2) * 65535).astype(int)]; u, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); vi = u[:, 0]; K.append(mv[vi]); P.append(v[vi]); N.append(ln[vi]); U.append(uv.reshape(-1, 2)[first]); m = M[vi]; o = np.argsort(-m, 1)[:, :4]; w = np.take_along_axis(m, o, 1); w[w < .01] = 0; w /= np.maximum(w.sum(1, keepdims=True), 1e-6); J.append(o); Wt.append(w); I.append(inv.ravel() + n); n += len(u)
    return [np.concatenate(a) for a in (P, N, U, np.zeros((0,)) if 0 else J, I)][:4] + [np.concatenate(I), np.concatenate(Wt), np.concatenate(K)]

def write(path, s, names, meshes):
    """Layout: u32 header length, JSON header, then quantised buffers (4-byte aligned)."""
    buf = b''; info = []
    for (P, N, U, J, I, W, K), tag in zip(meshes, s.tags):
        lo, hi = P.min(0), P.max(0); e = {'n': len(P), 'i': len(I), 'lo': [round(float(x), 5) for x in lo], 'hi': [round(float(x), 5) for x in hi], 'at': len(buf), 'mat': 1, **({'tag': tag} if tag else {})}
        w = np.round(W * 255).astype(int); w[:, 0] += 255 - w.sum(1)
        for a in (np.round((P - lo) / (hi - lo) * 65535).astype('<u2'), np.round(U * 65535).astype('<u2'), np.round(N * 127).astype('i1'), J.astype('u1'), np.clip(w, 0, 255).astype('u1'), I.astype('<u2' if len(P) < 65536 else '<u4'), K.astype('u1')): b = a.tobytes(); buf += b + b'\0' * (-len(b) % 4)
        info.append(e)
    h = json.dumps({'bones': [[n, s.B[n][0], [round(float(x), 4) for x in s.B[n][1]]] for n in names], 'meshes': info, **getattr(s, 'meta', {})}).encode(); h += b' ' * (-len(h) % 4); open(path, 'wb').write(struct.pack('<I', len(h)) + h + buf)
