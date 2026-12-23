"""The cast. python cast.py <kind> <out dir> [resolution]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from wardrobe import *
P = np.array
FEM = [(172, -.42, .16, 0, 3.0), (136, -.48, .12, 0, 2.2), (152, 0, .46, .08, 1.9), (149, -.06, .20, 0, 1.4), (150, .04, .10, 0, 1.4), (1, 0, .34, -.48, 1.3), (2, 0, .12, -.05, .8), (195, 0, .05, -.12, 1.0), (168, 0, 0, -.15, 1.2), (105, 0, .10, -.35, 1.8), (9, 0, 0, -.20, 1.8), (205, .10, .15, .15, 1.6), (0, 0, .06, .12, .7), (17, 0, -.05, .14, .8), (98, -.40, .08, 0, .8), (61, -.06, .05, 0, .7)]
MASC = [(172, .45, -.1, 0, 2.8), (152, 0, -.35, .15, 2.2), (1, .0, -.1, .28, 1.4), (98, .12, 0, 0, .9), (105, 0, -.22, .32, 1.8), (9, 0, 0, .25, 1.6)]
GAUNT = MASC + [(205, -.12, .1, -.42, 2.6), (50, 0, .1, -.28, 1.9), (105, 0, -.1, .25, 1.6), (162, -.2, 0, 0, 1.6)]

def plac(q, col, c='#cfc8b4', x0=0, y0=.95, y1=1.45, h=1):
    """Shirt front: placket, stitches, buttons, breast pocket."""
    R = q['rest']; x, y, f = R[:, 0] - x0, R[:, 1] / h, R[:, 2] > 0; hh = np.zeros(len(R)); l = np.abs(x); m = f & (y < y1); hh += m * (.0010 * ss(.0165, .0150, l) - .0005 * np.exp(-((l - .0125) / .0008) ** 2)); col = mix(col, col * .72, m * np.exp(-((x - .016) / .0014) ** 2)); dy = (y - .93) % .085 - .0425; r = np.hypot(x, dy); b = m * ss(.0056, .0048, r); col = mix(col, hexc(c), b); hh += b * .0014 - m * .0008 * ss(.0014, .0006, np.abs(np.hypot(x, dy) - .0018)); return col, hh
def pocket(R, x, y, w, h, z=1):
    d = np.maximum(np.abs(R[:, 0] - x) - w, np.abs(R[:, 1] - y) - h); f = (R[:, 2] * z > 0); return f * (.0012 * ss(.001, -.001, d) - .0006 * np.exp(-((d + .004) / .0008) ** 2)), f * np.exp(-(d / .0014) ** 2)
def seams(q, col, h=1):
    """Trouser side seams, fly, pockets, worn knees."""
    R = q['rest']; N = np.zeros(len(R)); y = R[:, 1] / h; hh = N.copy(); s = np.exp(-(R[:, 2] / .0016) ** 2) * (y < .98); hh -= s * .0007; col = mix(col, col * .65, s * .6); fl = (R[:, 2] > 0) * (np.abs(R[:, 0]) < .03) * (y > .86); e = np.exp(-((R[:, 0] - .022) / .001) ** 2) * fl; hh -= e * .0006; col = mix(col, col * .7, e * .6); p = np.exp(-((R[:, 2] - .035 - (y - .93) * .55) / .0018) ** 2) * (y > .84) * (y < .985) * (np.abs(R[:, 0]) > .07); hh -= p * .0012; col = mix(col, col * .5, p * .7); wb = np.exp(-((y - 1.005) / .0012) ** 2); hh -= wb * .0008
    for x in (-.085, .085): a, b = pocket(R * [1, 1 / h, 1], x, .915, .062, .070, -1); hh += a; col = mix(col, col * .6, b * .6)
    kn = np.exp(-((y - .50) / .07) ** 2) * (R[:, 2] > 0); return mix(col, np.clip(col * 1.35 + .03, 0, 1), kn * .45), hh
def belt(s, y=1.005, w=.020, off=.021, c='#1b1512', buckle='#8f7b45', tris=420, extra=None):
    def dr(fd, b):
        lo, hi = [-.30 * s.w, (y - .05) * s.h, -.25 * s.h], [.30 * s.w, (y + .05) * s.h, .25 * s.h]; fd.add(lambda X, Y, Z: smax(np.maximum(b(X, Y, Z) - off, off - .008 - b(X, Y, Z)), np.abs(Y - y * s.h) - w, .003) + (np.abs(X) > (.170 if s.sex == 'f' else .195) * s.w), lo, hi, k=.002); zz = np.linspace(0, .3, 300); z = zz[np.argmin(np.abs(s.fd.at(np.c_[np.zeros(300), np.full(300, y * s.h), zz]) - off))]; s.buckle = z
        for a, bb in (((-.026, 1), (.026, 1)), ((-.026, -1), (.026, -1)), ((-.026, 1), (-.026, -1)), ((.026, 1), (.026, -1)), ((0, .9), (0, -.9))): fd.cap([a[0], y * s.h + a[1] * w * .95, z + .003], [bb[0], y * s.h + bb[1] * w * .95, z + .003], .0034, .0034, k=.001)
        if extra: extra(fd, b, z)
    s.gear('belt', dr, pt.leather(c, .45, regions=[(lambda P: ss(.032, .029, np.abs(P[:, 0])) * ss(s.buckle + .0005, s.buckle + .002, P[:, 2]), buckle, .3)]), tris, .0022, lo=[-.30 * s.w, (y - .16) * s.h, -.26 * s.h], hi=[.30 * s.w, (y + .06) * s.h, .28 * s.h])

def shambler(out, res):
    s = Person('shambler', head=dict(moves=GAUNT, gape=.30, lids=(.04, .0), neck=.95, crook=.25)); h = s.at; w = [(h + [-.050, .046, .055], .024, 1.2), (P([.085, 1.27, .115]), .040, 1.2), (P([-.262, 1.13, .02]), .030, 1.5)]
    s.skins(wounds=w, base='#9a8a70', dead=1, lips='#5a3f3c', hair='#1d1813', scalp=.85, rot=.5, gore=1, stubble=.5, veins=.3); s.eyes(dead=1)
    pin = lambda v: ss(.960, 1.0, v[:, 1]); s.garment('trousers', .009, s.keep_legs(1.03, .052), pt.cloth('#353a47', weave='denim', dirt=.55, wear=.5, bloods=.25, pattern=seams), 2600, pin=pin, grow=.05, holes=[(P([.10, .50, .07]), .030, .8), (P([-.13, .36, .05]), .020, 1.4)], tear=.02)
    s.garment('shirt', .013, s.keep_top(.875, .006, front=.35), pt.cloth('#8c8675', dirt=.55, wear=.3, bloods=.38, tint=1, pattern=lambda q, c: plac(q, np.where((np.abs(((q['rest'][:, 0] * 1.0) % .022) - .011) < .0012)[:, None], c * .62, c)), gore_at=[(P([.05, 1.38, .09]), .13), (P([-.27, 1.13, .02]), .07)]), 4200, pin=lambda v: ss(.028, .0, s.neckring(v, .086, .02, .35)) * .9, grow=.055, holes=[(P([.085, 1.265, .13]), .040, 1.2), (P([-.262, 1.13, .03]), .034, 1.6), (P([-.11, 1.02, .11]), .020, 1.8), (P([.05, 1.18, -.12]), .036, 1.2)], tear=.045)
    collar(s, pt.cloth('#8c8675', dirt=.6, bloods=.45, tint=1, gore_at=[(P([.03, 1.44, .07]), .09)])); s.boots(pt.leather('#2a1c13', .42, regions=[(lambda P: ss(.020, .017, P[:, 1]), '#0f0c0a', .8)]), top=.095, sole=.018, laces=True, tris=900)
    short_hair(s, 330, .055, .55, 3); s.fig.meta = dict(hair='#241d17'); s.finish(out, res=res)

def player(out, res):
    s = Person('player', 'f', .965, .90, head=dict(width=.915, scale=.0093, moves=FEM, lids=(-.05, .015), eye=1.15, neck=.80, skull=.955), hand_=dict(a=.90, curl=.45)); h = s.at; H = s.h
    s.skins(base='#c29a80', lips='#a8645a', hair='#2a1a12', makeup=.25, scalp=1, blood_=0, tris=(7500, 1700, 3000), head_dens=3.0); s.eyes('#4f5b4a'); s.lashes()
    glove = [(lambda P: np.ones(len(P)), '#1f1e1d', .62)]
    for p in s.fig.parts:                                                                 # fingerless gloves are painted on, with a rolled edge
        if p['name'].startswith('hand'):
            fd = s.hands[p['name'][-1]]; w0, dn, fr, inn = fd.frame; base = p['paint']; lea = pt.leather('#24211f', .60, wear=.7, dirt=.35)
            def g(P, fd=fd, dn=dn, w0=w0): u = (P - w0) @ dn; th = np.linalg.norm(P - fd.fing[4][2], axis=1); near = np.minimum.reduce([np.linalg.norm(P - (j[1] * .45 + j[2] * .55), axis=1) for j in fd.fing[:4]]); t = np.minimum.reduce([(P - (j[1] * .55 + j[2] * .45)) @ unit(j[2] - j[1]) + (np.linalg.norm(P - j[2], axis=1) > .035) * -1 for j in fd.fing[:4]]); m = np.max([((P - (j[1] * .55 + j[2] * .45)) @ unit(j[2] - j[1])) * (np.linalg.norm(P - j[2], axis=1) < .026) for j in fd.fing[:4]], 0); m = np.maximum(m, ((P - fd.fing[4][1] * .3 - fd.fing[4][2] * .7) @ unit(fd.fing[4][2] - fd.fing[4][1])) * (th < .032)); return -m, u + .060
            def paint(q, base=base, lea=lea, g=g): a, b = base(q), lea(q); e, u = g(q['P']); m = ss(-.0006, .0006, np.minimum(e + 1e-9, u)); rim = np.exp(-((np.minimum(e, u) - .0025) / .0018) ** 2); return dict(col=mix(a['col'], b['col'] * (1 + .5 * rim)[:, None], m), rough=a['rough'] + (b['rough'] - a['rough']) * m, h=a['h'] * (1 - m) + m * (b['h'] + .0010))
            n = normals(p['v'], p['f']); e, u = g(p['v']); p['v'] = p['v'] + n * (.0012 * ss(-.0008, .0008, np.minimum(e, u)))[:, None]; p['paint'] = paint
    if os.environ.get('FACE'): s.bodypart = None; tied_hair(s, [0, .120, -.108], tail=(.20, .020), n=300, width=.017, loose=2); s.fig.meta = dict(hair='#4a3022'); return s.finish(out, res=res)     # quick look at the face alone
    s.garment('trousers', .010, s.keep_legs(1.045, .15), pt.cloth('#3a3b36', weave='canvas', dirt=.35, wear=.5, pattern=lambda q, c: seams(q, c, H)), 3400, pin=lambda v: np.maximum(ss(.965, 1.0, v[:, 1] / H), ss(.19, .16, v[:, 1]) * .8), grow=.075, bend=.35, frames=30)
    s.garment('tee', .009, s.keep_top(.93, .355, neck=.074, front=.10), pt.cloth('#35505c', weave='knit', dirt=.35, wear=.4, tint=0), 2600, pin=lambda v: np.maximum(ss(.022, .0, s.neckring(v, .074, .02, .10)) * .9, ss(1.02, .97, v[:, 1] / H) * (~s.armlen(v)[1])), grow=.045)
    s.boots(pt.leather('#2b2019', .45, wear=.7, regions=[(lambda P: ss(.024, .021, P[:, 1]), '#100e0d', .85)]), top=.21, sole=.024, tris=1700, k=.93, heel=.004)
    vest_gear(s); short = s.at; tied_hair(s, [0, .120, -.108], tail=(.20, .020), n=300, width=.017, loose=2); s.fig.meta = dict(hair='#4a3022'); s.finish(out, res=res)

def vest_gear(s):
    H = s.h; Y = lambda y: y * H; pch = [(-.074, 1.085, .027, .040), (-.012, 1.085, .027, .040), (.052, 1.085, .027, .040)]
    zz = np.linspace(0, .3, 400); surf = lambda x, y, off: zz[::-1][np.argmax(s.fd.at(np.c_[np.full(400, x), np.full(400, y), zz[::-1]]) < off)]
    box = lambda c, h, r: (lambda X, Y_, Z: np.sqrt(np.maximum(np.abs(X - c[0]) - h[0] + r, 0) ** 2 + np.maximum(np.abs(Y_ - c[1]) - h[1] + r, 0) ** 2 + np.maximum(np.abs(Z - c[2]) - h[2] + r, 0) ** 2) - r)
    bx = lambda fd, c, h, r=.005, k=.002: fd.add(box(c, h, r), P(c) - h, P(c) + h, k)
    def dr(fd, b):
        lo, hi = [-.20, Y(1.02), -.20], [.20, Y(1.47), .22]
        def panel(X, Y_, Z):
            d = b(X, Y_, Z); sh = np.maximum(d - .031, .012 - d); ax = np.abs(X); top = Y(1.375) - .02 * np.cos(np.clip(ax / .08, 0, 1.5)) + (Z < 0) * .03; bot = Y(1.035); reg = np.maximum(np.maximum(Y_ - top, bot - Y_), ax - np.interp(Y_, [Y(1.03), Y(1.18), Y(1.26), Y(1.37)], [.17, .17, .122, .098])); st = np.maximum(np.abs(ax - .072) - .021, Y(1.30) - Y_); return smax(sh, np.minimum(reg, st), .004)
        fd.add(panel, lo, hi, k=0)
        for x, y, w, h in pch: z = surf(x, Y(y), .031); bx(fd, [x, Y(y), z + .010], [w, h, .017], .007); bx(fd, [x, Y(y) + h * .62, z + .017], [w + .0015, h * .42, .0125], .005); fd.cap([x, Y(y) + h * .32, z + .030], [x, Y(y) + h * .32, z + .031], .0045, .0045, k=.001)
        z = surf(.082, Y(1.28), .031); bx(fd, [.084, Y(1.285), z + .012], [.022, .042, .015], .005); fd.cap([.098, Y(1.32), z + .012], [.099, Y(1.365), z + .006], .0032, .0026, k=.002)       # radio
        z = surf(-.075, Y(1.255), .031); bx(fd, [-.072, Y(1.262), z + .006], [.032, .030, .010], .004); bx(fd, [-.072, Y(1.282), z + .011], [.0335, .013, .008], .003)
        for y in (1.10, 1.16):                                                              # side straps
            fd.add(lambda X, Y_, Z, y=y: np.maximum(np.maximum(np.abs(b(X, Y_, Z) - .0325) - .0025, np.abs(Y_ - Y(y)) - .011), np.maximum(.10 - np.abs(X), np.abs(X) - .158)), [-.2, Y(y) - .02, -.12], [.2, Y(y) + .02, .16], k=.001)
    dark = pt.cloth('#2a2f31', weave='canvas', dirt=.35, wear=.55, rough=.85); s.gear('vest', dr, dark, 4200, .0027, lo=[-.21, Y(1.00), -.22], hi=[.21, Y(1.50), .25], dens=1.1)
    s.covers = []
    def bl(fd, b, z):
        for x, w in ((-.135, .024), (.125, .030)): c = [x, Y(.965), .055]; bx(fd, c, [w, .040, .035], .006); bx(fd, [x, Y(.965) + .022, .058], [w + .002, .020, .036], .005)
    belt(s, .985, .020, .024, '#2a1d13', '#6f6750', 700, bl)
    Th = s.B['thighR'][1]; K = s.B['shinR'][1]; ax = unit(K - Th)
    def hol(fd, b):
        c = Th + ax * .115 + [-.088, 0, .004]
        for y in (.075, .165): q = Th + ax * y; fd.add(lambda X, Y_, Z, q=q: np.maximum(np.maximum(np.abs(b(X, Y_, Z) - .0225) - .0025, np.abs((X - q[0]) * ax[0] + (Y_ - q[1]) * ax[1] + (Z - q[2]) * ax[2]) - .011), X + .004), [-.25, q[1] - .03, -.13], [-.004, q[1] + .03, .13], k=.001)
        bx(fd, c, [.011, .070, .040], .009, .004); bx(fd, c + [-.002, .062, .010], [.015, .028, .030], .008, .003); fd.cap(c + [-.002, .080, .012], c + [-.004, .128, -.014], .0125, .0135, k=.002, sq=(.9, 1.35)); fd.cap(c + [.004, .06, 0], P([-.150, Y(.985), .0]), .010, .010, k=.003, sq=(.5, 1.6))
    s.gear('holster', hol, pt.leather('#1d1815', .5, wear=.8), 900, .0021, lo=[-.26, Th[1] - .25, -.14], hi=[.0, Y(1.0), .14])
    for k in 'LR':
        K = s.B['shin' + k][1]
        def kp(fd, b, K=K): z = surf(K[0], K[1], .016); fd.ell([K[0], K[1] + .008, z + .002], [.050, .066, .020], k=.004); [fd.add(lambda X, Y_, Z, y=y: np.maximum(np.maximum(np.abs(b(X, Y_, Z) - .0205) - .0025, np.abs(Y_ - y) - .009), np.abs(X - K[0]) - .09), [K[0] - .09, y - .02, -.11], [K[0] + .09, y + .02, .11], k=.001) for y in (K[1] + .040, K[1] - .038)]
        s.gear('knee' + k, kp, pt.leather('#26282a', .62, wear=.9), 500, .0024, lo=[K[0] - .095, K[1] - .09, -.12], hi=[K[0] + .095, K[1] + .10, .13])


# ---- helpers for the less human
def lumps(items):
    """Swellings: (centre, radius). Returns a displacement and a paint wrapper."""
    C = [(P(c, float), r) for c, r in items]
    def mask(p):
        m = np.zeros(len(p)); t = np.zeros(len(p)); w = (np.stack([pt.N1(p, 13, 2), pt.N2(p, 13, 2), pt.N3(p, 13, 2)], 1) - .5)
        for c, r in C: d = np.linalg.norm(p + w * r * 1.25 - c, axis=1) / r; k = ss(1.08, .22, d); t = np.maximum(t, r * k); np.maximum(m, k, out=m)
        return m, t
    def disp(v, n): m, t = mask(v); knob = np.abs(pt.N1(v, 24, 2) - .5) * 2; return n * (t * (.34 + .16 * (1 - knob)) + m * .012 * (pt.N3(v, 40, 2) - .5))[:, None]
    def wrap(fn, c1='#8a7c42', c2='#5a1f1a'):
        def f(q):
            r = fn(q); p = q['P']; m, t = mask(p); a = ss(.25, .80, m + (pt.N2(p, 30, 3) - .5) * .5); g = pt.N1(p + 4, 18, 3); v = ss(.030, .005, np.abs(pt.N1(p, 30, 2) - .5)); c = mix(np.tile(hexc(c1), (len(p), 1)) * (.65 + .7 * pt.N2(p, 40, 2))[:, None], hexc(c2), ss(.35, .65, g)); c = mix(c, hexc('#8a7a55'), ss(.66, .82, pt.N3(p + 2, 22, 2)) * .5); c = mix(c, hexc('#260a10'), v * .75); c = mix(c, r['col'], .18)
            r['col'] = mix(r['col'], c * (.5 + .5 * q['ao'])[:, None], a * .92); r['rough'] = r['rough'] + (.36 + .2 * (g - .5) - r['rough']) * a; r['h'] = r['h'] + v * a * .0012; return r
        return f
    return disp, wrap
def muscle(seed=0, fat=.4):
    """Skinned: fibres, tendon, scraps of fat."""
    def f(q):
        p, ao = q['P'], q['ao']; n = len(p); u = pt.N1(p, 9, 2); fib = pt.N2(np.c_[p[:, 0] * 330 + u * 9, p[:, 1] * 34, p[:, 2] * 330 + u * 9], 1, 2); g = pt.N3(p + seed, 16, 3); c = mix(np.tile(hexc('#58201a'), (n, 1)), hexc('#2c0c0b'), ss(.35, .7, g)); c = mix(c, hexc('#855043'), ss(.58, .85, fib) * .6); t = ss(.60, .72, pt.N1(p + 9, 12, 2)); c = mix(c, hexc('#b09a78') * (.7 + .5 * fib)[:, None], t * fat); v = ss(.022, .004, np.abs(pt.N2(p + 3, 15, 2) - .5)); c = mix(c, hexc('#2a1030'), v * .7); c = mix(c, hexc('#1b0606'), ss(.62, .78, pt.N3(p + 4, 30, 2)) * .6); return dict(col=c * (.45 + .55 * ss(0, .8, ao))[:, None], rough=np.clip(.52 + .30 * (g - .5) + .2 * t, .3, 1), h=(fib - .5) * .0010 + v * .0008)
    return f
def skirtfield(s, y1, r, y0=1.0, front=1.0, k=.05):
    f = Field(s.fd.lo, s.fd.lo + (s.fd.n - 1) * s.fd.c, s.fd.c); f.f = s.fd.f.copy(); F = s.sex == 'f'; w = .155 if F else .160; f.loft([0, (y0 + .02) * s.h, 0], [0, y1 * s.h - .03, 0], [(0, .06, .05, .05, 2.2), (.12, w * .86, .095, .095, 2.2), (.30, w * 1.10, .105, .118, 2.2), (1, r, r * .80 * front, r * .84, 2.1)], k=k, side=[1, 0, 0]); return f
def wrapband(s, name, paint, y, w, tilt=0, off=.0035, tris=500, extra=None, th=.0035):
    """Bandage or cloth wound round the head."""
    fd = s.H.field; g = s.g; f = Field(fd.lo + s.at, fd.lo + (fd.n - 1) * fd.c + s.at, .0022 * g)
    X, Y, Z = np.meshgrid(*f.ax, indexing='ij'); q = np.stack([X, Y, Z], -1).reshape(-1, 3) - s.at; b = fd.at(q); r = np.full(len(q), .05)
    for yy, ww, tt, o in ([(y, w, tilt, off)] + (extra or [])): sl = np.abs(q[:, 1] / g - yy - tt * q[:, 0] / g + (pt.N1(q, 30) - .5) * .006) * g - ww * g; r = np.minimum(r, smax(np.maximum(b - (o + th) * g, o * .2 * g - b), sl, .003))
    f.f = r.reshape(X.shape).astype(f32); v, t = f.mesh(); v = smooth(v, t, 2); s.fig.add(name, v, t, tris, paint, bone='head', dens=1.6)
gauze = lambda c='#9c927c', b=.5, seed=0: (lambda fn: (lambda q: (lambda r, st: dict(r, col=r['col'] * (1 - .28 * st)[:, None], h=r['h'] - st * .0009))(fn(q), ss(.10, .02, np.abs(((q['P'][:, 1] + .22 * q['P'][:, 0] + .008 * pt.N1(q['P'], 30)) / .0115) % 1 - .5)))))(pt.cloth(c, dirt=.8, wear=.2, bloods=b, seed=seed))
def tie(s, c='#1a1c24', off=.021, y1=1.03):
    zz = np.linspace(0, .32, 400); ys = np.linspace(1.425, y1, 26) * s.h; z = np.array([zz[np.argmin(np.abs(s.fd.at(np.c_[np.zeros(400), np.full(400, y), zz]) - off))] for y in ys]); z = np.minimum.accumulate(z[::-1])[::-1] if False else np.maximum.accumulate(z); t = np.linspace(0, 1, 26); w = np.interp(t, [0, .05, .09, .8, .93, 1], [.017, .015, .012, .034, .036, .002]); prof = [P([[-w[i], ys[i], z[i] - .003], [-w[i] * .5, ys[i], z[i] + .001], [0, ys[i], z[i] + .003 + (.007 if i < 2 else 0)], [w[i] * .5, ys[i], z[i] + .001], [w[i], ys[i], z[i] - .003]]) + [.010 * np.sin(t[i] * 3), 0, 0] for i in range(26)]; v, f = strip(range(26), lambda i: prof[i]); f = f if (normals(v, f)[:, 2].mean() > 0) else f[:, ::-1]; v, f = subdivide(v, f, 1); s.fig.add('tie', v, f, 260, pt.cloth(c, dirt=.3, bloods=.3), attrs={'edge': edgedist(v, f)})
SHOE = lambda c='#2a1c13', d=.4, sole='#0f0c0a', sh=.020: pt.leather(c, .42, dirt=d, regions=[(lambda q: ss(sh, sh - .003, q[:, 1]), sole, .8)])

def worker(out, res):
    s = Person('worker', h=1.03, w=1.05, torso_=dict(bulk=1.05), limbs_=dict(arm=1.06, leg=1.04), head=dict(moves=GAUNT + [(172, .5, -.1, 0, 2.6), (152, 0, -.3, .1, 2.0)], gape=.26, lids=(-.02, .02), neck=1.08, crook=-.2), hand_=dict(a=1.06)); H = s.h; at = s.at; w = [(at + [.040, .165, .035], .034, 1.0), (P([-.08, 1.13, .115]), .050, 1.1)]
    s.skins(lost='L', wounds=w, base='#94866f', dead=1, lips='#54403a', hair='#3b342b', scalp=.85, rot=.6, gore=1, stubble=1, veins=.4, seed=3); s.eyes(dead=1); hv = lambda R: np.maximum.reduce([ss(.021, .019, np.abs(R[:, 1] / H - 1.16)) * (np.abs(R[:, 0]) < .21), ss(.019, .017, np.abs(np.abs(R[:, 0]) - .085)) * (R[:, 1] / H > 1.16)])
    def pat(q, c): r, h = plac(q, c, '#77705c', h=H); m = hv(q['rest']); r = mix(r, hexc('#b9b48f'), m); a, b = pocket(q['rest'], .085, 1.275 * H, .045, .050); return mix(r, r * .6, b * .6), h + a + m * .0004
    A, E = s.B['armL'][1], s.B['foreL'][1]; stump = A + (E - A) * .42
    s.garment('trousers', .012, s.keep_legs(1.03, .055), pt.cloth('#9a5a24', '#5d3412', weave='canvas', dirt=.75, wear=.55, bloods=.25, pattern=lambda q, c: seams(q, c, H)), 2600, pin=lambda v: ss(.960, 1.0, v[:, 1] / H), grow=.06, bend=.4, holes=[(P([-.11, .52, .07]), .035, .8)], tear=.015)
    kt = s.keep_top(.90, .010, neck=.094, front=.25); s.garment('jacket', .018, lambda v: np.minimum(kt(v), np.where(v[:, 0] > .16, .150 - (v - A) @ unit(E - A), 1)), pt.cloth('#9a5a24', '#5d3412', weave='canvas', dirt=.7, wear=.5, bloods=.42, pattern=pat, gore_at=[(stump, .17), (P([-.08, 1.13, .12]), .11), (P([0, 1.42, .08]), .09)]), 4000, pin=lambda v: ss(.028, 0, s.neckring(v, .094, .02, .25)) * .9, grow=.055, bend=.5, holes=[(P([-.08, 1.125, .14]), .052, 1.1), (P([.11, 1.05, .11]), .022, 1.7)], tear=.035)
    collar(s, pt.cloth('#7c4519', dirt=.7, bloods=.4), r=.074, off=.034, stand=.036, flare=.030)
    def st(fd, b):
        u = unit(E - A); fd.cap(A + u * .02, stump, .050, .040, k=.01); fd.cap(stump - u * .01, stump + u * .055, .0125, .0110, k=.004)
        for i in range(9): r = np.random.default_rng(i); a = i * .7; d = P([np.cos(a), 0, np.sin(a)]) * .028; fd.cap(stump + d - u * .02, stump + d * r.uniform(.8, 1.5) + u * r.uniform(.02, .075), .0095, .003, k=.008)
    def stp(q): r = muscle(2)(q); u = unit(E - A); m = ss(.028, .034, (q['P'] - stump) @ u) * (np.linalg.norm(np.cross(q['P'] - stump, u), axis=1) < .0140); r['col'] = mix(r['col'], hexc('#a8957a') * (.7 + .4 * pt.N2(q['P'], 90))[:, None], m * .8); return r
    s.gear('stump', st, stp, 700, .0018, lo=stump - .11, hi=stump + .11)
    s.boots(SHOE('#3a2a1a', .7), top=.17, sole=.024, tris=1100, k=1.06, toe=1.06); s.fig.meta = dict(hair='#3c342a'); s.finish(out, res=res)

def cop(out, res):
    s = Person('cop', h=1.03, w=1.05, torso_=dict(bulk=1.03), limbs_=dict(arm=1.04, leg=1.02), head=dict(moves=GAUNT + [(172, .35, 0, 0, 2.6), (1, 0, 0, .15, 1.3)], gape=.34, lids=(.06, .0), neck=1.04, crook=-.3), hand_=dict(a=1.03)); H = s.h; at = s.at; Y = lambda y: y * H
    w = [(at + [.052, -.040, .010], .036, 1.2), (P([-.08, 1.27, .115]), .040, 1.2)]; s.skins(wounds=w, base='#9a8b76', dead=1, lips='#54403c', hair='#1b1510', scalp=.9, rot=.35, gore=.9, stubble=.7, veins=.4, seed=5); s.eyes(dead=1)
    def pat(q, c):
        r, h = plac(q, c, '#9a8a4a', h=H); R = q['rest']
        for x in (-.082, .082): a, b = pocket(R, x, Y(1.285), .040, .046); a2, b2 = pocket(R, x, Y(1.322), .042, .013); h = h + a + a2; r = mix(r, r * .55, np.maximum(b, b2) * .7)
        for x in (.21,): m = (R[:, 0] > .19) * ss(.040, .037, np.hypot(R[:, 1] - Y(1.33), R[:, 2] + .015)); r = mix(r, hexc('#6f5a1e'), m); r = mix(r, hexc('#1a2338'), m * ss(.028, .026, np.hypot(R[:, 1] - Y(1.33), R[:, 2] + .015)))
        return r, h
    s.garment('trousers', .010, s.keep_legs(1.04, .050), pt.cloth('#23272f', dirt=.45, wear=.45, bloods=.2, pattern=lambda q, c: seams(q, c, H)), 2500, pin=lambda v: ss(.960, 1.0, v[:, 1] / H), grow=.05, holes=[(P([.115, .50, .07]), .030, .9)])
    s.garment('shirt', .012, s.keep_top(.95, .010, front=.10, neck=.082), pt.cloth('#2c3c58', '#141c2c', dirt=.45, wear=.35, bloods=.40, pattern=pat, gore_at=[(at + [.05, -.06, .03], .14), (P([-.08, 1.27, .12]), .09)]), 4200, pin=lambda v: np.maximum(ss(.026, 0, s.neckring(v, .082, .02, .10)) * .9, ss(1.03, .985, v[:, 1] / H) * (~s.armlen(v)[1])), grow=.05, holes=[(P([-.08, 1.265, .13]), .042, 1.2), (P([.285, 1.05, 0]), .026, 1.6)])
    collar(s, pt.cloth('#25324b', dirt=.4, bloods=.5), gap=.22, off=.019, leaf=.040); tie(s); zz = np.linspace(0, .32, 400); surf = lambda x, y, off=.018: zz[::-1][np.argmax(s.fd.at(np.c_[np.full(400, x), np.full(400, y), zz[::-1]]) < off)]
    def ex(fd, b, z):
        for x, wd, hh in ((.105, .024, .034), (.055, .020, .026), (-.075, .022, .030)): zf = surf(x, Y(.985), .024); fd.ell([x, Y(.975), zf + .010], [wd, hh, .018], k=.003)
        fd.cap([-.170, Y(1.0), .02], [-.186, Y(.87), .025], .022, .017, k=.004, sq=(.8, 1.5)); fd.cap([-.178, Y(1.015), .025], [-.176, Y(1.055), -.002], .012, .014, k=.003, sq=(.8, 1.3)); fd.cap([.168, Y(.995), .01], [.200, Y(.73), -.02], .0125, .0115, k=.003)
    belt(s, 1.000, .024, .0235, '#141210', '#8f7b45', 1300, ex); zb = surf(.082, Y(1.375), .017)
    def bd(fd, b): c = P([.080, Y(1.365), zb]); [fd.cap(c, c + [np.sin(a) * .021, np.cos(a) * .024, -.001], .009, .0045, k=.004, sq=(1, .5)) for a in np.arange(5) * 2 * np.pi / 5]; fd.ell(c + [0, 0, .003], [.012, .013, .006], k=.002); fd.cap([-.10, Y(1.345), zb - .001], [-.060, Y(1.345), zb + .001], .0050, .0050, k=.001, sq=(1, .6))
    s.gear('badge', bd, pt.leather('#9c8238', .30, wear=1, dirt=.3), 420, .0012, lo=[-.12, Y(1.32), zb - .03], hi=[.12, Y(1.41), zb + .03], dens=1.5); L = s.H.lm
    def cap_(fd, b):
        c = at + [0, .185, -.016]; fd.loft(c + [0, -.030, 0], c + [0, .045, .010], [(0, .083, .102, .100, 2.1), (.45, .083, .103, .101, 2.1), (.62, .108, .128, .118, 2.1), (.85, .112, .134, .122, 2.1), (1, .090, .112, .105, 2.1)], k=.004, side=[1, 0, 0]); fd.ell(c + [0, -.036, 0], [.078, .040, .096], k=.003, sub=True)
        for i in range(61): a = (i - 30) / 30 * 1.05; q = c + [np.sin(a) * .083, -.024 - .008 * np.cos(a), np.cos(a) * .101]; fd.cap(q, q + P([np.sin(a) * .020, -.022, np.cos(a) * .046]) * np.cos(a * .9), .0026, .0022, k=.003)
        fd.ell(c + [0, .014, .118], [.017, .022, .007], k=.002)
    s.gear('cap', cap_, pt.leather('#1b2433', .75, dirt=.4, wear=.3, regions=[(lambda q: ss(-.004, .006, (q - at)[:, 2] - .088 - .3 * ((q - at)[:, 1] - .16)) * ((q - at)[:, 1] < .162), '#0a0a0c', .22), (lambda q: ss(.103, .108, (q - at)[:, 2]) * (np.abs((q - at)[:, 0]) < .017) * ((q - at)[:, 1] > .175) * ((q - at)[:, 1] < .222), '#9c8238', .3), (lambda q: ss(.012, .010, np.abs((q - at)[:, 1] - .172)) * ((q - at)[:, 2] < .10), '#0d0f14', .5)]), 1100, .0020, lo=at + [-.13, .10, -.16], hi=at + [.13, .26, .17], bone='head', dens=1.3)
    s.boots(SHOE('#141210', .4), top=.12, sole=.020, tris=900, k=1.04); short_hair(s, 170, .030, .35, 9, lift=.002, width=.010); s.fig.meta = dict(hair='#1e1712'); s.finish(out, res=res)

def nurse(out, res):
    s = Person('nurse', 'f', .97, .92, head=dict(width=.94, scale=.0094, moves=FEM + [(205, -.1, .1, -.45, 2.4), (105, 0, -.1, .15, 1.6)], gape=.38, lids=(.12, .0), neck=.84, crook=.3), hand_=dict(a=.90, curl=.7)); H = s.h; at = s.at
    w = [(at + [-.040, -.050, .020], .030, 1.2), (at + [.050, .060, .050], .020, 1.6), (P([-.105, .33, .03]), .034, 1.5)]; s.skins(wounds=w, base='#a3927c', dead=1, lips='#5a3636', hair='#3a2417', scalp=1, rot=.35, gore=1, veins=.5, makeup=.5, seed=7, tris=(5200, 1500, 5200)); s.eyes(dead=1); s.lashes()
    B2 = skirtfield(s, .52, .168); s._sf = B2; kt = s.keep_top(.52, .385, neck=.080, front=.30); keep = lambda v: np.where((v[:, 1] < .98 * H) & (np.abs(v[:, 0]) < .205), v[:, 1] - .52 * H, kt(v))
    def pat(q, c): r, h = plac(q, c, '#d8d2c0', h=H); R = q['rest']; [None for _ in ()]; a, b = pocket(R, .070, 1.265 * H, .032, .036); e = np.exp(-((R[:, 1] / H - .555) / .0012) ** 2); return mix(r, r * .65, np.maximum(b, e) * .5), h + a - e * .0006
    v0, f0 = s.fd, None; body = s.fd; s.fd, keepfd = B2, s.fd
    s.col = None; s.fd = keepfd; s.collider(); shell0 = s.shell; s.shell = lambda off, k_, it=6, step=2, base=None: shell0(off, k_, it, step, B2)
    s.garment('dress', .010, keep, pt.cloth('#b9b5a4', '#77705e', dirt=.6, wear=.25, bloods=.50, pattern=pat, gore_at=[(at + [-.03, -.09, .04], .17), (P([.03, 1.02, .11]), .14), (P([-.08, .66, .12]), .09)]), 5200, pin=lambda v: np.maximum(ss(.024, 0, s.neckring(v, .080, .02, .30)) * .9, .6 * np.exp(-((v[:, 1] / H - 1.055) / .02) ** 2)), grow=.05, bend=.3, frames=30, holes=[(P([.09, .72, .13]), .034, 1.4), (P([-.10, 1.16, .08]), .024, 1.5)], tear=.05, spread=.075)
    s.shell = shell0; belt(s, 1.055, .016, .0215, '#3c4a4c', '#8f8b80', 420); collar(s, pt.cloth('#c4c0b0', dirt=.5, bloods=.5), r=.060, off=.018, leaf=.036, stand=.022, gap=.30, y=1.445)
    def ap(q, c): r = q['rest']; return c
    s.boots(pt.leather('#8f8b7e', .5, dirt=.7, regions=[(lambda q: ss(.020, .017, q[:, 1]), '#3a352c', .8)]), top=.072, sole=.018, tris=700, k=.93, laces=False)
    for p in s.fig.parts: pass
    base = s.bodypart['sk']; bp = pt.skin(wounds=w, base='#a3927c', dead=1, rot=.35, veins=.5, seed=7)
    def stock(q): r = bp(q); y = q['P'][:, 1]; g = ss(.62, .60, y) * (1 - ss(.46, .56, pt.N1(q['P'], 14, 3)) * .9); lad = ss(.07, .02, np.abs(((np.arctan2(q['P'][:, 2], np.abs(q['P'][:, 0]) - .105) * 3) % 1) - .5)) * .2; r['col'] = mix(r['col'], hexc('#8d8778') * (.8 + .3 * pt.N2(q['P'], 60, 2))[:, None], g * (.75 - lad)); return r
    s.bodypaint = stock; tied_hair(s, [0, .105, -.106], bun=.030, n=260, loose=12, width=.015, seed=4)
    def cp(fd, b):
        for i in range(81): a = (i - 40) / 40 * 1.15; q = at + P([np.sin(a) * .074, .192 + .012 * np.cos(a), -.020 + np.cos(a) * .064]); t = q + P([np.sin(a) * .010, .040 * np.cos(a * .85) + .006, np.cos(a) * .006 - .004]); fd.cap(q, t, .0026, .0022, k=.003)
        q = at + P([0, .222, .046]); fd.cap(q + [-.010, 0, 0], q + [.010, 0, 0], .003, .003, k=.001); fd.cap(q + [0, -.010, 0], q + [0, .010, 0], .003, .003, k=.001)
    s.gear('hat', cp, pt.cloth('#c9c5b6', dirt=.5, bloods=.42, seed=3, pattern=lambda q, c: mix(c, hexc('#24474c'), ss(.0036, .0026, np.minimum(np.maximum(np.abs(q['P'][:, 0]), np.abs(q['P'][:, 1] - at[1] - .222) - .009), np.maximum(np.abs(q['P'][:, 1] - at[1] - .222), np.abs(q['P'][:, 0]) - .009))) * (q['P'][:, 2] > .03))), 700, .0016, lo=at + [-.10, .16, -.09], hi=at + [.10, .27, .08], bone='head', dens=1.3)
    s.fig.meta = dict(hair='#4a2d1c'); s.finish(out, res=res)

def patient(out, res):
    s = Person('patient', h=1.0, w=.96, torso_=dict(bulk=.90, lean=1), limbs_=dict(arm=.84, leg=.84), head=dict(moves=GAUNT + [(205, -.2, 0, -.35, 2.2)], gape=.32, lids=(.16, .05), neck=.88, crook=.2), hand_=dict(a=.94, curl=.6, bony=1)); at = s.at
    w = [(P([-.262, 1.02, .02]), .024, 1.5), (P([.112, .30, .03]), .030, 1.6)]; s.skins(wounds=w, base='#a0988c', dead=1, lips='#594848', hair='#4a4238', scalp=.35, rot=.5, gore=.8, veins=.9, seed=9, tris=(5000, 1500, 5600)); s.eyes(dead=1)
    B2 = skirtfield(s, .56, .175); sh0 = s.shell; s.shell = lambda off, k_, it=6, step=2, base=None: sh0(off, k_, it, step, B2); kt = s.keep_top(.56, .350, neck=.092, front=.10); keep = lambda v: np.where((v[:, 1] < .98) & (np.abs(v[:, 0]) < .212), v[:, 1] - .56, kt(v))
    def pat(q, c): R = q['rest']; d = np.hypot(((R[:, 0] + (np.floor(R[:, 1] / .028) % 2) * .014) % .028) - .014, (R[:, 1] % .028) - .014); c = mix(c, hexc('#4a6a72'), ss(.0036, .0026, d) * .7); b = (R[:, 2] < 0) * np.exp(-(R[:, 0] / .0016) ** 2); return mix(c, c * .4, b), -b * .001
    s.garment('gown', .013, keep, pt.cloth('#8fa39b', '#55635e', dirt=.6, wear=.25, bloods=.45, pattern=pat, gore_at=[(at + [.02, -.11, .06], .13), (P([-.06, .92, .10]), .12)]), 4600, pin=lambda v: ss(.024, 0, s.neckring(v, .092, .02, .10)) * .9, grow=.06, bend=.2, frames=30, holes=[(P([.08, .80, .13]), .036, 1.4), (P([.02, 1.1, -.11]), .05, 1.6)], tear=.06, spread=.075); s.shell = sh0
    wrapband(s, 'bandage', gauze(b=.62), .160, .020, .25, extra=[(.140, .018, -.30, .006), (.176, .016, .05, .005)], tris=900)
    for k in 'LR':
        W, E = s.B['hand' + k][1], s.B['fore' + k][1]; u = unit(W - E); c = W - u * .035
        s.gear('cuff' + k, lambda fd, b, c=c, u=u: fd.add(lambda X, Y, Z: np.maximum(np.abs(b(X, Y, Z) - .003) - .0035, np.abs((X - c[0]) * u[0] + (Y - c[1]) * u[1] + (Z - c[2]) * u[2]) - .018), c - .06, c + .06, k=.001), pt.leather('#5a4326', .6, dirt=.6), 220, .0020, lo=c - .07, hi=c + .07)
    short_hair(s, 90, .050, .5, 12, lift=.002, width=.006); s.fig.meta = dict(hair='#5a5146'); s.finish(out, res=res)

def runner(out, res):
    s = Person('runner', h=1.02, w=.94, torso_=dict(bulk=.88, lean=1.6), limbs_=dict(arm=.86, leg=.86), head=dict(moves=GAUNT + [(205, -.1, 0, -.35, 2.2), (152, 0, -.4, .2, 1.8)], gape=.46, lids=(.34, .14), neck=.92, ears=False), hand_=dict(a=1.02, curl=.9, bony=1, claw=.18)); H = s.h; at = s.at; m = muscle(1); sk0 = dict(base='#a57d6a', dead=1, lips='#5a1a16', brow=0, hair='#17100d', scalp=.5, rot=.8, gore=1, veins=1, seed=11)
    s.skins(tris=(5600, 1700, 7000), **sk0); s.eyes(dead=1)
    for p in s.fig.parts:
        if p['name'] in ('head', 'handL', 'handR'):
            b = p['paint']; hd = p['name'] == 'head'; p['paint'] = (lambda b, hd: lambda q: (lambda r, z, k: dict(col=mix(r['col'], z['col'], k), rough=r['rough'] + (z['rough'] - r['rough']) * k, h=r['h'] * (1 - k) + z['h'] * k))(b(q), m(q), np.clip(ss(.40, .52, pt.N1(q['P'] + 2, 15, 3) + (ss(.03, -.04, (q['P'] - at)[:, 1]) * .5 if hd else .25)), 0, 1)))(b, hd)
    s.bodypaint = m; s.garment('trousers', .008, s.keep_legs(1.02, .40), pt.cloth('#4a4a44', weave='denim', dirt=.8, wear=.6, bloods=.6, pattern=lambda q, c: seams(q, c, H)), 2000, pin=lambda v: ss(.950, .995, v[:, 1] / H), grow=.05, holes=[(P([-.10, .70, .07]), .040, 1.6), (P([.13, .62, .03]), .035, 1.4)], tear=.14)
    short_hair(s, 150, .13, .5, 5, lift=.004, width=.011, gravity=1.6); s.fig.meta = dict(hair='#17100d'); s.finish(out, res=res)

def bloater(out, res):
    H = 1.03; L = [((.13, 1.36, .13), .050), ((-.19, 1.10, .20), .070), ((.07, 1.50, .06), .048), ((-.05, 1.665, .055), .030), ((.30, 1.26, .05), .045), ((.11, 1.20, .27), .050), ((-.08, 1.29, .20), .038), ((.02, 1.03, .30), .045), ((-.29, 1.06, .04), .034), ((.05, 1.62, .06), .020)]; disp, wrap = lumps(L)
    s = Person('bloater', h=H, w=1.16, torso_=dict(bulk=1.24, fat=.115), limbs_=dict(arm=1.34, leg=1.24, muscle=.95), hip=1.15, head=dict(width=1.12, moves=[(205, .5, -.2, .35, 2.6), (172, .9, -.3, .2, 3.0), (152, 0, -.5, .1, 2.4), (105, 0, -.2, .2, 1.6)], gape=.30, lids=(-.10, -.06), neck=1.40, crook=.3), hand_=dict(a=1.20, curl=.25), cell=.005); at = s.at
    s.skins(body_disp=disp, base='#97946a', dead=1, lips='#5a4a3c', hair='#2a241c', scalp=.4, rot=.9, gore=1, veins=1, seed=13, tris=(5200, 1500, 7500)); s.eyes(dead=1)
    for p in s.fig.parts:
        if p['name'] == 'head': p['paint'] = wrap(p['paint'])
    s.bodypaint = wrap(pt.skin(base='#97946a', dead=1, rot=.8, veins=1, seed=13))
    s.garment('trousers', .010, s.keep_legs(1.00, .052), pt.cloth('#4e4637', dirt=.8, wear=.4, bloods=.4, pattern=lambda q, c: seams(q, c, H)), 2400, pin=lambda v: ss(.930, .975, v[:, 1] / H), grow=.04, holes=[(P([-.15, .55, .09]), .040, 1.0)], tear=.02)
    s.garment('vest', .008, lambda v: np.minimum(s.keep_top(1.10, None, neck=.100, front=.5)(v), 1), pt.cloth('#a39c86', dirt=.9, wear=.3, bloods=.45, weave='knit', gore_at=[(P([.02, 1.40, .14]), .15)]), 3000, pin=lambda v: ss(.03, 0, s.neckring(v, .100, .02, .5)) * .9, grow=.02, holes=[(P([.12, 1.21, .28]), .060, 1.1), (P([-.18, 1.12, .20]), .080, 1.0), (P([.0, 1.18, -.16]), .06, 1.4)], tear=.05)
    s.boots(SHOE('#231a13', .6), top=.11, sole=.018, tris=800, k=1.14); short_hair(s, 110, .028, .4, 14, low=.0, lift=.002, width=.010); s.fig.meta = dict(hair='#2c261d'); s.finish(out, res=res)

def crawler(out, res):
    s = Person('crawler', h=1.0, w=.98, torso_=dict(bulk=.94, lean=1), limbs_=dict(arm=.95), head=dict(moves=GAUNT, gape=.44, lids=(.16, .02), neck=.95, crook=-.25), hand_=dict(a=1.0, curl=.8, bony=1)); at = s.at; cut = lambda v: v[:, 1] - np.where(v[:, 0] > 0, .73, .86) + (pt.N1(v, 26, 3) - .5) * .09
    w = [(P([.05, 1.08, .11]), .050, 1.1), (at + [.045, .050, .055], .026, 1.3)]; s.skins(wounds=w, legcut=cut, base='#958a72', dead=1, lips='#553d38', hair='#41382d', scalp=.7, rot=.7, gore=1, veins=.6, seed=17, tris=(5200, 1700, 4200)); s.eyes(dead=1)
    kl = s.keep_legs(1.03, .60); s.garment('trousers', .009, lambda v: np.minimum(kl(v), cut(v) + .015), pt.cloth('#38342c', dirt=.8, wear=.5, bloods=.75, pattern=seams, gore_at=[(P([.10, .74, 0]), .16), (P([-.10, .86, 0]), .16)]), 1500, pin=lambda v: ss(.95, 1.0, v[:, 1]), grow=.04, tear=.06)
    s.garment('shirt', .012, s.keep_top(.93, .05, front=.35), pt.cloth('#5b6a50', dirt=.8, wear=.4, bloods=.55, tint=1, pattern=lambda q, c: plac(q, mix(c, c * .6, (((q['rest'][:, 0] % .05) < .012) | ((q['rest'][:, 1] % .05) < .012)) * .55)), gore_at=[(P([.05, 1.06, .10]), .15), (P([0, 1.42, .08]), .10)]), 3600, pin=lambda v: ss(.028, 0, s.neckring(v, .086, .02, .35)) * .9, grow=.05, holes=[(P([.05, 1.08, .12]), .062, 1.0), (P([-.06, 1.24, -.12]), .06, 1.4), (P([.25, 1.12, 0]), .03, 1.5)], tear=.09)
    def gut(fd, b):
        r = np.random.default_rng(3)
        for sd, y in ((1, .73), (-1, .86)):
            c = P([.095 * sd, y + .03, .0]); fd.ell(c, [.068, .035, .070], k=.02); fd.cap(c, c + [.004 * sd, -.085, .004], .0165, .0155, k=.004); fd.ell(c + [.004 * sd, -.09, .004], [.018, .012, .018], k=.003)
            for i in range(12): a = i * .52; d = P([np.cos(a), 0, np.sin(a)]) * r.uniform(.030, .058); fd.cap(c + d, c + d * r.uniform(.8, 1.3) + [0, -r.uniform(.04, .13), 0], .012, .0025, k=.012)
    def gp(q): r = muscle(5)(q); p = q['P']; m = np.maximum(*[(np.hypot(p[:, 0] - .099 * sd, p[:, 2] - .004) < .0205) * ss(y - .012, y - .025, p[:, 1]) for sd, y in ((1, .73), (-1, .86))]); r['col'] = mix(r['col'], hexc('#a8957a') * (.6 + .5 * pt.N2(p, 80))[:, None], m * .8); return r
    s.gear('stumps', gut, gp, 1500, .0022, lo=[-.22, .52, -.13], hi=[.22, .96, .13]); collar(s, pt.cloth('#4d5a44', dirt=.8, bloods=.6)); short_hair(s, 230, .060, .7, 19); s.fig.meta = dict(hair='#40372b'); s.finish(out, res=res)

def matron(out, res):
    H = 1.16; s = Person('matron', 'f', H, .98, 1.42, head=dict(width=.90, moves=FEM + [(205, -.2, .1, -.6, 2.4), (152, 0, -.9, 0, 2.4)], gape=.36, lids=(.0, .0), neck=.86, crook=.4), grow_head=1.06, hand_=dict(a=1.12, curl=.35, claw=.80, bony=1), limbs_=dict(arm=.98, leg=.95), torso_=dict(bulk=.98, lean=1.2)); at = s.at; g = s.g; Y = lambda y: y * H
    s.skins(base='#aaa394', dead=1, lips='#4a2a28', hair='#4d463e', brow=0, scalp=.8, rot=.7, gore=1, veins=1, seed=21, tris=(5200, 2200, 4200), wounds=[(P([.08, 1.27 * H, .10]), .036, 1.3)]); s.eyes(dead=1)
    for p in s.fig.parts:
        if p['name'].startswith('hand'): p['paint'] = pt.skin(hand=[s.hands[p['name'][-1]]], claw=[s.hands[p['name'][-1]]], base='#aaa394', dead=1, rot=.8, veins=1, seed=21, blood_=.35)
    B2 = skirtfield(s, .085, .215, front=1.05); sh0 = s.shell; s.shell = lambda off, k_, it=6, step=2, base=None: sh0(off, k_, it, step, B2); kt = s.keep_top(.085, .10, neck=.078, front=.0); keep = lambda v: np.where((v[:, 1] < .93 * H) & (np.abs(v[:, 0]) < .245), v[:, 1] - .085 * H, kt(v))
    def pat(q, c): r, h = plac(q, c, '#5a564c', h=H); return r, h
    A = lambda R: (R[:, 2] > .0) * ss(.0, .004, .115 + .035 * ss(1.0, .3, R[:, 1] / H) - np.abs(R[:, 0])) * ss(.20, .204, R[:, 1] / H) * ss(1.365, 1.36, R[:, 1] / H) * np.where(R[:, 1] / H > 1.06, ss(.0, .004, .082 - np.abs(R[:, 0])), 1)
    dark = pt.cloth('#6e7472', '#3a3e3d', dirt=.6, wear=.3, bloods=.40, pattern=pat, gore_at=[(at + [0, -.15, .08], .20)])
    s.garment('dress', .010, keep, dark, 6000, pin=lambda v: np.maximum(ss(.024, 0, s.neckring(v, .078, .02)) * .9, .6 * np.exp(-((v[:, 1] / H - 1.055) / .02) ** 2)), grow=.05, bend=.35, frames=32, holes=[(P([.08, 1.27 * H, .12]), .036, 1.3)], tear=.07, spread=.11)
    v, f, R, e = (lambda p: (p['v'], p['f'], p['rest'], p['attrs']))(s.fig.parts[-1]); ga = A(R) - .5; n = normals(v, f); v2, f2, (R2,) = clip(v + n * .0045, f, ga, (R,)); s.fig.add('apron', v2, f2, 2600, pt.cloth('#b5b09e', '#77705e', dirt=.65, wear=.2, bloods=.62, seed=4, gore_at=[(at + [0, -.20, .10], .20), (P([.02, .92 * H, .15]), .18), (P([-.05, .5 * H, .2]), .16)]), rest=R2, attrs={'edge': edgedist(v2, f2)}, spread=.11); s.shell = sh0
    belt(s, 1.055, .018, .0225, '#8f8a78', '#5a564c', 420); collar(s, pt.cloth('#bdb8a8', dirt=.5, bloods=.7), r=.060, off=.018, leaf=.040, stand=.030, gap=.16, y=1.445)
    wrapband(s, 'blindfold', gauze('#a09680', .55, 2), .105, .024, .06, tris=1000, extra=[(.122, .016, -.14, .0055)]); s.boots(SHOE('#1c1815', .5), top=.12, sole=.022, tris=700, k=1.05)
    tied_hair(s, P([0, .100, -.106]) * g, bun=.034, n=240, loose=16, width=.016, seed=6)
    def hat(fd, b):
        for i in range(121): a = (i - 60) / 60 * 1.75; q = at + P([np.sin(a) * .083, .196 + .010 * np.cos(a), -.030 + np.cos(a) * .078]) * g; t = q + P([np.sin(a) * .024, .064 * max(.2, np.cos(a * .5)), np.cos(a) * .010]); fd.cap(q, t, .0032, .0028, k=.003)
        for i in range(65): a = (i - 32) / 32 * 1.0 + np.pi; q = at + P([np.sin(a) * .085, .190, -.030 + np.cos(a) * .080]) * g; k = [q, q + P([np.sin(a) * .016, -.10, np.cos(a) * .020]), q + P([np.sin(a) * .030, -.24, np.cos(a) * .012 + .010 * np.sin(i * .5)])]; fd.cap(k[0], k[1], .0030, .0028, k=.003); fd.cap(k[1], k[2], .0028, .0024, k=.003)
    s.gear('hat', hat, pt.cloth('#bcb7a7', dirt=.6, bloods=.5, seed=6), 1500, .0020, lo=at + [-.17, -.10, -.20], hi=at + [.17, .33, .12], bone='head', dens=1.2); s.fig.meta = dict(hair='#575047'); s.finish(out, res=res)

def giant(name, out, res, H, W, reach, bulk, arm, leg, items, claws, base, seed, top=None, spikes=(), gh=1.12):
    disp, wrap = lumps(items); hk = dict(a=arm * .97, curl=.45, bony=.6); s = Person(name, h=H, w=W, reach=reach, hip=1.18, torso_=dict(bulk=bulk, lean=1.2), limbs_=dict(arm=arm, leg=leg, muscle=1.15), head=dict(width=1.08, moves=GAUNT + [(172, .8, -.3, 0, 2.8), (152, 0, -.6, .3, 2.2), (105, 0, -.55, .85, 2.0), (334, 0, -.45, .7, 1.8), (9, 0, -.4, .6, 1.8), (205, -.4, 0, -.7, 2.2), (425, .4, 0, -.7, 2.2)], gape=.50, lids=(-.10, .06), neck=1.75, crook=-.5), grow_head=gh, hand_=hk, cell=.0060); at = s.at
    for k in claws: s.hands[k] = hand(s.B, k, .0018, **dict(hk, claw=1.3, curl=.30))
    s.skins(body_disp=disp, base=base, dead=1, lips='#3f2a26', hair='#1a1512', brow=0, rot=1, gore=.8, veins=1, seed=seed, tris=(6000, 2000, 10000), wounds=[(at + P([-.050, .085, .060]) * gh, .034, 1.5)]); s.eyes(dead=1)
    for p in s.fig.parts:
        if p['name'] == 'head': p['paint'] = wrap(p['paint'], '#6b1f1a', '#3a0d10')
        if p['name'].startswith('hand'): k = p['name'][-1]; p['paint'] = pt.skin(hand=None if k in claws else [s.hands[k]], claw=[s.hands[k]] if k in claws else None, base=base, dead=1, rot=1, veins=1, seed=seed, blood_=.45 if k in claws else .2)
    bp = pt.skin(base=base, dead=1, rot=1, veins=1, seed=seed, blood_=.22); m = muscle(seed)
    def bod(q): r, z = bp(q), m(q); k = np.zeros(len(q['P'])); 
    def bod(q):
        r, z = bp(q), m(q); p = q['P']; k = np.max([ss(1.55, .85, np.linalg.norm(p - c, axis=1) / rr + (pt.N1(p, 22, 3) - .5) * 1.1) for c, rr in items], 0); return dict(col=mix(r['col'], z['col'], k), rough=r['rough'] + (z['rough'] - r['rough']) * k, h=r['h'] + z['h'] * k)
    s.bodypaint = wrap(bod, '#74211a', '#3a0d10')
    s.garment('trousers', .012, s.keep_legs(1.02, .10), pt.cloth('#2e2d28', '#161512', weave='canvas', dirt=.7, wear=.55, bloods=.3, pattern=lambda q, c: seams(q, c, H)), 3000, pin=lambda v: ss(.945, .99, v[:, 1] / H), grow=.05, bend=.5, holes=[(P([.16 * W / 1.3, .52 * H, .10]), .045, 1.0)], tear=.05)
    if top: top(s)
    belt(s, 1.0, .026, .026, '#1d1712', '#5f5a50', 600); s.boots(SHOE('#1b1714', .6), top=.30 * H, sole=.032, tris=1500, k=leg * 1.02, toe=1.05)
    if spikes:
        def sp(fd, b):
            for a, bb, r in spikes: q = P(a, float); t = q + (P(bb, float) - q) * 1.35; r = r * .9; mid = (q + t) / 2 + [0, .02, .02]; fd.cap(q, mid, r, r * .62, k=.02); fd.cap(mid, t, r * .62, r * .10, k=.01); fd.ell(q, [r * 1.7, r * 1.3, r * 1.6], k=.02)
        def spp(q): p = q['P']; z = muscle(3)(q); d = np.min([np.linalg.norm(p - P(a), axis=1) / np.linalg.norm(P(bb) - P(a)) for a, bb, r in spikes], 0); k = ss(.22, .42, d + (pt.N2(p, 40, 2) - .5) * .25); b = hexc('#94835f') * (.65 + .6 * pt.N2(p * [1, .25, 1], 120, 2))[:, None]; return dict(col=mix(z['col'], b * (.5 + .5 * q['ao'])[:, None], k), rough=np.full(len(p), .42), h=z['h'])
        s.gear('spikes', sp, spp, 1400, .0035)
    s.finish(out, res=res)

def brute(out, res):
    H = 1.24; W = 1.28; A = P([-.178 * W, 1.415 * H, -.02])
    def top(s): s.garment('tank', .011, s.keep_top(.93, None, neck=.120, front=.4), pt.cloth('#3c423c', '#1c201c', weave='canvas', dirt=.7, wear=.5, bloods=.5, gore_at=[(A + [.06, -.05, .10], .26)]), 4200, pin=lambda v: ss(.03, 0, s.neckring(v, .120, .02, .4)) * .9, grow=.04, bend=.4, holes=[(A + [.10, -.06, .14], .13, 1.1), (P([.10, 1.10 * H, .16]), .035, 1.6), (P([.05, 1.22 * H, -.17]), .07, 1.5)], tear=.06)
    giant('brute', out, res, H, W, 1.0, 1.34, 1.62, 1.28, [(A + [-.05, .04, .03], .11), (A + [.07, -.05, .13], .075), (A + [-.09, -.17, .05], .075), (P([-.10, 1.50 * H, .03]), .065), (A + [-.04, -.05, -.10], .085)], 'R', '#7d7263', 23, top)

def tyrant(out, res):
    H = 1.38; W = 1.42; AR, AL = P([-.178 * W, 1.415 * H, -.02]), P([.178 * W, 1.415 * H, -.02]); C = lambda x, y, z: (x, 1.25 * H + y, z)
    giant('tyrant', out, res, H, W, 1.12, 1.52, 1.95, 1.36, [(AR + [-.06, .05, .03], .13), (AL + [.06, .05, .02], .12), (P(C(-.17, .15, .17)), .10), (P([-.12, 1.47 * H, .02]), .095), (P([.16, 1.08 * H, .16]), .09), (P(C(.03, .09, .19)), .11), (AR + [-.12, -.42, .02], .08), (AL + [.12, -.44, .02], .08)], 'LR', '#7f6458', 29, None,
          [(C(-.22, .26, -.10), C(-.36, .50, -.22), .036), (C(.21, .25, -.12), C(.33, .46, -.25), .034), (C(-.12, .30, -.15), C(-.19, .60, -.30), .036), (C(.09, .30, -.16), C(.14, .56, -.31), .034), (C(0, .16, -.20), C(0, .38, -.40), .034)], gh=1.14)

def leech(out, res):
    H, W = 1.70, 1.60; C = lambda x, y, z: P([x, 1.25 * H + y, z]); items = [(C(.22, .12, .16), .10), (C(-.24, -.24, .20), .12), (C(.15, .37, .06), .085), (C(-.17, .20, .18), .075), (C(.17, -.38, .24), .10), (C(-.05, -.55, .27), .08), (C(.27, .20, -.05), .08), (C(-.27, .18, -.02), .08)]; disp, wrap = lumps(items)
    s = Person('leech', h=H, w=W, reach=1.1, torso_=dict(bulk=1.36, fat=.04, lean=1.4), limbs_=dict(arm=1.70, leg=1.0), head=dict(width=1.15, moves=GAUNT + [(152, 0, -1.0, 0, 2.6), (105, 0, -.3, .3, 1.8), (1, 0, .6, -1.6, 1.5)], gape=.60, lids=(-.04, -.02), neck=1.9, ears=False), grow_head=1.55, hand_=dict(a=1.95, curl=.35, claw=1.0, bony=.5), cell=.0085); at = s.at; f = s.fd
    X, Y, Z = np.meshgrid(*f.ax, indexing='ij', sparse=True); f.f = np.where(Y < .80 * H, np.minimum(f.f, .05) * 0 + .05, f.f).astype(f32); f.loft([0, 1.02 * H, 0], [0, .02, -.02], [(0, .19, .17, .17, 2.1), (.2, .205, .20, .21, 2.1), (.6, .235, .23, .25, 2.1), (1, .215, .21, .21, 2.1)], k=.10, side=[1, 0, 0]); part_arms(f, s.B, 1.70); limbs(f, s.B, arm=1.70, only='arm'); t = s.fig.ft; t.loft([0, 1.02 * H, 0], [0, .02, -.02], [(0, .19, .17, .17, 2.1), (.2, .205, .20, .21, 2.1), (.6, .235, .23, .25, 2.1), (1, .215, .21, .21, 2.1)], k=.10, side=[1, 0, 0]); part_arms(t, s.B, 1.70)
    rings = lambda v, n: disp(v, n) + n * (np.where(v[:, 1] < 1.04 * H, .018 * np.abs(np.sin(v[:, 1] * 34 + pt.N1(v, 4) * 3)) ** .6 - .010, 0) + (pt.N1(v, 12, 3) - .5) * .022)[:, None]; w = [(C(.02, -.10, .24), .10, 1.6), (C(.05, -.52, .27), .07, 1.2)]
    s.skins(body_disp=rings, base='#8d927a', dead=1, lips='#3a2220', hair='#222222', brow=0, rot=1, gore=1, veins=1, seed=31, wounds=w, cover_keep=9, tris=(6000, 2000, 13000)); s.eyes(dead=1); wet = lambda fn: lambda q: (lambda r: dict(r, rough=np.clip(r['rough'] - .24, .16, 1), col=r['col'] * mix(P([1., 1, 1]), P([.72, .80, .62]), ss(.45, .65, pt.N1(q['P'], 5, 3)))))(fn(q))
    for p in s.fig.parts:
        if p['name'] == 'head': p['paint'] = wet(wrap(p['paint'], '#7f7a3c', '#3a2a1a'))
        if p['name'].startswith('hand'): p['paint'] = wet(pt.skin(claw=[s.hands[p['name'][-1]]], base='#8d927a', dead=1, rot=1, veins=1, seed=31))
    s.bodypaint = wet(wrap(pt.skin(base='#8d927a', dead=1, rot=1, veins=1, seed=31, wounds=w), '#7f7a3c', '#4a2a1a'))
    def tent(fd, b):
        for i in range(11): a = i * .56 - 2.8; r = np.random.default_rng(i); d = P([np.sin(a), 0, -np.abs(np.cos(a))]); q = C(*(d * [.26, 0, .20])) + [0, -.15 + (i % 3) * .16, 0]; k = curve([q, q + d * .12 + [0, .10, 0], q + d * .20 + [0, .26, -.02], q + d * r.uniform(.16, .30) + [0, .40 + .1 * r.random(), -.06]], 9); [fd.cap(k[j], k[j + 1], .040 * (1 - j / 9), .040 * (1 - (j + 1) / 9) + .003, k=.02) for j in range(8)]
    s.gear('tentacles', tent, wet(pt.skin(base='#616a52', dead=1, rot=1, veins=1, seed=33)), 2600, .0060, lo=C(-.62, -.35, -.62), hi=C(.62, .75, .12)); s.finish(out, res=res)

DOG = dict(hips=(None, [0, .56, -.30]), spine=('hips', [0, .57, -.08]), chest=('spine', [0, .56, .16]), neck=('chest', [0, .62, .32]), head=('neck', [0, .75, .44]), jaw=('head', [0, .71, .48]), tail=('hips', [0, .60, -.42]))
for k_, m_ in (('L', 1), ('R', -1)): DOG.update({'arm' + k_: ('chest', [.085 * m_, .50, .20]), 'fore' + k_: ('arm' + k_, [.09 * m_, .30, .17]), 'hand' + k_: ('fore' + k_, [.09 * m_, .07, .19]), 'thigh' + k_: ('hips', [.085 * m_, .52, -.32]), 'shin' + k_: ('thigh' + k_, [.095 * m_, .33, -.27]), 'foot' + k_: ('shin' + k_, [.095 * m_, .13, -.39])})
def dog(out, res):
    B = {k: (a, P(b, float)) for k, (a, b) in DOG.items()}; fd = Field([-.24, -.01, -.72], [.24, .96, .78], .0036)
    fd.loft([0, .565, -.36], [0, .575, .26], [(0, .062, .055, .060, 2.1), (.12, .080, .085, .085, 2.1), (.35, .066, .078, .070, 2.1), (.60, .086, .080, .115, 2.1), (.82, .095, .085, .140, 2.1), (1, .066, .075, .105, 2.1)], k=.03, side=[1, 0, 0])
    C = curve([[0, .60, .22], [0, .67, .33], [0, .745, .41], [0, .775, .45]], 10); [fd.cap(C[i], C[i + 1], .088 - i * .0036, .088 - (i + 1) * .0036, k=.03, sq=(.82, 1)) for i in range(9)]; fd.ell([0, .782, .468], [.058, .056, .068], k=.02)
    fd.cap([0, .772, .52], [0, .748, .655], .036, .0245, k=.022, sq=(.92, 1)); fd.ell([0, .757, .672], [.016, .012, .012], k=.004)
    for m in (1, -1):
        fd.ell([.034 * m, .762, .500], [.026, .030, .038], k=.015); fd.ell([.031 * m, .803, .508], [.018, .0095, .020], k=.008); fd.ell([.043 * m, .760, .505], [.020, .028, .040], k=.014); e_ = P([.0345 * m, .787, .5165]); fd.ell(e_, [.0150, .0125, .0150], k=.006); fd.ell(e_ + [.0075 * m, .0, .0095], [.0110, .0040, .0125], k=.003, sub=True); fd.cap([.020 * m, .764, .57], [.017 * m, .752, .645], .012, .010, k=.010); fd.cap([.036 * m, .822, .445], [.056 * m, .900, .428], .023, .0045, k=.012, sq=(1, .42)); fd.ell([.050 * m, .860, .447], [.010, .026, .010], k=.006, sub=True); fd.ell([.010 * m, .758, .684], [.0035, .0035, .006], k=.002, sub=True)
        A, E, W, T, K, F = [B[k + ('L' if m > 0 else 'R')][1] for k in ('arm', 'fore', 'hand', 'thigh', 'shin', 'foot')]
        fd.ell(A + [-.005 * m, .025, -.01], [.040, .085, .060], k=.03); fd.cap(A + [0, .01, 0], E, .040, .026, k=.03, sq=(.85, 1.1)); fd.ell(E + [0, .012, -.020], [.014, .020, .014], k=.012); fd.cap(E, E + (W - E) * .4, .0255, .0215, k=.02); fd.cap(E + (W - E) * .4, W, .0205, .0165, k=.01); fd.ell(T + [-.004 * m, -.02, .02], [.044, .110, .080], k=.03, rot=np.array([[1, 0, 0], [0, .96, -.28], [0, .28, .96]])); fd.cap(T + [0, -.03, .02], K, .056, .034, k=.03, sq=(.7, 1.1)); fd.cap(K, K + (F - K) * .5, .032, .020, k=.02); fd.cap(K + (F - K) * .5, F, .019, .0150, k=.01); fd.cap(F + [0, .004, -.014], F, .012, .015, k=.008)
        for q in (W, F):
            pz = q + ([0, -.042, .012] if q is W else [0, -.095, .030]); fd.cap(q, pz, .0165, .0170, k=.012); fd.ell(pz + [0, -.012, .018], [.024, .014, .030], k=.012)
            for i in range(4): x = (i - 1.5) * .0125; e = pz + [x, -.014, .030 + (.012 if i in (1, 2) else 0)]; fd.ell(e, [.0085, .0105, .0150], k=.004); fd.cap(e + [0, -.001, .012], e + [0, -.009, .024], .0034, .0012, k=.001)
    t = curve([[0, .600, -.33], [0, .590, -.45], [0, .53, -.55], [0, .47, -.59]], 8); [fd.cap(t[i], t[i + 1], .021 - i * .0018, .021 - (i + 1) * .0018, k=.01) for i in range(7)]
    fd.f = np.maximum(fd.f, -.2)
    for i in range(7):
        for m in (1, -1): z = .20 - i * .045; k = curve([[.052 * m, .665, z], [.088 * m, .60, z - .010], [.080 * m, .52, z - .004], [.040 * m, .468 + i * .008, z + .008]], 7); [fd.cap(k[j], k[j + 1], .0066, .0066, k=.010) for j in range(6)]
    s = Person.__new__(Person); s.name, s.h, s.w, s.g, s.B, s.fd, s.sex = 'dog', 1, 1, 1, B, fd, 'm'
    class Fig(Figure):
        def weight_fields(q): pass
        def weights(q, p, spread=None):
            N = list(q.B); M = np.zeros((len(p), len(N)), f32); y, z, x = p[:, 1], p[:, 2], p[:, 0]; J = {k: v for k, (_, v) in q.B.items()}; tail = ss(-.40, -.45, z) * (y > .44); hip = ss(-.15, -.23, z) * (1 - tail); che = ss(-.02, .10, z); nk = ss(-.035, .045, (p - J['neck']) @ unit(J['head'] - J['neck'])); hd = ss(-.02, .03, (p - J['head']) @ unit(P([0, .35, 1.]))) * (y > .66); T = dict(tail=tail, hips=hip, spine=(1 - hip - tail) * (1 - che), chest=che * (1 - nk), neck=che * nk * (1 - hd), head=che * nk * hd); tot = np.zeros(len(p))
            for k, m in (('L', 1), ('R', -1)):
                for a, b, c, z0 in (('arm', 'fore', 'hand', .19), ('thigh', 'shin', 'foot', -.31)):
                    A, E, W = J[a + k], J[b + k], J[c + k]; mem = ss(.53, .43, y) * (x * m > 0) * (np.abs(z - z0) < .17); e = ss(-.026, .026, (p - E) @ unit(unit(E - A) + unit(W - E))); w = ss(-.016, .016, (p - W) @ unit(unit(W - E) + [0, -1, 0])); M[:, N.index(a + k)] = mem * (1 - e); M[:, N.index(b + k)] = mem * e * (1 - w); M[:, N.index(c + k)] = mem * e * w; tot += mem
            for k in T: M[:, N.index(k)] += T[k] * np.clip(1 - tot, 0, 1)
            return M
    s.fig = Fig('dog', B, None); W0 = [(P([.082, .60, .08]), .062, 1.1), (P([-.07, .60, -.28]), .055, 1.0), (P([.05, .69, .33]), .042, 1.2), (P([-.030, .752, .60]), .034, .8), (P([-.09, .42, .19]), .035, 1.4)]; v, f = fd.mesh(); v = smooth(v, f, 1); n = normals(v, f); v = v - n * (pt.wound_mask(v, W0) * .010)[:, None]
    def fur(q):
        p, ao = q['P'], q['ao']; n = len(p); a, b = pt.N1(p, 12, 3), pt.N2(p, 50, 2); st = pt.N3(p * [300, 300, 60], 1, 2); c = mix(np.tile(hexc('#2e2620'), (n, 1)), hexc('#4d3c2c'), ss(.45, .7, a) * .7); tan = np.maximum(ss(.20, .10, p[:, 1]), ss(.60, .64, p[:, 2]) * .8); c = mix(c, hexc('#5f472f'), tan * .7) * (.70 + .6 * st)[:, None]; mange = ss(.56, .66, pt.N1(p + 5, 10, 3)); c = mix(c, hexc('#7a5a4c') * (.8 + .4 * b)[:, None], mange * .85); r = np.full(n, .78) - mange * .2; h = (st - .5) * .0014 * (1 - mange); c, r, h = pt.flesh(p, c, r, h, pt.wound_mask(p, W0)); c, r = pt.blood(p, c, r, .40, 2); mz = ss(.065, .03, np.linalg.norm((p - [0, .72, .66]) * [1, 1, .8], axis=1) + (b - .5) * .04); c = mix(c, hexc('#3f0b08'), mz * .85); r += (.35 - r) * mz; ns = np.linalg.norm(p - [0, .757, .676], axis=1) < .018; c[ns] = c[ns] * .35; cl = (p[:, 1] < .035) * ss(.036, .044, np.minimum(np.abs(p[:, 2] - .19 - .012), 9) * 0 + .0); return dict(col=c * (.45 + .55 * ss(0, .8, ao))[:, None], rough=np.clip(r, .2, 1), h=h)
    s.fig.add('dog', v, f, 11000, fur, dens=1); hd = P([0, .75, .44])
    for m in (1, -1): c = P([.0365 * m, .787, .5205]); u, w = np.meshgrid(np.linspace(0, np.pi, 10), np.linspace(0, 2 * np.pi, 15)[:-1]); q = np.stack([np.sin(u) * np.cos(w), np.sin(u) * np.sin(w), np.cos(u)], -1).reshape(-1, 3) * .0112 + c; i = np.arange(14)[:, None] * 10 + np.arange(9); j = (np.arange(14)[:, None] + 1) % 14 * 10 + np.arange(9); t = np.concatenate([np.stack([i, i + 1, j + 1], -1).reshape(-1, 3), np.stack([i, j + 1, j], -1).reshape(-1, 3)]); t = t if (normals(q, t) * unit(q - c)).sum(1).mean() > 0 else t[:, ::-1]; s.fig.add('eye', q, t, 9999, (lambda c: lambda q: (lambda d: dict(col=mix(mix(np.tile(hexc('#6e5a30'), (len(d), 1)) * (.7 + .5 * pt.N2(q['P'], 300, 2))[:, None], hexc('#3b1208'), ss(.0062, .0085, d)), hexc('#0a0705'), ss(.0032, .0024, d)), rough=np.full(len(d), .14), h=np.zeros(len(d))))(np.linalg.norm(q['P'] - c - unit(P([c[0] * 14, .05, .75])) * .0112, axis=1)))(c), dens=3, bone='head')
    def maw(fd, b):
        k = curve([[0, .718, .50], [0, .704, .57], [0, .699, .640]], 8); [fd.cap(k[i], k[i + 1], .0225 - i * .0013, .0225 - (i + 1) * .0013, k=.006, sq=(1, .62)) for i in range(7)]; fd.cap([0, .728, .53], [0, .722, .640], .0145, .012, k=.003, sq=(1, .5))
        for m in (1, -1): [fd.cap([m * (.0185 - i * .0014), .715 - i * .0012, .565 + i * .0115], [m * (.0185 - i * .0014), .731 - i * .0012 + (.010 if i == 6 else 0), .566 + i * .0115], .0040, .0012, k=.001) for i in range(8)]
    s.gear('jaw', maw, lambda q: (lambda r, t: dict(r, col=mix(r['col'], hexc('#b3a070'), t)))(muscle(4)(q), ss(.0, .004, q['P'][:, 1] - .7195 + (q['P'][:, 2] - .565) * .104) * (np.abs(q['P'][:, 0]) > .0085 - (q['P'][:, 2] - .565) * .05) * (q['P'][:, 2] > .558)), 1100, .0016, lo=[-.05, .66, .45], hi=[.05, .76, .69], bone='jaw')
    def up(fd, b):
        for m in (1, -1): [fd.cap([m * (.0245 - i * .0016), .742 - i * .0012, .568 + i * .0125], [m * (.0250 - i * .0016), .727 - i * .0012 - (.013 if i == 6 else 0), .569 + i * .0125], .0042, .0012, k=.001) for i in range(8)]
    s.gear('fangs', up, pt.flat('#a8966a', .3, .5), 600, .0014, lo=[-.05, .69, .54], hi=[.05, .76, .69], bone='head'); s.fig.meta = dict(eyes=[[m * .0365, .037, .0805] for m in (1, -1)], eye=.0112); s.fig.finish(out, res=res)

if __name__ == '__main__':
    k, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); globals()[k](out, int(sys.argv[3]) if len(sys.argv) > 3 else 1536 if k == 'player' else 1024)
