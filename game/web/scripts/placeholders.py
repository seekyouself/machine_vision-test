"""Flat grey pictures with true depth for every camera whose final picture is not there yet.

Usage, from web/:  python3 scripts/placeholders.py [camera ...]     (numpy, PIL and node needed)
Camera poses come from the room specification, walls and floor from the game's own data. A picture written here
is marked in its .json; finals carry no mark and are left alone. Cameras named on the command line are always redone,
`all` redoes every placeholder.
"""
import json, math, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

W, H, NEAR, FAR = 640, 360, 0.5, 60.0
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(HERE, 'assets')
spec = open(os.path.join(HERE, '..', 'design', '房间规格.md'), encoding='utf8').read()
num = r'\(([-\d., ]+)\)'
POSE = {m[1]: ([float(v) for v in m[2].split(',')], [float(v) for v in m[3].split(',')], float(m[4])) for m in re.finditer(r'\| `(\w+)`(?:（[^|]*）)? \| `' + num + ', ' + num + r', ([\d.]+)` \|', spec)}
# rooms that came with the map revision, until their own specification has a camera table
POSE.setdefault('under1', ([-7.2, .75, .9], [1.5, 1.1, -.5], 24)); POSE.setdefault('under2', ([3.6, 1.9, 4.9], [5.2, .7, -1.2], 20))
POSE.setdefault('underpass1', ([3.2, 1.2, 12.0], [-.8, 3.0, -6.0], 24)); POSE.setdefault('underpass2', ([-3.6, 5.6, -13.2], [1.2, .9, -1.0], 24))
ROOMS = json.loads(subprocess.run(['node', 'scripts/roomdump.mjs'], cwd=HERE, capture_output=True, check=True).stdout)


