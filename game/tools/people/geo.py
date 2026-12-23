"""Sculpting in a distance field: numpy grids, smooth unions, lofted sections, marching cubes. Game space: x left, y up, z front, metres."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline, PchipInterpolator
from skimage.measure import marching_cubes
f32 = np.float32

def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def smax(a, b, k): return -smin(-a, -b, k)
def unit(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)

class Noise:
    """Smooth 3-D value noise, cheap enough for millions of points."""
    def __init__(s, seed=1, n=32): r = np.random.default_rng(seed); s.g = r.random((n, n, n)).astype(f32); s.n = n
    def __call__(s, p, f=1.0, oct=1, gain=.5):
        p = np.asarray(p, f32); out = 0; amp = 1; tot = 0
        for o in range(oct):
            q = p * f + o * 17.3; i = np.floor(q).astype(int); t = q - i; t = t * t * (3 - 2 * t); i %= s.n; j = (i + 1) % s.n; g = s.g; r = 0
            for c in range(8):
                a = [(j if c >> k & 1 else i)[..., k] for k in range(3)]; w = 1
                for k in range(3): w = w * (t[..., k] if c >> k & 1 else 1 - t[..., k])
                r = r + g[a[0], a[1], a[2]] * w
            out = out + r * amp; tot += amp; amp *= gain; f *= 2
        return out / tot

class Field:
    def __init__(s, lo, hi, cell):
        s.lo = np.array(lo, float); s.c = cell; s.n = np.ceil((np.array(hi) - s.lo) / cell).astype(int) + 1
        s.ax = [(s.lo[i] + np.arange(s.n[i]) * cell).astype(f32) for i in range(3)]; s.f = np.full(s.n, .05, f32)
    def box(s, lo, hi, m=.02):
        a = np.clip(np.floor((np.array(lo) - m - s.lo) / s.c).astype(int), 0, s.n); b = np.clip(np.ceil((np.array(hi) + m - s.lo) / s.c).astype(int) + 1, 0, s.n)
        sl = tuple(slice(i, j) for i, j in zip(a, b)); return sl, np.meshgrid(*[s.ax[i][sl[i]] for i in range(3)], indexing='ij', sparse=True)
    def add(s, fn, lo, hi, k=.01, m=None):
        sl, (X, Y, Z) = s.box(lo, hi, (k + 3 * s.c) if m is None else m); s.f[sl] = smin(s.f[sl], fn(X, Y, Z).astype(f32), k) if k else np.minimum(s.f[sl], fn(X, Y, Z))
    def sub(s, fn, lo, hi, k=.004):
        sl, (X, Y, Z) = s.box(lo, hi, k + 3 * s.c); s.f[sl] = smax(s.f[sl], -fn(X, Y, Z).astype(f32), k)
    def cap(s, a, b, ra, rb, k=.01, sq=(1, 1), sub=False):
        """Tapered capsule, optionally squashed in x and z."""
        a, b = np.array(a, float), np.array(b, float); R = max(ra, rb) * max(1, *sq); d = b - a; dd = d @ d + 1e-12
        def fn(X, Y, Z):
            x, y, z = X - a[0], Y - a[1], Z - a[2]; t = np.clip((x * d[0] + y * d[1] + z * d[2]) / dd, 0, 1)
            return (np.sqrt(((x - d[0] * t) / sq[0]) ** 2 + (y - d[1] * t) ** 2 + ((z - d[2] * t) / sq[1]) ** 2) - (ra + (rb - ra) * t)) * min(1, *sq)
        (s.sub if sub else s.add)(fn, np.minimum(a, b) - R, np.maximum(a, b) + R, k)
    def ell(s, c, r, k=.01, sub=False, rot=None):
        c, r = np.array(c, float), np.array(r, float); R = np.eye(3) if rot is None else rot; e = r if rot is None else np.full(3, r.max())
        def fn(X, Y, Z):
            p = [X - c[0], Y - c[1], Z - c[2]]; q = [R[0][i] * p[0] + R[1][i] * p[1] + R[2][i] * p[2] for i in range(3)]
            l0 = np.sqrt(sum((q[i] / r[i]) ** 2 for i in range(3))); l1 = np.sqrt(sum((q[i] / r[i] ** 2) ** 2 for i in range(3))); return l0 * (l0 - 1) / np.maximum(l1, 1e-6)
        (s.sub if sub else s.add)(fn, c - e, c + e, k)
    def loft(s, a, b, secs, k=.02, side=None, m=.03):
        """Sections along a->b: (t, half width, front, back, power[, shift x, shift z]); front/back run along local z."""
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); up = (b - a) / L; sx = unit(np.cross(up, [0, 0, 1.0]) if side is None else np.array(side, float)); sx = unit(sx - up * (sx @ up)); fz = np.cross(sx, up)
        if fz[2] < 0: fz = -fz
        Q = np.array([list(q) + [0] * (7 - len(q)) for q in secs], float); T = Q[:, 0]; sp = PchipInterpolator(T, Q[:, 1:], axis=0); R = Q[:, 1:4].max() + np.abs(Q[:, 5:]).max(); pts = np.array([a + up * L * T[0], a + up * L * T[-1]])
        def fn(X, Y, Z):
            x, y, z = X - a[0], Y - a[1], Z - a[2]; t = (x * up[0] + y * up[1] + z * up[2]) / L; u = x * sx[0] + y * sx[1] + z * sx[2]; v = x * fz[0] + y * fz[1] + z * fz[2]
            tab = np.linspace(T[0], T[-1], 257); P = sp(tab); tc = np.clip(t, T[0], T[-1]); g = lambda i: np.interp(tc, tab, P[:, i]).astype(f32)
            u = u - g(4); v = v - g(5); w = g(0); d = np.where(v > 0, g(1), g(2)); n = g(3); r = (np.abs(u / w) ** n + np.abs(v / d) ** n) ** (1 / n); rad = np.sqrt(u * u + v * v); d1 = rad - rad / np.maximum(r, 1e-4); d1 = np.where(r < .05, -np.minimum(w, d), d1)
            e = np.maximum(T[0] - t, t - T[-1]) * L; return smax(d1, e, .015)
        s.add(fn, pts.min(0) - R, pts.max(0) + R, k, m)
    def mesh(s, level=0.0, step=1):
        g = np.pad(s.f[::step, ::step, ::step], 1, constant_values=.05); v, f, n, _ = marching_cubes(g, level); return (v - 1) * s.c * step + s.lo, f.copy()
    def at(s, p):
        from scipy.ndimage import map_coordinates
        return map_coordinates(s.f, ((np.asarray(p) - s.lo) / s.c).T, order=1, mode='nearest')

def normals(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; n = np.cross(b - a, c - a); out = np.zeros_like(v)
    for i in range(3):
        for k in range(3): out[:, k] += np.bincount(f[:, i], n[:, k], len(v))
    return unit(out)

def smooth(v, f, it=3, w=.5, mask=None):
    import scipy.sparse as sp; n = len(v); i = f[:, [0, 1, 2, 1, 2, 0]].ravel(); j = f[:, [1, 2, 0, 0, 1, 2]].ravel(); A = sp.csr_matrix((np.ones(len(i)), (i, j)), (n, n)); A.data[:] = 1; D = np.maximum(np.asarray(A.sum(1)).ravel(), 1)[:, None]
    m = 1 if mask is None else mask[:, None]
    for _ in range(it): v = v + (A @ v / D - v) * w * m
    return v

def poly2d(P, x, y):
    """Signed distance to a closed 2-D polygon (negative inside)."""
    x, y = np.broadcast_arrays(x, y); d = np.full(x.shape, 1e9, f32); ins = np.zeros(x.shape, bool)
    for (ax, ay), (bx, by) in zip(P, np.roll(P, -1, 0)):
        ex, ey = bx - ax, by - ay; t = np.clip(((x - ax) * ex + (y - ay) * ey) / (ex * ex + ey * ey + 1e-15), 0, 1); d = np.minimum(d, (x - ax - ex * t) ** 2 + (y - ay - ey * t) ** 2); c = (ay > y) != (by > y); ins ^= c & (x < (bx - ax) * (y - ay) / (by - ay + 1e-15) + ax)
    return np.where(ins, -1, 1) * np.sqrt(d)

def curve(P, n=60, closed=False):
    P = np.array(P, float); P = np.r_[P, P[:1]] if closed else P; t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; c = CubicSpline(t, P, bc_type='periodic' if closed else 'natural'); return c(np.linspace(0, t[-1], n, endpoint=not closed))

def near_curve(p, P, n=200):
    """Distance to a curve and the 0..1 parameter of the nearest point."""
    C = curve(P, n); d, i = cKDTree(C).query(p); return d, i / (n - 1)
