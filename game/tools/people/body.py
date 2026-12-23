"""The body below the head: lofted torso and limbs with muscle and bone laid on top, separate high-resolution hands."""
import numpy as np
from geo import *

side = lambda a, s: a[0 if s in ('L', 1) else 1] if isinstance(a, (tuple, list)) else a             # a size given as (left, right) or once for both

def skeleton(h=1.0, w=1.0, reach=1.0, hip=1.0, palm=1.0):
    """Rest joints in game space. Names match the game's animation code."""
    p = lambda x, y, z: [x * w, y * h, z]; q = lambda x, y, z: [x * hip, y * h, z]
    B = dict(hips=(None, p(0, .95, 0)), spine=('hips', p(0, 1.08, 0)), chest=('spine', p(0, 1.25, -.01)), neck=('chest', p(0, 1.455, -.025)), head=('neck', p(0, 1.545, 0)), jaw=('head', p(0, 1.625, .0)))
    rc = reach
    for s, m in (('L', 1), ('R', -1)):
        reach = side(rc, s); g = side(palm, s); e = [(.178 + .078) * m * w, (1.415 - .275 * reach) * h, -.028]; a = [(.178 + .078 + .046 * reach) * m * w, (1.415 - .530 * reach) * h, .012]; d = unit(np.array(a) - e)
        B['clav' + s] = ('chest', p(.030 * m, 1.425, .025)); B['arm' + s] = ('clav' + s, p(.178 * m, 1.415, -.018)); B['fore' + s] = ('arm' + s, e); B['hand' + s] = ('fore' + s, a); B['fing' + s] = ('hand' + s, list(np.array(a) + d * .090 * g + [.004 * m, 0, .004])); B['tip' + s] = ('fing' + s, list(np.array(a) + d * .128 * g + [.003 * m, 0, .010])); B['thum' + s] = ('hand' + s, list(np.array(a) + d * .030 * g + [-.006 * m * g, 0, .030 * g]))
        B['thigh' + s] = ('hips', q(.092 * m, .915, 0)); B['shin' + s] = ('thigh' + s, q(.104 * m, .495, .006)); B['foot' + s] = ('shin' + s, q(.110 * m, .085, -.022)); B['toe' + s] = ('foot' + s, q(.120 * m, .022, .105))
    return {k: (a, np.array(b, float)) for k, (a, b) in B.items()}

MALE = [  # y, half width, front, back, power, shift z
    (.800, .150, .088, .100, 2.3, -.006), (.860, .166, .098, .122, 2.3, -.008), (.910, .172, .102, .126, 2.3, -.006), (.970, .164, .104, .106, 2.3, -.002), (1.030, .152, .106, .092, 2.3, .002), (1.090, .146, .106, .088, 2.3, .002), (1.150, .150, .108, .094, 2.3, .000),
    (1.210, .160, .112, .102, 2.3, -.002), (1.270, .168, .118, .108, 2.35, -.005), (1.320, .170, .118, .112, 2.4, -.008), (1.370, .162, .104, .110, 2.4, -.014), (1.410, .140, .082, .098, 2.3, -.020), (1.445, .100, .062, .078, 2.2, -.024), (1.480, .066, .056, .060, 2.1, -.024)]
FEMALE = [
    (.800, .152, .080, .096, 2.25, -.004), (.850, .172, .090, .124, 2.25, -.008), (.900, .177, .094, .130, 2.25, -.008), (.950, .170, .094, .112, 2.25, -.002), (1.000, .152, .092, .090, 2.25, .002), (1.060, .130, .088, .076, 2.25, .004), (1.110, .122, .086, .074, 2.25, .004), (1.160, .126, .088, .080, 2.3, .000),
    (1.210, .136, .092, .088, 2.3, -.003), (1.270, .144, .095, .094, 2.35, -.007), (1.320, .147, .094, .096, 2.4, -.010), (1.370, .142, .086, .094, 2.4, -.015), (1.410, .124, .070, .084, 2.3, -.020), (1.440, .088, .054, .068, 2.2, -.023), (1.470, .056, .048, .052, 2.1, -.023)]

