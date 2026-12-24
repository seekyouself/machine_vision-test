import bpy,sys,math
from mathutils import Vector
A,O=sys.argv[1:3]
def load(n):
    with bpy.data.libraries.load(f'{A}/models/{n}/{n}.blend') as (a,b): b.objects=a.objects
    return [o for o in b.objects if o]
def setup(cam,rot,scale,name,res=(1600,900)):
    S=bpy.context.scene;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=scale;o=bpy.data.objects.new('c',c);o.location=cam;o.rotation_euler=rot;S.collection.objects.link(o);S.camera=o
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True
    for n in w.node_tree.nodes:
        if n.type=='BACKGROUND':n.inputs[1].default_value=.7;n.inputs[0].default_value=(1,1,1,1)
    d=bpy.data.lights.new('s','SUN');d.energy=2.5;q=bpy.data.objects.new('s',d);q.rotation_euler=(.8,.3,0);S.collection.objects.link(q)
    r=S.render;r.engine='CYCLES';S.cycles.samples=6;S.cycles.use_denoising=True;S.cycles.max_bounces=3;r.resolution_x,r.resolution_y=res;r.filepath=f'{O}/{name}.png';r.threads_mode='FIXED';r.threads=2
    bpy.ops.render.render(write_still=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
if sys.argv[3]=='facade':
    for o in load('modular_urban_apartments_facade'):
        bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    ms=[o for o in bpy.context.scene.objects if o.type=='MESH']
    P=[o.matrix_world@Vector(v) for o in ms for v in o.bound_box]
    lo=[min(p[i] for p in P) for i in range(3)];hi=[max(p[i] for p in P) for i in range(3)];print('##',lo,hi)
    for o in ms:
        if not o.name.startswith('w'): 
            c=[o.matrix_world@Vector(v) for v in o.bound_box];print('#',o.name,[tuple(round(f(p[i] for p in c),1) for f in(min,max)) for i in range(3)])
    print('#W',' '.join(f"{o.name}@{tuple(round(x,1) for x in o.location)}" for o in ms if o.name.startswith('w')))
    w=hi[0]-lo[0];setup(((lo[0]+hi[0])/2,-60,(lo[2]+hi[2])/2),(math.pi/2,0,0),w*1.02,'facade',(2000,int(2000*(hi[2]-lo[2]+1)/w)))
else:
    x=0
    for n in sys.argv[4].split(','):
        obs=[o for o in load(n) if not('LOD' in o.name and 'LOD0' not in o.name)]
        for o in obs:bpy.context.scene.collection.objects.link(o)
        bpy.context.view_layer.update()
        P=[o.matrix_world@Vector(v) for o in obs if o.type=='MESH' for v in o.bound_box];print('##',n,[tuple(round(f(p[i] for p in P),2) for f in(min,max)) for i in range(3)],[o.name for o in obs if o.type=='MESH'][:14]);lo=min(p.x for p in P);hi=max(p.x for p in P)
        e=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(e)
        for o in obs:
            if not o.parent:o.parent=e
        e.location.x=x-lo;x+=hi-lo+.4
    setup((x/2,-34.6+0,20.6),(math.radians(60),0,0),x*1.02,sys.argv[3],(2000,int(2000*3.4/x)))
