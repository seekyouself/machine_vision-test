"""The people of Blackwater. python city.py <kind> <out dir> [resolution]     FACE=1: only the head, for a quick look."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cast import *
from body import side
from PIL import Image, ImageDraw, ImageFont

FONT = os.environ.get('PEOPLE_FONT', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
def word(text, x, y, w, col='#a9adad', z=1, wear=.35):
    """Lettering printed on cloth or a plate: a function of the unsimulated position that returns colour and mask."""
    f = ImageFont.truetype(FONT, 96); l, t, r, b = f.getbbox(text); im = Image.new('L', (r - l + 16, b - t + 16)); ImageDraw.Draw(im).text((8 - l, 8 - t), text, 255, f); A = np.asarray(im, f32) / 255; h = w * A.shape[0] / A.shape[1]
    def mask(R):
        u = (R[:, 0] - x) / w * z + .5; v = .5 - (R[:, 1] - y) / h; ok = (u > 0) & (u < 1) & (v > 0) & (v < 1) & (R[:, 2] * z > 0); m = np.zeros(len(R)); m[ok] = A[(v[ok] * (A.shape[0] - 1)).astype(int), (u[ok] * (A.shape[1] - 1)).astype(int)]; return m * (1 - wear * ss(.45, .7, pt.N2(R, 60, 3)))
    return lambda R, c: mix(c, hexc(col), mask(R))
def patch(R, c, x, y, r, a='#7a2320', b='#c9ccc8', arm=0):
    """A round cloth badge: a ring and three bars, on the chest or on the upper arm (seen from the side)."""
    u, v = (R[:, 2] - x, R[:, 1] - y) if arm else (R[:, 0] - x, R[:, 1] - y); on = (R[:, 0] * arm > .17) if arm else (R[:, 2] > 0); d = np.hypot(u, v); c = mix(c, hexc('#101214'), on * ss(r, r - .001, d)); c = mix(c, hexc(b), on * ss(.0018, .0008, np.abs(d - r * .84))); bars = np.min([np.maximum(np.abs(u - k * r * .30) - r * .085, np.abs(v) - r * (.50 - .16 * abs(k))) for k in (-1, 0, 1)], 0); return mix(c, hexc(a), on * ss(.0006, -.0006, bars))
def box(c, h, r): return lambda X, Y, Z: np.sqrt(np.maximum(np.abs(X - c[0]) - h[0] + r, 0) ** 2 + np.maximum(np.abs(Y - c[1]) - h[1] + r, 0) ** 2 + np.maximum(np.abs(Z - c[2]) - h[2] + r, 0) ** 2) - r
def brick(fd, c, h, r=.005, k=.002): fd.add(box(c, h, r), P(c) - h, P(c) + h, k)
def surf(s, x, y, off, back=False):
    """Depth of the clothed body's surface at a point of the front (or back)."""
    zz = np.linspace(0, .5, 600)[::-1] * (-1 if back else 1); return zz[np.argmax(s.fd.at(np.c_[np.full(600, x), np.full(600, y), zz]) < off)]
def only_face(s, out, res):
    """With FACE set: throw the body away and export the head."""
    if os.environ.get('FACE'): s.bodypart = None; s.fig.parts = [p for p in s.fig.parts if not p['name'].startswith('hand')]; s.finish(out, res=res); return True

# faces ------------------------------------------------------------------------------------------------ landmark, dx, dy, dz (cm), radius
BOY = MASC + [(172, .25, -.15, .05, 2.4), (152, 0, -.15, .10, 1.8), (205, -.05, .05, -.05, 1.8), (17, 0, .02, .06, .8)]
def carrier(s, y0, y1, th=.019, off=.013, wide=1.0, strap=.115, name='vest', paint=None, tris=3800, extra=None, side_=True, back=.03):
    """A light armoured vest over the shirt: front and back panel, shoulder straps, side straps, and what `extra` hangs on it."""
    Y = lambda y: y * s.h; W = s.w * wide
    def dr(fd, b):
        lo, hi = [-.26 * W, Y(y0) - .02, -.24], [.26 * W, Y(1.49), .26]
        def panel(X, Y_, Z):
            d = b(X, Y_, Z); q_ = np.where(Z < 0, .008, .002); sh = np.maximum(d - off - th - q_, off - d); ax = np.abs(X); top = Y(y1) - .018 * np.cos(np.clip(ax / .08, 0, 1.5)) + (Z < 0) * back; reg = np.maximum(np.maximum(Y_ - top, Y(y0) - Y_), ax - W * np.interp(Y_ / s.h, [y0, 1.18, 1.27, 1.36], [.158, .165, .138, .108])); st = np.maximum(np.abs(ax - strap * W * .72) - .031 * W, Y(1.30) - Y_); return smax(sh, np.minimum(reg, st), .005)
        fd.add(panel, lo, hi, k=0)
        if side_:
            for y in (y0 + .055, y0 + .115): fd.add(lambda X, Y_, Z, y=y: np.maximum(np.maximum(np.abs(b(X, Y_, Z) - off - th * .8) - .003, np.abs(Y_ - Y(y)) - .016), np.maximum(.10 * W - np.abs(X), np.abs(X) - .195 * W)), [-.26 * W, Y(y) - .03, -.14], [.26 * W, Y(y) + .03, .18], k=.001)
        if extra: extra(fd, b, off + th)
    s.gear(name, dr, paint, tris, .0026, lo=[-.27 * W, Y(y0) - .04, -.27], hi=[.27 * W, Y(1.52), .30], dens=1.15)
def pouch(s, fd, x, y, w, h, d, off, flap=True, back=False):
    H = s.h; z = surf(s, x, y * H, off, back); q = -1 if back else 1; brick(fd, [x, y * H, z + q * d * .55], [w, h, d], min(.008, d * .5)); 
    if flap: brick(fd, [x, y * H + h * .60, z + q * d * 1.02], [w + .0018, h * .44, d * .75], .005); fd.cap([x, y * H + h * .30, z + q * d * 1.75], [x, y * H + h * .30, z + q * (d * 1.75 + .001)], .0045, .0045, k=.001)

def ages(s, k=1.0, frown=1.0):
    """Lines of a face that has been worn for a while: from the nose to the mouth, between the brows, on the forehead, under the eyes."""
    L = s.H.lm; g = s.H.k; E = lambda I: L[I] + [0, -.0072 * g, 0]; nl = lambda m: (lambda a, b: np.array([a + [m * .0035 * g, .003 * g, 0], (a + b) / 2 + [m * .0095 * g, .0015 * g, 0], b + [m * .0105 * g, -.003 * g, 0]]))(L[358 if m > 0 else 129], L[291 if m > 0 else 61]); C = [(nl(m), .0016, 1.0) for m in (1, -1)] + [(E([163, 144, 145, 153, 154]), .0013, .7), (E([390, 373, 374, 380, 381]), .0013, .7)]
    y0, y1 = L[9, 1] + .010 * g, L[10, 1] - .012 * g; C += [(np.array([[L[i, 0] * w, y + b, L[151, 2] - abs(L[i, 0]) * .25] for i, b in ((103, -.003), (67, .0), (109, .0008), (10, -.0005), (338, .0010), (297, .0), (332, -.003))]), .0010, .42 * frown) for y, w in ((y0, .85), ((y0 + y1) / 2 + .002, 1.0))]; C += [(np.array([[m * .0062 * g, L[9, 1] - .006 * g, L[9, 2]], [m * .0068 * g, L[9, 1] + .001 * g, L[9, 2]], [m * .0060 * g, L[9, 1] + .007 * g, L[9, 2]]]), .0011, .9 * frown) for m in (1, -1)]
    for p in s.fig.parts:
        if p['name'] != 'head': continue
        def paint(q, base=p['paint']):
            r = base(q); x = q['P'] - s.at; f = x[:, 2] > .01; m = np.zeros(len(x))
            for c, w, a in C: z = f & (np.linalg.norm(x[:, :2] - c[:, :2].mean(0), axis=1) < .06 * g); d, t = near_curve(x[z][:, :2] @ np.array([[1, 0, 0], [0, 1, 0]]), np.c_[c[:, :2], np.zeros(len(c))]); m[z] = np.maximum(m[z], np.exp(-(d / (w * g)) ** 2) * a * (.35 + .65 * np.sin(np.pi * np.clip(t, .06, .94))))
            r['col'] = mix(r['col'], r['col'] * [.66, .52, .48], m * .75 * k); r['h'] = r['h'] - m * .0016 * k; return r
        p['paint'] = paint
def crew(s, n=3600, length=.012, seed=1, width=.0042, low=.007, up=.22, thin=0):
    """Clipped hair: short tufts that stand a little off the skull, forward and up at the brow, down at the sides."""
    R, Nn, r = scalp(s, int(n * 1.3), seed, low); out = []; top = s.H.field.ax[1][-1]
    for p, nn in zip(R, Nn):
        if thin and r.random() < thin * ss(.02, .07, p[2]) * ss(.045, .02, abs(p[0])): continue
        side_ = ss(.62, .90, abs(nn[0])); t = np.array([.35 * np.sign(p[0]) * (1 - side_), -.9 * side_ - .25 * (nn[2] < -.3), .8 * (1 - side_) * (nn[2] > -.3) - .5 * side_]) + r.normal(0, .10, 3); t = unit(t - nn * (t @ nn)); L = length * r.uniform(.6, 1.2) * (1 - .65 * side_); d = unit(t + nn * up); q = [p - nn * .001, p + d * L * .4 + nn * .0008, p + d * L * .75 + nn * .0008, p + d * L * .95 + t * L * .10]; out.append((np.array(q), width * r.uniform(.6, 1.3), nn))
    hair(s, out, seg=1)
