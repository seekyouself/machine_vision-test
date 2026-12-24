"""Surface painting: every function gets the sculpt's position, normal, occlusion per texel and returns colour, roughness, tint mask, micro height."""
import os, numpy as np, bpy
from geo import *
from cloth import bmesh
N1, N2, N3 = Noise(1), Noise(2), Noise(3)
hexc = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
def mix(a, b, t): t = np.asarray(t); t = t[..., None] if t.ndim else t; return a + (b - a) * t
sg = lambda n, a=.5: n - a

def AO(parts, dist=.16, samples=20):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = samples; s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ.get('THREADS', 4))
    if not s.world: s.world = bpy.data.worlds.new('w')
    s.world.light_settings.distance = dist; obs = []
    for o in s.objects: o.select_set(False)
    for p in parts: o = bmesh(p['name'], p['v'], p['f']); a = o.data.color_attributes.new('ao', 'FLOAT_COLOR', 'POINT'); o.data.color_attributes.active_color = a; obs.append(o); o.data.materials.append(bpy.data.materials.new('m'))
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]; s.render.bake.target = 'VERTEX_COLORS'; bpy.ops.object.bake(type='AO', target='VERTEX_COLORS')
    for o, p in zip(obs, parts):
        c = np.empty(len(o.data.vertices) * 4, f32); o.data.color_attributes['ao'].data.foreach_get('color', c); a = c.reshape(-1, 4)[:, 0]; p['ao'] = smooth(np.c_[a, a, a], p['f'], 2)[:, 0]; bpy.data.objects.remove(o)

def wound_mask(P, wounds, freq=38):
    """0..1 depth of torn flesh. wounds: (centre, radius, stretch y)."""
    m = np.zeros(len(P))
    for i, (c, r, sy) in enumerate(wounds): d = np.linalg.norm((P - c) * [1, 1 / sy, 1], axis=1) / r; q = d < 2; m[q] = np.maximum(m[q], ss(1.0, .55, d[q] + (N1(P[q] + i * 3.1, freq, 2) - .5) * .75))
    return m

def flesh(P, col, rough, h, m):
    """Lay raw flesh over a painted surface where m > 0."""
    f = N2(P * [1, .35, 1], 210, 2); g = N1(P, 60, 2); c = mix(hexc('#4a100d'), hexc('#220505'), ss(.35, .7, g)); c = mix(c, hexc('#74382c'), ss(.62, .80, f) * .5); rim = ss(.02, .22, m) * (1 - ss(.25, .6, m)); a = ss(.12, .30, m)
    col = mix(col, hexc('#3a1210'), ss(.0, .10, m) * .75); col = mix(col, c, a); col = mix(col, hexc('#1c0404'), rim * .55); return col, mix(rough[:, None], np.full((len(P), 1), .50), a)[:, 0], h + a * (f - .5) * .0011

def blood(P, col, rough, amount, seed=0, drip=True, dry=.46):
    """Soaked patches with runs below them."""
    if amount <= 0: return col, rough
    q = P + seed * 7.7; a = N1(q, 7, 3) + (N2(q, 30, 2) - .5) * .35; m = ss(1 - amount * .62, 1 - amount * .62 + .07, a)
    if drip: u = np.floor(P[:, 0] * 90 + P[:, 2] * 60); r = N3(q * [55, 2.2, 55], 1, 1); up = N1(q + [0, .07, 0], 7, 3); m = np.maximum(m, ss(.66, .74, r) * ss(1 - amount * .70, 1 - amount * .60, up) * .9)
    sp = N2(q, 95, 1); m = np.maximum(m, ss(.80, .84, sp) * ss(.45, .6, a)); thick = ss(.4, 1, m) * (.7 + .3 * N3(q, 25, 2)); c = mix(hexc('#4a0a07'), hexc('#1f0503'), thick); return mix(col, c, m * .92), rough + (dry + .12 * N1(q, 40) - rough) * m * .8

