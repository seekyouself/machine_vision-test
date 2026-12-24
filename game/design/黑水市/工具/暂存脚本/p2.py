import sys,time,numpy as np; sys.path.insert(0,'/home/user/machine_vision-test/game/tools/people'); import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from pv import *; from geo import *; from head import *; from body import *
t=time.time(); stage((1500,1100),12); sk=mat('s',(.6,.40,.31),.45); z=mat('z',(.42,.44,.36),.5)
exec(open(sys.path[1]+'/p1.py').read().split("FEM=")[1].join(["FEM=",""]).split("for i,(H")[0]) if 0 else None
for i,(sex,x,mt,B) in enumerate([('f',-.55,sk,skeleton(.965,.90,1,1.0)),('m',.35,z,skeleton(1,1,1,1.0))]):
    fd=Field([-.50,-.02,-.22],[.50,1.52,.24],.004); torso(fd,B,sex,lean=0); limbs(fd,B,sex); print('f',time.time()-t); v,f=fd.mesh(); mesh('b',smooth(v,f,3)+[x,0,0],f,mt)
    for s in 'LR': v,f=hand(B,s,.0014,.92 if sex=='f' else 1.0).mesh(); mesh('h',smooth(v,f,2)+[x,0,0],f,mt)
    h=Head(cell=.002,ears=True,**(dict(width=.93,scale=.0093,neck=.86) if sex=='f' else {})); v,f=h.field.mesh(); mesh('hd',smooth(v,f,2)+[x,0,0]+B['head'][1],f,mt); print(time.time()-t)
shot(sys.argv[1]+'_a.jpg',(-.1,0,.88),5.0,0,2,24); shot(sys.argv[1]+'_b.jpg',(-.1,0,.88),5.0,125,2,24); bpy.context.scene.render.resolution_y=700; shot(sys.argv[1]+'_c.jpg',(.68,0,.83),.9,40,0,24); print(time.time()-t)