def fall_hair(s, n=300, length=.5, seed=1, width=.010, low=0, lift=.004, part=.004, front=.5):
    """Long thin hair: parted, down the skull, then hanging clear of the shoulders. The upper part follows the head, the rest the chest."""
    R, Nn, r = scalp(s, n, seed, low); out = []; g = s.g; chin = s.H.lm[152, 1]
    def clear(p, m):
        for _ in range(3): d = s.fd.at(p[None] + s.at)[0]; e = .006; gr = unit(np.array([s.fd.at(p[None] + s.at + np.eye(3)[i] * e)[0] - s.fd.at(p[None] + s.at - np.eye(3)[i] * e)[0] for i in range(3)]) + 1e-9); p = p + gr * max(m - d, 0) * [1, .2, 1]
        return p
    for p, nn in zip(R, Nn):
        sd = np.sign(p[0] - part) or 1; d = np.array([sd, -.15, .15 * (p[2] > .02)]); d = unit(d - nn * (d @ nn)); L = length * r.uniform(.55, 1.05); q = [p - nn * .001]; c = p.copy(); w = r.normal(0, .05, 3); K = 11; back = p[2] < .03 or r.random() > front
        for i in range(K):
            d = unit(d * .62 + np.array([sd * .02, -.55, (-.16 if back else .02) * (c[1] > chin) + ((-.150 if back else .070) - c[2]) * 5 * (c[1] < .03)]) + [-2.6 * c[0] * (c[1] < .02) * (abs(c[0]) > .07), 0, 0] + w * [1, 0, 1]); c = c + d * L / K; c = onskull(s, c[None], lift * (1 + .5 * r.random()))[0]
            if c[1] < .02: c = clear(c, .016 + .012 * r.random())
            q.append(c.copy())
        out.append((np.array(q), width * r.uniform(.5, 1.3), nn))
    V, N, U, F, n0 = [], [], [], [], 0
    for i, (q, w, nn) in enumerate(out): v, no, u, f = lock(None, q, w, nn, i % 4, seg=12); V.append(v + s.at); N.append(no); U.append(u); F.append(f + n0); n0 += len(v)
    def fix(v, M, N_): y = (v - s.at)[:, 1] / g; a = ss(-.02, -.16, y); M[:] = 0; M[:, N_.index('head')] = 1 - a; M[:, N_.index('chest')] = a * ss(-.06, -.24, y); M[:, N_.index('neck')] = a * (1 - ss(-.06, -.24, y))
    s.fig.add('hair', np.concatenate(V), np.concatenate(F), 1e9, None, bone=None, attrs=dict(n=np.concatenate(N), uv=np.concatenate(U)), hair=True); s.fig.parts[-1]['wfix'] = fix

def lining(s, col, dark=None, keep=None, seed=3):
    """What little of the body can be seen under an arm that is lifted is painted like the shirt, not like skin. keep: where the cloth is (default everywhere)."""
    c = pt.cloth(col, dark, dirt=.4, wear=.1, seed=seed); sk = {a: b for a, b in s.bodypart['sk'].items() if a in ('base', 'dead', 'veins', 'rot', 'seed', 'blood_')}; base = getattr(s, 'bodypaint', None) or pt.skin(wounds=s.bodypart['wounds'], **sk)
    def f(q):
        z = c(dict(q, rest=q['P']))
        if keep is None: return z
        a = base(q); k = ss(.0, .010, keep(q['P'])); return dict(col=mix(a['col'], z['col'], k), rough=a['rough'] + (z['rough'] - a['rough']) * k, h=a['h'] * (1 - k))
    s.bodypaint = f
    b = s.bodypart; n = normals(b['v'], b['f']); k = np.ones(len(n)) if keep is None else ss(.0, .035, keep(b['v'])); b['v'] = b['v'] - n * (k * (.016 if keep else .006))[:, None]          # and it draws back, so that a bent joint does not push it through
def coat(s, hem, colour, dark, gap=.012, lapel=True, r=.200, arm='LR', tear=0, holes=(), bloods=0, gore_at=(), waist=1.02, tris=6200, grow=.042, name='coat'):
    """A long coat worn open: cut from a shell that hangs from the waist, draped over whatever is below it, with lapels turned out of its own front."""
    H = s.h; W = s.w; Y = lambda y: y * H; B2 = skirtfield(s, hem - .06, r * W, front=1.0); sh0 = s.shell; s.shell = lambda off, k_, it=6, step=2, base=None: sh0(off, k_, it, step, B2)
    kt = s.keep_top(hem, .004, neck=.090, front=.10); V0, V1 = 1.17, 1.44
    def opening(v): y = v[:, 1] / H; return np.interp(y, [hem, .70, 1.0, V0, 1.32, V1], [.085, .040, .016, gap, .040, .062]) * W
    def keep(v):
        g = np.where((v[:, 1] < Y(.985)) & (np.abs(v[:, 0]) < .222 * W), v[:, 1] - Y(hem), kt(v)); g = np.where(v[:, 2] > .0, np.minimum(g, np.abs(v[:, 0]) - opening(v)), g); g = np.where((v[:, 2] < 0) & (v[:, 1] < Y(.80)), np.minimum(g, np.abs(v[:, 0]) - .003), g)
        for k, m in (('L', 1), ('R', -1)):
            if k not in arm: A, E = s.B['arm' + k][1], s.B['fore' + k][1]; d = (v - A) @ unit(E - A); g = np.where(v[:, 0] * m > .150 * W, np.minimum(g, .055 - d + (pt.N1(v, 26, 2) - .5) * .06), g)
        return g
    def pat(q, c):
        R = q['rest']; y = R[:, 1] / H; h = np.zeros(len(R)); e = np.exp(-((np.abs(R[:, 0]) - .098 * W) / .0012) ** 2) * (y < 1.33); h -= e * .0008; c = mix(c, c * .6, e * .7)
        for x in (-.115, .115): a, b = pocket(R, x * W, Y(.905), .060, .012); h += a * 1.4; c = mix(c, c * .55, b * .7)
        m = (R[:, 2] < 0) * np.exp(-(R[:, 0] / .0014) ** 2); h -= m * .0008; c = mix(c, c * .6, m * .7)
        for i in range(3): d = np.hypot(R[:, 0] - .034 * W, y * H - Y(1.13 - i * .085)); b = (R[:, 2] > 0) * ss(.0105, .0095, d); c = mix(c, hexc('#0b0b0c'), b); h += b * .0022
        return c, h
    wool = pt.cloth(colour, dark, weave='canvas', dirt=.32, wear=.30, rough=.90, pattern=pat, bloods=bloods, gore_at=gore_at)
    s.garment(name, .021, keep, wool, tris, pin=lambda v: np.maximum.reduce([ss(1.33, 1.40, v[:, 1] / H) * .9 * (np.abs(v[:, 0]) < .20 * W), (v[:, 2] > 0) * ss(.075, .045, np.abs(v[:, 0]) - opening(v)) * ss(.98, 1.08, v[:, 1] / H) * .9, ss(.085, .060, s.armlen(v)[0]) * s.armlen(v)[1] * .8]), grow=grow, bend=1.6, frames=34, holes=holes, tear=tear, spread=.10); s.shell = sh0; p = s.fig.parts[-1]
    if lapel:
        v, f, R, n = p['v'], p['f'], p['rest'], normals(p['v'], p['f']); y = R[:, 1] / H; lw = np.interp(y, [V0 + .01, 1.24, 1.36, 1.375, 1.40, V1 + .02], [.0, .040, .066, .046, .060, .058]) * W; e = np.abs(R[:, 0]) - opening(R); g = np.where((R[:, 2] > 0) & (y > V0 + .01), np.minimum(lw - e, .5), -1.0); t = ss(.0, .5, e / np.maximum(lw, 1e-3)); v2, f2, (R2,) = clip(v + n * (.0035 + .0045 * t)[:, None], f, g, (R,)); s.fig.add('lapel', v2, f2, 900, pt.cloth(colour, dark, weave='canvas', dirt=.25, wear=.35, rough=.86), rest=R2, attrs={'edge': edgedist(v2, f2)})
    collar(s, pt.cloth(colour, dark, weave='canvas', dirt=.3, wear=.4, bloods=bloods * .7), r=.078, gap=.62, off=.030, stand=.034, leaf=.050, flare=.026, y=1.448, tilt=.34)

def kane_clothes(s, coat_kw=None):
    H = s.h; at = s.at; Y = lambda y: y * H
    s.garment('trousers', .010, s.keep_legs(1.04, .055), pt.cloth('#303238', '#191a1d', dirt=.30, wear=.35, pattern=lambda q, c: seams(q, c, H)), 2400, pin=lambda v: ss(.965, 1.0, v[:, 1] / H), grow=.05, bend=.4)
    s.garment('sweater', .010, s.keep_top(.96, .05, neck=.066, front=.0, dy=.042), pt.cloth('#4b4f57', '#282b30', weave='knit', dirt=.25, wear=.35), 2400, pin=lambda v: np.maximum(ss(.022, .0, s.neckring(v, .066, .042, .0)) * .9, ss(1.04, .99, v[:, 1] / H) * (~s.armlen(v)[1])), grow=.035)
    belt(s, 1.0, .018, .022, '#141312', '#8b8d90', 420)
    s.boots(pt.leather('#131314', .30, wear=.45, dirt=.45, regions=[(lambda q: ss(.018, .015, q[:, 1]), '#0a0a0a', .8)]), top=.13, sole=.018, tris=1000, k=1.04, laces=False)
    coat(s, **dict(dict(hem=.36, colour='#363940', dark='#1b1d20'), **(coat_kw or {})))

def shoulderpad(s, fd, m, x=.215, y=1.40): fd.ell([m * x * s.w, y * s.h, -.015], [.060, .050, .075], k=.004)