def trace(room, pos, look, mm, clear=.15):
    p, t = np.array(pos), np.array(look)
    f = t - p; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f)
    tx = 18 / mm; ty = tx * H / W
    x, y = np.meshgrid((np.arange(W) + .5) / W * 2 - 1, 1 - (np.arange(H) + .5) / H * 2)
    d = f + x[..., None] * tx * r + y[..., None] * ty * u          # view depth along d is 1 per unit
    best = np.full((H, W), FAR); shade = np.full((H, W), 0.06)
    x0, z0, x1, z1 = room['bounds']; h = np.array(room['h']).reshape(room['m'], room['n'])

    def floor(px, pz):
        i = np.clip(((px - x0) / .1).round().astype(int), 0, room['n'] - 1); j = np.clip(((pz - z0) / .1).round().astype(int), 0, room['m'] - 1)
        return h[j, i]
    # floor: walk along the ray until it is below the ground, then halve the last step
    lo = np.full((H, W), 0.2); hit = np.zeros((H, W), bool); hi = lo.copy(); s = 0.2
    while s < FAR:
        n = s * 1.02 + 0.03; q = p + d * n; below = ~hit & (q[..., 1] < floor(q[..., 0], q[..., 2]))
        lo[below] = s; hi[below] = n; hit |= below; s = n
    for _ in range(9):
        mid = (lo + hi) / 2; q = p + d * mid[..., None]; b = q[..., 1] < floor(q[..., 0], q[..., 2]); hi = np.where(b, mid, hi); lo = np.where(b, lo, mid)
    q = p + d * hi[..., None]; grid = (np.abs(q[..., 0] % 1 - .5) > .485) | (np.abs(q[..., 2] % 1 - .5) > .485)
    best = np.where(hit, hi, best); shade = np.where(hit, np.where(grid, .30, .24), shade)
    walls = [((x0 + x1) / 2, z0 - .05, x1 - x0, .1, 4), ((x0 + x1) / 2, z1 + .05, x1 - x0, .1, 4), (x0 - .05, (z0 + z1) / 2, .1, z1 - z0, 4), (x1 + .05, (z0 + z1) / 2, .1, z1 - z0, 4)]
    # a camera that stands behind a wall looks through it: nothing counts until the ray is inside the room
    a0 = np.full((H, W), -1e9); b0 = np.full((H, W), 1e9)
    for i, l, g in ((0, x0, x1), (2, z0, z1)):
        with np.errstate(divide='ignore', invalid='ignore'): e0, e1 = (l - p[i]) / d[..., i], (g - p[i]) / d[..., i]
        a0 = np.maximum(a0, np.minimum(e0, e1)); b0 = np.minimum(b0, np.maximum(e0, e1))
    inside = np.where((a0 > 0) & (a0 < b0), np.maximum(a0 + .4, clear), clear)
    for k, c in enumerate(room['solids'] + walls):
        cx, cz, w, dd = c[:4]; top = c[4] if len(c) > 4 else 3; a = c[5] if len(c) > 5 else 0
        ca, sa = math.cos(a), math.sin(a); base = float(floor(np.array(cx), np.array(cz)))
        ox, oz = p[0] - cx, p[2] - cz; o = (ca * ox - sa * oz, p[1], sa * ox + ca * oz); v = (ca * d[..., 0] - sa * d[..., 2], d[..., 1], sa * d[..., 0] + ca * d[..., 2])
        t0 = np.full((H, W), -1e9); t1 = np.full((H, W), 1e9); ax = np.zeros((H, W), int)
        for i, (l, g) in enumerate(((-w / 2, w / 2), (min(0, base), base + top), (-dd / 2, dd / 2))):
            with np.errstate(divide='ignore', invalid='ignore'):
                e0, e1 = (l - o[i]) / v[i], (g - o[i]) / v[i]
            n, x_ = np.minimum(e0, e1), np.maximum(e0, e1); ax = np.where(n > t0, i, ax); t0 = np.maximum(t0, n); t1 = np.minimum(t1, x_)
        ok = (t0 < t1) & (t0 > inside) & (t0 < best); best = np.where(ok, t0, best); shade = np.where(ok, np.choose(ax, [.42, .56, .34]) * (.9 + .1 * (k % 3)), shade)
    m = [[r[0], u[0], -f[0], p[0]], [-r[2], -u[2], f[2], -p[2]], [r[1], u[1], -f[1], p[1]], [0, 0, 0, 1]]
    return best, shade * np.clip(1.25 - best / 34, .25, 1.1), m, 2 * math.degrees(math.atan(tx))


made = []
for name, room in ROOMS.items():
    for cam in dict.fromkeys(room['cams']):
        js = os.path.join(A, cam + '.json'); old = os.path.exists(js) and os.path.exists(os.path.join(A, cam + '_depth.webp'))
        if old and cam not in sys.argv[1:] and not ('all' in sys.argv and json.load(open(js)).get('placeholder')): continue
        if cam not in POSE: print('no pose in the specification:', cam); continue
        for clear in (.15, 1, 2, 3.2):          # rough walls may stand closer to the lens than the real ones
            z, s, m, fov = trace(room, *POSE[cam], clear)
            if np.mean(z < clear + 1.6) < .45: break
        v = np.clip(NEAR / z * 65535, 0, 65535).astype(np.uint16)
        Image.fromarray(np.dstack([v >> 8, v & 255, np.zeros_like(v)]).astype(np.uint8)).save(os.path.join(A, cam + '_depth.webp'), lossless=True)
        im = Image.fromarray((np.clip(s, 0, 1)[..., None] * [255, 252, 244]).astype(np.uint8)).resize((1280, 720), Image.BILINEAR); ImageDraw.Draw(im).text((24, 20), cam, fill=(150, 140, 110)); im.save(os.path.join(A, cam + '.webp'), quality=70)
        json.dump({'matrix': m, 'fovX': fov, 'size': [1280, 720], 'near': NEAR, 'placeholder': True}, open(js, 'w')); made.append(cam)
print(len(made), 'placeholders:', *made)
