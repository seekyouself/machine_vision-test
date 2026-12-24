import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools/people')
import numpy as np, cast, pv, re
from head import *; from geo import *
src=open(cast.__file__).read()
pv.stage((520,560),12); X=0
i=src.index("def player("); m=re.search(r"head=dict\((.*?)\), hand_|head=dict\((.*?)\)[,)]", src[i:]); kw=eval('dict('+(m.group(1) or m.group(2))+')', vars(cast)); print(kw)
H=Head(cell=.0011,**kw); v,f=H.field.mesh(); v=smooth(v,f,2); pv.mesh('h',v,f,pv.mat('m',(.62,.45,.36)))
for c in H.eyes:
    import bpy; bpy.ops.mesh.primitive_uv_sphere_add(radius=H.eyeR,location=(c[0],-c[2],c[1])); bpy.context.object.data.materials.append(pv.mat('m',(.7,.7,.68)))
for n,y in (('a',0),('b',38),('c',90)): pv.shot(f'/tmp/claude-0/s/546979038065/scratchpad/out/p/ht_{n}.jpg',(0,-.02,.10),.72,y,0)
