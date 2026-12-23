"""The loading doors: each style swings open in the dark as a pre-rendered strip.

    python door_anim.py <asset_dir> <out_dir> [wood metal glass double lab stairs] [--samples 12]

Writes door_{style}.webp, a 5 x 4 grid of 640x360 frames.
"""
import argparse
import math
from pathlib import Path

import bpy
from mathutils import Matrix, Vector
from PIL import Image

import interiors
import kit
import sets
from interiors import MATS, RX, RZ, T, box, lamp
from kit import add

W, H, COLS, ROWS = 640, 360, 5, 4
SIZE = {"wood": (1.0, 2.1), "metal": (1.0, 2.1), "glass": (1.6, 2.3), "double": (2.0, 2.6), "lab": (1.7, 2.4), "stairs": None}
ease = lambda t: t * t * (3 - 2 * t)


def stairs():
    """A flight of worn steps between two walls; the camera climbs it."""
    sets.materials()
    n, rise, run, w = 15, .17, .28, 1.7
    for i in range(n):
        box(Matrix(), (-w / 2, i * run, i * rise - .4), (w / 2, (i + 1) * run + .02, (i + 1) * rise), MATS["concgrey"], .008), box(Matrix(), (-w / 2, i * run - .004, (i + 1) * rise - .035), (w / 2, i * run + .035, (i + 1) * rise + .004), MATS["ironplate"], .003)
    box(Matrix(), (-3, -5, -.1), (3, .02, 0), MATS["concfloor"]), box(Matrix(), (-w / 2, n * run, n * rise - .3), (w / 2, n * run + 2.4, n * rise), MATS["concfloor"])
    for s in (-1, 1):
        interiors.wall(T((s * w / 2, 1.5, 0)) @ RZ(-90 * s), 12, 6.5, "concwall", [], dado=False, crown=False, base="panelwood")
        interiors.tube([Vector((s * (w / 2 - .09), -.1, .95)), Vector((s * (w / 2 - .09), n * run, n * rise + .95)), Vector((s * (w / 2 - .09), n * run + 1.6, n * rise + .95))], .024, MATS["rustpaint"])
    interiors.wall(T((0, n * run + 2.4, 0)), 3, 6.5, "concwall", [], dado=False, crown=False, base="panelwood")


def lab():
    """The Greenway doors: a sealed lock whose two leaves part without a sound."""
    import labkit as L
    sets.materials(), L.materials()
    w, h = SIZE["lab"]
    F, old = T((-3, 0, 0)), set(bpy.context.scene.objects)
    L.portal(F, 3 - w / 2, w, h, "doorshut", "GREENWAY")
    bpy.context.view_layer.update()
    leaves = []
    for s in (-1, 1):
        e = bpy.data.objects.new("slide", None)
        bpy.context.scene.collection.objects.link(e)
        leaves.append((s, e))
    for o in [o for o in bpy.context.scene.objects if o not in old and o.type == "MESH"]:
        p = [o.matrix_world @ Vector(c) for c in o.bound_box]
        lo, hi = [min(q[i] for q in p) for i in range(3)], [max(q[i] for q in p) for i in range(3)]
        if [m.material.name for m in o.material_slots][:1] == ["black"]:
            bpy.data.objects.remove(o)
        elif lo[1] > .03 and hi[1] < .14 and hi[2] <= h + .01 and lo[0] > -w / 2 - .01 and hi[0] < w / 2 + .01:
            o.parent = leaves[0 if lo[0] + hi[0] < 0 else 1][1]
    L.wall(F, 6, 3.4, [(3 - w / 2, w, h, "open", "GREENWAY")], lit=0)
    L.floor(-3, -6, 3, 6), L.path([(0, 6), (0, -6)], 1.1)
    for s in (-1, 1):
        L.wall(T((s * 2.5, 0 if s > 0 else -4.4, 0)) @ RZ(-90 * s), 4.4, 3.4, lit=0), L.wall(T((s * 1.5, 5 if s > 0 else .3, 0)) @ RZ(-90 * s), 4.7, 3.0, lit=0)
    lamp("AREA", (0, 3.0, 2.7), 60, L.TEAL, 1.6, aim=(0, 1.6, 0))
    return leaves