def skin(H=None, claw=None, base='#b98a6e', dead=0, lips='#8f4f48', hair='#2b1a12', makeup=0, brow=1, scalp=0, wounds=(), veins=0, head_at=None, rot=0, nails='#a58478', hand=None, gore=0, seed=0, freckle=0, stubble=0, blood_=0):
    """H: the Head (for landmarks), head_at: its origin. dead 0..1 drains and mottles."""
    import head as hd; base = hexc(base); lips = hexc(lips); hair = hexc(hair)
    def f(q):
        P, N, ao = q['P'], q['N'], q['ao']; n = len(P); a, b = N1(P + seed, 9, 3), N2(P + seed, 45, 3); col = np.tile(base, (n, 1)) * (1 + .10 * (a - .5) + .12 * (b - .5))[:, None]; rough = np.full(n, .56 + .06 * dead) + .12 * (b - .5); pore = N3(P, 900, 1); h = (pore - .5) * .00010 + (N1(P, 260, 2) - .5) * .00016
        col = col * (1 + (np.array([.03, -.02, -.02]) * (1 - dead)) * ss(.5, .8, a)[:, None]); col = mix(col, col * [.96, .925, .91], ss(.70, .25, ao) * (1 - dead * .4))
        if dead:
            W = P + (np.stack([N1(P, 40), N2(P, 40), N3(P, 40)], 1) - .5) * .030; v = np.minimum(np.abs(N1(W + 5, 19, 1) - .5), np.abs(N2(W + 2, 31, 1) - .5) * 1.4); vn = ss(.030, .004, v) * ss(.50, .72, N2(P + 3, 13, 2)); liv = ss(.50, .72, N3(P + seed, 7, 3)); col = mix(col, hexc('#6d6a5c'), dead * .35); col = mix(col, hexc('#4f4550'), liv * .55 * dead); col = mix(col, hexc('#3d4150'), vn * (.30 + veins) * dead); col = mix(col, hexc('#7d7a4e'), ss(.55, .75, N2(P + 9, 11, 2)) * .35 * dead); col *= (1 - .35 * dead * ss(.8, .2, ao))[:, None]; h += (N2(P, 120, 3) - .5) * .00045 * dead; rough -= .06 * dead
            if rot: r = ss(.60, .70, N1(P + 21 + seed, 16, 3)) * rot; col = mix(col, hexc('#33241c'), r * .8); h -= r * .0012
        if H is not None:
            p = P - head_at; L = H.lm; front = p[:, 2] > .02; hd_ = p[:, 1] > -.03; k = H.k
            # lips
            q1 = front & (np.abs(p[:, 0]) < .045) & (p[:, 1] < L[1, 1]); d = np.full(n, 1.0); d[q1] = poly2d(curve(L[hd.LIP_OUT][:, :2], 60, True), p[q1, 0], p[q1, 1]); lm = ss(.0022, -.0022, d); col = mix(col, lips * (1 + .25 * (N2(P * [1, .25, 1], 700) - .5))[:, None], lm * (.80 - .15 * dead)); rough -= lm * .12; h += lm * (N2(P * [1, .2, 1], 420) - .5) * .0004
            mid = np.full(n, 1.0); C = np.array([L[i] for i in (78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308)]); mid[q1] = near_curve(p[q1], C)[0]; col *= (1 - .46 * ss(.0020, .0003, mid))[:, None]
            # eyes: rims, shadow, lashes
            for E, c, sgn in ((hd.EYE_L, H.eyes[0], 1), (hd.EYE_R, H.eyes[1], -1)):
                d = np.linalg.norm((p - c) * [.72, 1, .8], axis=1); z = d < .05
                if not z.any(): continue
                e2 = np.full(n, 1.0); w = z & front; e2[w] = np.abs(poly2d(curve(L[E][:, :2], 60, True), p[w, 0], p[w, 1])); up = ss(-.001, .004, p[:, 1] - c[1]); col = mix(col, hexc('#5a3430') if not dead else hexc('#2a1a1c'), ss(.026, .010, d) * (.22 + .62 * dead)); line = ss(.0026, .0007, e2); col = mix(col, hexc('#1c100c'), line * (up * (.72 + .28 * makeup) + .20)); cr = np.exp(-((e2 - .0046) / .0010) ** 2) * up * ss(.026, .018, d); col = mix(col, col * [.62, .50, .46], cr * .75); h -= cr * .0007; col = mix(col, hexc('#a06a5c') if not dead else hexc('#5a1f1c'), ss(.0012, .0, e2) * (1 - up) * .5); col = mix(col, hexc('#4a3038'), makeup * .35 * ss(.013, .004, e2) * up)
            # brows
            if brow:
                for BR in (hd.BROW_L, hd.BROW_R):
                    C = np.array([(L[i] + L[j]) / 2 for i, j in BR]); C[0, 1] -= .0022; C[1, 1] -= .0004; C[-1, 1] += .0008; w = front & (np.linalg.norm(p - C[2], axis=1) < .05)
                    if w.any(): d, t = near_curve(p[w], C); th = .0026 * k * (1 - .60 * t) * ss(-.05, .15, t) * brow; st = N3(P[w] * [1, .5, 1], 700, 2); m = ss(1.25, .55, d / np.maximum(th, 1e-5) + (st - .5) * 1.1); col[w] = mix(col[w], hair * .8, m * .74); h[w] += m * (st - .5) * .0008
            # cheeks, nose tip, ears
            for i, r, s_ in ((205, .022, .16), (425, .022, .16), (1, .014, .18)): d = np.linalg.norm(p - L[i], axis=1); col = mix(col, col * [1.08, .80, .76], ss(r, 0, d) * s_ * 2 * (1 - dead))
            col = mix(col, hexc('#1c0c08'), ss(.0028, .0006, np.linalg.norm((p - (L[2] + [0, .002, -.0015])) * [.38, 1, 1], axis=1)) * .85)
            if freckle: w = front & hd_; s_ = ss(.74, .80, N2(P, 330)) * ss(.05, .02, np.linalg.norm(p - L[1] - [0, .012, 0], axis=1)); col = mix(col, col * [.80, .66, .58], s_ * freckle)
            if stubble: jaw = ss(L[0, 1] + .012, L[0, 1] - .008, p[:, 1]) * ss(-.03, .0, p[:, 1] - L[152, 1] + .01) * ss(-.03, .01, p[:, 2]); col = mix(col, hair, jaw * (.35 + .5 * (N3(P, 800) - .4)) * stubble)
            if scalp: line = scalp_mask(p, H); col = mix(col, hair * .75, line * scalp * (.85 + .15 * N3(P * [1, .3, 1], 500))); h += line * (N3(P * [1, .15, 1], 420, 2) - .5) * .0010; rough += line * .1
            nk = ss(-.02, -.06, p[:, 1]); col *= (1 - .12 * nk)[:, None]
        if hand:                                                                             # nails, knuckles, grime
            for fd in hand:
                w0, dn, fr, inn = fd.frame
                for i, j in enumerate(fd.fing): e = j[-1] - inn * .0045 - unit(j[-1] - j[-2]) * .0015; d = np.linalg.norm((P - e) * 1.0, axis=1); m = ss(.0068, .0054, d) * ss(.15, .5, (N * -inn).sum(1)); col = mix(col, hexc(nails) if not dead else hexc('#4a3f2c'), m * .9); rough -= m * .2; [None for _ in ()]
                for i, j in enumerate(fd.fing[:4]):
                    for e in j[:-1]: d = np.linalg.norm(P - e + inn * .006, axis=1); m = ss(.012, .003, d); col = mix(col, col * [1.02, .80, .74], m * .5); h += m * np.sin((P @ dn) * 2600) * .00018
        if claw:
            for fd in claw:
                for j in fd.fing: a = unit(j[2] - j[1]); d = (P - j[2]) @ a; m = ss(-.012, .010, d + (b - .5) * .02) * (np.linalg.norm(P - (j[2] + j[3]) / 2, axis=1) < np.linalg.norm(j[3] - j[2]) * .5 + .03); bone_ = mix(hexc('#8a7a5c') * (.7 + .6 * N2(P * [1, .2, 1], 160, 2))[:, None], hexc('#231a12'), ss(.03, .10, d)); col = mix(col, bone_, m); rough += (.35 - rough) * m
        if wounds: m = wound_mask(P, wounds); col, rough, h = flesh(P, col, rough, h, m); near = wound_mask(P, [(c, r * 1.7, s_) for c, r, s_ in wounds], 26); col = mix(col, hexc('#4d0c08'), near * (1 - m) * .55)
        if blood_: col, rough = blood(P, col, rough, blood_, seed)
        if gore and H is not None: d = np.linalg.norm((P - head_at - H.lm[17]) * [1, .55, .9], axis=1); m = ss(.046, .014, d + (N1(P * [1, .4, 1], 90, 3) - .5) * .060) * ss(.30, .50, N3(P * [1, .5, 1], 130, 2) + ss(.030, .010, d) * .4); col = mix(col, mix(hexc('#5a100b'), hexc('#230604'), N2(P, 60)), m * gore * .92); rough = rough + (.46 - rough) * m * gore
        return dict(col=col * (.62 + .38 * ss(0, .75, ao))[:, None], rough=np.clip(rough, .2, 1), h=h, mat=MAT['skin'])
    return f