def cleaner(out, res):
    s = Person('cleaner', h=1.04, w=1.14, hip=.96, torso_=dict(prof='man', bulk=1.08, trap=1.1), limbs_=dict(arm=1.12, leg=1.07, muscle=1.05), head=dict(width=1.0, scale=.0098, moves=MASC, neck=1.10, ears=False), hand_=dict(a=1.10, curl=.45), palm=1.1); H = s.h; at = s.at; Y = lambda y: y * H
    s.skins(base='#a98873', lips='#8a5a50', hair='#241c16', scalp=.8, tris=(2200, 1500, 2600)); s.eyes()
    for p in s.fig.parts:
        if p['name'].startswith('hand'): p['paint'] = pt.leather('#191a1b', .62, wear=.7, dirt=.35)
    drab = dict(weave='canvas', dirt=.40, wear=.50); fatigue = lambda **k: pt.cloth('#33373b', '#191b1d', **drab, **k)
    s.garment('trousers', .013, s.keep_legs(1.04, .13), fatigue(pattern=lambda q, c: seams(q, c, H)), 3000, pin=lambda v: np.maximum(ss(.965, 1.0, v[:, 1] / H), ss(.17, .14, v[:, 1]) * .8), grow=.075, bend=.45, frames=30)
    s.garment('smock', .016, s.keep_top(.93, -.004, front=.0, neck=.080), fatigue(pattern=lambda q, c: (patch(q['rest'], c, -.012, Y(1.33), .034, arm=-1), np.zeros(len(c)))), 3800, pin=lambda v: np.maximum(ss(.026, 0, s.neckring(v, .080, .02, 0)) * .9, ss(1.02, .97, v[:, 1] / H) * (~s.armlen(v)[1])), grow=.060, bend=.35)
    s.boots(pt.leather('#141516', .45, wear=.6, dirt=.5, regions=[(lambda q: ss(.028, .025, q[:, 1]), '#0a0a0a', .85)]), top=.21, sole=.028, tris=1500, k=1.10)
    base = pt.cloth('#17191b', weave='canvas', dirt=.30, wear=.60, rough=.84); T = [word('KRONOS', 0, Y(1.33), .17, '#8a8f90', z=-1), word('07', .088, Y(1.332), .040, '#a8342a')]
    def paint(q):
        r = base(q)
        for f in T: r['col'] = f(q['P'], r['col'])
        return r
    def kit(fd, b, o):
        for x in (-.095, -.032, .031): pouch(s, fd, x, 1.110, .028, .052, .018, o)
        pouch(s, fd, .098, 1.110, .028, .040, .020, o); pouch(s, fd, -.088, 1.270, .030, .028, .010, o)
        for x in (-.075, .075): pouch(s, fd, x, 1.13, .050, .060, .022, o, back=True)
        z = surf(s, 0, Y(1.27), o, True); brick(fd, [0, Y(1.265), z - .024], [.085, .062, .026], .012)                       # filter pack, flat against the plate
    carrier(s, 1.040, 1.375, th=.022, off=.016, paint=paint, extra=kit, tris=4600)
    def bl(fd, b, z):
        for x, w in ((-.158, .026), (.150, .030)): brick(fd, [x, Y(.960), .040], [w, .050, .036], .006); brick(fd, [x, Y(.960) + .026, .042], [w + .002, .022, .038], .005)
    belt(s, .988, .023, .027, '#101112', '#3c3f41', 700, bl); g = s.g
    for k in 'LR':
        K = s.B['shin' + k][1]
        def kp(fd, b, K=K): z = surf(s, K[0], K[1], .018); fd.ell([K[0], K[1] + .008, z + .002], [.056, .072, .022], k=.004); [fd.add(lambda X, Y_, Z, y=y: np.maximum(np.maximum(np.abs(b(X, Y_, Z) - .0235) - .0025, np.abs(Y_ - y) - .010), np.abs(X - K[0]) - .10), [K[0] - .10, y - .02, -.13], [K[0] + .10, y + .02, .13], k=.001) for y in (K[1] + .042, K[1] - .040)]
        s.gear('knee' + k, kp, pt.leather('#1b1d1e', .55, wear=.9), 500, .0024, lo=[K[0] - .11, K[1] - .10, -.14], hi=[K[0] + .11, K[1] + .11, .15])
    hd = s.H.field
    def bh(X, Y_, Z): G = np.stack(np.broadcast_arrays(X, Y_, Z), -1); return hd.at((G.reshape(-1, 3) - at)).reshape(G.shape[:3]).astype(f32)
    lo, hi = at + [-.17, -.13, -.19], at + [.17, .28, .24]
    def balaclava(fd, b): fd.add(lambda X, Y_, Z: np.maximum(np.maximum(bh(X, Y_, Z) - .0055, .0005 - bh(X, Y_, Z)), np.maximum(Y_ - at[1] - .15, at[1] - .085 - Y_)), lo, hi, k=0)
    s.gear('hood', balaclava, pt.cloth('#17181a', weave='knit', dirt=.3, wear=.3), 1300, .0022, lo=lo, hi=hi, dens=1.1); s.fig.parts[-1]['wfix'] = lambda v, M, N: s.headweight(v, M, N)
    E = [e + at for e in s.H.eyes]
    def mask(fd, b):
        fd.add(lambda X, Y_, Z: smax(np.abs(bh(X, Y_, Z) - .010) - .004, np.maximum(np.abs(Y_ - at[1] - .062) - .058, at[2] + .020 - Z), .006), lo, hi, k=0)
        for e in E:                                                                            # two flat round panes in rims
            c = P([e[0] * 1.05, e[1] - .001, e[2] + .028]); d = unit(P([np.sign(e[0]) * .22, -.02, 1])); fd.cap(c - d * .016, c, .0265, .0255, k=.004); fd.cap(c - d * .002, c + d * .0035, .0275, .0275, k=.001); fd.cap(c + d * .002, c + d * .012, .0225, .0225, k=.0005, sub=True)
        n = s.H.lm[1] + at; m = s.H.lm[13] + at; c = (n + m) / 2; fd.ell(c + [0, .000, -.012], [.040, .046, .034], k=.012)                      # one snout over nose and mouth
        def can(a, d, r, l, k=.0015):                                                          # a flat tin: radius r, length l, along d
            d = unit(P(d)); lo_, hi_ = a - r - l, a + r + l; fd.add(lambda X, Y_, Z: (lambda t, q: np.maximum(np.sqrt(np.maximum(q - t * t, 0)) - r, np.abs(t - l / 2) - l / 2))((X - a[0]) * d[0] + (Y_ - a[1]) * d[1] + (Z - a[2]) * d[2], (X - a[0]) ** 2 + (Y_ - a[1]) ** 2 + (Z - a[2]) ** 2), lo_, hi_, k=k)
        can(m + [0, -.006, .004], [0, -.25, 1], .0165, .020)
        a = m + [.026, -.012, -.010]; d = [.62, -.42, .66]; can(a, d, .024, .026, .006); can(a + unit(P(d)) * .024, d, .033, .024); can(a + unit(P(d)) * .046, d, .026, .006)
        a = m + [-.028, -.010, -.010]; can(a, [-.75, -.30, .58], .019, .024, .006)               # the other socket is plugged
        for y in (.045, .100): fd.add(lambda X, Y_, Z, y=y: np.maximum(np.maximum(np.abs(bh(X, Y_, Z) - .0095) - .0022, np.abs(Y_ - at[1] - y - .10 * (Z - at[2])) - .008), Z - at[2] - .03), lo, hi, k=0)
    pane = lambda q: np.max([ss(.0235, .0225, np.hypot(q[:, 0] - e[0] * 1.02, q[:, 1] - e[1] + .001)) * (q[:, 2] > e[2] + .016) for e in E], 0); s.gear('mask', mask, pt.leather('#1a1c1d', .55, wear=.5, dirt=.3, regions=[(pane, '#2a1408', .06)]), 3000, .0015, lo=lo, hi=hi, bone='head', dens=1.7)
    def helmet(fd, b):
        c = at + [0, .118, -.016]; fd.ell(c, [.104, .124, .128], k=.002); fd.ell(c, [.095, .115, .119], k=.001, sub=True); fd.sub(lambda X, Y_, Z: Y_ - (c[1] + .006 + .030 * ss(-.02, .07, Z - c[2]) - .052 * ss(.03, -.06, Z - c[2])), lo, hi, k=.003)
        for i in range(72): a = i / 72 * 2 * np.pi; z = np.cos(a); y = .006 + .030 * ss(-.02, .07, z * .126) - .052 * ss(.03, -.06, z * .126); r_ = np.sqrt(max(0, 1 - (y / .124) ** 2)); q = c + [np.sin(a) * .1035 * r_, y, z * .1275 * r_]; fd.cap(q, q + [.0001, 0, 0], .0042, .0042, k=.002)
        for q in (1, -1): brick(fd, c + [q * .102, -.012, .004], [.006, .012, .036], .003); fd.cap(c + [q * .100, -.030, .0], c + [q * .082, -.112, .030], .0045, .0045, k=.001, sq=(.5, 1.6))
        brick(fd, c + [0, .062, .112], [.022, .017, .010], .003); fd.cap(c + [-.0815, -.112, .030], c + [0, -.126, .062], .004, .004, k=.001); fd.cap(c + [.0815, -.112, .030], c + [0, -.126, .062], .004, .004, k=.001)
    s.gear('helmet', helmet, pt.leather('#202427', .58, wear=.75, dirt=.35), 2000, .0020, lo=lo - .02, hi=hi + .02, bone='head', dens=1.5, it=4); s.fig.meta = dict(hair='#241c16'); lining(s, '#2b2f32', '#191b1d'); s.finish(out, res=res)

def ring(s, k='L', col='#c49a3c', small=None):
    """A wedding ring on the third finger."""
    fd = small or s.hands[k]; j = fd.fing[2]; c = j[0] + (j[1] - j[0]) * .62; ax = unit(j[1] - j[0]); u = unit(np.cross(ax, [0, 0, 1.0])); v = np.cross(ax, u); a_ = np.linalg.norm(j[1] - j[0]) / .043
    def dr(f, b):
        for i in range(28): a = i / 28 * 2 * np.pi; q = c + (u * np.cos(a) + v * np.sin(a)) * .0100 * a_; f.cap(q, q + ax * .0036 * a_, .0021 * a_, .0021 * a_, k=.0008)
    s.gear('stump_ring', dr, pt.leather(col, .16, dirt=.15, wear=1), 220, .0008, lo=c - .022 * a_, hi=c + .022 * a_, bone='hand' + k if not small else 'handS', dens=2.0)
def grown(s, items, seed, base, claws='', sk=None, c1='#6b1f1a', c2='#3a0d10', blood_=.2, hurt=.45, raw=1.0):
    """The growth: swellings, raw muscle round them, and hands that belong to it."""
    disp, wrap = lumps(items); sk = dict(dict(base=base, dead=1, rot=.8, veins=1, seed=seed), **(sk or {})); s.disp = disp; m = muscle(seed)
    def dress_():
        for p in s.fig.parts:
            if p['name'] == 'head': p['paint'] = wrap(p['paint'], c1, c2)
            if p['name'].startswith('hand'): k = p['name'][-1]; h_ = s.hands[k]; p['paint'] = pt.skin(hand=None if k in claws else [h_], claw=[h_] if k in claws else None, blood_=hurt if k in claws else .1, **sk)
        bp = pt.skin(blood_=blood_, **sk)
        def bod(q): r, z = bp(q), m(q); p = q['P']; k = np.max([ss(1.55, .85, np.linalg.norm(p - c, axis=1) / rr + (pt.N1(p, 22, 3) - .5) * 1.1) for c, rr in items], 0) * raw; return dict(col=mix(r['col'], z['col'], k), rough=r['rough'] + (z['rough'] - r['rough']) * k, h=r['h'] + z['h'] * k)
        s.bodypaint = wrap(bod, c1, c2)
    return disp, dress_
along = lambda s, k, t, d=(0, 0, 0): (lambda A, E, H: (A + (E - A) * min(t, 1) + (H - E) * max(t - 1, 0)) + P(d, float))(s.B['arm' + k][1], s.B['fore' + k][1], s.B['hand' + k][1])     # t 0 shoulder, 1 elbow, 2 wrist

def kane_grown(name, out, res, H, W, reach, arm, ha, claw, hem, sleeves, items, tear, coat_holes, seed=61):
    pt.EAR = 1; s = Person(name, h=H, w=W, reach=reach, hip=1.0, torso_=dict(prof='man', bulk=1.06, trap=1.3), limbs_=dict(arm=arm, leg=1.06, muscle=1.1), head=kane_head(gape=.14, lids=(-.02, .02), neck=1.28, crook=-.25), grow_head=1.02, hand_=dict(a=ha, curl=(.45, .35), claw=claw, bony=(0, .5)), palm=ha, cell=.0052); at = s.at; it = items(s)
    disp, paint_ = grown(s, it, seed, '#a08478', claws='R' if claw[0] == 0 else 'LR', sk=dict(dead=.8, rot=.5)); s.skins(body_disp=disp, **dict(KANE, base='#a58879', dead=.45, veins=1, tris=(6500, 2000, 8000), gore=.35, seed=seed)); s.eyes('#a8b0a0'); ages(s, 1.0); crew(s, 3400, .011, 43, thin=.35); s.fig.meta = dict(hair='#8d8f91'); paint_()
    if only_face(s, out, res): return
    kane_clothes(s, dict(hem=hem, arm=sleeves, tear=tear, holes=[(c, r, 1.2) for c, r in coat_holes(s)], bloods=.30, gore_at=[(along(s, 'R', .05), .22)], lapel='L' in sleeves)); s.finish(out, res=res)

