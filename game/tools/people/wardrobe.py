"""Assembles people: body + head + hands, garments, footwear, gear and hair."""
import numpy as np, bpy
from geo import *
from head import *
from body import *
from cloth import *
from figure import *
import paint as pt
from paint import hexc, mix

class Person:
    def __init__(s, name, sex='m', h=1.0, w=1.0, reach=1.0, hip=1.0, head=None, torso_=None, limbs_=None, hand_=None, cell=.0045, headcell=.0013, legs=True, grow_head=1.0, palm=1.0):
        s.name, s.sex, s.h, s.w = name, sex, h, w; s.B = B = skeleton(h, w, reach, hip, palm); s.legs = legs; r = max(w, 1) * 1.0; torso_ = torso_ or {}; limbs_ = limbs_ or {}
        fat = torso_.get('fat', 0); bl = torso_.get('bulk', 1); lo = [-.42 * r - .06, -.02, -.24 * max(h, bl) - fat * .7]; hi = [.42 * r + .06, 1.55 * h, .26 * max(h, bl) + fat * 1.5]; s.fd = fd = Field(lo, hi, cell); torso(fd, B, sex, **torso_); (fat or bl > 1.2) and part_arms(fd, B, limbs_.get('arm', 1.0)); limbs(fd, B, sex, **limbs_)
        s.at = B['head'][1]; hk = dict(head or {}); s.H = H = Head(cell=headcell, **hk); s.g = g = grow_head
        if g != 1: F_ = H.field; F_.lo = F_.lo * g; F_.c *= g; F_.f = F_.f * g; F_.ax = [(a * g).astype(f32) for a in F_.ax]; H.lm = H.lm * g; H.eyes = [e * g for e in H.eyes]; H.eyeR *= g; H.k *= g; H.sc *= g; H.mouth = H.mouth and (H.mouth[0] * g, H.mouth[1] * g)
        B['jaw'] = ('head', s.at + np.array([0, .078, .0145]) * g); s.skullmove = 0
        s.fig = Figure(name, B, dict(lo=lo, hi=hi, torso=torso_, limbs=limbs_, hand=(hand_ or {}).get('a', 1.0)), sex); s.ha = (hand_ or {}).get('a', 1.0); s.hands = {k: hand(B, k, .0012 * max(1, h), **{q_: side(v_, k) for q_, v_ in (hand_ or {}).items()}) for k in 'LR'}; s.col = None; s.rng = np.random.default_rng(abs(hash(name)) % 9999 if False else sum(map(ord, name))); s.covers = []
        f = H.field; nb = int(.10 / headcell); X, Y, Z = np.meshgrid(*f.ax, indexing='ij', sparse=True); G = np.stack(np.broadcast_arrays(X, Y, Z), -1); q = G[:, :nb].reshape(-1, 3) + s.at; b = fd.at(q).reshape(G[:, :nb].shape[:3]); f.f[:, :nb] = smin(f.f[:, :nb], b, .022)
        s.fig.log('fields')
    def cut_head(s, p): q = p - s.at; return np.minimum(.094 * s.g - np.abs(q[:, 0]), q[:, 1] + .118 * s.g)
    def cut_hand(s, p, k): B = s.B; e, w = B['fore' + k][1], B['hand' + k][1]; u = unit(w - e); t = (p - w) @ u; ax = np.linalg.norm(p - w - u * np.clip(t, -.1, .5)[:, None], axis=1); return np.where(ax < .070 * side(s.ha, k), t + .030, -1)
    def collider(s, n=9000):
        if s.col is None: v, f = s.fd.mesh(0, 2); s.col = decimate(smooth(v, f, 2), f, n)
        return s.col
    # ---- skin
    def skins(s, lost=(), body=True, tris=(5200, 1500, 5000), cover_keep=.046, wounds=(), legcut=None, head_dens=2.5, body_disp=None, **sk):
        H, at = s.H, s.at; s.hd_sk = sk; P1 = pt.skin(H=H, head_at=at, wounds=wounds, **sk); v, f = H.field.mesh(); v = smooth(v, f, 2) + at; n = normals(v, f); m = pt.wound_mask(v, wounds) if wounds else np.zeros(len(v)); v = v - n * (m * .007)[:, None]
        if body_disp: v = v + body_disp(v, n)
        g = s.cut_head(v); v, f, _ = clip(v, f, g); f = biggest(v, f); v, f, _ = compact(v, f); s.fig.add('head', v, f, tris[0], P1, dens=head_dens); s.fig.parts[-1]['wfix'] = s.jawfix
        ey = []
        for c in H.eyes: u, w = np.meshgrid(np.linspace(0, np.pi * .62, 9), np.linspace(0, 2 * np.pi, 17)[:-1]); p = np.stack([np.sin(u) * np.cos(w), np.sin(u) * np.sin(w), np.cos(u)], -1).reshape(-1, 3) * H.eyeR + c + at; i = np.arange(16)[:, None] * 9 + np.arange(8); j = (np.arange(16)[:, None] + 1) % 16 * 9 + np.arange(8); ey.append((p, np.concatenate([np.stack([i, i + 1, j + 1], -1).reshape(-1, 3), np.stack([i, j + 1, j], -1).reshape(-1, 3)])[:, ::-1]))
        for p, t in ey:
            if (normals(p, t) * unit(p - p.mean(0))).sum(1).mean() < 0: t = t[:, ::-1]
            k = subdivide(p, t, 1); s.fig.add('eye', k[0], k[1], 9999, s.eyepaint, dens=3.2, bone='head', lo=(p, t))
        tf = H.teeth()
        if tf: v, f = tf.mesh(); s.fig.add('teeth', smooth(v, f, 1) + at, f, 700, pt.gums(H, at), dens=2.2); s.fig.parts[-1]['wfix'] = s.teethfix
        for k in 'LR':
            if k in lost: continue
            v, f = s.hands[k].mesh(); v = smooth(v, f, 1); v, f, _ = clip(v, f, s.cut_hand(v, k)); s.fig.add('hand' + k, v, f, tris[1], pt.skin(hand=[s.hands[k]], wounds=wounds, **{a: b for a, b in sk.items() if a in ('base', 'dead', 'veins', 'rot', 'seed', 'blood_', 'nails')}), dens=1.5)
        if body:
            v, f = s.fd.mesh(); v = smooth(v, f, 7); g = -s.cut_head(v) + (.016 * s.g if body_disp else .003)
            for k in 'LR': g = np.minimum(g, -s.cut_hand(v, k) + .002)
            for k in lost: e, a = s.B['fore' + k][1], s.B['arm' + k][1]; d = (v - a) @ unit(e - a); g = np.where((np.abs(v[:, 0]) > .115 * s.w) & (v[:, 0] * (1 if k == 'L' else -1) > 0), np.minimum(g, .115 - d + (pt.N1(v, 40, 2) - .5) * .05), g)
            if legcut: g = np.minimum(g, legcut(v))
            v, f, _ = clip(v, f, g); n = normals(v, f); m = pt.wound_mask(v, wounds) if wounds else np.zeros(len(v)); v = v - n * (m * .012)[:, None]
            if body_disp: v0 = v; v = v + body_disp(v, n); s.fig.bare = (cKDTree(v), v0)          # joints are judged before the growths
            s.bodypart = dict(v=v, f=f, tris=tris[2], keep=cover_keep, wounds=wounds, sk=sk)
    def eyepaint(s, q): return s._eye(q)
    def eyes(s, iris='#5b4632', dead=0): s._eye = pt.eyeball(s.H, s.at, iris, dead)
    def lashes(s, long=.0042, c='#120c0a'):
        L = s.H.lm
        for E, m in ((EYE_L, 1), (EYE_R, -1)):
            up = np.array([E[8], *E[9:], E[0]]); C = curve(L[up], 22); t = np.linspace(0, 1, 22); o = np.abs(C[:, 0]); o = (o - o.min()) / np.ptp(o); ln = long * (.25 + .75 * np.sin(np.pi * np.clip(o * .85 + .12, 0, 1))) * (.7 + .5 * o); d = unit(np.c_[m * (.05 + .75 * o), np.full(22, .22), np.full(22, 1.0)]); a = C + [0, -.0002, .0002]; b = a + d * ln[:, None] * .6 + [0, -.0002, 0]; e = a + d * ln[:, None] + [0, .0011, 0]; v = np.concatenate([a, b, e]) + s.at; f = []
            for k in (0, 22):
                for i in range(21): f += [[k + i, k + i + 1, k + i + 23], [k + i, k + i + 23, k + i + 22]]
            s.fig.add('lash', v, np.array(f), 9999, pt.flat(c, .8, .2), dens=1, bone='head')
    def jawmask(s, v):
        p = (v - s.at) / s.g; L = s.H.lm / s.g; lip = L[13]; t = np.clip((lip[2] - p[:, 2]) / (lip[2] - .0145), 0, 1.3); line = lip[1] - .001 + (.078 - lip[1]) * t ** 1.4; return ss(.003, -.012, p[:, 1] - line) * ss(-.010, .030, p[:, 2]) * ss(L[152, 1] - .050, L[152, 1] - .012, p[:, 1])
    def headweight(s, v, M, N):
        p = (v - s.at) / s.g; t = p[:, 1] + .55 * p[:, 2]; h = ss(-.050, .012, t); low = ss(-.10, -.055, p[:, 1]); i, j = N.index('head'), N.index('neck'); M[:] = M * (1 - low[:, None]); M[:, i] += h * low; M[:, j] += (1 - h) * low; return i
    def jawfix(s, v, M, N): i = s.headweight(v, M, N); w = s.jawmask(v) * M[:, i]; M[:, N.index('jaw')] += w; M[:, i] -= w
    def teethfix(s, v, M, N): L = s.H.lm; p = v - s.at; M[:] = 0; low = np.abs(p[:, 1] - L[13, 1]) > np.abs(p[:, 1] - L[14, 1]); M[low, N.index('jaw')] = 1; M[~low, N.index('head')] = 1
    # ---- cloth
    def shell(s, off, keep, it=6, step=2, base=None):
        v, f = (base or s.fd).mesh(off, step); v = smooth(v, f, it); v, f, _ = clip(v, f, keep(v)); f = biggest(v, f); v, f, _ = compact(v, f); return v, f
    def garment(s, name, off, keep, paint, tris, pin=None, grow=.06, frames=26, stiff=12, bend=.2, gap=.004, over=True, holes=(), dens=1.0, sim=True, spread=None, tear=0, grav=1.0, selfc=True, lift=0, noise=0, sub=1, it=6, press=0, after=None):
        """keep(v) > 0 is cloth. holes: (centre, radius, stretch); tear: ragged lower hem in metres."""
        v, f = s.shell(off, keep, it); r = v.copy()
        if noise: v = v + normals(v, f) * ((pt.N1(v, 18, 2) - .5) * noise)[:, None]
        if sim: v = drape(v, f, [s.collider()] + (s.covers if over else []), np.zeros(len(v)) if pin is None else np.clip(pin(v), 0, 1), frames, grow, stiff, bend, gap=gap, grav=grav, selfc=selfc, press=press)
        if after: v = after(v)
        v2, f2, r2 = subdivide(v, f, sub, r); e = edgedist(v2, f2); at = {'edge': e}
        if holes or tear:
            g = np.full(len(v2), 1.0)
            for i, (c, rad, sy) in enumerate(holes): d = np.linalg.norm((r2 - c) * [1, 1 / sy, 1], axis=1) / rad; g = np.minimum(g, (d - 1 + (pt.N1(r2 + i * 2.3, 34, 3) - .5) * 1.5 + (pt.N2(r2, 160, 1) - .5) * .35) * rad)
            if tear: low = keep(r2); g = np.minimum(g, low - tear * ss(.35, .8, pt.N1(r2 * [1, .25, 1] + 4, 22, 2)) * (r2[:, 1] < 1.15 * s.h) + .001)
            v2, f2, (r2, e, g) = clip(v2, f2, g, (r2, e, g)); f2 = biggest(v2, f2); v2, f2, (r2, e, g) = compact(v2, f2, (r2, e, g)); at = {'edge': e, 'hole': g}
        s.fig.add(name, v2, f2, int(tris * 1.15), paint, rest=r2, attrs=at, dens=dens, spread=spread); s.covers.append(decimate(v2, f2, 7000)); s.fig.log(name, len(v2)); return v2, f2
    def armlen(s, v, k=None):
        """Metres before the wrist (positive = above it), and whether a point belongs to an arm."""
        B = s.B; d, isarm = np.zeros(len(v)), np.zeros(len(v), bool)
        for q, m in (('L', 1), ('R', -1)):
            A, E, H = B['arm' + q][1], B['fore' + q][1], B['hand' + q][1]; k_ = v[:, 0] * m >= 0; x = v[k_, 0] * m; d[k_] = (H - v[k_]) @ unit(H - E); isarm[k_] = x > np.interp(v[k_, 1], [.85 * s.h, E[1], 1.24 * s.h, 1.30 * s.h, 1.36 * s.h], np.array([.205, .200, .200, .195, .20]) * s.w)
        return d, isarm
    def neckring(s, v, r=.088, dy=.02, front=0): c = np.array([0, 1.475 * s.h + dy, -.018]); q = v - c; return np.linalg.norm(q * [1, 1.35, 1], axis=1) - r * (1 + front * ss(.0, .06, v[:, 2]))
    def keep_top(s, hem, sleeve, neck=.086, front=0, dy=.02):
        """Shirt-like cut. sleeve = metres above the wrist where it ends; None = sleeveless."""
        def f(v):
            d, arm = s.armlen(v); nk = s.neckring(v, neck, dy, front); y = v[:, 1] - hem * s.h
            if sleeve is None: return np.minimum(np.minimum(y, nk), s.armhole(v))
            return np.where(arm, np.minimum(d - sleeve, nk), np.minimum(y, nk))
        return f
    def armhole(s, v): A = s.B['armL'][1]; w = np.abs(v[:, 0]); return (A[0] - .012 - w) + .25 * np.clip(v[:, 1] - A[1], 0, 1)
    def keep_legs(s, top, bottom):
        def f(v): _, arm = s.armlen(v); low = v[:, 1] < 1.2 * s.h; hnd = np.abs(v[:, 0]) > np.interp(v[:, 1], [.5 * s.h, .8 * s.h, 1.0 * s.h], [.26 * s.w, .218 * s.w + .0, .222 * s.w]) ; return np.where(hnd, -1, np.minimum(top * s.h - v[:, 1], v[:, 1] - bottom * s.h))
        return f
    # ---- hard gear
    def gear(s, name, parts, paint, tris, cell=.0022, dens=1.0, bone=None, lo=None, hi=None, it=1, spread=None, base=None, shrink=0):
        """parts(field, base) draws into a fresh field; base(X,Y,Z) is the clothed body's distance."""
        fd = Field(s.fd.lo if lo is None else lo, s.fd.lo + (s.fd.n - 1) * s.fd.c if hi is None else hi, cell); b = base or s.fd
        def bf(X, Y, Z): G = np.stack(np.broadcast_arrays(X, Y, Z), -1); return b.at(G.reshape(-1, 3)).reshape(G.shape[:3]).astype(f32)
        parts(fd, bf); v, f = fd.mesh(); v = smooth(v, f, it); s.fig.add(name, v, f, tris, paint, dens=dens, bone=bone, spread=spread); s.fig.parts[-1]['noarm'] = not name.startswith(('stump', 'cuff', 'spikes')) ; s.fig.log(name, len(v)); return fd
    def boots(s, paint, top=.20, tris=1500, thick=.010, sole=.022, heel=.0, toe=1.0, laces=True, dens=1.0, only='LR', k=1.0):
        b = s.bodypart; v, f, _ = clip(b['v'], b['f'], b['v'][:, 1] - top + .035); b['v'], b['f'] = v, f
        for a in only:
            K, A, Tn = s.B['shin' + a][1], s.B['foot' + a][1], s.B['toe' + a][1]; m = 1 if a == 'L' else -1; h = A[1] / .085; r = k
            def dr(fd, b, m=m, K=K, A=A, Tn=Tn):
                ax = unit(K - A); t = A + ax * (top - A[1]) / ax[1]; fd.loft(A + [0, -.02, 0], t, [(0, .040 * r, .046 * r, .048 * r, 2.2), (.35, .039 * r, .044 * r, .046 * r, 2.2), (1, (.039 + thick + .07 * max(0, top - .12)) * r, (.040 + thick * .8) * r, (.045 + thick + .12 * max(0, top - .12)) * r, 2.1)], k=.012, side=[1, 0, 0])
                fd.ell([A[0], .040 * r, A[2] - .020], [.037 * r, .046 * r, .042 * r], k=.02); fd.cap([A[0], .056 * r, A[2] + .030], [Tn[0], .040 * r, Tn[2] - .010], .038 * r, .031 * r, k=.03, sq=(1.12, 1)); fd.ell([Tn[0], .034 * r, Tn[2] + .018], [.046 * r * toe, .033 * r, .050 * r], k=.022)
                def outline(X, Y, Z): t = np.clip((Z - (A[2] - .06 * r)) / (Tn[2] + .068 * r - A[2] + .06 * r), 0, 1); c = A[0] + (Tn[0] - A[0]) * ss(.2, .8, t); wd = np.interp(t, [0, .12, .35, .55, .75, .92, 1], np.array([.022, .036, .033, .040, .048, .036, .018]) * r * toe); zc = np.abs(Z - (A[2] + Tn[2]) * .5 - .004 * r) - ((Tn[2] - A[2]) * .5 + .064 * r); return smax(np.abs(X - c) - wd, zc, .02)
                lo, hi = [A[0] - .08 * r, 0, A[2] - .09 * r], [A[0] + .08 * r, .05, Tn[2] + .09 * r]
                fd.sub(lambda X, Y, Z: Y - sole * .7, [lo[0], -.05, lo[2]], [hi[0], sole * .7, hi[2]], k=.002)
                fd.add(lambda X, Y, Z: smax(outline(X, Y, Z), np.abs(Y - sole * .5) - sole * .5 + ((Z > A[2] + .045) & (Z < A[2] + .065)) * heel, .004), lo, hi, k=.0015)
                fd.cap([t[0], t[1], t[2]], [t[0], t[1] + .02, t[2]], .027 * r, .027 * r, k=.006, sub=True)
                if laces:
                    for i in range(6): y = .072 + i * .020; z = A[2] + .048 - i * .0045 + (.030 if i == 0 else .012 if i == 1 else 0); c = A[0] + .002 * m; fd.cap([c - .017, y, z], [c + .017, y + .012 * (-1) ** i, z], .0030, .0030, k=.0015) if y < top - .01 else None
            s.gear('boot' + a, dr, paint, tris, .0021 * max(1, s.h), lo=[A[0] - .10 * r, -.012, A[2] - .11 * r], hi=[A[0] + .10 * r, top + .03, Tn[2] + .10 * r], dens=dens)
    def finish(s, out, **kw):
        s.fig.meta = {**getattr(s.fig, 'meta', {}), 'eyes': [[round(float(x), 4) for x in e] for e in s.H.eyes], 'eye': round(float(s.H.eyeR), 4)}
        b = getattr(s, 'bodypart', None)
        if b:                                                                              # drop skin that is well covered, tuck in the rest under cloth
            v, f = decimate(b['v'], b['f'], 12000); n = normals(v, f); T = bvh([(p['v'], p['f']) for p in s.fig.parts if p['name'] not in ('head', 'eye', 'teeth', 'handL', 'handR') and not p['hair'] and not p.get('layer')]); from mathutils import Vector
            hit = np.array([T.ray_cast(Vector(p - d * .004), Vector(d), .075)[0] is not None for p, d in zip(v, n)]) if T else np.zeros(len(v), bool)
            if hit.all(): b = None
            else:
                op = cKDTree(v[~hit]); d, _ = op.query(b['v']); g = b['keep'] - d; V, F, _ = clip(b['v'], b['f'], g); d, _ = op.query(V); nn = normals(V, F); V = V - nn * (ss(.022, .040, d) * .0045)[:, None]; sk = {a: c for a, c in b['sk'].items() if a in ('base', 'dead', 'veins', 'rot', 'seed', 'blood_')}
                if len(F): s.fig.add('body', V, F, int(b['tris'] * np.clip(len(F) / len(b['f']) * 1.3, .05, 1)), getattr(s, 'bodypaint', None) or pt.skin(wounds=b['wounds'], **sk), dens=1.0)
        s.fig.finish(out, **kw)