MAT = dict(none=0, skin=1, plain=2, denim=3, knit=4, canvas=5, leather=6, metal=7)          # tiles of detail.py; the game gives each its own grain and gloss
def mat_of(name):
    """For painters that do not say what they paint."""
    k = name.lower(); return 0 if k in ('dog', 'eye', 'teeth', 'lash', 'hair', 'brow') else 1 if k.startswith(('head', 'hand', 'body', 'small', 'sturgeon', 'arm', 'stump', 'growth', 'shell', 'item', 'gut', 'tent', 'spike', 'claw', 'maw')) else 6 if k.startswith(('boot', 'belt', 'strap', 'holster', 'knee', 'shoe', 'gear', 'mask', 'vest', 'glove', 'pouch', 'sole')) else 2
EAR = 0                                                                                 # 1: the hair is cut round the ear (clipped heads)
def scalp_mask(p, H, low=0):
    """1 where head hair grows."""
    L = H.lm / (H.sc / .0097); p = p / (H.sc / .0097); k = 1; y0 = L[10, 1] - .002; y = p[:, 1]; z = p[:, 2]; x = np.abs(p[:, 0]); front = y0 - (.018 + .024 * ss(.046, .020, z)) * ss(.030, .062, x); line = np.where(z > .018, front, np.where(z > -.004, front + (.112 * k - front) * ss(.018, -.002, z) - .030 * ss(.012, .018, z) * 0, .052 * k - .055 * ss(-.03, -.075, z))); ear = ss(-.0005, .0015, x - .0735 * H.w - .0008) * ss(.040, .034, np.abs(z + .014)) * ss(.040, .046, y) * ss(.136, .130, y); ear = ss(1.0, .90, np.hypot((z + .012) / .033, (y - .090) / .043)) * ss(.052, .056, x) if EAR else ear; soft = 1.3 if EAR else 1; return (1 - ear) * ss(-.013 * soft, .008 * soft, y - line + (N1(p, 160, 2) - .5) * .016 * soft + (N2(p * [1, .2, 1], 420) - .5) * .010 - low)

