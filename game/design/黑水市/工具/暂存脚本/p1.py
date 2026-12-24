import sys,time,numpy as np; sys.path.insert(0,'/home/user/machine_vision-test/game/tools/people'); import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from pv import *; from geo import *; from head import *
t=time.time(); stage((1500,1500),16)
sk=mat('s',(.6,.40,.31),.45,**{'Subsurface Weight':.15,'Subsurface Radius':(.01,.004,.002)}); z=mat('z',(.42,.44,.36),.5); ey=mat('e',(.8,.78,.74),.1); te=mat('t',(.6,.5,.32),.3)
FEM=[(152,0,.35,-.25,2.6),(172,-.75,.35,0,3.0),(136,-.5,.3,0,2.4),(1,0,.12,-.45,1.3),(168,0,0,-.25,1.2),(105,0,.12,-.45,1.8),(9,0,0,-.25,1.8),(205,.1,.1,.18,1.8),(17,0,0,.12,1.0),(0,0,.04,.10,.8),(98,-.28,0,0,.8)]
ZOM=[(205,-.25,.1,-.75,1.7),(50,0,.1,-.3,1.4),(105,0,-.1,.25,1.6),(172,.1,0,0,2)]
for i,(H,m,kw) in enumerate([(None,sk,dict(width=.93,scale=.0093,moves=FEM,lids=(.22,.06),neck=.86)),(None,z,dict(moves=ZOM,gape=.36,lids=(.05,.0),neck=.95))]):
    h=Head(cell=.0014,**kw); v,f=h.field.mesh(); off=np.array([.32*i-.16,1.54,0]); mesh('h%d'%i,smooth(v,f,2)+off,f,m); print(len(f),time.time()-t)
    for c in h.eyes:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=h.eyeR,location=(c[0]+off[0],-c[2],c[1]+1.54)); o=bpy.context.object; o.data.materials.append(ey); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    tf=h.teeth()
    if tf: v,f=tf.mesh(); mesh('t',smooth(v,f,1)+off,f,te)
bpy.context.scene.render.resolution_y=800; shot(sys.argv[1]+'_a.jpg',(0,0,1.60),1.7,0,0,24); shot(sys.argv[1]+'_b.jpg',(0,0,1.60),1.7,55,4,24); print(time.time()-t)