def kane2(out, res):
    items = lambda s: [(along(s, 'R', .0, (-.02, .03, .03)), .090), (along(s, 'R', .35, (-.02, 0, .05)), .080), (along(s, 'R', .75, (.03, 0, -.05)), .075), (along(s, 'R', 1.25, (-.04, 0, .03)), .070), (along(s, 'R', 1.6, (.02, 0, .05)), .060), (P([-.085, 1.475 * s.h, .030]), .055), (P([-.060, 1.53 * s.h, -.045]), .040)]
    kane_grown('kane2', out, res, 1.13, 1.17, (1.0, 1.30), (1.05, 2.25), (1.05, 1.85), (0, .7), .38, 'L', items, .03, lambda s: [(along(s, 'R', .0, (.05, .02, .06)), .11)])
def kane3(out, res):
    items = lambda s: [(along(s, 'R', .0, (-.02, .05, .02)), .13), (along(s, 'R', .3, (-.05, 0, .06)), .10), (along(s, 'R', .7, (.04, 0, -.06)), .10), (along(s, 'R', 1.1, (-.05, 0, .05)), .09), (along(s, 'R', 1.5, (.03, 0, .06)), .085), (P([-.10, 1.49 * s.h, .035]), .085), (P([-.055, 1.60 * s.h, -.050]), .055), (P([-.12, 1.30 * s.h, .13]), .085), (P([-.05, 1.34 * s.h, -.15]), .10), (along(s, 'L', .1, (.03, .02, .02)), .065), (P([.03, 1.47 * s.h, .055]), .045)]
    kane_grown('kane3', out, res, 1.18, 1.24, (1.04, 1.46), (1.34, 2.85), (1.22, 2.35), (.35, 1.0), .52, '', items, .20, lambda s: [(along(s, 'R', .0, (.06, .02, .06)), .16), (P([-.10, 1.28 * s.h, .15]), .12), (P([-.03, 1.30 * s.h, -.17]), .13)])

def police(s, seed=71, torn=.05):
    """What is left of the uniform below the belt: navy trousers with a stripe, duty belt, boots."""
    H = s.h; W = s.w; Y = lambda y: y * H
    def pat(q, c):
        r, h = seams(q, c, H); R = q['rest']; st = ss(.0095, .0085, np.abs(R[:, 2] + .004)) * (R[:, 1] < Y(.97)) * (np.abs(R[:, 0]) > .06 * W); r = mix(r, hexc('#54606e'), st * .75)
        for x in (-.150, .150): a, b = pocket(R * [1, 1, 1], x * W * .92, Y(.70), .050, .066); h = h + a * 1.4; r = mix(r, r * .55, b * .7)
        return r, h
    s.garment('trousers', .013, s.keep_legs(1.02, .115), pt.cloth('#263145', '#121722', weave='canvas', dirt=.60, wear=.50, bloods=.30, pattern=pat, seed=seed), 3200, pin=lambda v: np.maximum(ss(.945, .99, v[:, 1] / H), ss(.155, .13, v[:, 1]) * .7), grow=.055, bend=.5, holes=[(P([.115 * W, .52 * H, .09]), .045, 1.0), (P([-.10 * W, .74 * H, .10]), .030, 1.8)], tear=torn)
    def bl(fd, b, z):
        for x, w, h_ in ((.105, .026, .036), (.052, .020, .028), (-.085, .024, .032)): zf = surf(s, x * W, Y(.985), .024); brick(fd, [x * W, Y(.975), zf + .012], [w * W, h_ * H, .017], .006); brick(fd, [x * W, Y(.975) + h_ * .7, zf + .016], [w * W + .002, h_ * .4, .017], .005)
        brick(fd, [-.178 * W, Y(.905), .015], [.020, .080, .034], .008); fd.cap([-.180 * W, Y(.985), .010], [-.182 * W, Y(1.025), -.020], .015, .017, k=.003, sq=(.8, 1.3))
    belt(s, 1.0, .026, .027, '#131211', '#8f8a78', 1100, bl); s.boots(pt.leather('#161514', .48, wear=.7, dirt=.7, regions=[(lambda q: ss(.032, .028, q[:, 1]), '#0b0b0b', .85)]), top=.25 * H, sole=.032, tris=1500, k=1.30, toe=1.05)
def jawguard(s):
    """Bolted over the lower face by the people who made him."""
    at, g, hd = s.at, s.g, s.H.field; lo, hi = at + P([-.13, -.06, -.12]) * g, at + P([.13, .13, .20]) * g; L = s.H.lm + at
    def bh(X, Y_, Z): G = np.stack(np.broadcast_arrays(X, Y_, Z), -1); return hd.at((G.reshape(-1, 3) - at)).reshape(G.shape[:3]).astype(f32)
    top = L[2][1] - at[1] - .001; bot = L[152][1] - at[1] - .008
    def dr(fd, b):
        fd.add(lambda X, Y_, Z: smax(np.abs(bh(X, Y_, Z) - .010) - .0040, np.maximum(np.maximum(Y_ - at[1] - top - .20 * (np.abs(X) - .02) - .004 * np.cos(X * 60), at[1] + bot + .40 * np.maximum(at[2] + .06 - Z, 0) - Y_), at[2] - .012 - Z), .003), lo, hi, k=0)
        for i in range(5): x = (i - 2) * .0125 * g; z = L[14][2] + .012; fd.cap([x, L[14][1] + .014 * g, z + .006], [x, L[14][1] - .020 * g, z - .001], .0030, .0030, k=.001, sub=True)
        for m in (1, -1):
            for y, z in ((.030, .012), (.062, .004)): c = at + P([m * .078, y, z]) * g; n = unit(P([m, 0, .1])); d = hd.at((c - at)[None])[0]; c = c - n * (d - .013); fd.cap(c, c + n * .007, .0075, .0062, k=.001)
        for y in (.052,): fd.add(lambda X, Y_, Z: np.maximum(np.maximum(np.abs(bh(X, Y_, Z) - .006) - .003, np.abs(Y_ - at[1] - y * g - .12 * (Z - at[2])) - .013), Z - at[2]), lo, hi, k=0)
    s.gear('jawguard', dr, pt.leather('#3a3d3f', .34, wear=1.0, dirt=.6, bloods=.25), 1700, .0018, lo=lo, hi=hi, bone='head', dens=1.6)
def needle(s, k='R', L=.17):
    j = s.hands[k].fing[0]; d = unit(j[-1] - j[-2]); a = j[-1] - d * .012
    def dr(fd, b): fd.cap(a, a + d * .05, .0145, .0090, k=.004); fd.cap(a + d * .045, a + d * L, .0072, .0012, k=.002); fd.cap(a - d * .055 + [0, 0, .006], a + d * .01, .0150, .0140, k=.010)
    def pa(q): t = (q['P'] - a) @ d; z = muscle(7)(q); m = ss(.035, .055, t); b_ = hexc('#b8a988') * (.6 + .6 * pt.N2(q['P'] * [1, .2, 1], 160, 2))[:, None]; return dict(col=mix(z['col'], mix(b_, hexc('#1d1512'), ss(.09, .16, t) * .7), m), rough=np.full(len(t), .30), h=z['h'] * (1 - m))
    s.gear('stump_needle', dr, pa, 420, .0022, lo=np.minimum(a, a + d * L) - .06, hi=np.maximum(a, a + d * L) + .06, bone='tip' + k)
CAP = MASC + [(172, .55, -.15, .05, 2.8), (152, 0, -.35, .20, 2.2), (105, 0, -.30, .45, 1.9), (9, 0, -.10, .35, 1.7), (205, -.15, 0, -.40, 2.2), (50, .10, .05, .05, 1.8)]
def policevest(s):
    W, H = s.w, s.h; Y = lambda y: y * H; F = word('POLICE', .015, Y(1.315), .190, '#b9bcb8'); K_ = word('POLICE', 0, Y(1.335), .250, '#b9bcb8', z=-1); base = pt.cloth('#1c2534', '#0c1018', weave='canvas', dirt=.65, wear=.70, rough=.86, bloods=.30)
    def paint(q): r = base(q); r['col'] = K_(q['P'], F(q['P'], r['col'])); return r
    def kit(fd, b, o):
        for i in range(3): pouch(s, fd, (-.095 + i * .078) * W, 1.115, .030, .046, .016, o)
        for x0, y0, x1, y1, r in ((.13, 1.40, -.03, 1.20, .008), (.17, 1.36, .02, 1.17, .010), (.19, 1.30, .07, 1.14, .007)):                          # three claws went across it
            for i in range(26): t = i / 25; x = (x0 + (x1 - x0) * t) * W; y = Y(y0 + (y1 - y0) * t); z = surf(s, x, y, o - .006); rr = r * np.sin(np.pi * np.clip(t, .06, .94)); fd.cap([x, y, z - .02], [x, y, z + .05], rr, rr, k=.003, sub=True)
        A = s.B['armL'][1]; fd.ell([A[0] * .70, Y(1.45), 0], [.085, .10, .20], k=.006, sub=True); fd.ell([-.15 * W, Y(1.03), .15], [.05, .045, .08], k=.004, sub=True)        # the left strap went with the shoulder
    carrier(s, 1.045, 1.375, th=.020, off=.022, wide=1.12, paint=paint, extra=kit, tris=4200, strap=.12); s.fig.parts[-1]['layer'] = 'vest'; s.fig.parts[-1]['tris'] = 4200