def cloth(c1, c2=None, weave='plain', dirt=.4, wear=.4, tint=0, bloods=0, seed=0, pattern=None, edge_dark=.5, rough=.88, gore_at=(), scale=1.0, wet=0):
    """Woven cloth. pattern(rest, col) may recolour using the unsimulated position; attrs: edge = distance to the nearest open border."""
    A = hexc(c1); C = hexc(c2) if c2 else A * .7
    def f(q):
        P, R, ao = q['P'], q['rest'], q['ao']; n = len(P); a, b, c = N1(R + seed, 5, 3), N2(R + seed, 24, 3), N3(R + seed, 90, 2); col = np.tile(A, (n, 1)); hh = np.zeros(n)
        if pattern is not None: r = pattern(q, col); col, hh = (r if isinstance(r, tuple) else (r, hh))
        fr = {'denim': 1500, 'canvas': 1100, 'knit': 800}.get(weave, 1300) / scale; w = np.sin((R[:, 0] + R[:, 2]) * fr) * np.sin(R[:, 1] * fr); tw = np.sin((R[:, 0] + R[:, 2] + R[:, 1]) * fr); g = tw if weave == 'denim' else w; col = col * (1 + .05 * g + .16 * (b - .5) + .10 * (c - .5))[:, None]; h = hh + g * .00010 + (c - .5) * .00035
        cur = ss(.55, .95, ao); col = mix(col, np.clip(col * 1.28 + .035, 0, 1), wear * cur * ss(.42, .68, b) * .8); col = mix(col, C * .55, wear * .5 * ss(.62, .30, ao))                       # worn ridges, dark folds
        d = ss(.42, .72, a + (b - .5) * .4); col = mix(col, hexc('#2c251a'), dirt * d * .60); low = ss(.55, .05, P[:, 1]); col = mix(col, hexc('#2a231a'), low * dirt * (.45 + .5 * b)); st = ss(.60, .75, N1(R + 31 + seed, 8, 3)); col = mix(col, hexc('#4b4028'), st * dirt * .35)
        ro = np.full(n, rough) - .05 * d
        if 'edge' in q: e = q['edge']; h += .0007 * ss(.0085, .0065, e) - .0006 * np.exp(-((e - .0100) / .0013) ** 2); col = mix(col, col * .55, edge_dark * ss(.006, .0, e + (c - .5) * .006)); col *= (1 - .18 * np.exp(-((e - .0100) / .0016) ** 2))[:, None]
        if 'hole' in q: e = q['hole']; m = ss(.020, .001, e + (b - .5) * .02); col = mix(col, hexc('#2a0b08') if bloods else hexc('#1c1712'), m * .75); h += ss(.004, 0, e) * (N3(R, 700) - .5) * .0016
        for c0, r0 in gore_at: d0 = np.linalg.norm((P - c0) * [1, .62, 1], axis=1) / r0; dn = np.linalg.norm((P - c0 + [0, r0 * .7, 0]) * [1.5, .40, 1.5], axis=1) / r0; m = ss(1.0, .55, np.minimum(d0, dn) + (N1(P * [1, .5, 1], 26, 3) - .5) * 1.0); th = ss(.3, 1, m); col = mix(col, mix(hexc('#4b0c08'), hexc('#1d0504'), th * (.5 + .5 * b)), m * .93); ro = ro + (.66 - ro) * m
        if bloods: col, ro = blood(P, col, ro, bloods, seed, dry=.66)
        if wet: ro -= wet * ss(.4, .7, a); col *= (1 - .25 * wet * ss(.4, .7, a))[:, None]
        return dict(col=np.clip(col, 0, 1) * (.42 + .58 * ss(0, .85, ao))[:, None], rough=np.clip(ro, .25, 1), h=h, tint=np.full(n, float(tint)), mat=MAT[weave])
    return f