def edgedist(v, f):
    e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); u, c = np.unique(e, axis=0, return_counts=True); b = u[c == 1]
    if not len(b): return np.full(len(v), 1.0)
    pts = np.concatenate([v[b[:, 0]], v[b[:, 1]], (v[b[:, 0]] + v[b[:, 1]]) / 2]); return cKDTree(pts).query(v)[0]

def strip(P, prof):
    """Grid mesh: P (n,3) frames handled by the caller -> prof(i) returns (m,3)."""
    G = np.array([prof(i) for i in range(len(P))]); n, m, _ = G.shape; i = np.arange(n - 1)[:, None] * m + np.arange(m - 1); return G.reshape(-1, 3), np.concatenate([np.stack([i, i + 1, i + m + 1], -1).reshape(-1, 3), np.stack([i, i + m + 1, i + m], -1).reshape(-1, 3)])

def collar(s, paint, stand=.030, leaf=.046, r=.066, gap=.35, point=.022, y=1.452, tris=1300, flare=.020, off=.020, tilt=.30, dens=1.2):
    """A shirt collar: a stand around the neck, folded over, open at the front."""
    a = np.linspace(gap, 2 * np.pi - gap, 72); c = np.array([0, y * s.h, -.020]); k = s.w * .5 + .5; prof = []
    for t in a:
        d = np.array([np.sin(t), 0, np.cos(t)]); fr = ss(.9, gap, min(t, 2 * np.pi - t)); b = c + d * r * k * [1, 0, .98] - [0, tilt * r * (.5 + .5 * np.cos(t)), 0]; L = leaf + point * fr; q = [b, b + [0, stand * .5, 0] - d * .002, b + [0, stand, 0] - d * .001, b + [0, stand + .003, 0] + d * .004, b + [0, stand - .004, 0] + d * .0085]; q += [b + [0, stand - L * u, 0] + d * (.0085 + flare * u ** .8 + .014 * fr * u) for u in (.3, .6, .85, 1)]; prof.append(np.array(q[2:]) if False else np.array([q[0], q[1], q[2], q[3]] + q[5:]))
    G = np.array(prof); v, f = strip(a, lambda i: G[i]); g = s.fd.at(v); e = 3e-3; gr = unit(np.stack([s.fd.at(v + np.eye(3)[i] * e) - s.fd.at(v - np.eye(3)[i] * e) for i in range(3)], 1)); v = v + gr * np.maximum(off - g, 0)[:, None]; v = smooth(v, f, 3); g = s.fd.at(v); v = v + gr * np.maximum(off * .8 - g, 0)[:, None]; v += (pt.N1(v, 22, 2)[:, None] - .5) * gr * .005; v = smooth(v, f, 1)
    v, f = subdivide(v, f, 2); s.fig.add('collar', v, f, tris, paint, attrs={'edge': edgedist(v, f)}, dens=dens)