def reaper(out, res):
    pt.EAR = 1; H, W = 1.24, 1.38; s = Person('reaper', h=H, w=W, hip=1.10, torso_=dict(prof='man', bulk=1.30, trap=1.9), limbs_=dict(arm=(1.78, 1.70), leg=1.24, muscle=1.18), head=dict(width=1.06, moves=CAP, lids=(-.14, .02), eye=.95, neck=1.95, gape=0), grow_head=1.10, hand_=dict(a=(1.50, 1.60), curl=(.55, .35), claw=(0, .30), bony=(0, .5)), palm=1.5, cell=.0058); at = s.at; g = s.g
    it = [(along(s, 'L', -.05, (-.02, .05, .02)), .105), (along(s, 'L', .28, (.03, 0, .05)), .080), (along(s, 'L', .55, (-.02, 0, -.06)), .070), (P([.115, 1.485 * H, .010]), .075), (P([.10, 1.36 * H, -.16]), .095), (P([.12, 1.38 * H, .13]), .055)]
    disp, paint_ = grown(s, it, 71, '#93857a', claws='R', blood_=.12); s.skins(body_disp=disp, base='#93857a', dead=.9, lips='#4a3632', hair='#57554f', scalp=.55, brow=1, rot=.6, veins=1, seed=71, stubble=.3, tris=(6500, 2000, 9500), head_dens=2.6, wounds=[(at + P([.060, .150, .030]) * g, .030, 1.4)]); s.eyes(dead=1); ages(s, 1.2); crew(s, 1300, .009, 71, thin=.7); s.fig.meta = dict(hair='#6a6861'); paint_()
    if only_face(s, out, res): return
    human = pt.skin(hand=[s.hands['L']], base='#b08f7b', veins=.5, seed=72)                       # the forearm that is still his own: the colour of living skin up to the elbow
    EL, HL = s.B['foreL'][1], s.B['handL'][1]; ax = unit(HL - EL); bp = s.bodypaint; far = lambda q: ss(-.02, .06, (q['P'] - EL) @ ax + (pt.N1(q['P'], 26, 3) - .5) * .07) * (q['P'][:, 0] > .18 * W)
    def body(q): r, z = bp(q), human(q); k = far(q); return dict(col=mix(r['col'], z['col'], k), rough=r['rough'] + (z['rough'] - r['rough']) * k, h=r['h'] * (1 - k) + z['h'] * k)
    s.bodypaint = body
    for p in s.fig.parts:
        if p['name'] == 'handL': p['paint'] = human
    police(s); d_ = s.keep_top(.95, .34, neck=.118, front=.35); AL = s.B['armL'][1]
    s.garment('shirt', .012, lambda v: np.where(v[:, 0] > .150 * W, -1, d_(v)), pt.cloth('#2b3950', '#131a28', dirt=.65, wear=.45, bloods=.40, seed=5, gore_at=[(AL + [-.05, -.02, .10], .24)]), 4200, pin=lambda v: np.maximum(ss(.03, 0, s.neckring(v, .118, .02, .35)) * .9, ss(1.03, .985, v[:, 1] / H) * (~s.armlen(v)[1])), grow=.04, bend=.4, holes=[(AL + [-.09, -.02, .13], .115, 1.1), (P([.09, 1.16 * H, .16]), .045, 1.6), (P([.10, 1.32 * H, -.17]), .12, 1.2)], tear=.06)
    policevest(s); jawguard(s); needle(s); ring(s); s.finish(out, res=res)

def reaper3(out, res):
    pt.EAR = 1; H, W = 1.33, 1.48; s = Person('reaper3', h=H, w=W, reach=(1.26, 1.04), hip=1.12, torso_=dict(prof='man', bulk=1.42, trap=2.2), limbs_=dict(arm=(2.95, 1.72), leg=1.32, muscle=1.18), head=dict(width=1.07, moves=CAP, lids=(-.14, .02), eye=.95, neck=2.0, gape=0), grow_head=1.10, hand_=dict(a=(2.35, 1.55), curl=(.35, .4), claw=(1.0, .15), bony=(.5, .2)), palm=(2.0, 1.5), cell=.0064); at = s.at; g = s.g; C = lambda x, y, z: P([x, y * H, z])
    it = [(along(s, 'L', -.05, (-.03, .10, .02)), .17), (along(s, 'L', .30, (.05, 0, .08)), .13), (along(s, 'L', .65, (.05, 0, -.09)), .12), (along(s, 'L', 1.15, (.03, 0, .09)), .11), (along(s, 'L', 1.55, (-.03, 0, -.08)), .10), (C(.16, 1.50, .01), .13), (C(.20, 1.33, .15), .13), (C(.16, 1.36, -.18), .15), (C(.20, 1.12, .12), .12), (C(.18, 1.02, -.08), .11), (at + P([.055, -.035, -.045]) * g, .062)]
    disp, paint_ = grown(s, it, 73, '#93857a', claws='L', blood_=.15, c1='#74211a'); s.skins(body_disp=disp, base='#978a7e', dead=.9, lips='#4a3632', hair='#57554f', scalp=.5, brow=1, rot=.6, veins=1, seed=73, stubble=.3, tris=(6500, 2400, 11000), head_dens=2.6); s.eyes(dead=1); ages(s, 1.2); crew(s, 1000, .009, 71, thin=.8); s.fig.meta = dict(hair='#6a6861'); paint_()
    if only_face(s, out, res): return
    police(s, 73, .10); jawguard(s); needle(s)
    # the arm that is still his, grown over: it hangs from the inside of the great one
    A, E = s.B['armL'][1], s.B['foreL'][1]; u = unit(E - A); el = A + (E - A) * .80 + [-.040, 0, .150]; d = unit(P([-.10, -1, .16])); wr = el + d * .285; s.B['foreS'] = ('armL', el); s.B['handS'] = ('foreS', wr); tmp = dict(foreL=(None, el), handL=(None, wr)); hs = hand(tmp, 'L', .0014, a=1.22, curl=1.35); human = pt.skin(hand=[hs], base='#b48f78', veins=.4, seed=72)
    def fix(v, M, N): t = (v - el) @ d; a = ss(-.03, .03, t); w = ss(-.02, .02, (v - wr) @ d); M[:] = 0; M[:, N.index('armL')] = 1 - a; M[:, N.index('foreS')] = a * (1 - w); M[:, N.index('handS')] = a * w
    v, f = hs.mesh(); v = smooth(v, f, 1); v, f, _ = clip(v, f, (v - wr) @ d + .040); s.fig.add('smallhand', v, f, 1500, human, dens=1.6); s.fig.parts[-1]['wfix'] = fix
    def fore(fd, b):
        k = 1.25; fd.loft(el - d * .01, wr, [(0, .040 * k, .038 * k, .040 * k, 2.1), (.18, .044 * k, .043 * k, .041 * k, 2.1), (.35, .042 * k, .042 * k, .038 * k, 2.1), (.65, .032 * k, .034 * k, .031 * k, 2.15), (.90, .0225 * k, .029 * k, .028 * k, 2.3), (1.0, .0205 * k, .0285 * k, .0275 * k, 2.3)], k=.014, side=[1, 0, 0]); fd.cap(el - d * .01, el + [.050, .055, -.125], .055, .085, k=.05)
    def fp(q): r, z = human(q), muscle(9)(q); k = ss(.02, -.04, (q['P'] - el) @ d + (pt.N1(q['P'], 30, 3) - .5) * .06); return dict(col=mix(r['col'], z['col'], k), rough=r['rough'] + (z['rough'] - r['rough']) * k, h=r['h'])
    s.gear('stump_small', fore, fp, 900, .0030, lo=el - .24, hi=np.maximum(el, wr) + .16); s.fig.parts[-1]['wfix'] = fix; s.fig.parts[-1]['v'], s.fig.parts[-1]['f'], _ = clip(s.fig.parts[-1]['v'], s.fig.parts[-1]['f'], .004 - (s.fig.parts[-1]['v'] - wr) @ d + 0); s.fig.parts[-1]['rest'] = s.fig.parts[-1]['v']
    def cuff(fd, b):                                                                                # the sleeve of his shirt is still on it, torn off at the elbow
        q0 = el + d * .015; fd.loft(q0, el + d * .150, [(0, .066, .066, .064, 2.1), (.5, .064, .064, .060, 2.1), (1, .054, .057, .054, 2.1)], k=.004, side=[1, 0, 0]); fd.loft(q0 - d * .05, el + d * .20, [(0, .060, .060, .058, 2.1), (.5, .058, .058, .054, 2.1), (1, .048, .050, .047, 2.1)], k=.001) if False else None
    s.gear('stump_cuff', cuff, pt.cloth('#2b3950', '#131a28', dirt=.6, wear=.5, bloods=.5), 500, .0026, lo=el - .10, hi=el + d * .15 + .10); s.fig.parts[-1]['wfix'] = fix; ring(s, small=hs)
    # the badge in the meat, and the plate of growth over it that the beam burns away
    zc = surf(s, .02, 1.335 * H, .004); bc = P([.02, 1.335 * H, zc])
    def bd(fd, b): fd.ell(bc, [.052, .060, .012], k=.004); [fd.cap(bc + [0, 0, .008], bc + [np.sin(a) * .050, np.cos(a) * .054, .005], .017, .007, k=.006, sq=(1, .5)) for a in np.arange(6) * 2 * np.pi / 6]; fd.ell(bc + [0, 0, .014], [.022, .024, .008], k=.003)
    num = word('31', .02, 1.335 * H, .026, '#1d1508', wear=0); gold = pt.leather('#b08d35', .24, wear=1, dirt=.3)
    def bp_(q): r = gold(q); r['col'] = num(q['P'], r['col']); return r
    s.gear('badge', bd, bp_, 700, .0016, lo=bc - .09, hi=bc + .09, bone='chest', dens=2.2); s.fig.parts[-1]['layer'] = 'badge'
    def shell(fd, b):
        r = np.random.default_rng(5)
        fd.add(lambda X, Y_, Z: smax(np.abs(b(X, Y_, Z) - .022) - .018, np.sqrt(((X - .035) / .165) ** 2 + ((Y_ - 1.325 * H) / .150) ** 2) * .15 - .15, .02) + (Z < 0) * .2, [-.20, 1.15 * H, .0], [.26, 1.50 * H, .34], k=0)
        for i in range(16): a, q = r.uniform(0, 6.28), r.uniform(.2, .95); x, y = .035 + np.cos(a) * .15 * q, 1.325 * H + np.sin(a) * .13 * q; z = surf(s, x, y, .030); fd.ell([x, y, z], [r.uniform(.022, .05), r.uniform(.022, .05), .024], k=.02)
    sp = wrap_ = lumps([(bc + [.015, 0, .04], .19)])[1](muscle(11), '#5a1d18', '#2c0a0c'); s.gear('shell', shell, sp, 1500, .0040, lo=[-.24, 1.13 * H, .0], hi=[.30, 1.52 * H, .42], bone='chest'); s.fig.parts[-1]['layer'] = 'shell'
    spikes = [(C(.20, 1.53, -.10), C(.30, 1.72, -.22), .040), (C(.30, 1.49, -.06), C(.46, 1.66, -.14), .038), (C(.10, 1.50, -.16), C(.13, 1.68, -.31), .034), (C(.38, 1.38, -.05), C(.57, 1.47, -.14), .034)]
    def sp_(fd, b):
        for a, bb, r in spikes: mid = (a + bb) / 2 + [0, .02, .02]; fd.cap(a, mid, r, r * .62, k=.02); fd.cap(mid, bb, r * .62, r * .10, k=.01); fd.ell(a, [r * 1.7, r * 1.3, r * 1.6], k=.02)
    def spp(q): p = q['P']; z = muscle(3)(q); k = ss(.22, .42, np.min([np.linalg.norm(p - a, axis=1) / np.linalg.norm(bb - a) for a, bb, r in spikes], 0) + (pt.N2(p, 40, 2) - .5) * .25); b = hexc('#94835f') * (.65 + .6 * pt.N2(p * [1, .25, 1], 120, 2))[:, None]; return dict(col=mix(z['col'], b * (.5 + .5 * q['ao'])[:, None], k), rough=np.full(len(p), .42), h=z['h'])
    s.gear('spikes', sp_, spp, 1100, .0040); s.finish(out, res=res)

