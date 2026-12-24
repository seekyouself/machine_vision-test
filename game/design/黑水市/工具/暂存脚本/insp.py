import bpy,sys,glob,os
from mathutils import Vector
for f in sorted(glob.glob(sys.argv[1]+'/models/*/*.blend')):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(f) as (a,b): b.objects=a.objects
    n=os.path.basename(f)[:-6];r=[]
    for o in b.objects: bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    ms=[o for o in b.objects if o.type=='MESH']
    for o in ms:
        c=[o.matrix_world@Vector(v) for v in o.bound_box];lo=[min(p[i] for p in c) for i in range(3)];hi=[max(p[i] for p in c) for i in range(3)]
        r.append(f"{o.name.replace(n,'~')}[{','.join('%.1f:%.1f'%(l,h) for l,h in zip(lo,hi))}]")
    print('##',n,len(ms),' '.join(r[:40]))
