"""Garments: shells taken from the body's distance field, cut open, then dropped onto the body with a cloth simulation."""
import numpy as np, bpy
from geo import *

def clip(v, f, g, attrs=()):
    """Keep the part where g > 0, cutting triangles exactly on the border."""
    s = g > 0; k = s[f].sum(1); out = [f[k == 3]]; V = [v]; A = [[a] for a in attrs]; G = [g]; n = len(v); cache = {}; new = []
    def mid(a, b):
        nonlocal n; key = (min(a, b), max(a, b))
        if key not in cache: cache[key] = n; new.append((a, b, g[a] / (g[a] - g[b]))); n += 1
        return cache[key]
    ex = []
    for t in f[(k == 1) | (k == 2)]:
        q = s[t]; r = int(np.argmax(q)) if q.sum() == 1 else int(np.argmin(q)); a, b, c = t[r], t[(r + 1) % 3], t[(r + 2) % 3]; p, w = mid(a, b), mid(a, c)
        if q.sum() == 1: ex.append((a, p, w))
        else: ex += [(p, b, c), (p, c, w)]
    if new: N = np.array([(a, b) for a, b, _ in new]); t = np.array([x[2] for x in new])[:, None]; V.append(v[N[:, 0]] * (1 - t) + v[N[:, 1]] * t); [A[i].append(a[N[:, 0]] * ((1 - t) if a.ndim > 1 else (1 - t[:, 0])) + a[N[:, 1]] * (t if a.ndim > 1 else t[:, 0])) for i, a in enumerate(attrs)]
    V = np.concatenate(V); F = np.concatenate([out[0], np.array(ex, int).reshape(-1, 3)]); A = [np.concatenate(a) for a in A]; return compact(V, F, A)

def compact(V, F, A=()):
    u, i = np.unique(F, return_inverse=True); return V[u], i.reshape(-1, 3), [a[u] for a in A]

def biggest(v, f, keep=1, minv=200):
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components; n = len(v); _, l = connected_components(sp.csr_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), (n, n)), directed=False); c = np.bincount(l); ok = np.isin(l, np.argsort(-c)[:keep]) & (c[l] >= min(minv, c.max())); return f[ok[f[:, 0]]]

def bmesh(name, v, f):
    v = np.asarray(v); m = bpy.data.meshes.new(name); m.vertices.add(len(v)); m.vertices.foreach_set('co', np.c_[v[:, 0], -v[:, 2], v[:, 1]].ravel()); m.loops.add(len(f) * 3); m.loops.foreach_set('vertex_index', np.asarray(f).ravel()); m.polygons.add(len(f)); m.polygons.foreach_set('loop_start', np.arange(len(f)) * 3); m.update(calc_edges=True); m.validate(); m.polygons.foreach_set('use_smooth', [True] * len(m.polygons)); o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o); return o

def arrays(o, ev=True):
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh() if ev else o.data; e.calc_loop_triangles(); v = np.empty(len(e.vertices) * 3); e.vertices.foreach_get('co', v); t = np.empty(len(e.loop_triangles) * 3, int); e.loop_triangles.foreach_get('vertices', t); v = v.reshape(-1, 3); return np.c_[v[:, 0], v[:, 2], -v[:, 1]], t.reshape(-1, 3)

def decimate(v, f, n, sym=False):
    o = bmesh('d', v, f); d = o.modifiers.new('d', 'DECIMATE')
    e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); u, c = np.unique(e, axis=0, return_counts=True); b = np.unique(u[c == 1])          # keep open edges smooth
    if len(b): g = o.vertex_groups.new(name='k'); g.add(np.setdiff1d(np.arange(len(v)), b).tolist(), 1.0, 'REPLACE'); g.add(b.tolist(), .35, 'REPLACE'); d.vertex_group = 'k'; d.vertex_group_factor = 1.0
    d.ratio = min(1, n / len(f)); d.use_collapse_triangulate = True; r = arrays(o); bpy.data.objects.remove(o); return r

def remesh(v, f, size):
    """Even triangles of about the given edge length (keeps open borders)."""
    import bmesh as bm_; o = bmesh('r', v, f); b = bm_.new(); b.from_mesh(o.data)
    bm_.ops.remove_doubles(b, verts=b.verts, dist=size * .35); b.to_mesh(o.data); b.free(); r = arrays(o, False); bpy.data.objects.remove(o); return r

def drape(v, f, body, pin, frames=30, grow=.05, stiff=12, bend=.4, mass=.25, gap=.004, grav=1.0, press=0, selfc=True, wind=None):
    """Simulate. body: list of (v, f) colliders. pin: 0..1 per vertex. grow: how much more cloth there is than the shell shows."""
    import hashlib, os; key = hashlib.sha1(b''.join(np.round(np.asarray(a, float), 4).tobytes() for a in [v, f, pin] + [x for b in body for x in b]) + repr((frames, grow, stiff, bend, mass, gap, grav, press, selfc)).encode()).hexdigest()[:20]; store = os.environ.get('PEOPLE_CACHE'); file = store and f'{store}/{key}.npy'
    if file and os.path.exists(file): return np.load(file)
    s = bpy.context.scene; s.frame_set(1); s.gravity = (0, 0, -9.8 * grav); cols = []
    for bv, bf in body: c = bmesh('col', bv, bf); c.modifiers.new('c', 'COLLISION'); c.collision.thickness_outer = gap * .5; c.collision.cloth_friction = 12; cols.append(c)
    o = bmesh('cloth', v, f); g = o.vertex_groups.new(name='pin')
    for w in np.unique(np.round(pin, 1)):
        if w > 0: g.add(np.nonzero(np.round(pin, 1) == w)[0].tolist(), float(w), 'REPLACE')
    m = o.modifiers.new('c', 'CLOTH'); q = m.settings; q.quality = 6; q.mass = mass; q.tension_stiffness = q.compression_stiffness = stiff; q.shear_stiffness = stiff * .4; q.bending_stiffness = bend; q.vertex_group_mass = 'pin'; q.pin_stiffness = 1; q.shrink_min = -grow; q.air_damping = 2; q.tension_damping = q.compression_damping = 8
    if press: q.use_pressure = True; q.uniform_pressure_force = press
    c = m.collision_settings; c.collision_quality = 3; c.distance_min = gap; c.use_self_collision = selfc; c.self_distance_min = gap * .7; m.point_cache.frame_start = 1; m.point_cache.frame_end = frames + 1
    for i in range(1, frames + 1): s.frame_set(i)
    out, _ = arrays(o); [bpy.data.objects.remove(x) for x in cols + [o]]; s.frame_set(1)
    bad = ~np.isfinite(out).all(1) | (np.linalg.norm(out - v, axis=1) > .25); out[bad] = v[bad]
    if file: os.makedirs(store, exist_ok=True); np.save(file, out)
    return out