def leather(c1, rough=.5, dirt=.4, wear=.5, seed=0, bloods=0, regions=()):
    """Boots, belts, holsters, straps. regions: (fn(P)->mask, colour, roughness)."""
    A = hexc(c1)
    def f(q):
        P, ao = q['P'], q['ao']; n = len(P); a, b, c = N1(P + seed, 14, 3), N2(P + seed, 70, 3), N3(P + seed, 420, 2); col = np.tile(A, (n, 1)) * (1 + .22 * (b - .5) + .14 * (c - .5))[:, None]; ro = np.full(n, rough) + .16 * (b - .5); cr = ss(.03, .0, np.abs(N1(P, 85, 2) - .5)); h = (c - .5) * .0004 - cr * .0004
        mt = np.full(n, MAT['leather'])
        for fn, cc, r in regions: m = fn(P); mt = np.where((m > .5) & (r <= .42), MAT['metal'], mt); col = mix(col, hexc(cc) * (1 + .25 * (b - .5))[:, None], m); ro = ro + (r - ro) * m
        col = mix(col, np.clip(col * 1.7 + .05, 0, 1), wear * ss(.80, 1, ao) * ss(.45, .65, b) * .7); d = ss(.40, .70, a) + ss(.16, .0, P[:, 1]) * .5; col = mix(col, hexc('#3a3022'), dirt * np.clip(d, 0, 1) * .55); ro += dirt * .2 * np.clip(d, 0, 1)
        if bloods: col, ro = blood(P, col, ro, bloods, seed)
        return dict(col=np.clip(col, 0, 1) * (.45 + .55 * ss(0, .85, ao))[:, None], rough=np.clip(ro, .15, 1), h=h, mat=mt)
    return f