MAN = [  # a trained man: narrow hips, chest wider than the waist
    (.800, .140, .090, .096, 2.3, -.004), (.860, .153, .097, .110, 2.3, -.006), (.910, .158, .100, .112, 2.3, -.004), (.970, .154, .102, .100, 2.3, -.001), (1.030, .148, .102, .092, 2.3, .002), (1.090, .147, .103, .090, 2.3, .002), (1.150, .154, .107, .096, 2.3, .000),
    (1.210, .168, .115, .106, 2.3, -.002), (1.270, .181, .123, .114, 2.35, -.005), (1.320, .186, .124, .118, 2.4, -.008), (1.370, .178, .110, .116, 2.4, -.014), (1.410, .152, .088, .104, 2.3, -.020), (1.445, .108, .066, .084, 2.2, -.024), (1.480, .070, .060, .064, 2.1, -.024)]

def torso(fd, B, sex='m', fat=0, bulk=1.0, lean=0, k=1.0, prof=None, trap=1.0):
    h = B['hips'][1][1] / .95; w = B['armL'][1][0] / .178; T = np.array(dict(man=MAN)[prof] if prof else MALE if sex == 'm' else FEMALE); y0, y1 = .800 * h, T[-1, 0] * h
    belly = lambda y: fat * np.exp(-((y - 1.04) / .16) ** 2); secs = [((y * h - y0) / (y1 - y0), (a * (.5 + .5 * w) * bulk + belly(y) * .52), f * bulk + belly(y) * 1.25, b * bulk + belly(y) * .45, n, 0, z) for y, a, f, b, n, z in T]
    fd.loft([0, y0, 0], [0, y1, 0], secs, k=.02, side=[1, 0, 0]); Y = lambda y: y * h; g = bulk
    for m in (1, -1):
        A = B['armL' if m > 0 else 'armR'][1]; hp = B['thighL' if m > 0 else 'thighR'][1]
        fd.cap([.045 * m, Y(1.475), -.045], [A[0] * .86, Y(1.440), -.030], .026 * g * trap, .030 * g * trap, k=.045)                                   # trapezius
        fd.cap([.018 * m, Y(1.420), .048 * g], [A[0] * .55, Y(1.446), .030], .0085, .0085, k=.030); fd.cap([A[0] * .55, Y(1.446), .030], [A[0] * .98, Y(1.448), -.014], .0100, .0140, k=.040)     # clavicle
        fd.ell([A[0] * .50, Y(1.33), -.095 * g], [.055, .075, .022], k=.03)                                                                       # shoulder blade
        if sex == 'm': fd.ell([.074 * m * g, Y(1.335), .082 * g], [.080 * g, .056, .036 * g], k=.030)                                             # chest muscle
        else: fd.ell([.066 * m, Y(1.262), .074], [.056, .058, .052], k=.040)
        fd.cap([.140 * m * g, Y(1.30), -.040], [.112 * m * g, Y(1.12), -.042], .038 * g, .022 * g, k=.05)                                         # flank
        fd.ell([.074 * m * g, Y(.885), -.078 + (.010 if prof else 0)], [.074 * g, .080, .060 * g], k=.045)                                                                # buttock
        if lean:
            for i in range(6): y = Y(1.30 - i * .030); fd.cap([.050 * m, y, .098 * g - i * .002], [.140 * m, y + .035, .030], .0055 * lean, .0055 * lean, k=.010)
            fd.ell([.095 * m, Y(.985), .062], [.020, .045, .024], k=.03)
        if g > 1.1:
            for i in range(3): fd.ell([.030 * m * g, Y(1.19 - i * .062), .100 * g], [.030 * g, .032, .018], k=.012)
    return h

