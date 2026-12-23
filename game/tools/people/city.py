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
def carrier(s, y0, y1, th=.016, off=.013, wide=1.0, strap=.115, name='vest', paint=None, tris=3800, extra=None, side_=True, back=.03):
    """A light armoured vest over the shirt: front and back panel, shoulder straps, side straps, and what `extra` hangs on it."""
    Y = lambda y: y * s.h; W = s.w * wide
    def dr(fd, b):
        lo, hi = [-.26 * W, Y(y0) - .02, -.24], [.26 * W, Y(1.49), .26]
        def panel(X, Y_, Z):
            d = b(X, Y_, Z); sh = np.maximum(d - off - th, off - d); ax = np.abs(X); top = Y(y1) - .018 * np.cos(np.clip(ax / .08, 0, 1.5)) + (Z < 0) * back; reg = np.maximum(np.maximum(Y_ - top, Y(y0) - Y_), ax - W * np.interp(Y_ / s.h, [y0, 1.18, 1.27, 1.36], [.158, .165, .138, .108])); st = np.maximum(np.abs(ax - strap * W * .72) - .026 * W, Y(1.30) - Y_); return smax(sh, np.minimum(reg, st), .005)
        fd.add(panel, lo, hi, k=0)
        if side_:
            for y in (y0 + .055, y0 + .115): fd.add(lambda X, Y_, Z, y=y: np.maximum(np.maximum(np.abs(b(X, Y_, Z) - off - th * .8) - .003, np.abs(Y_ - Y(y)) - .016), np.maximum(.10 * W - np.abs(X), np.abs(X) - .195 * W)), [-.26 * W, Y(y) - .03, -.14], [.26 * W, Y(y) + .03, .18], k=.001)
        if extra: extra(fd, b, off + th)
    s.gear(name, dr, paint, tris, .0026, lo=[-.27 * W, Y(y0) - .04, -.27], hi=[.27 * W, Y(1.52), .30], dens=1.15)
def pouch(s, fd, x, y, w, h, d, off, flap=True, back=False):
    H = s.h; z = surf(s, x, y * H, off, back); q = -1 if back else 1; brick(fd, [x, y * H, z + q * d * .55], [w, h, d], min(.008, d * .5)); 
    if flap: brick(fd, [x, y * H + h * .60, z + q * d * 1.02], [w + .0018, h * .44, d * .75], .005); fd.cap([x, y * H + h * .30, z + q * d * 1.75], [x, y * H + h * .30, z + q * (d * 1.75 + .001)], .0045, .0045, k=.001)

def jason(out, res):
    s = Person('jason', h=1.035, w=1.13, hip=.96, torso_=dict(prof='man', bulk=1.05, trap=1.15), limbs_=dict(arm=1.13, leg=1.05, muscle=1.08), head=dict(width=1.02, scale=.0098, moves=BOY, lids=(-.05, .015), eye=1.03, neck=1.13), hand_=dict(a=1.07, curl=.45), palm=1.07); H = s.h; at = s.at; Y = lambda y: y * H
    s.skins(base='#b98e72', lips='#9a6254', hair='#2c1f16', scalp=1, stubble=.32, tris=(7000, 1700, 3000), head_dens=3.0); s.eyes('#5a4630')
    short_hair(s, 420, .026, .35, 41, lift=.0035, width=.010); s.fig.meta = dict(hair='#3a2a1e')
    if only_face(s, out, res): return
    name = word('KRONOS', .083, Y(1.372), .062, '#b4b8b8')
    def shirt(q, c): r, h = plac(q, c, '#1c1e20', h=H); r = patch(q['rest'], r, -.012, Y(1.33), .034, arm=1); return r, h
    s.garment('trousers', .011, s.keep_legs(1.04, .13), pt.cloth('#2a2c30', '#17181a', weave='canvas', dirt=.40, wear=.50, pattern=lambda q, c: seams(q, c, H)), 3200, pin=lambda v: np.maximum(ss(.965, 1.0, v[:, 1] / H), ss(.17, .14, v[:, 1]) * .8), grow=.065, bend=.4, frames=30)
    s.garment('shirt', .012, s.keep_top(.94, .012, front=.12, neck=.086), pt.cloth('#565b62', '#2c2f34', dirt=.35, wear=.35, pattern=shirt, gore_at=[(P([-.30, 1.02, .02]), .05)], bloods=.10), 4000, pin=lambda v: np.maximum(ss(.026, 0, s.neckring(v, .086, .02, .12)) * .9, ss(1.03, .985, v[:, 1] / H) * (~s.armlen(v)[1])), grow=.050)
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
    s.finish(out, res=res)

if __name__ == '__main__':
    k, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); globals()[k](out, int(sys.argv[3]) if len(sys.argv) > 3 else 1024)