def flat(c, rough=.5, noise=.1):
    A = hexc(c); return lambda q: dict(col=np.tile(A, (len(q['P']), 1)) * (1 + noise * (N2(q['P'], 120, 2) - .5))[:, None] * (.5 + .5 * q['ao'])[:, None], rough=np.full(len(q['P']), rough))

def eyeball(H, at, iris='#5b4632', dead=0, glow=None):
    def f(q):
        P = q['P'] - at; n = len(P); col = np.tile(hexc('#d9d2c6') if not dead else hexc('#b3a988'), (n, 1)); ro = np.full(n, .10)
        for c, s in zip(H.eyes, (1, -1)):
            d = P - c; w = np.linalg.norm(d, axis=1) < H.eyeR * 1.2; g = unit(np.array([.015 * s, -.01, 1.0])); r = np.linalg.norm(np.cross(unit(d[w]), g), axis=1) * H.eyeR + (d[w] @ g < 0) * 1; v = ss(.03, .006, np.abs(N2(P[w], 190, 2) - .5)); k = mix(col[w], hexc('#8c3a30'), v * (.30 + .5 * dead) * ss(.006, .012, r)); an = np.arctan2(d[w, 1], d[w, 0]); st = N3(np.c_[np.cos(an) * 3, np.sin(an) * 3, r * 250], 2.2, 2)
            if dead < .8: ic = hexc(iris) * (.7 + .8 * st)[:, None]; R = .0066; k = mix(k, ic, ss(R + .0004, R - .0004, r)); k = mix(k, hexc('#0c0806'), ss(R - .0014, R + .0002, r) * ss(R + .0006, R, r) * .7); k = mix(k, np.array([.01, .01, .01]), ss(.0030, .0024, r))
            else: k = mix(k, hexc('#8d8f86') * (.8 + .4 * st)[:, None], ss(.0066, .0052, r) * .75); k = mix(k, hexc('#5c5f5a'), ss(.0028, .0018, r) * .6)
            col[w] = k * (.55 + .45 * ss(-.0085, -.001, -(d[w, 1] - .001)))[:, None]
        return dict(col=col * (.35 + .65 * ss(0, .5, q['ao']))[:, None], rough=ro)
    return f

def gums(H, at):
    L = H.lm; ut, lb = L[13], L[14]
    def f(q):
        P = q['P'] - at; n = len(P); y = P[:, 1]; up = np.abs(y - ut[1]) < np.abs(y - lb[1]); g = np.where(up, ss(ut[1] - .0005, ut[1] + .0015, y), ss(lb[1] - .0005, lb[1] - .0030, y)); b = N2(P, 220, 2); col = mix(np.tile(hexc('#a08a58'), (n, 1)) * (.75 + .5 * b)[:, None], hexc('#4a1614'), g); tongue = ss(ut[2] - .020, ut[2] - .024, P[:, 2]) * ~up; col = mix(col, hexc('#3c1010'), tongue); col = mix(col, hexc('#3a0705'), ss(.50, .62, N1(P, 160, 2)) * .75); return dict(col=col * (.25 + .75 * ss(0, .7, q['ao']))[:, None], rough=np.full(n, .28))
    return f