def mei_clothes(s):
    H = s.h; W = s.w; at = s.at; Y = lambda y: y * H; pale = dict(dirt=.45, wear=.20, seed=6)
    def pants(q, c): R = q['rest']; y = R[:, 1] / H; h = -np.exp(-(R[:, 2] / .0014) ** 2) * (y < .95) * .0006; hem = np.exp(-((y - .085) / .0012) ** 2) * .0007; return mix(c, c * .75, np.exp(-(R[:, 2] / .0014) ** 2) * (y < .95) * .5), h - hem
    s.garment('trousers', .013, s.keep_legs(1.03, .052), pt.cloth('#a4b3ae', '#66736f', pattern=pants, gore_at=[(P([.10, .52 * H, .08]), .05)], **pale), 2600, pin=lambda v: ss(.955, .995, v[:, 1] / H), grow=.075, bend=.22, frames=30)
    kt = s.keep_top(.885, .36, neck=.082, front=.0); vee = lambda v: np.where((v[:, 2] > 0) & (v[:, 1] > Y(1.325)), np.abs(v[:, 0]) - .062 * np.clip((v[:, 1] / H - 1.325) / .105, 0, 1.3), 1)
    def top(q, c):
        R = q['rest']; a, b = pocket(R, .066, Y(1.265), .032, .038); e = np.where(R[:, 2] > 0, np.abs(np.abs(R[:, 0]) - .062 * np.clip((R[:, 1] / H - 1.325) / .105, 0, 1.3) - .012), 1) * (R[:, 1] > Y(1.31)) + (R[:, 1] <= Y(1.31)); c = mix(c, c * .62, np.maximum(b * .7, np.exp(-(e / .0012) ** 2) * .7)); p = ss(.0042, .0034, np.abs(R[:, 0] - .078)) * ss(.034, .032, np.abs(R[:, 1] - Y(1.285))) * (R[:, 2] > 0); return mix(c, hexc('#26303c'), p), a + p * .002
    s.garment('scrubs', .012, lambda v: np.minimum(kt(v), vee(v)), pt.cloth('#a4b3ae', '#66736f', pattern=top, gore_at=[(P([-.05, 1.05 * H, .12]), .08)], **pale), 3600, pin=lambda v: ss(.030, 0, s.neckring(v, .082, .02, 0)) * .9, grow=.060, bend=.22)
    kc = s.keep_top(.845, .050, neck=.090, front=.0); op = lambda y: np.interp(y, [.84, 1.0, 1.15, 1.30, 1.44], [.088, .070, .052, .062, .070]) * W / .89
    def keep(v): g = kc(v); return np.where(v[:, 2] > 0, np.minimum(g, np.abs(v[:, 0]) - op(v[:, 1] / H)), g)
    def knit(q, c):
        R = q['rest']; d, arm = s.armlen(R); y = R[:, 1] / H; rib = np.maximum.reduce([(arm) * ss(.108, .104, d), (~arm) * ss(.900, .896, y), (R[:, 2] > 0) * (~arm) * ss(.024, .021, np.abs(R[:, 0]) - op(y))]); k = np.sin(np.where(arm | (y < .9), R[:, 0] + R[:, 2], R[:, 1]) * 900); st = np.sin(R[:, 1] * 760 + 1.6 * np.sin((R[:, 0] + R[:, 2]) * 420)); c = c * (1 + .13 * k * rib + .10 * st * (1 - rib))[:, None]; h = k * rib * .0010 + st * (1 - rib) * .0006
        for x in (-.105, .105): a, b = pocket(R, x * W / .89, Y(.965), .036, .040); h = h + a * 1.6; c = mix(c, c * .55, b * .7)
        for i in range(5): d_ = np.hypot(R[:, 0] - op(y) - .012, R[:, 1] - Y(.90 + i * .105)); b = (R[:, 2] > 0) * ss(.0078, .0070, d_); c = mix(c, hexc('#2e2a26'), b); h = h + b * .002
        return c, h
    s.garment('cardigan', .024, keep, pt.cloth('#6d5f63', '#3a3235', weave='knit', dirt=.45, wear=.30, rough=.95, pattern=knit, gore_at=[(along(s, 'R', 1.6), .07), (P([.13, 1.00 * H, .06]), .06)], seed=8), 4600, pin=lambda v: np.maximum(ss(.034, 0, s.neckring(v, .090, .02, 0)) * .9, .8 * ss(.085, .065, s.armlen(v)[0]) * s.armlen(v)[1] + .4 * np.exp(-((v[:, 1] / H - 1.41) / .025) ** 2)), grow=.060, bend=.5, frames=32)
    s.boots(pt.leather('#b9b7ac', .55, dirt=.6, regions=[(lambda q: ss(.022, .019, q[:, 1]), '#6f6a5e', .8)]), top=.070, sole=.020, tris=900, k=.92)
def nora_clothes(s):
    H = s.h; W = s.w; at = s.at; Y = lambda y: y * H; B2 = skirtfield(s, .40, .172); sh0 = s.shell; s.shell = lambda off, k_, it=6, step=2, base=None: sh0(off, k_, it, step, B2); kt = s.keep_top(.42, .43, neck=.088, front=.28); keep = lambda v: np.where((v[:, 1] < Y(.96)) & (np.abs(v[:, 0]) < .220), v[:, 1] - Y(.42), kt(v))
    def pat(q, c): R = q['rest']; d = np.hypot(((R[:, 0] + (np.floor(R[:, 1] / .034) % 2) * .017) % .034) - .017, (R[:, 1] % .034) - .017); c = mix(c, hexc('#5f7f8c'), ss(.0040, .0030, d) * .45); b = (R[:, 2] < 0) * np.exp(-(R[:, 0] / .0016) ** 2); hem = np.exp(-((R[:, 1] / H - .445) / .0012) ** 2); return mix(c, c * .45, np.maximum(b, hem * .5)), -(b + hem * .5) * .001
    s.garment('gown', .018, keep, pt.cloth('#b3bcb8', '#6d7876', dirt=.60, wear=.15, pattern=pat, gore_at=[(P([.07, .93 * H, .12]), .07), (along(s, 'R', 1.0), .06)], seed=9), 5200, pin=lambda v: ss(.026, 0, s.neckring(v, .088, .02, .28)) * .9, grow=.095, bend=.16, frames=34, tear=.012, spread=.075); s.shell = sh0; lining(s, '#8f9894', '#5c6664', lambda v: keep(v) - .02)
    for k in 'LR':
        Wr, E = s.B['hand' + k][1], s.B['fore' + k][1]; u = unit(Wr - E); c = Wr - u * (.035 if k == 'L' else .09); w_ = .010 if k == 'L' else .026
        s.gear('cuff' + k, lambda fd, b, c=c, u=u, w_=w_: fd.add(lambda X, Y_, Z: np.maximum(np.abs(b(X, Y_, Z) - .003) - .0028, np.abs((X - c[0]) * u[0] + (Y_ - c[1]) * u[1] + (Z - c[2]) * u[2]) - w_), c - .06, c + .06, k=.001), pt.leather('#c9c9c0', .5, dirt=.4) if k == 'L' else gauze('#b7b3a4', .35, 3), 260, .0018, lo=c - .07, hi=c + .07)
    ring(s)

def jason(out, res):
    pt.EAR = 1
    s = Person('jason', h=1.035, w=1.13, hip=.96, torso_=dict(prof='man', bulk=1.05, trap=1.15), limbs_=dict(arm=1.13, leg=1.05, muscle=1.08), head=dict(width=1.02, scale=.0098, moves=BOY, lids=(-.05, .015), eye=1.03, neck=1.13), hand_=dict(a=1.07, curl=.45), palm=1.07); H = s.h; at = s.at; Y = lambda y: y * H
    s.skins(base='#b98e72', lips='#9a6254', hair='#2c1f16', scalp=1, stubble=.40, brow=1.25, tris=(7000, 1700, 3000), head_dens=3.0); s.eyes('#5a4630')
    crew(s, 3800, .015, 41); s.fig.meta = dict(hair='#3a2a1e')
    if only_face(s, out, res): return
    name = word('KRONOS', .083, Y(1.372), .062, '#b4b8b8')
    def shirt(q, c): r, h = plac(q, c, '#1c1e20', h=H); r = patch(q['rest'], r, -.012, Y(1.33), .034, arm=1); return r, h
    s.garment('trousers', .011, s.keep_legs(1.04, .13), pt.cloth('#2a2c30', '#17181a', weave='canvas', dirt=.40, wear=.50, pattern=lambda q, c: seams(q, c, H)), 3200, pin=lambda v: np.maximum(ss(.965, 1.0, v[:, 1] / H), ss(.17, .14, v[:, 1]) * .8), grow=.065, bend=.4, frames=30)
    s.garment('shirt', .012, s.keep_top(.94, .012, front=.12, neck=.086), pt.cloth('#565b62', '#2c2f34', dirt=.35, wear=.35, pattern=shirt, gore_at=[(P([-.30, 1.02, .02]), .05)]), 4000, pin=lambda v: np.maximum(ss(.026, 0, s.neckring(v, .086, .02, .12)) * .9, ss(1.03, .985, v[:, 1] / H) * (~s.armlen(v)[1])), grow=.050)
    collar(s, pt.cloth('#4c5158', dirt=.35, bloods=.05), r=.070, gap=.26, off=.019, leaf=.036); s.boots(pt.leather('#17171a', .42, wear=.6, dirt=.5, regions=[(lambda q: ss(.026, .023, q[:, 1]), '#0c0c0d', .85)]), top=.20, sole=.026, tris=1600, k=1.07)
    back = word('KRONOS', 0, Y(1.345), .20, '#9a9e9e', z=-1); sub = word('SECURITY', 0, Y(1.300), .135, '#7d8181', z=-1); chest = word('KRONOS', -.062, Y(1.318), .078, '#9a9e9e')
    base = pt.cloth('#1d1f23', weave='canvas', dirt=.30, wear=.55, rough=.86)
    def paint(q): r = base(q); R = q['P']; a = r['col']; 
    def paint(q):
        r = base(q); a = r['col']
        for f in (back, sub, chest): a = f(q['P'], a)
        r['col'] = a; return r
    def kit(fd, b, o):
        for x in (-.092, -.030, .034): pouch(s, fd, x, 1.105, .027, .044, .014, o)
        pouch(s, fd, .098, 1.115, .026, .034, .013, o); z = surf(s, .088, Y(1.29), o); brick(fd, [.090, Y(1.295), z + .012], [.022, .044, .014], .005); fd.cap([.104, Y(1.33), z + .012], [.107, Y(1.40), z - .004], .0034, .0026, k=.002)
    carrier(s, 1.045, 1.375, paint=paint, extra=kit)
    def bl(fd, b, z):
        for x, w in ((-.150, .024), (.140, .030)): brick(fd, [x, Y(.965), .050], [w, .038, .034], .006); brick(fd, [x, Y(.965) + .020, .052], [w + .002, .020, .036], .005)
    belt(s, .990, .021, .024, '#141416', '#55585a', 700, bl)
    lining(s, '#474b52', '#2a2d31'); s.finish(out, res=res)

