import sys,time,resource; G='/home/user/machine_vision-test/game/tools/'; sys.path.insert(0,G)
import render_rooms, interiors as I, bpy, surface, decay
m=sys.argv[1]
if m=='nosurf': surface.apply=lambda:0
if m=='nobevel': surface._edge=lambda n,r:(0.0,n.new("ShaderNodeNewGeometry").outputs["Position"])
from pathlib import Path
I.build('hotel','assets'); I.configure((480,270),16,1); I.camera('hotel1'); bpy.context.scene.render.filepath=f'/tmp/claude-0/s/546979038065/scratchpad/tst/prof_{m}.exr'
if m=='noao':
    g=bpy.data.node_groups['Decay']
    for x in g.nodes:
        if x.type=='AMBIENT_OCCLUSION': x.inputs['Distance'].default_value=0; [g.links.remove(l) for l in list(x.outputs['AO'].links)]
c=lambda: resource.getrusage(resource.RUSAGE_SELF).ru_utime
a=c(); bpy.ops.render.render(write_still=False); print('CPU',m,round(c()-a,1))
