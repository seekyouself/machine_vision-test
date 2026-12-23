"""Measure rooms straight from their 3D sets: colliders for the web game and the places no camera can see.

    python cover.py <assets> <out.json> <room>[:x0,z0,x1,z1]... [--solids]

Prints a map per room (# solid, digit = number of cameras that show a player standing there, X = none) and, with --solids, adds the
solid parts as rectangles [x, z, w, d, h] to <out.json>. Heights are above the ground given by I.FLOOR_Y[room]; I.WALK[room] limits where a player can be."""
import json
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

import interiors as I
import render_rooms  # noqa: F401  (registers every room)

STEP, BODY, CLEAR = .1, .26, ("shaft", "glass", "dirtyglass", "smoke", "haze", "dust")


def cast(sc, dg, a, b):
    """First opaque thing between a and b."""
    d, left = (b - a).normalized(), (b - a).length
    for _ in range(12):
        hit, p, _n, i, o, _m = sc.ray_cast(dg, a, d, distance=left)
        if not hit:
            return None
        me = o.data
        m = me.materials[me.polygons[i].material_index] if hasattr(me, "polygons") and len(me.materials) and i < len(me.polygons) else None
        if m is None or not any(m.name.startswith(k) for k in CLEAR):
            return p
        left -= (p - a).length + .002
        a = p + d * .002
        if left <= 0:
            return None
    return None


def rectangles(g):
    """Cover the solid cells with few rectangles, kept apart by height so low things can be shot over."""
    out = []
    for lo, hi in ((.30, .70), (.70, 1.25), (1.25, 9)):
        m = (g > lo) & (g <= hi)
        while m.any():
            best = None
            for j, i in np.argwhere(m):
                if best and not m[j, i]:
                    continue
                w = 0
                run = m.shape[1] - i
                for h in range(1, m.shape[0] - j + 1):
                    r = m[j + h - 1, i:i + run]
                    run = int(np.argmin(r)) if not r.all() else len(r)
                    if not run:
                        break
                    w = run * h
                    if not best or w > best[0]:
                        best = (w, j, i, h, run)
            _, j, i, h, r = best
            if h * r >= 3:
                out.append([i, j, r, h, float(g[j:j + h, i:i + r].max())])
            m[j:j + h, i:i + r] = False
    return out


def main():
    a = [v for v in sys.argv[1:] if not v.startswith("--")]
    out, keep = Path(a[1]), {}
    for room in a[2:]:
        room, _, given = room.partition(":")
        box = []
        real = I.floor

        def floor(x0, z0, x1, z1, *r, **k):
            box.append((x0, z0, x1, z1))
            return real(x0, z0, x1, z1, *r, **k)
        for mod in list(sys.modules.values()):
            if getattr(mod, "floor", None) is real:
                mod.floor = floor
        I.build(room, a[0])
        for mod in list(sys.modules.values()):
            if getattr(mod, "floor", None) is floor:
                mod.floor = real
        x0, z0, x1, z1 = map(float, given.split(",")) if given else (min(r[0] for r in I.WALK[room]), min(r[1] for r in I.WALK[room]), max(r[2] for r in I.WALK[room]), max(r[3] for r in I.WALK[room])) if room in I.WALK else box[0]
        cams = [c for c in I.CAMERAS if c.rstrip("0123456789") == room]
        objs = [I.camera(c) for c in cams]
        sc = bpy.context.scene
        sc.render.resolution_x, sc.render.resolution_y = 1280, 720
        bpy.context.view_layer.update()
        dg = bpy.context.view_layer.depsgraph
        nx, nz = round((x1 - x0) / STEP), round((z1 - z0) / STEP)
        g, base = np.zeros((nz, nx)), np.zeros((nz, nx))
        fy, rects = I.FLOOR_Y.get(room, lambda x, z: 0.0), I.WALK.get(room)
        for j in range(nz):
            for i in range(nx):
                x, z = x0 + (i + .5) * STEP, z0 + (j + .5) * STEP
                y = base[j, i] = fy(x, z)
                if rects and not any(r[0] <= x <= r[2] and r[1] <= z <= r[3] for r in rects):
                    g[j, i] = 2.0
                    continue
                p = cast(sc, dg, Vector((x, -z, y + 1.78)), Vector((x, -z, y - .5)))
                q = cast(sc, dg, Vector((x, -z, y + .35)), Vector((x, -z, y + 1.75)))
                g[j, i] = max(p.z - y if p else 0, q.z - y if q else 0)
        solid = g > .30
        k = int(BODY / STEP)
        wide = solid.copy()
        for dj in range(-k, k + 1):
            for di in range(-k, k + 1):
                if dj * dj + di * di <= k * k + 1:
                    wide |= np.roll(np.roll(solid, dj, 0), di, 1)
        wide[:k + 1], wide[-k - 1:], wide[:, :k + 1], wide[:, -k - 1:] = True, True, True, True
        lab, best = np.zeros_like(wide, int), (0, 0)
        for s in map(tuple, np.argwhere(~wide)):
            if lab[s]:
                continue
            n, q = lab.max() + 1, [s]
            lab[s], c = n, 0
            while q:
                y, x = q.pop()
                c += 1
                for v in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= v[0] < nz and 0 <= v[1] < nx and not wide[v] and not lab[v]:
                        lab[v] = n
                        q.append(v)
            best = max(best, (c, n))
        walk = lab == best[1]
        seen = {}
        for name, o in zip(cams, objs):
            inv, eye = o.matrix_world.inverted(), o.matrix_world.translation
            tx = np.tan(o.data.angle_x / 2)
            ty = tx * 9 / 16
            v = np.zeros((nz, nx), int)
            for j, i in np.argwhere(walk[::2, ::2]) * 2:
                x, z = x0 + (i + .5) * STEP, z0 + (j + .5) * STEP
                for y in (.4, .8, 1.15, 1.5):
                    p = Vector((x, -z, base[j, i] + y))
                    c = inv @ p
                    if c.z < -.1 and abs(c.x) < -c.z * tx and abs(c.y) < -c.z * ty and cast(sc, dg, p, eye) is None:
                        v[j, i] += 1
            seen[name] = v
        cells = np.argwhere(walk[::2, ::2]) * 2
        top = sum((v >= 2).astype(int) for v in seen.values())
        blind = [c for c in cells if not top[tuple(c)]]
        print(f"\n== {room}: {len(cells) * .04:.1f} m2 walkable, blind {100 * len(blind) / max(1, len(cells)):.1f}%  " + "  ".join(f"{n} {100 * np.mean([v[tuple(c)] >= 2 for c in cells]):.0f}%" for n, v in seen.items()))
        for j in range(0, nz, 2):
            print("".join("#" if solid[j, i] else (str(top[j, i]) if top[j, i] else "X") if walk[j, i] else "." if lab[j, i] == 0 else "?" for i in range(0, nx, 2)))
        keep[room] = [[round(x0 + (i + w / 2) * STEP, 2), round(z0 + (j + h / 2) * STEP, 2), round(w * STEP, 2), round(h * STEP, 2), round(y, 2)] for i, j, w, h, y in rectangles(g)]
        print(room, "solids", len(keep[room]))
        if "--solids" in sys.argv:
            old = json.loads(out.read_text()) if out.exists() else {}
            old.update(keep)
            out.write_text(json.dumps(old))


main()