HARD = MASC + [(172, .30, -.05, .05, 2.4), (205, -.14, .05, -.30, 2.2), (50, .06, .10, .04, 1.6), (105, 0, -.10, .16, 1.6), (152, .0, -.10, .12, 1.6), (0, 0, -.02, -.10, .8), (17, 0, .03, -.08, .8), (61, .06, -.08, 0, .8)]
def kane_head(**k): return dict(dict(width=.97, scale=.0099, moves=HARD, lids=(-.09, .0), eye=.97, neck=1.02), **k)
KANE = dict(base='#b08e7c', lips='#8d625a', hair='#77787a', scalp=.9, stubble=.42, tris=(7000, 1700, 3000), head_dens=3.0)

def kane(out, res):
    pt.EAR = 1
    s = Person('kane', h=1.075, w=1.06, hip=.94, torso_=dict(prof='man', bulk=.97), limbs_=dict(arm=1.0, leg=.98), head=kane_head(), hand_=dict(a=1.05, curl=.45), palm=1.05); H = s.h; at = s.at; Y = lambda y: y * H
    s.skins(**KANE); s.eyes('#8596a0'); ages(s, 1.0); crew(s, 3600, .011, 43, thin=.25); s.fig.meta = dict(hair='#8d8f91')
    if only_face(s, out, res): return
    kane_clothes(s); lining(s, '#3c3f46', '#24262a'); s.finish(out, res=res)

def mei(out, res):
    s = Person('mei', 'f', .955, .89, head=dict(width=.965, scale=.0091, moves=FEM + [(205, .18, .08, .16, 2.0), (172, .30, -.02, 0, 2.6), (152, 0, .12, -.06, 1.6), (9, 0, 0, -.22, 1.6), (168, 0, 0, -.10, 1.0), (1, 0, .02, -.30, 1.1), (98, .10, 0, 0, .8), (50, .10, .06, .10, 1.8), (61, -.03, .02, 0, .7), (107, 0, -.06, 0, .9)], lids=(-.13, -.01), eye=1.06, neck=.80, skull=.96), hand_=dict(a=.89, curl=.45)); H = s.h; at = s.at; Y = lambda y: y * H
    s.skins(base='#c69c7e', lips='#a3645a', hair='#14100f', makeup=.10, scalp=1, tris=(7000, 1600, 3000), head_dens=3.0); s.eyes('#33211a'); s.lashes(.0034); ages(s, .24, .3); tied_hair(s, [0, .112, -.106], bun=.036, n=300, loose=3, width=.016, seed=47); s.fig.meta = dict(hair='#1c1715')
    if only_face(s, out, res): return
    mei_clothes(s); s.finish(out, res=res)

def nora(out, res):
    s = Person('nora', 'f', 1.14, .92, (1.34, 1.34), head=dict(width=.90, scale=.0095, moves=FEM + [(205, -.16, .10, -.48, 2.4), (152, 0, -.45, 0, 2.2), (50, .05, .1, 0, 1.6), (105, 0, -.05, .10, 1.6)], gape=.10, lids=(.10, .03), eye=1.10, neck=.80, skull=.97), grow_head=1.03, hand_=dict(a=1.04, curl=.35, claw=.22, bony=1), palm=1.15, limbs_=dict(arm=.82, leg=.86), torso_=dict(bulk=.86, lean=1.0)); H = s.h; at = s.at; Y = lambda y: y * H
    s.skins(base='#b8aea2', dead=.55, lips='#7c5f5c', hair='#4a433c', scalp=.95, veins=.8, tris=(7000, 2200, 5200), head_dens=3.0, nails='#8d8074', seed=53); s.eyes(dead=1); eye0 = s._eye; s._eye = lambda q: (lambda e: dict(e, col=mix(e['col'], hexc('#d3dad8') * (.55 + .45 * q['ao'])[:, None], .62)))(eye0(q)); ages(s, .8, .6); fall_hair(s, 640, .50, 53); s.fig.meta = dict(hair='#574f46')
    if only_face(s, out, res): return
    nora_clothes(s); s.finish(out, res=res)