def build(style):
    if style == "stairs":
        return stairs() or []
    if style == "lab":
        return lab()
    w, h = SIZE[style]
    paper, base = {"wood": ("papergreen", "panelwood"), "metal": ("concwall", "panelwood"), "glass": ("paperred", "mahogany"), "double": ("paperred", "mahogany")}[style]
    old = set(bpy.context.scene.objects)
    interiors.wall(T((-3, 0, 0)), 6, 3.4, paper, [(3, w, h, style)], dado=style != "metal", crown=False, base=base)
    box(Matrix(), (-3, -6, -0.1), (3, 0.14, 0), MATS["concfloor" if style == "metal" else "hallfloor"])
    bpy.context.view_layer.update()
    leaves = []
    for s in (-1, 1) if style in ("glass", "double") else (-1,):
        e = bpy.data.objects.new("hinge", None)
        bpy.context.scene.collection.objects.link(e)
        e.location = (s * w / 2, 0.04, 0)
        leaves.append((s, e))
    bpy.context.view_layer.update()
    for o in [o for o in bpy.context.scene.objects if o not in old and o.type in ("MESH", "FONT", "CURVE")]:
        p = [o.matrix_world @ Vector(c) for c in o.bound_box]
        lo, hi = [min(q[i] for q in p) for i in range(3)], [max(q[i] for q in p) for i in range(3)]
        if lo[0] < -w / 2 - 0.02 or hi[0] > w / 2 + 0.02 or hi[2] > h + 0.02 or hi[2] < 0.03 or hi[0] - lo[0] > w + 0.01:
            continue
        if any(sl.material and sl.material.name.startswith("neonspill") for sl in o.material_slots):
            bpy.data.objects.remove(o)
            continue
        e = leaves[0][1] if len(leaves) == 1 or (lo[0] + hi[0]) < 0 else leaves[1][1]
        m = o.matrix_world.copy()
        o.parent = e
        o.matrix_parent_inverse = e.matrix_world.inverted()
        o.matrix_world = m
    return leaves


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("assets", type=Path), p.add_argument("out", type=Path), p.add_argument("styles", nargs="*", default=[])
    p.add_argument("--samples", type=int, default=12), p.add_argument("--only", type=int, nargs="*")
    a = p.parse_args()
    out = a.out.resolve()
    (out / "tmp").mkdir(parents=True, exist_ok=True)
    for style in a.styles or SIZE:
        MATS.clear(), interiors.LIB.clear()
        interiors.setup(a.assets, a.assets / "prints")
        leaves = build(style)
        interiors.configure((W, H), a.samples, 0)
        s = bpy.context.scene
        s.world.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
        if hasattr(s.render.image_settings, "media_type"):
            s.render.image_settings.media_type = "IMAGE"
        s.render.image_settings.file_format, s.render.image_settings.color_mode, s.render.image_settings.color_depth = "PNG", "RGB", "8"
        d = bpy.data.cameras.new("c")
        d.lens = 32
        s.camera = add("c", d, Matrix())
        lamp("SPOT", (0.9, -2.6, 3.0), 260 if style == "double" else 640, (1, 0.74, 0.46), 0.12, aim=(-0.05, 0, 1.0), angle=46, blend=0.7), lamp("AREA", (-2.6, -2.0, 1.8), 16, (0.45, 0.62, 1), 1.0, aim=(0, 0, 1.1))
        if style == "stairs":
            lamp("POINT", (0, 5.6, 4.3), 90, (1, .72, .42), .10), lamp("SPOT", (0, -2.6, 3.4), 90, (.5, .66, 1), .3, aim=(0, 1, .6), angle=60, blend=.8)
        n = COLS * ROWS
        sheet = Image.new("RGB", (W * COLS, H * ROWS))
        for i in range(n):
            if a.only and i not in a.only:
                continue
            t = i / (n - 1)
            swing = ease(max(0.0, (t - 0.16) / 0.84))
            for side, e in leaves:
                if style == "lab":
                    e.location = (side * .80 * ease(min(1, max(0, (t - .22) / .42))), 0, 0)
                    continue
                e.rotation_euler = (0, 0, math.radians(-side * 98 * swing))
            eye, aim = Vector((0.30 - 0.22 * swing, -3.05 + 2.55 * ease(max(0, (t - 0.3) / 0.7)), 1.30)), Vector((0.02, 1.0, 1.16))
            if style == "stairs":
                k = ease(t)
                eye = Vector((.03 * math.sin(t * 19), -2.1 + 4.6 * k, 1.42 + 2.72 * max(0, k - .30) / .70 * .93 + .022 * abs(math.sin(t * 19)))); aim = eye + Vector((0, 2.0, .52 - .55 * k))
            s.camera.matrix_world = T(eye) @ (aim - eye).to_track_quat("-Z", "Y").to_matrix().to_4x4()
            s.render.filepath = str(out / "tmp" / f"{style}.png")
            bpy.ops.render.render(write_still=True)
            sheet.paste(Image.open(s.render.filepath), (i % COLS * W, i // COLS * H))
        sheet.save(out / f"door_{style}.webp", quality=80, method=5)
