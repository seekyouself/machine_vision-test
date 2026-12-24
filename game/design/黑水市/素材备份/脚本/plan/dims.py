import sys,json; G='/home/user/machine_vision-test/game/tools/'; sys.path.insert(0,G)
import bpy,os,interiors as I,kit
from mathutils import Vector
I.setup('assets','assets/prints'); D={}
for n in sorted(os.listdir('assets/models')):
    old=set(bpy.data.objects)
    try: I.put(n,(0,0))
    except Exception as e: print(n,e); continue
    bpy.context.view_layer.update(); new=[o for o in bpy.data.objects if o not in old and o.type=='MESH' and o.name in bpy.context.view_layer.objects]
    P=[o.matrix_world@Vector(c) for o in new for c in o.bound_box]
    if P: D[n]=[round(f(p[i] for p in P),2) for i in range(3) for f in(min,max)]+[len(new)]
    for o in new: bpy.data.objects.remove(o)
json.dump(D,open('plan/dims.json','w'))
for k,v in D.items(): print(k,'x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f n%d'%tuple(v))
