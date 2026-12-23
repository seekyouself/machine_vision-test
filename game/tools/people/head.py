"""A head: the canonical face mesh gives the proportions, everything else is sculpted around it. Local origin = atlas joint."""
import os, numpy as np, bpy
from geo import *
HERE = os.path.dirname(os.path.abspath(__file__))
EYE_L = [263, 249, 390, 373, 374, 380, 381, 382, 362, 398, 384, 385, 386, 387, 388, 466]
EYE_R = [33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246]
LIP_IN = [78, 95, 88, 178, 87, 14, 317, 402, 318, 324, 308, 415, 310, 311, 312, 13, 82, 81, 80, 191]
LIP_OUT = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185]
OVAL = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109]
BROW_L = [[336, 285], [296, 295], [334, 282], [293, 283], [300, 276]]
BROW_R = [[107, 55], [66, 65], [105, 52], [63, 53], [70, 46]]

def load():
    V, F = [], []
    for l in open(HERE + '/face.obj'):
        if l.startswith('v '): V.append([float(a) for a in l.split()[1:4]])
        elif l.startswith('f'): F.append([int(a.split('/')[0]) - 1 for a in l.split()[1:]])
    return np.array(V), np.array(F)

def subdiv(V, F, lv=3):
    m = bpy.data.meshes.new('t'); m.from_pydata(V.tolist(), [], F.tolist()); o = bpy.data.objects.new('t', m); bpy.context.scene.collection.objects.link(o); s = o.modifiers.new('s', 'SUBSURF'); s.levels = lv
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); v = np.empty(len(e.vertices) * 3); e.vertices.foreach_get('co', v); t = np.empty(len(e.loop_triangles) * 3, int); e.loop_triangles.foreach_get('vertices', t)
    bpy.data.objects.remove(o); return v.reshape(-1, 3), t.reshape(-1, 3)

def warp(V, moves):
    """moves: (landmark, dx, dy, dz, radius cm); mirrored when the landmark is off the centre line."""
    D = np.zeros_like(V); B = V.copy()
    for i, dx, dy, dz, r in moves:
        for m in ((1, -1) if abs(B[i, 0]) > .3 else (1,)):
            c = B[i] * [m, 1, 1]; D += np.exp(-((B - c) ** 2).sum(1) / (r * r))[:, None] * [dx * m * np.sign(B[i, 0] or 1), dy, dz]
    return V + D