# ---- hair
def lock(root, path, width, n0, ncol, side=None, seg=6, curl=0):
    """A ribbon of hair along path (m,3); returns v, n, uv, f."""
    P = curve(path, seg + 1); T = unit(np.gradient(P, axis=0)); S = unit(np.cross(T, n0)) if side is None else side; t = np.linspace(0, 1, seg + 1)[:, None]; w = width * (.30 + .70 * ss(0, .28, t)) * (1 - .55 * t ** 2) * (.75 + .25 * np.sin(np.pi * np.minimum(t * 1.6, 1))); up = unit(np.cross(S, T)); mid = P + up * w * .18; V = np.concatenate([P - S * w / 2, mid, P + S * w / 2]); m = seg + 1; N = np.concatenate([unit(up - S * .55), up, unit(up + S * .55)]); u0 = ncol * .25; uv = np.concatenate([np.c_[np.full(m, u0 + .01), 1 - t[:, 0]], np.c_[np.full(m, u0 + .125), 1 - t[:, 0]], np.c_[np.full(m, u0 + .24), 1 - t[:, 0]]]); F = []
    for a, b in ((0, m), (m, 2 * m)):
        for i in range(seg): F += [(a + i, b + i, b + i + 1), (a + i, b + i + 1, a + i + 1)]
    return V, N, uv, np.array(F)

