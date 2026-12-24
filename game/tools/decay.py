"""Weathering for a finished set: every surface gets dust on top, grime in the corners, streaks, stains and faded colour."""
import bpy

from kit import Nodes

SKIP = ("blood", "bloodd", "bloodwall", "soot", "damp", "puddle", "pane", "mirror", "glass", "greenglass", "flame", "night", "corpse", "mk_", "shaft", "hole", "autoglass", "shard", "roomglow", "water", "slime", "tankglass", "roadpaint", "oil", "scorch")
FLAT = ("blood", "drag", "puddle", "damp", "soot", "slime", "oil", "ash", "mk_", "scorch")
# material name -> (dust, grime, fade); names not listed get the room default
TUNE = {"floorwood": (0.4, .85, 0.2), "hallfloor": (0.4, .85, 0.2), "checker": (0.4, .9, 0.15), "concfloor": (0.25, 0.7, 0.2), "mahogany": (0.45, .8, 0.12), "marbletop": (0.4, .8, 0.1),
        "rug_red": (0.35, .8, 0.22), "rug_blue": (0.35, .8, 0.2), "runner": (0.35, .8, 0.22), "paper": (0.3, 0.6, 0.2)}


class Group(Nodes):
    def __init__(self, tree):
        self.t = tree


def _group():
    g = bpy.data.node_groups.get("Decay")
    if g:
        return g
    g = bpy.data.node_groups.new("Decay", "ShaderNodeTree")
    for nme, kind, d in (("Color", "Color", None), ("Rough", "Float", 0.5), ("Coat", "Float", 0.0), ("Dust", "Float", 0.6), ("Grime", "Float", 0.8), ("Fade", "Float", 0.3)):
        s = g.interface.new_socket(nme, in_out="INPUT", socket_type=f"NodeSocket{kind}")
        if d is not None:
            s.default_value = d
    for nme, kind in (("Color", "Color"), ("Rough", "Float"), ("Coat", "Float")):
        g.interface.new_socket(nme, in_out="OUTPUT", socket_type=f"NodeSocket{kind}")
    n = Group(g)
    i, o = n.new("NodeGroupInput").outputs, n.new("NodeGroupOutput")
    geo = n.new("ShaderNodeNewGeometry")
    pos = geo.outputs["Position"]
    up = n.ramp(n.new("ShaderNodeSeparateXYZ", {0: geo.outputs["Normal"]}).outputs[2], 0.45, 0.95)
    side = n.math("SUBTRACT", 1.0, up)
    broad, fine = n.noise(pos, 1.35, 5), n.noise(pos, 15, 4)
    lay = n.math("ADD", n.math("MULTIPLY", broad, 0.6), n.math("MULTIPLY", fine, 0.4))
    dust = n.math("MULTIPLY", n.math("MULTIPLY", up, n.ramp(lay, 0.33, 0.60)), i["Dust"])
    ao = n.new("ShaderNodeAmbientOcclusion", {"Distance": 0.20}, samples=1).outputs["AO"]
    cav = n.math("MULTIPLY", n.ramp(n.math("ADD", ao, n.math("MULTIPLY", n.math("SUBTRACT", fine, 0.5), 0.5)), 0.92, 0.38), i["Grime"])
    sv = n.new("ShaderNodeVectorMath", {0: pos, 1: (4.2, 4.2, 0.28)}, operation="MULTIPLY").outputs[0]
    streak = n.math("MULTIPLY", n.math("MULTIPLY", n.ramp(n.noise(sv, 1.0, 5), 0.49, 0.70), side), n.math("MULTIPLY", i["Grime"], 0.45))
    blotch = n.math("MULTIPLY", n.ramp(n.noise(pos, 2.1, 6), 0.52, 0.68), n.math("MULTIPLY", i["Grime"], 0.45))
    speck = n.math("MULTIPLY", n.math("MULTIPLY", n.ramp(n.noise(pos, 46, 1), 0.60, 0.68), n.ramp(n.noise(pos, 0.8, 2), 0.46, 0.60)), n.math("MULTIPLY", i["Grime"], 0.8))
    c = n.new("ShaderNodeHueSaturation", {"Saturation": n.math("SUBTRACT", 1.0, i["Fade"]), "Value": n.math("SUBTRACT", 1.0, n.math("MULTIPLY", i["Fade"], 0.25)), "Color": i["Color"]}).outputs[0]
    c = n.mix(blotch, c, n.mix(1.0, c, (0.42, 0.34, 0.23, 1), "MULTIPLY"))
    c = n.mix(streak, c, (0.022, 0.017, 0.010, 1))
    c = n.mix(speck, c, (0.010, 0.012, 0.007, 1))
    c = n.mix(n.math("MULTIPLY", cav, 0.88), c, (0.009, 0.007, 0.005, 1))
    c = n.mix(n.math("MULTIPLY", dust, 0.55), c, (0.105, 0.092, 0.072, 1))
    r = n.new("ShaderNodeMix", {0: n.math("MULTIPLY", n.math("MAXIMUM", dust, blotch), 0.75), 2: i["Rough"], 3: 0.85}).outputs[0]
    g.links.new(c, o.inputs["Color"])
    g.links.new(n.math("MAXIMUM", r, 0.13), o.inputs["Rough"])
    g.links.new(n.math("MULTIPLY", i["Coat"], n.math("MULTIPLY", n.math("SUBTRACT", 1.0, n.math("MAXIMUM", dust, blotch)), 0.8)), o.inputs["Coat"])
    return g