class Head:
    def __init__(s, cell=.0011, scale=.0097, width=1.0, moves=(), gape=0, lids=(.10, .02), neck=1.0, ears=True, skull=1.0, crook=0, lipgap=0, eye=1.0):
        V, F = load(); V = V * [width, 1, 1]; V = warp(V, moves)
        for E in (EYE_L, EYE_R): c = V[E].mean(0); g = np.exp(-(((V - c) / [1, 1, 1.3]) ** 2).sum(1) / 2.6 ** 2); V = c * g[:, None] * (1 - eye) + V * (1 + (eye - 1) * g[:, None])
        L0 = V.copy(); s.w = width
        # neutral capture has parted lips: close them, then swing the jaw open again if asked
        lo = {13: 14, 312: 317, 311: 402, 310: 318, 415: 324, 82: 87, 81: 178, 80: 88, 191: 95}
        for a, b in lo.items(): g = V[a] - V[b]; V[b] += g * .5 + [0, -.02, 0]; V[a] -= g * .5 - np.array([0, .02, 0])
        for i in (17, 314, 405, 84, 181, 15, 16, 315, 316, 404, 403, 85, 86, 180, 179): V[i, 1] += .16
        if gape:
            piv = np.array([0, .3, -1.6]); w = ss(0, 1, (V[LIP_IN[15], 1] - .1 - V[:, 1]) / 1.6); w = np.where(np.isin(np.arange(len(V)), [14, 87, 317, 178, 402, 88, 318, 95, 324]), [1], w); w[[78, 308]] = .42; w[[61, 291]] = .38; w *= ss(-3.2, .5, V[:, 2]) * .5 + .5
            a = gape * w; y, z = V[:, 1] - piv[1], V[:, 2] - piv[2]; c, q = np.cos(a), np.sin(a); V[:, 1], V[:, 2] = piv[1] + y * c - z * q, piv[2] + y * q + z * c
        if crook: V[:, 0] += crook * ss(0, -8, V[:, 1])
        for E in (EYE_L, EYE_R):                                                           # raise the upper lid, drop the lower
            n = np.array(E); b = np.sin(np.pi * np.clip((np.abs(V[n, 0]) - np.abs(V[n, 0]).min()) / np.ptp(np.abs(V[n, 0])), 0, 1)); V[n[9:], 1] += lids[0] * b[9:]; V[n[1:8], 1] -= lids[1] * b[1:8]
        s.off = np.array([0, .075, .030]); s.sc = scale; P = V * scale + s.off; s.lm = P; k = scale / .0097; s.k = k
        # the mask stops at the jaw line: carry it round underneath, towards the throat, so that the jaw has an edge
        J = OVAL[9:28]; Q = P[J]; t = np.clip(np.abs(Q[:, 0]) / np.abs(Q[:, 0]).max(), 0, 1)[:, None]; tg = Q * [.66, 1, 1] + np.concatenate([0 * t, .004 + .010 * (1 - t), -.016 - .026 * (1 - t) ** 1.0], 1); r1 = Q * .72 + tg * .28 - np.concatenate([0 * t, .0030 * (1 - t ** 3), 0 * t], 1); r2 = Q * .35 + tg * .65 + [0, .0005, 0]; n0 = len(P); m_ = len(J); X_ = np.concatenate([P, r1, r2, tg]); ids = [np.array(J)] + [n0 + m_ * i + np.arange(m_) for i in range(3)]; nf = []
        for a, b in zip(ids, ids[1:]):
            for i in range(m_ - 1): nf += [[a[i], a[i + 1], b[i + 1]], [a[i], b[i + 1], b[i]]]
        nf = np.array(nf); rim = np.concatenate([P[OVAL[:9]], tg, P[OVAL[28:]]])
        if normals(X_, nf)[ids[1][m_ // 2], 1] > 0: nf = nf[:, ::-1]
        F = np.concatenate([F, nf]); topw = np.r_[np.ones(9), np.zeros(m_), np.ones(len(OVAL) - 28)]
        DV, DF = subdiv(X_, F); DN = normals(DV, DF); tr = cKDTree(DV); ob = np.linalg.norm(DV[:, None] - curve(rim, 200, True)[None], axis=2).min(1); s.dense = (DV, DF)
        eyes = [np.array([P[E][:, 0].mean(), P[E][:, 1].mean() + .0006, 0]) for E in (EYE_L, EYE_R)]; R = s.eyeR = .0121 * k
        for c, E in zip(eyes, (EYE_L, EYE_R)): c[2] = P[E][:, 2].max() - R - .0012
        s.eyes = eyes
        fd = Field([-.105, -.135, -.135], [.105, .225, .13], cell); X, Y, Z = np.meshgrid(*fd.ax, indexing='ij', sparse=True); w = width
        # cranium, back of the jaw, neck
        sk = skull; fd.f[:] = .05
        fd.ell([0, .121 * k, -.022], [.0755 * w * sk, .091 * k * sk, .097 * sk], k=.02, ); fd.ell([0, .085 * k, -.055], [.064 * w * sk, .070 * k, .062 * sk], k=.03); fd.ell([0, .118 * k, .015], [.070 * w * sk, .078 * k, .064], k=.03)
        for m in (1, -1): fd.ell([.026 * w * m, .132 * k, -.030], [.046 * w * sk, .064 * k * sk, .080 * sk], k=.04)
        fd.loft([0, .012, .004], [0, .075, .006], [(0, .030 * w, .016, .038, 2.2), (.4, .048 * w, .030, .050, 2.3), (1, .066 * w, .05, .058, 2.3)], k=.018)
        n = neck; nt = min(n, 1.0); nm = (n + 2 * nt) / 3; fd.loft([0, -.16, -.026], [0, .075, -.030], [(0, .062 * n, .052 * n, .058 * n, 2.1), (.3, .056 * n, .051 * n, .054 * n, 2.1), (.6, .050 * nm, .049 * nm, .052 * nm, 2.1), (1, .048 * nt, .044 * nt, .050 * nt, 2.1)], k=.022)
        for a, b in zip(Q, tg): c = a * .62 + b * .38 + [0, .013 * k, 0]; fd.cap(c, c * [.6, 1, .9] + [0, .006, 0], .0105 * k, .014 * k, k=.012)
        for m in (1, -1): fd.cap([.052 * w * m, .060, -.034], [.014 * m, -.135, .018], .0100 * n, .0085 * n, k=.020)      # sternomastoid
        fd.cap([0, -.034, .014 - .004 * (neck < .9)], [0, -.10, .018 - .005 * (neck < .9)], .0145 * n, .012 * n, k=.022)
        # blend in the face
        lo_, hi_ = P.min(0) - .02, P.max(0) + .025; sl, (x, y, z) = fd.box(lo_, hi_, 0); G = np.stack(np.broadcast_arrays(x, y, z), -1).reshape(-1, 3); base = fd.f[sl].ravel(); q = np.abs(base) < .035; D8, I8 = tr.query(G[q], k=8, workers=-1); d, i = D8[:, 0], I8[:, 0]; ok = d < .05; wt = 1 / (D8 ** 2 + (.35 * d[:, None]) ** 2 + 4e-7); wt /= wt.sum(1, keepdims=True)
        pl = ((G[q][:, None] - DV[I8]) * DN[I8]).sum(2); sd = (pl * wt).sum(1); far = np.sqrt(np.maximum(d ** 2 - pl[:, 0] ** 2, 0)); sd = sd + ss(.003, .009, far) * (np.sign(sd) * np.maximum(np.abs(sd), far * .8) - sd); oB = (ob[I8] * wt).sum(1); up = ss(.030, .075, G[q][:, 1] - s.off[1] + .060); ww = (ss(.007, .036, oB) * up + ss(.001, .014, oB) * (1 - up)) * (ss(.05, .03, d) * up + ss(.018, .007, d) * (1 - up)) * ok; b = base[q]; base[q] = b + (np.clip(sd, -.03, .03) - b) * ww; fd.f[sl] = base.reshape(fd.f[sl].shape)
        # nostrils
        for m in (1, -1): a = P[237 if m < 0 else 457]; c = np.array([(P[2, 0] + .0072 * k * m), P[2, 1] + .0020, P[2, 2] - .0015]); fd.ell(c, [.0038 * k, .0050 * k, .0052 * k], k=.003, sub=True)
        # eyelids over the ball, aperture, ball socket
        for c, E in zip(eyes, (EYE_L, EYE_R)):
            C2 = curve(P[E][:, :2], 64, True); r = R + .0019
            def lid(x, y, z, c=c, r=r): return smax(np.sqrt((x - c[0]) ** 2 + (y - c[1]) ** 2 + (z - c[2]) ** 2) - r, -(z - c[2] - .003), .003)
            fd.add(lid, c - r, c + r, k=.0050)
            def ap(x, y, z, c=c, C2=C2): return np.maximum(poly2d(C2, x[:, :, :1] if x.ndim == 3 else x, y)[..., :1] if False else poly2d(C2, np.broadcast_to(x[:, :, 0], (x.shape[0], y.shape[1])), np.broadcast_to(y[:, :, 0], (x.shape[0], y.shape[1])))[:, :, None], c[2] - z)
            fd.sub(ap, c - [.017, .010, .004], c + [.017, .010, .022], k=.0012)
            fd.sub(lambda x, y, z, c=c: np.sqrt((x - c[0]) ** 2 + (y - c[1]) ** 2 + (z - c[2]) ** 2) - R - .0002, c - R, c + R, k=.0004)
        s.mouth = None
        if gape or lipgap:
            C2 = curve(P[LIP_IN][:, :2], 80, True); mz = P[LIP_IN][:, 2].mean(); s.mouth = (C2, mz)
            def mo(x, y, z): d = poly2d(C2, np.broadcast_to(x[:, :, 0], (x.shape[0], y.shape[1])), np.broadcast_to(y[:, :, 0], (x.shape[0], y.shape[1])))[:, :, None]; return smax(d - .004 * ss(mz - .006, mz - .02, z), (mz - .052) - z, .006)
            fd.sub(mo, [C2[:, 0].min() - .004, C2[:, 1].min() - .004, mz - .052], [C2[:, 0].max() + .004, C2[:, 1].max() + .004, mz + .03], k=.0016)
        if ears:
            for m in (1, -1):
                es = .84 if neck < .9 else .94; q = lambda u, v, t: (lambda u, v: np.array([(.0735 * w + .004 + t + .30 * max(0, -u)) * m, .088 * k + v, -.012 + u]))(u * es, v * es)     # u forward, v up, t out; the shell leans away behind
                H = [q(.006, .012, .002), q(.004, .026, .003), q(-.008, .034, .004), q(-.021, .029, .006), q(-.026, .012, .007), q(-.022, -.006, .006), q(-.013, -.021, .005), q(-.002, -.026, .003)]; C = curve(H, 26)
                for a, b in zip(C, C[1:]): fd.cap(a, b, .0030, .0030, k=.003)
                fd.ell(q(-.011, .006, .0010), [.0050, .032 * es, .0190 * es], k=.006); fd.ell(q(-.006, -.021, .003), [.0036, .0085, .0075], k=.005)                       # shell, lobe
                A = curve([q(-.002, .020, .005), q(-.014, .016, .007), q(-.017, .0, .007), q(-.008, -.013, .006), q(.003, -.010, .005)], 14)
                for a, b in zip(A, A[1:]): fd.cap(a, b, .0024, .0024, k=.003)
                fd.ell(q(-.005, .001, .0075), [.0062, .0105, .0085], k=.003, sub=True); fd.ell(q(-.012, .023, .0085), [.0040, .0050, .0085], k=.003, sub=True); fd.ell(q(.005, -.002, .004), [.0038, .0055, .0035], k=.003)
        s.field = fd
    def teeth(s, long=0):
        """Two arches of separate teeth, gums and a tongue as one small field."""
        if s.mouth is None: return None
        P = s.lm; k = s.k; ut, lb = P[13], P[14]; fd = Field([-.032, lb[1] - .02, ut[2] - .055], [.032, ut[1] + .015, ut[2] + .006], .0008); r = np.random.default_rng(4)
        for arch, y0, d in ((1, ut[1] + .004, -1), (0, lb[1] - .005, 1)):
            for i in range(-6, 7):
                if arch and i == 0 or not arch and i == 0: continue
                if r.random() < .10: continue
                a = (abs(i) - .5) * np.sign(i) * .205; R = .0235 * k; x, z = np.sin(a) * R * (1 if arch else .92), (ut[2] - .0075 if arch else min(lb[2], ut[2]) - .0165) - (1 - np.cos(a)) * R * 1.15; L = (.0085 if arch else .0070) * (1.15 if abs(i) in (1, 3) else 1) * (1 + long * r.random()); wd = (.0040 if arch else .0031) * (1.1 if abs(i) == 1 else .92)
                fd.cap([x, y0, z], [x * 1.0, y0 + d * L, z + .0006], .0030, .0021, k=.0002, sq=(wd / .003, .72))
            C = [[np.sin(a) * .0225 * k * (1 if arch else .92), y0 - d * .0015, (ut[2] - .0095 if arch else min(lb[2], ut[2]) - .0185) - (1 - np.cos(a)) * .027 * k] for a in np.linspace(-1.35, 1.35, 15)]
            for a, b in zip(C, C[1:]): fd.cap(a, b, .0042, .0042, k=.002)
        fd.ell([0, lb[1] - .004, ut[2] - .030], [.0165, .0075, .022], k=.003); return fd
