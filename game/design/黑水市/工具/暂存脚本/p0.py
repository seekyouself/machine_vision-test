import sys,numpy as np; sys.path.insert(0,sys.path[0]); import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from pv import *
V=[];F=[]
for l in open(sys.argv[1]):
    if l.startswith('v '): V.append([float(a) for a in l.split()[1:4]])
    if l.startswith('f'): F.append([int(a.split('/')[0])-1 for a in l.split()[1:]])
V=np.array(V); print(V.min(0),V.max(0)); 
for n,i in dict(top=10,chin=152,nose=1,eyeLo=33,eyeLi=133,eyeRi=362,eyeRo=263,lipT=0,lipB=17,in_t=13,in_b=14,earL=234,earR=454,browL=105,upLid=159,loLid=145,glab=168,jawL=172).items(): print(n,V[i])
stage((1400,700),16); o=mesh('f',V*.01+[0,1.6,0],F,mat('s',(.6,.42,.33)))
m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=2; m.subdivision_type='CATMULL_CLARK'
o2=mesh('g',V*.01+[.2,1.6,0],F,mat('s',(.6,.42,.33)),False); o2.rotation_euler[2]=0
shot(sys.argv[2],(.1,-0.03,1.6),1.15,0,0,24)