def hair(s, paths, bone='head', name='hair', wfix=None, seg=None):
    """paths: list of (points local to the head, width, surface normal)."""
    V, N, U, F, n = [], [], [], [], 0
    for i, (p, w, nn) in enumerate(paths): v, no, u, f = lock(None, np.array(p), w, nn, i % 4, seg=seg or (6 if len(p) > 3 else 4)); V.append(v + s.at); N.append(no); U.append(u); F.append(f + n); n += len(v)
    s.fig.add(name, np.concatenate(V), np.concatenate(F), 1e9, None, bone=bone, attrs=dict(n=np.concatenate(N), uv=np.concatenate(U)), hair=True); 
    if wfix: s.fig.parts[-1]['wfix'] = wfix

def scalp(s, n, seed=0, low=0):
    """Root points and normals on the hairy part of the head."""
    v, f = s.H.field.mesh(0, 3); v = smooth(v, f, 1); nr = normals(v, f); c = v[f].mean(1); m = pt.scalp_mask(c, s.H, low) > .5; m &= (np.abs(c[:, 0]) < .074 * s.H.sc / .0097 * 1.02 + .002) | (c[:, 1] > .112 * s.g); A = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1) * m * (1 + 3.5 * (pt.scalp_mask(c, s.H, low + .014) < .5)); r = np.random.default_rng(seed); i = r.choice(len(f), n, p=A / A.sum()); return c[i], unit(nr[f[i]].mean(1)), r

