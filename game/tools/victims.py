"""The dead in the pictures: the game's own sculpted figures (web/assets/people), posed and skinned here."""
import json
import math
import random
from pathlib import Path

import bpy
import numpy as np
from mathutils import Euler, Matrix

from kit import MATS, new_mat

PEOPLE = Path(__file__).resolve().parent.parent / "web" / "assets" / "people"
# victim: (figure, cloth tints to pick from)
CAST = {"man": ("shambler", ((1, 1, 1), (.55, .62, .85), (.85, .66, .50), (.60, .75, .62))), "woman": ("nurse", ((.62, .34, .30), (.36, .44, .62), (.60, .54, .40))), "cop": ("cop", ((1, 1, 1),)), "medic": ("nurse", ((.92, .95, .95), (.52, .74, .74))),
        "patient": ("patient", ((1, 1, 1), (.70, .85, .95))), "hazmat": ("worker", ((1.7, 1.25, .30),)), "worker": ("worker", ((1, 1, 1), (.75, .80, .95))), "subject": ("tyrant", ((1, 1, 1),))}
# joint: (x, y, z) in radians, applied y, x, z; "hip" moves the pelvis (metres on a 0.95 m leg)
POSES = {
    "sit": dict(hip=(0, -.80, 0), hips=(-.22, 0, .04), spine=(.14, 0, .05), chest=(.16, .05, .06), neck=(.35,), head=(.42, .25, .28), thighL=(-1.36, 0, .20), shinL=(.12,), footL=(.1, 0, .35), thighR=(-1.72, 0, -.12), shinR=(.95,), footR=(.1, 0, -.2), armL=(.18, 0, .34), foreL=(-.35,), armR=(-.30, 0, .02), foreR=(-1.05, .5, .3)),
    "prone": dict(hip=(0, -.83, 0), hips=(1.52, .1, 0), spine=(-.02, .05, 0), neck=(-.05,), head=(-.1, 1.05, 0), armL=(-2.75, 0, .35), foreL=(-.25,), armR=(.1, 0, -.45), foreR=(-.35,), thighL=(-.05, 0, .18), shinL=(.12,), footL=(.9,), thighR=(-.28, 0, -.30), shinR=(.75,), footR=(.9,)),
    "supine": dict(hip=(0, -.82, 0), hips=(-1.55, 0, 0), spine=(.03, .06, 0), head=(.05, .65, .15), armL=(.02, 0, 1.0), foreL=(-.4,), armR=(-.25, 0, -.25), foreR=(-1.25, .6, .6), thighL=(-.05, 0, .20), shinL=(.12,), thighR=(-.35, 0, -.22), shinR=(.75,), footL=(.45, 0, .3), footR=(.4, 0, -.3)),
    "curl": dict(hip=(0, -.80, 0), hips=(0, 0, 1.52), spine=(.42,), chest=(.35,), neck=(.3,), head=(.45,), thighL=(-1.75,), shinL=(1.9,), thighR=(-1.45,), shinR=(1.6,), footL=(.4,), footR=(.4,), armL=(-1.2, 0, -.2), foreL=(-1.7,), armR=(-1.35, 0, .1), foreR=(-1.4,)),
    "slump": dict(hip=(0, -.44, 0), hips=(.18,), spine=(.55,), chest=(.45, 0, .1), neck=(.35,), head=(.25, .7, .2), thighL=(-1.72, 0, .12), shinL=(1.5,), thighR=(-1.70, 0, -.10), shinR=(1.62,), armL=(-1.35, 0, .35), foreL=(-.7,), armR=(-.75, 0, -.10), foreR=(-.15,)),
    "float": dict(hip=(0, 0, 0), hips=(.06,), spine=(.18,), neck=(.35,), head=(.40, .15, .1), thighL=(-.42, 0, .06), shinL=(.75,), footL=(.7,), thighR=(-.18, 0, -.05), shinR=(.42,), footR=(.7,), armL=(-.30, 0, .12), foreL=(-.45,), armR=(-.18, 0, -.10), foreR=(-.35,)),
    "chair": dict(hip=(0, -.44, 0), hips=(-.10,), chest=(-.05, 0, .08), neck=(-.35,), head=(-.40, .3, .2), thighL=(-1.50, 0, .18), shinL=(1.25,), thighR=(-1.46, 0, -.14), shinR=(1.5,), armL=(.05, 0, .22), foreL=(-.15,), armR=(.05, 0, -.20), foreR=(-.2,)),
}
_FIG = {}