FISH = dict(hips=(None, [0, .33, 0]), spine=('hips', [0, .33, .42]), chest=('spine', [0, .33, .82]), head=('chest', [0, .34, 1.22]), jaw=('head', [0, .20, 1.44]), barb=('head', [0, .215, 1.66]), tl1=('hips', [0, .33, -.42]), tl2=('tl1', [0, .335, -.84]), tl3=('tl2', [0, .345, -1.24]), tl4=('tl3', [0, .37, -1.60]), finL=('chest', [.215, .17, 1.00]), finR=('chest', [-.215, .17, 1.00]), pelL=('tl1', [.10, .14, -.62]), pelR=('tl1', [-.10, .14, -.62]))
def sturgeon(out, res):
    """Gustav, four metres twenty: five rows of bone along him, a long flat snout, four whiskers and a mouth that comes out like a sleeve."""
    B = {k: (a, P(b, float)) for k, (a, b) in FISH.items()}; fd = Field([-.44, -.06, -1.80], [.44, .82, 2.02], .0085)
    T = lambda z: (z + 1.75) / 3.30; secs = [(-1.75, .030, .040, .045), (-1.55, .042, .055, .060), (-1.25, .068, .078, .092), (-.90, .118, .125, .150), (-.45, .185, .185, .225), (.0, .235, .225, .272), (.45, .255, .240, .285), (.85, .250, .230, .268), (1.12, .232, .205, .232), (1.32, .200, .165, .180), (1.55, .130, .098, .110)]
    fd.loft([0, .33, -1.75], [0, .33, 1.55], [(T(z), w, d, u, 2.15) for z, w, d, u in secs], k=.02, side=[1, 0, 0])
    fd.loft([0, .325, 1.40], [0, .372, 1.98], [(0, .160, .110, .125, 2.4), (.35, .112, .066, .080, 2.6), (.7, .074, .034, .046, 2.6), (.92, .050, .022, .028, 2.4), (1, .022, .012, .014, 2.2)], k=.06, side=[1, 0, 0])
    prof = lambda z, i: np.interp(z, [q[0] for q in secs], [q[i] for q in secs]); r = np.random.default_rng(3); plates = []
    def plate(c, n, l, w, h, lean=.35):                                                          # one bony shield: a low roof with a hook that points at the tail
        t = unit(P([0, 0, -1.]) - n * (P([0, 0, -1.]) @ n)); b = np.cross(n, t); R = np.stack([b, n, t]); fd.ell(c - n * .004, [w, h * .55, l], k=.006, rot=R); fd.cap(c + t * -l * .5, c + t * l * .55 + n * h, w * .22, w * .10, k=.012); plates.append((c, w, l))
    for i in range(14): z = 1.08 - i * .178; u = prof(z, 3); plate(P([0, .33 + u, z]), P([0, 1, 0]), .078 * (1 - i * .022), .066 * (1 - i * .035), .052 * (1 - i * .02))
    for m in (1, -1):
        for i in range(30): z = 1.10 - i * .092; w = prof(z, 1); plate(P([m * w * .995, .345 + .010 * np.sin(i), z]), P([m, .12, 0]), .040, .046 * (1 - i * .016), .022)
        for i in range(11): z = .92 - i * .150; w, d = prof(z, 1), prof(z, 2); plate(P([m * w * .72, .33 - d * .74, z]), unit(P([m * .72, -.72, 0])), .056, .042, .026)
        # head: cheek, gill cover with its raised edge, brow
        fd.ell([m * .115, .400, 1.42], [.070, .055, .150], k=.03); fd.ell([m * .185, .315, 1.225], [.050, .115, .120], k=.02)
        e = curve([[m * .110, .515, 1.150], [m * .200, .440, 1.110], [m * .236, .330, 1.100], [m * .205, .215, 1.140], [m * .110, .140, 1.230]], 20)
        for a, b in zip(e, e[1:]): fd.cap(a, b, .015, .015, k=.012); fd.cap(a + [0, 0, -.026], b + [0, 0, -.026], .012, .012, k=.008, sub=True)
        ey = P([m * .1285, .398, 1.560]); fd.ell(ey, [.030, .026, .030], k=.012); fd.ell(ey + [m * .014, 0, .004], [.020, .0165, .019], k=.004, sub=True); fd.ell([m * .085, .392, 1.655], [.014, .011, .019], k=.006, sub=True); fd.ell([m * .078, .384, 1.695], [.010, .009, .012], k=.004, sub=True)
    for z, w in ((1.20, .080), (1.36, .062), (1.50, .045)): fd.ell([0, .33 + np.interp(z, [1.12, 1.32, 1.55], [.232, .185, .118]), z], [w, .020, .085], k=.012)
    fd.ell([0, .205, 1.485], [.074, .052, .092], k=.010, sub=True)                              # the hollow the mouth lies in
    s = Person.__new__(Person); s.name, s.h, s.w, s.g, s.B, s.fd, s.sex = 'sturgeon', 1, 1, 1, B, fd, 'm'; chain = [('head', 1.22), ('chest', .82), ('spine', .42), ('hips', -.42), ('tl1', -.84), ('tl2', -1.24), ('tl3', -1.60)]
    class Fig(Figure):
        def weight_fields(q): pass
        def weights(q, p, spread=None):
            N = list(q.B); M = np.zeros((len(p), len(N)), f32); z = p[:, 2]; left = np.ones(len(p))
            for k, z0 in chain: a = ss(z0 - .16, z0 + .16, z); M[:, N.index(k)] = left * a; left = left * (1 - a)
            M[:, N.index('tl4')] = left; return M
    s.fig = Fig('sturgeon', B, None); s.covers = []; W0 = [(P([.215, .46, .55]), .13, .9), (P([-.23, .28, -.10]), .12, .8), (P([.12, .50, -.62]), .085, 1.0), (P([-.15, .47, 1.28]), .06, .9), (P([.20, .20, 1.02]), .07, .8)]
    L = [((.17, .50, .62), .085), ((-.20, .42, -.02), .080), ((-.12, .52, 1.10), .060), ((.21, .30, .95), .060)]; disp, wrap = lumps(L); v, f = fd.mesh(); v = smooth(v, f, 1); n = normals(v, f); v = v + disp(v, n) - n * (pt.wound_mask(v, W0) * .014)[:, None]
    PC = P([c for c, w, l in plates]); PR = P([[w * 1.05, w * 1.05, l * 1.05] for c, w, l in plates]); tr = cKDTree(PC)
    def hide(q, fin=0):
        p, ao, N = q['P'], q['ao'], q['N']; n = len(p); a, b, c = pt.N1(p, 7, 3), pt.N2(p, 38, 3), pt.N3(p, 420, 1); up = np.clip((p[:, 1] - .33) / .27 + (a - .5) * .5, -1, 1); col = mix(np.tile(hexc('#8d8774'), (n, 1)), hexc('#3a3c33'), ss(-.15, .55, up)); col = mix(col, hexc('#c0b69e'), ss(-.30, -.75, up)); col = mix(col, hexc('#26281f'), ss(.55, .75, pt.N3(p, 16, 3)) * ss(-.2, .5, up) * .6); h = (c - .5) * .0010 + ss(.72, .84, pt.N2(p, 75, 1)) * .0016; ro = np.full(n, .34) + .14 * (b - .5)
        d, i = tr.query(p, k=3); m = np.max([ss(1.12, .92, np.linalg.norm((p - PC[i[:, k]]) / PR[i[:, k]], axis=1)) for k in range(3)], 0) * (1 - fin); bone = mix(np.tile(hexc('#9b917a'), (n, 1)) * (.72 + .55 * pt.N2(p * [1, 1, .35], 120, 2))[:, None], hexc('#4a4332'), ss(.55, .8, a) * .6); col = mix(col, bone, m * .85); col = mix(col, hexc('#191a14'), 4 * m * (1 - m) * .55); ro = ro + (.42 - ro) * m; h = h * (1 - m) + m * (pt.N3(p * [1, 1, .3], 190, 2) - .5) * .0022
        hd = ss(1.12, 1.24, p[:, 2]) * (1 - fin); ray = ss(.10, .02, np.abs((pt.N1(p, 14, 2) * 5) % 1 - .5)); col = mix(col, hexc('#5f5a49') * (.7 + .6 * b)[:, None], hd * .45 * ss(-.4, .3, up)); h += hd * ray * .0016; col = mix(col, hexc('#2a1512'), ss(.62, .72, pt.N1(p + 5, 9, 3)) * .45); return col, ro, h, ao
    def skin_(q): col, ro, h, ao = hide(q); p = q['P']; col, ro, h = pt.flesh(p, col, ro, h, pt.wound_mask(p, W0)); near = pt.wound_mask(p, [(c, r_ * 1.5, k) for c, r_, k in W0], 26); col = mix(col, hexc('#4d1210'), near * (1 - pt.wound_mask(p, W0)) * .5); return dict(col=col * (.45 + .55 * ss(0, .8, ao))[:, None], rough=np.clip(ro, .18, 1), h=h)
    s.fig.add('sturgeon', v, f, 15000, wrap(skin_, '#7a5a4a', '#3a1512'), dens=1.0)
    def fin(name, root, tip, base, ends, thick, bone, tris=420, bow=0, fold=(0, 0, 0)):
        """A fin between two edges: base (two points on the body) and ends (points of its outer edge)."""
        root0, root1 = P(base[0], float), P(base[1], float); E = curve(ends, 24); lo = np.minimum.reduce([root0, root1, E.min(0)]) - .05; hi = np.maximum.reduce([root0, root1, E.max(0)]) + .05; b_ = np.linspace(0, 1, 24)[:, None]; R_ = root0 + (root1 - root0) * b_
        def dr(fd_, bf):
            for a, c in zip(R_, E):
                m = (a + c) / 2 + P(fold, float); fd_.cap(a, m, thick, thick * .55, k=.010); fd_.cap(m, c, thick * .55, thick * .22, k=.006)
        def pf(q):
            col, ro, h, ao = hide(q, 1); p = q['P']; best = np.full(len(p), 9.0); t = np.zeros(len(p))
            for a, c in zip(R_, E): d = c - a; k = np.clip((p - a) @ d / (d @ d), 0, 1); q_ = np.linalg.norm(p - a - k[:, None] * d, axis=1); w = q_ < best; best[w] = q_[w]; t[w] = k[w]
            gap = np.linalg.norm(E[1:] - E[:-1], axis=1).mean() * .5; ray = ss(.75, .1, best / np.maximum(gap * (.35 + .65 * t), 1e-4)); col = mix(col * .85, hexc('#8f8168'), ray * .38); col = mix(col, hexc('#3a1f1a'), ss(.55, 1, t + (pt.N1(p, 24, 2) - .5) * .5) * .65); return dict(col=col * (.5 + .5 * ao)[:, None], rough=np.clip(ro, .2, 1), h=ray * .0016)
        s.gear(name, dr, pf, tris, .0068, lo=lo, hi=hi, dens=1.0)
        if bone:
            i0 = (root0 + root1) / 2; d0 = unit(E.mean(0) - i0)
            def fix(v, M, N): t = ss(-.01, .07, (v - i0) @ d0); M *= (1 - t[:, None]); M[:, N.index(bone)] += t
            s.fig.parts[-1]['wfix'] = fix
    for m, k in ((1, 'L'), (-1, 'R')):
        fin('pec' + k, None, None, ([m * .200, .185, 1.09], [m * .190, .155, .90]), [[m * .36, .125, 1.10], [m * .56, .070, .98], [m * .60, .055, .84], [m * .50, .070, .72], [m * .34, .100, .72], [m * .22, .125, .80]], .017, 'fin' + k, 560)
        fin('pelv' + k, None, None, ([m * .085, .165, -.56], [m * .070, .185, -.72]), [[m * .17, .070, -.60], [m * .27, .025, -.74], [m * .25, .020, -.86], [m * .14, .080, -.86]], .012, 'pel' + k, 260)
    fin('dors', None, None, ([0, .475, -.98], [0, .425, -1.26]), [[0, .62, -1.06], [0, .735, -1.20], [0, .715, -1.33], [0, .60, -1.34], [0, .485, -1.36]], .014, None, 420)
    fin('anal', None, None, ([0, .225, -1.06], [0, .255, -1.24]), [[0, .125, -1.14], [0, .055, -1.27], [0, .070, -1.35], [0, .170, -1.34]], .012, None, 260)
    fin('caud', None, None, ([0, .385, -1.56], [0, .285, -1.62]), [[0, .56, -1.86], [0, .79, -2.16], [0, .84, -2.24], [0, .70, -2.12], [0, .53, -1.94], [0, .38, -1.84], [0, .22, -1.88], [0, .06, -1.94], [0, .03, -1.92], [0, .14, -1.74]], .024, None, 700)
    def whisk(fd_, bf):
        for i, x in enumerate((-.055, -.019, .019, .055)): c = curve([[x, .312, 1.725], [x * 1.25, .255, 1.732], [x * 1.45, .185, 1.712 - .01 * (i % 2)], [x * 1.55, .118, 1.675]], 9); [fd_.cap(c[j], c[j + 1], .0085 - j * .0008, .0085 - (j + 1) * .0008, k=.004) for j in range(8)]
    s.gear('whiskers', whisk, pt.skin(base='#a08a76', dead=.6, seed=5), 420, .0035, lo=[-.12, .09, 1.62], hi=[.12, .34, 1.78]); s.fig.parts[-1]['wfix'] = lambda v, M, N: (M.fill(0), M.__setitem__((slice(None), N.index('barb')), ss(.31, .25, v[:, 1])), M.__setitem__((slice(None), N.index('head')), 1 - ss(.31, .25, v[:, 1])))
    def mouth(fd_, bf):
        a, b = P([0, .235, 1.470]), P([0, .118, 1.525]); fd_.cap(a, b, .066, .072, k=.01, sq=(1.10, .82))
        for i in range(30): t = i / 30 * 2 * np.pi; q = b + P([np.sin(t) * .073, .004 * np.cos(3 * t), np.cos(t) * .054]); fd_.ell(q, [.019, .017, .019], k=.012)
        fd_.cap(a + [0, .02, 0], b + [0, -.09, .035], .044, .058, k=.006, sub=True, sq=(1.12, .78))
        for i in range(17): t = i / 17 * 2 * np.pi + .1; q = b + P([np.sin(t) * .056, .010, np.cos(t) * .040]); fd_.cap(q, q + P([-np.sin(t) * .016, -.030 - .008 * (i % 2), -np.cos(t) * .012]), .0060, .0012, k=.002)
    def mp(q): z = muscle(6)(q); p = q['P'] - P([0, .118, 1.525]); r_ = np.hypot(p[:, 0] / 1.35, p[:, 2]); lip = ss(-.028, -.004, -np.abs(r_ - .054)); c = mix(z['col'], hexc('#a8786a') * (.7 + .5 * pt.N2(q['P'], 90, 2))[:, None], lip * .7); c = mix(c, hexc('#14060a'), ss(.036, .020, r_) * ss(-.01, .02, p[:, 1]) * .9); t = ss(.038, .044, r_) * ss(.056, .050, r_) * ss(-.004, -.010, p[:, 1]); return dict(col=mix(c, hexc('#b3a67e'), t * .8), rough=np.full(len(r_), .24), h=z['h'])
    s.gear('mouth', mouth, mp, 1500, .0036, lo=[-.13, .03, 1.36], hi=[.13, .32, 1.64], bone='jaw', dens=1.5)
    for m in (1, -1):
        c = P([m * .1330, .398, 1.5615]); u, w = np.meshgrid(np.linspace(0, np.pi, 10), np.linspace(0, 2 * np.pi, 15)[:-1]); q = np.stack([np.sin(u) * np.cos(w), np.sin(u) * np.sin(w), np.cos(u)], -1).reshape(-1, 3) * .0190 + c; i = np.arange(14)[:, None] * 10 + np.arange(9); j = (np.arange(14)[:, None] + 1) % 14 * 10 + np.arange(9); t = np.concatenate([np.stack([i, i + 1, j + 1], -1).reshape(-1, 3), np.stack([i, j + 1, j], -1).reshape(-1, 3)]); t = t if (normals(q, t) * unit(q - c)).sum(1).mean() > 0 else t[:, ::-1]
        s.fig.add('eye', q, t, 9999, (lambda c, m: lambda q: (lambda d: dict(col=mix(mix(np.tile(hexc('#a59b6a'), (len(d), 1)), hexc('#6b6650'), ss(.007, .011, d)), hexc('#0b0b08'), ss(.0058, .0046, d)), rough=np.full(len(d), .10), h=np.zeros(len(d))))(np.linalg.norm(q['P'] - c - P([m, .02, .10]) * .0189, axis=1)))(c, m), dens=2.5, bone='head')
    s.fig.meta = dict(eyes=[[m * .133, .058, .3415] for m in (1, -1)], eye=.019); s.fig.finish(out, res=res)

if __name__ == '__main__':
    k, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); globals()[k](out, int(sys.argv[3]) if len(sys.argv) > 3 else 1024)
