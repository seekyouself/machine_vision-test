import sys,time,numpy as np; sys.path.insert(0,'/home/user/machine_vision-test/game/tools/people'); import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from pv import *; from geo import *; from head import *; from body import *; from cloth import *
t=time.time(); sk=mat('s',(.42,.44,.36),.5); sh=mat('c',(.25,.27,.30),.85); pt=mat('p',(.06,.07,.10),.85)
B=skeleton(); fd=Field([-.50,-.02,-.22],[.50,1.52,.24],.005); torso(fd,B,'m'); limbs(fd,B,'m'); bv,bf=fd.mesh(); bv=smooth(bv,bf,2); lo=decimate(bv,bf,16000); print('body',time.time()-t)
def shell(off,keep,size=.011,it=6):
    v,f=fd.mesh(off,2); v=smooth(v,f,it); v,f,_=clip(v,f,keep(v)); return v,biggest(v,f)
arm=lambda v:np.abs(v[:,0])>.19
def kshirt(v):
    e,h=B['foreL'][1],B['handL'][1]; w=np.abs(v[:,0]); p=np.c_[w,v[:,1],v[:,2]]; d=(p-h)@unit(e-h)-.015; neck=np.linalg.norm((v-[0,1.475,-.015])*[1,1.4,1],axis=1)-.088; hem=v[:,1]-.86; armz=(p-B['armL'][1])@unit(e-B['armL'][1])
    r=np.minimum(hem,neck); out=(np.abs(v[:,0])>.215-.0*w)&(v[:,1]<1.2); return np.where(out|(w>.24),np.minimum(d,neck),np.where(v[:,1]<1.2,hem,neck))
def kpants(v): return np.where(np.abs(v[:,0])>.235,-1,np.minimum(1.03-v[:,1],v[:,1]-.045))
P=shell(.010,kpants); print('p',len(P[0]),time.time()-t)
pin=ss(.965,1.01,P[0][:,1]); pv=drape(P[0],P[1],[lo],pin,26,.06,bend=.25); print('pants',time.time()-t)
Q=shell(.016,kshirt); print('q',len(Q[0])); nk=np.linalg.norm((Q[0]-[0,1.475,-.015])*[1,1.4,1],axis=1)-.088; pin=ss(.03,.0,nk)*.9
pd=decimate(pv,P[1],9000); qv=drape(Q[0],Q[1],[lo,pd],pin,30,.07,bend=.15); print('shirt',time.time()-t); np.savez(sys.argv[1]+'.npz',pv=pv,pf=P[1],qv=qv,qf=Q[1])
stage((1400,1000),10); mesh('b',bv,bf,sk); mesh('p',pv,P[1],pt); o=mesh('q',qv,Q[1],sh); 
for x in 'pq': m=bpy.data.objects[x].modifiers.new('s','SUBSURF'); m.levels=m.render_levels=1
h=Head(cell=.002); v,f=h.field.mesh(); mesh('hd',smooth(v,f,2)+B['head'][1],f,sk); shot(sys.argv[1]+'_a.jpg',(0,0,.88),4.6,15,2,24); shot(sys.argv[1]+'_b.jpg',(0,0,.88),4.6,140,2,24); print(time.time()-t)
