"""The loading doors: each style swings open in the dark as a pre-rendered strip.

    python door_anim.py <asset_dir> <out_dir> [wood metal glass] [--samples 12]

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
from interiors import MATS, RX, RZ, T, box, lamp
from kit import add

W, H, COLS, ROWS = 640, 360, 5, 4
SIZE = {"wood": (1.0, 2.1), "metal": (1.0, 2.1), "glass": (1.6, 2.3)}
ease = lambda t: t * t * (3 - 2 * t)


def build(style):
    w, h = SIZE[style]
    paper, base = {"wood": ("papergreen", "panelwood"), "metal": ("concwall", "panelwood"), "glass": ("paperred", "mahogany")}[style]
    old = set(bpy.context.scene.objects)
    interiors.wall(T((-3, 0, 0)), 6, 3.4, paper, [(3, w, h, style)], dado=style != "metal", crown=False, base=base)
    box(Matrix(), (-3, -6, -0.1), (3, 0.14, 0), MATS["concfloor" if style == "metal" else "hallfloor"])
    bpy.context.view_layer.update()
    leaves = []
    for s in (-1, 1) if style == "glass" else (-1,):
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
        lamp("SPOT", (0.9, -2.6, 3.0), 640, (1, 0.74, 0.46), 0.12, aim=(-0.05, 0, 1.0), angle=46, blend=0.7), lamp("AREA", (-2.6, -2.0, 1.8), 16, (0.45, 0.62, 1), 1.0, aim=(0, 0, 1.1))
        n = COLS * ROWS
        sheet = Image.new("RGB", (W * COLS, H * ROWS))
        for i in range(n):
            if a.only and i not in a.only:
                continue
            t = i / (n - 1)
            swing = ease(max(0.0, (t - 0.16) / 0.84))
            for side, e in leaves:
                e.rotation_euler = (0, 0, math.radians(-side * 98 * swing))
            eye, aim = Vector((0.30 - 0.22 * swing, -3.05 + 2.55 * ease(max(0, (t - 0.3) / 0.7)), 1.30)), Vector((0.02, 1.0, 1.16))
            s.camera.matrix_world = T(eye) @ (aim - eye).to_track_quat("-Z", "Y").to_matrix().to_4x4()
            s.render.filepath = str(out / "tmp" / f"{style}.png")
            bpy.ops.render.render(write_still=True)
            sheet.paste(Image.open(s.render.filepath), (i % COLS * W, i // COLS * H))
        sheet.save(out / f"door_{style}.webp", quality=80, method=5)