def part_arms(fd, B, arm=1.0, gap=.021):
    """Wide torsos swallow the hanging arms: hollow the flank around each arm so the two stay separate skins."""
    for s, arm in (('L', side(arm, 'L')), ('R', side(arm, 'R'))):
        A, E, H = [B[k + s][1] for k in ('arm', 'fore', 'hand')]; u = unit(E - A); r = .046 * arm + gap
        fd.cap(A + u * .235, E, r, .043 * arm + gap, k=.030, sub=True); fd.cap(E, H, .043 * arm + gap, .030 * arm + gap, k=.030, sub=True); fd.cap(H, H + unit(H - E) * .12, .045 * arm ** .5 + gap, .040 + gap, k=.030, sub=True)

def limbs(fd, B, sex='m', arm=1.0, leg=1.0, muscle=1.0, only=None, claw=''):
    F = sex == 'f'; h = B['hips'][1][1] / .95
    for s, m in (('L', 1), ('R', -1)):
        J = {k: B[k + s][1] for k in ('arm', 'fore', 'hand', 'thigh', 'shin', 'foot', 'toe')}; big = 1.55 if s in claw else 1.0; a = side(arm, s) * (.88 if F else 1) * big; l = leg * (.98 if F else 1); u = muscle
        fd.ell(J['arm'] + [.010 * m, -.022, 0], [.052 * a, .074 * a, .056 * a], k=.045)
        fd.loft(J['arm'] + [0, .01, 0], J['fore'], [(0, .046 * a, .046 * a, .046 * a, 2.1), (.3, .046 * a, .048 * a, .047 * a, 2.1), (.6, .043 * a, .046 * a * u, .044 * a, 2.1), (.85, .037 * a, .036 * a, .037 * a, 2.1), (1.03, .036 * a, .032 * a, .036 * a, 2.1)], k=.022, side=[1, 0, 0])
        fd.loft(J['fore'] + (J['arm'] - J['fore']) * .06, J['hand'], [(0, .036 * a, .034 * a, .036 * a, 2.1), (.18, .043 * a, .042 * a, .040 * a, 2.1), (.35, .042 * a, .042 * a, .038 * a, 2.1), (.65, .032 * a, .034 * a, .031 * a, 2.15), (.90, .0225 * a, .029 * a, .028 * a, 2.3), (1.0, .0205 * a, .0285 * a, .0275 * a, 2.3)], k=.014, side=[1, 0, 0])
        if only == 'arm': continue
        T, K, A = J['thigh'], J['shin'], J['foot']
        fd.loft(T + [0, .02, 0], K, [(0, .050 * l, .058 * l, .060 * l, 2.1), (.14, .078 * l, .082 * l, .086 * l, 2.1), (.35, .075 * l, .080 * l, .080 * l, 2.1), (.65, .061 * l, .067 * l, .064 * l, 2.1), (.88, .051 * l, .052 * l, .053 * l, 2.1), (1.03, .049 * l, .046 * l, .052 * l, 2.1)], k=.035, side=[1, 0, 0])
        fd.ell(K + [0, .005, .036 * l], [.026 * l, .036, .018 * l], k=.026); fd.ell(T + (K - T) * .82 + [-.020 * m, 0, .034 * l], [.024 * l, .045, .024 * l], k=.02)
        fd.loft(K + [0, .03, 0], A, [(0, .044 * l, .040 * l, .046 * l, 2.1), (.15, .049 * l, .042 * l, .056 * l, 2.1), (.33, .053 * l, .040 * l, .064 * l, 2.1), (.55, .046 * l, .038 * l, .054 * l, 2.1), (.80, .034 * l, .032 * l, .036 * l, 2.1), (1.0, .031 * l, .030 * l, .036 * l, 2.1)], k=.028, side=[1, 0, 0])
        e = J['toe']; fd.ell(A + [0, -.035, -.022], [.032, .046, .036], k=.02); fd.cap(A + [0, -.010, .012], [e[0], .038 * h, e[2] - .035], .034, .024, k=.03, sq=(1.05, 1)); fd.ell([e[0], .024, e[2] - .010], [.046, .024, .040], k=.02)
        for i in range(5): x = e[0] + (i - 1.6) * .0155 * m; r = .0125 if i == 0 else .0095; fd.cap([x, .017, e[2] + .010], [x + .002 * m, .013, e[2] + .042 - i * .0065], r, r * .9, k=.006)

