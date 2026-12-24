# height map of the walkable street from every plate's depth, against the game's own open cells
import json,sys,numpy as np
from PIL import Image
A='/home/user/machine_vision-test/game/web/assets/'
x0,x1,z0,z1,s=-19.4,6.4,-21,-3.7,0.2; W=int((x1-x0)/s); H=int((z1-z0)/s)
acc=[[[] for _ in range(W)] for _ in range(H)]
for c in sys.argv[1:]:
    j=json.load(open(A+c+'.json')); d=np.asarray(Image.open(A+c+'_depth.webp').convert('RGB')).astype(float); inv=(d[...,0]*256+d[...,1])/65535; dep=j['near']/np.maximum(inv,1e-5)
    h,w=dep.shape; t=np.tan(np.radians(j['fovX'])/2); u=(np.arange(w)+.5)/w*2-1; v=(1-(np.arange(h)+.5)/h*2)*h/w; U,V=np.meshgrid(u,v)
    P=np.stack([U*t*dep,V*t*dep,-dep,np.ones_like(dep)],-1)@np.array(j['matrix']).reshape(4,4).T
    X,Z,Y=P[...,0],-P[...,1],P[...,2]
    m=(dep<16)&(X>x0)&(X<x1)&(Z>z0)&(Z<z1)&(Y<2.0)&(Y>-0.5)
    for a,b,y in zip(((X[m]-x0)/s).astype(int),((Z[m]-z0)/s).astype(int),Y[m]): acc[min(b,H-1)][min(a,W-1)].append(y)
np.save('out/hmap.npy',np.array([[np.percentile(q,60) if len(q)>5 else -9 for q in r] for r in acc]))