def onskull(s, p, lift):
    """Push points out to `lift` metres above the skull."""
    fd = s.H.field; p = np.array(p, float)
    for _ in range(3): g = fd.at(p); e = 2e-3; gr = unit(np.stack([fd.at(p + np.eye(3)[i] * e) - fd.at(p - np.eye(3)[i] * e) for i in range(3)], 1)); p = p + gr * np.maximum(lift - g, 0)[:, None] * 1.0
    return p

def short_hair(s, n=260, length=.045, mess=.5, seed=1, low=0, part=.35, lift=.004, width=.012, gravity=1.0):
    """Swept from the crown outwards, untidy."""
    n = int(n * 2.4); width *= .54; R, Nn, r = scalp(s, n, seed, low); crown = np.array([.012, s.H.field.ax[1][-1] * 0 + .205 * s.H.k, -.045]); out = []
    for p, nn in sorted(zip(R, Nn), key=lambda q: q[0][1]):
        if length > .08:                                                        # long: walk down the skull, then hang
            d = p - crown; d = unit(d - nn * (d @ nn) + r.normal(0, .02 * mess, 3) + 1e-4); L = length * r.uniform(.6, 1.2); q = [p - nn * .001]; c = p.copy(); w = r.normal(0, .10, 3)
            for i in range(7):
                d = unit(d * .75 + np.array([0, -.62 * gravity, 0]) + w * [1, 0, 1]); c = c + d * L / 7; c = onskull(s, c[None], lift * (1 + .4 * i))[0]; q.append(c.copy())
            out.append((np.array(q), width * r.uniform(.7, 1.4), nn)); continue
        d = p - crown; d -= nn * (d @ nn); d = unit(d + 1e-4); d = unit(d + r.normal(0, mess, 3) + [part * np.sign(p[0] + .02) * .3, -.25 * gravity, 0]); d = unit(d - nn * (d @ nn)); L = length * r.uniform(.65, 1.25); q = [p - nn * .001, p + d * L * .33 + nn * lift, p + d * L * .68 + nn * lift * 1.3 - [0, .10 * L * gravity, 0], p + d * L - [0, .35 * L * gravity, 0] + nn * lift * r.uniform(.3, 1.6)]; q[1:] = onskull(s, q[1:], .003 + lift * .5); out.append((q, width * r.uniform(.6, 1.4), nn))
    hair(s, out)