def weather(dust=0.6, grime=0.85, fade=0.32, tune=None):
    """Insert the decay group in front of every opaque, non-emissive Principled shader in the file."""
    g, table, done = _group(), {**TUNE, **(tune or {})}, 0
    for o in bpy.data.objects:                                                    # flat stains must not count as cover for the corner grime: it drew their outline as a dark rectangle
        if o.type == "MESH" and len(o.data.polygons) < 9 and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(FLAT):
            o.visible_shadow = False
    for m in bpy.data.materials:
        base = m.name.split(".")[0]
        if not m.use_nodes or not m.users or base.startswith(SKIP) or base in table and table[base] is None:
            continue
        t = m.node_tree
        for b in [n for n in t.nodes if n.type == "BSDF_PRINCIPLED"]:
            em, tr, al = (b.inputs[k] for k in ("Emission Strength", "Transmission Weight", "Alpha"))
            if em.is_linked or em.default_value > 0.8 or tr.default_value > 0.3:
                continue
            q = t.nodes.new("ShaderNodeGroup")
            q.node_tree = g
            for v, k in zip(table.get(base, (dust, grime, fade)), ("Dust", "Grime", "Fade")):
                q.inputs[k].default_value = v
            for src, k in (("Base Color", "Color"), ("Roughness", "Rough"), ("Coat Weight", "Coat")):
                s = b.inputs[src]
                if s.is_linked:
                    t.links.new(s.links[0].from_socket, q.inputs[k])
                else:
                    q.inputs[k].default_value = s.default_value
                t.links.new(q.outputs[k], s)
            # bounced light only needs the average colour, so everything but the camera sees a cheap stand-in
            outs = [l.to_socket for l in b.outputs[0].links]
            dim, dif, mix, path = (t.nodes.new(k) for k in ("ShaderNodeMix", "ShaderNodeBsdfDiffuse", "ShaderNodeMixShader", "ShaderNodeLightPath"))
            dim.data_type, dim.blend_type = "RGBA", "MULTIPLY"
            dim.inputs[0].default_value, dim.inputs[7].default_value = 1.0, (0.62, 0.58, 0.52, 1)
            src = q.inputs["Color"]
            if src.is_linked:
                t.links.new(src.links[0].from_socket, dim.inputs[6])
            else:
                dim.inputs[6].default_value = src.default_value
            if b.inputs["Metallic"].default_value < 0.5 or b.inputs["Metallic"].is_linked:
                t.links.new(dim.outputs[2], dif.inputs[0])
                t.links.new(path.outputs["Is Camera Ray"], mix.inputs[0])
                t.links.new(dif.outputs[0], mix.inputs[1])
                t.links.new(b.outputs[0], mix.inputs[2])
                for o in outs:
                    t.links.new(mix.outputs[0], o)
            done += 1
    return done