def hand(B, s, cell=.0010, a=1.0, curl=.35, claw=0, spread=1.0, bony=0):
    """Hand in model space, fingers slightly bent; palm faces the thigh, thumb to the front."""
    m = 1 if s == 'L' else -1; w = B['hand' + s][1]; e = B['fore' + s][1]; dn = unit(w - e); fr = unit(np.array([0, 0, 1.0]) - dn * dn[2]); inn = np.cross(dn, fr); inn = inn * (-m if inn[0] * m > 0 else m) if False else inn
    if inn[0] * m > 0: inn = -inn                                                                                # towards the thigh
    P = lambda d, f, i: w + (dn * d + fr * f + inn * i) * a; ext = 1 + claw * 1.6; r0 = .24 * a * (1 + claw); fd = Field(w - r0 * .62 + dn * .08 * a, w + r0 * .62 + dn * .08 * a * (1 + claw), cell); R = np.stack([-inn, -dn, fr])
    C = lambda p, q, ra, rb, k=.006: fd.cap(p, q, ra * a, rb * a, k=k * a)
    fd.loft(P(-.05, 0, 0), P(.012, 0, 0), [(0, .0232 * a, .0290 * a, .0285 * a, 2.2), (.8, .0200 * a, .0285 * a, .0275 * a, 2.3), (1, .0190 * a, .0290 * a, .0280 * a, 2.4)], k=.01, side=-inn)
    fd.ell(P(.048, .002, .000), np.array([.0140, .052, .0400]) * a, k=.012 * a, rot=R); fd.ell(P(.074, .003, -.001), np.array([.0118, .030, .0420]) * a, k=.012 * a, rot=R); fd.ell(P(.035, .021, .008), np.array([.0140, .034, .0170]) * a, k=.014 * a, rot=R); fd.ell(P(.045, -.024, .007), np.array([.0120, .034, .0130]) * a, k=.014 * a, rot=R)
    fing = []; L = [(.042, .025, .021), (.047, .029, .022), (.043, .027, .022), (.034, .020, .019)]
    for i in range(4):
        f = (.0290 - i * .0192) * spread + .0015; b = P(.086 - [.002, 0, .004, .012][i], f, -.002); ang = .10 + curl * .35; j = [b]; av = (.05 - i * .035) * spread
        for q, l in enumerate(L[i]): ang2 = ang; j.append(j[-1] + (dn * np.cos(ang2) + inn * np.sin(ang2) + fr * av) * l * a * ext); ang += curl * (1.0 if q == 0 else .75)
        r = [.0092, .0084, .0076, .0066][0:] ; q0 = [1, 1.03, .97, .86][i] * (1 - .18 * bony); C(P(.045, f * .7, -.004), b, .0075, .0088, .010)
        for q in range(3): C(j[q], j[q + 1], r[q] * q0, r[q + 1] * q0 * (.35 if claw and q == 2 else 1), .0035)
        for q in (0, 1): C(j[q] - inn * .0022 * a, j[q] - inn * .0022 * a + dn * .001, .0080 * q0 * (1 + .12 * bony) * (1 if q == 0 else .96), .0078 * q0, .005)
        fing.append(j)
    b = P(.022, .026, .008); t = [b, b + (dn * .034 + fr * .024 + inn * .006) * a, b + (dn * .064 + fr * .034 + inn * .012) * a * (1 + claw * .5), b + (dn * .090 + fr * .036 + inn * .018) * a * (1 + claw * .9)]
    C(t[0], t[1], .0135, .0105, .012); C(t[1], t[2], .0100, .0092, .004); C(t[2], t[3], .0092, .0072 * (.35 if claw else 1), .003); fing.append(t)
    fd.fing = fing; fd.frame = (w, dn, fr, inn); return fd