def tied_hair(s, tie, tail=None, n=230, seed=2, width=.016, bun=0, loose=6, low=0, lift=.004):
    """Hair drawn back over the skull to a tie; then a tail that hangs, or a bun."""
    n = int(n * 1.7); width *= .8; R, Nn, r = scalp(s, n, seed, low); tie = np.array(tie, float); out = []
    for p, nn in sorted(zip(R, Nn), key=lambda q: -np.linalg.norm(q[0] - tie)):
        k = [p + (tie - p) * t for t in (0, .22, .5, .78, 1)]; k = np.array(k); arc = np.sin(np.pi * np.array([0, .22, .5, .78, 1])); k += nn * arc[:, None] * .012; k[:, 1] += arc * .006 * r.uniform(-1, 1.4); q = onskull(s, k, lift + .0025 * r.random()); q[0] = p - nn * .001; out.append((q, width * r.uniform(.8, 1.3), nn))
    R, Nn, r = scalp(s, 2400, seed + 9, low - .004); edge = pt.scalp_mask(R, s.H, low + .009) < .5; R, Nn = R[edge][:260], Nn[edge][:260]                 # fine hairs along the hairline
    for p, nn in zip(R, Nn): d = tie - p; d = unit(d - nn * (d @ nn)); ln = r.uniform(.020, .045); q = np.array([p - nn * .0006, p + d * ln * .3 + nn * .0008, p + d * ln * .65 + nn * .0025, p + d * ln + nn * .0035]); out.append((onskull(s, q, .0008), r.uniform(.0035, .0065), nn))
    if bun:
        for i in range(46): a, b = r.uniform(0, 2 * np.pi), r.uniform(-1, 1); u = unit(np.array([np.cos(a), np.sin(a), b * .8])); v = unit(np.cross(u, r.normal(size=3))); c = tie + [0, 0, -bun * .75]; q = [c + (u * np.cos(t) + v * np.sin(t)) * bun * [1, 1, .85] for t in np.linspace(0, 1.9, 5)]; out.append((np.array(q), .013, u))
    H = s.H; L = H.lm
    for i in range(loose):                                                               # strands that slipped out beside the face
        m = 1 if i % 2 else -1; b = L[338 if m > 0 else 109] + [m * (.012 + .008 * r.random()), .004, .000]; a = r.random(); q = np.array([b + [0, .008, -.010], b + [m * .012, .002, .004], b + [m * (.022 + .006 * a), -.026, .003], b + [m * (.027 + .005 * a), -.062, -.004], b + [m * (.024 + .006 * a), -.096 - .03 * r.random(), -.006 + .008 * a]]) if True else 0; out.append((onskull(s, q, .0025 + .003 * a), .0045 + .003 * r.random(), np.array([m * .7, 0, .7])))
    hair(s, out)
    if tail:
        L, spread = tail; out = []
        for i in range(34): a = i * 2.4; e = np.array([np.cos(a), 0, np.sin(a) * .8]) * spread * np.sqrt((i + .5) / 34); t0 = tie + [0, 0, -.008]; ln = L * r.uniform(.75, 1.05); q = [t0 + e * .25, t0 + e * .8 + [0, .004, -.026], t0 + e * 1.1 + [0, -ln * .35, -.036], t0 + e * 1.0 + [0, -ln * .7, -.030], t0 + e * .45 + [r.normal(0, .004), -ln, -.020]]; out.append((np.array(q), .013, unit(e + [0, 0, -.004])))
        def w(v, M, N): M[:] = 0; t = ss(.0, -L * .55, v[:, 1] - s.at[1] - tie[1]); M[:, N.index('head')] = 1 - t; M[:, N.index('tail')] = t
        s.B['tail'] = ('head', s.at + tie + [0, -.01, -.03]); hair(s, out, name='tail', bone=None, wfix=w)