def figure(kind):
    """The packed figure: skeleton and its two meshes (body, hair)."""
    if kind in _FIG:
        return _FIG[kind]
    raw = (PEOPLE / f"{kind}.bin").read_bytes()
    hl = int(np.frombuffer(raw, "<u4", 1)[0])
    head, out = json.loads(raw[4:4 + hl]), []
    for m in head["meshes"]:
        n, o = m["n"], 4 + hl + m["at"]
        def take(kind_, count):
            nonlocal o
            a = np.frombuffer(raw, kind_, count, o)
            o += -(-a.nbytes // 4) * 4
            return a
        p, uv = take("<u2", n * 3).reshape(-1, 3), take("<u2", n * 2).reshape(-1, 2)
        take("i1", n * 3)
        si, sw = take("u1", n * 4).reshape(-1, 4), take("u1", n * 4).reshape(-1, 4)
        idx = take("<u2" if n < 65536 else "<u4", m["i"]).reshape(-1, 3)
        lo, hi = np.array(m["lo"]), np.array(m["hi"])
        out.append((lo + (hi - lo) * p / 65535, uv / 65535, si, sw / np.maximum(sw.sum(1, keepdims=True), 1), idx))
    _FIG[kind] = head, out
    return _FIG[kind]


def posed(kind, pose, seed=0):
    """Vertices of each mesh after the pose, Blender axes; small random slack so no two lie quite the same."""
    head, meshes = figure(kind)
    q, r = POSES[pose], random.Random(seed)
    at = {n: np.array(p) for n, _, p in head["bones"]}
    world = {}
    k = at["hips"][1] / .95
    for n, parent, p in head["bones"]:
        a = list(q.get(n, ())) + [0] * 3
        j = .10 if n[:3] in ("arm", "for", "hea", "nec", "han") else .04
        R = np.array(Euler([a[0] + (r.uniform(-j, j) if n in q else 0), a[1] + (r.uniform(-j, j) if n in q else 0), a[2]], "ZXY").to_matrix())     # three.js 'YXZ'
        M = np.eye(4)
        M[:3, :3] = R
        M[:3, 3] = at[n] - (at[parent] if parent else 0)
        if not parent:
            M[:3, 3] += np.array(q["hip"]) * k
        world[n] = world[parent] @ M if parent else M
    S = np.stack([world[n] @ np.vstack([np.hstack([np.eye(3), -at[n][:, None]]), [0, 0, 0, 1]]) for n, _, _ in head["bones"]])
    out = []
    for v, uv, si, sw, idx in meshes:
        h = np.hstack([v, np.ones((len(v), 1))])
        out.append(np.einsum("ij,ijkl,il->ik", sw, S[si], h)[:, :3])
    if pose not in ("slump", "chair", "float"):
        lo = np.percentile(out[0][:, 1], .15)
        for p in out:
            p[:, 1] = np.maximum(p[:, 1] - lo, .002)
    return [np.stack([p[:, 0], -p[:, 2], p[:, 1]], 1) for p in out]


def skin(kind, tint, i):
    """The figure's painted sheets, cloth recoloured, with old blood soaked into it."""
    name = f"corpse_{kind}{i}"
    if name in MATS:
        return MATS[name]
    m, n = new_mat(name)
    uv = n.new("ShaderNodeTexCoord").outputs["UV"]
    def sheet(k, colour=False):
        im = bpy.data.images.load(str(PEOPLE / f"{kind}_{k}.webp"), check_existing=True)
        if not colour:
            im.colorspace_settings.name = "Non-Color"
        return n.new("ShaderNodeTexImage", {"Vector": uv}, image=im).outputs[0]
    s = n.new("ShaderNodeSeparateColor", {0: sheet("s")}).outputs
    col = sheet("c", True)
    col = n.mix(s[2], col, n.mix(1.0, col, (*tint, 1), "MULTIPLY"))
    pos = n.new("ShaderNodeTexCoord").outputs["Object"]
    soak = n.math("MULTIPLY", n.ramp(n.noise(pos, 2.6, 6), .57, .66), .85)
    col = n.mix(1.0, n.mix(soak, col, (.040, .0035, .0025, 1)), (.80, .78, .74, 1), "MULTIPLY")
    nor = n.new("ShaderNodeNormalMap", {"Color": sheet("n"), "Strength": 1.0}).outputs[0]
    n.surface(n.new("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": n.new("ShaderNodeMix", {0: soak, 2: s[1], 3: .30}).outputs[0], "Normal": nor}))
    return m


def hair():
    if "corpse_hair" in MATS:
        return MATS["corpse_hair"]
    m, n = new_mat("corpse_hair")
    t = n.new("ShaderNodeTexImage", {"Vector": n.new("ShaderNodeTexCoord").outputs["UV"]}, image=bpy.data.images.load(str(PEOPLE / "hair.webp"), check_existing=True))
    body = n.new("ShaderNodeBsdfPrincipled", {"Base Color": n.mix(1.0, t.outputs[0], (.10, .07, .05, 1), "MULTIPLY"), "Roughness": .6})
    n.surface(n.new("ShaderNodeMixShader", {0: n.math("GREATER_THAN", t.outputs[1], .42), 1: n.new("ShaderNodeBsdfTransparent").outputs[0], 2: body.outputs[0]}))
    return m


def victim(key, matrix, seed=None):
    """key: pose_who, e.g. sit_cop. Returns the body object."""
    pose, who = key.split("_")
    seed = len(bpy.data.objects) if seed is None else seed
    kind, tints = CAST[who]
    i = seed % len(tints)
    first = None
    for (v, uv, _, _, idx), p, mat in zip(figure(kind)[1], posed(kind, pose, seed), (skin(kind, tints[i], f"{who}{i}"), hair())):
        me = bpy.data.meshes.new(key)
        me.from_pydata(p.tolist(), [], idx.tolist())
        layer = me.uv_layers.new(name="UVMap")
        layer.data.foreach_set("uv", uv[idx.reshape(-1)].astype(np.float32).ravel())
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        me.materials.append(mat)
        o = bpy.data.objects.new(key, me)
        o.matrix_world = matrix
        bpy.context.scene.collection.objects.link(o)
        first = first or o
    return first
