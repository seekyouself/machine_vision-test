"""camfind.py room [n]: build once, ray-cast candidate cameras near each present one, keep subject and coverage. No render."""
import sys,json,math,random,time
sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import numpy as np, render_rooms, interiors as I, bpy
import rooms_hosp_kit as HK
from mathutils import Vector
room=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 160
J=json.load(open(f'/home/user/machine_vision-test/game/design/黑水市/房间/{room}.json'))
HK.near_props=lambda *a,**k:None                       # judged on the real furniture alone
I.build(room,'assets'); bpy.context.view_layer.update()
sc,dg=bpy.context.scene,bpy.context.evaluated_depsgraph_get()
B=lambda p:Vector((p[0],-p[2],p[1]))
fy=I.FLOOR_Y[room]
def cast(o,d,far=80):
    h,loc,*_=sc.ray_cast(dg,o,d,distance=far); return (loc-o).length if h else far
W,H=32,18
def view(p,t,l):
    o=B(p); f=(B(t)-o).normalized(); r=f.cross(Vector((0,0,1))).normalized(); u=r.cross(f); k=18/l
    out=np.empty((H,W))
    for j in range(H):
        for i in range(W):
            x,y=((i+.5)/W*2-1)*k,(1-(j+.5)/H*2)*k*9/16; d=(f+r*x+u*y); n=d.length; out[j,i]=cast(o,d/n)/n
    return out
def stat(d):
    a,b=np.percentile(d,5),np.percentile(d,95); h,_=np.histogram(np.log(np.clip(d,.3,80)),bins=24,range=(np.log(.3),np.log(80)))
    return a,b/max(a,.01),int((h/h.sum()>.05).sum()),(d<1.0).mean()
def sees(p,t,l,q):
    o,Q=B(p),B(q); f=(B(t)-o).normalized(); v=Q-o; z=v.dot(f)
    if z<.4: return False
    r=f.cross(Vector((0,0,1))).normalized(); u=r.cross(f); k=18/l
    if abs(v.dot(r)/z)>k*.97 or abs(v.dot(u)/z)>k*9/16*.97: return False
    return cast(o,v.normalized(),v.length)>=v.length-.35
walk=J['walk']; P=[]
for x0,z0,x1,z1 in walk:
    for x in np.arange(x0+.2,x1,.7):
        for z in np.arange(z0+.2,z1,.7): P.append((x,fy(x,z)+1.1,z))
D=[(d['x'],1.2,d['z']) for d in J['doors']]; X=[(e['x'],.95,e['z']) for e in J['examine']]
mask=lambda c,L:np.array([sees(*c,q) for q in L],bool)
def ax(c):
    a=math.degrees(math.atan2(c[1][2]-c[0][2],c[1][0]-c[0][0]))%90; return min(a,90-a)
def val(s,c,cov,new):
    n,r,l,bl=s
    v=2*min(l,9)+1.5*min(r,8)-3*max(0,n-2.0)-12*max(0,.35-n)-18*max(0,bl-.2)+.28*min(ax(c),22)-14*max(0,.6-n)
    return v+18*cov+22*new
import os
cams=eval(open(f'plan/start_{room}.txt').read()) if os.path.exists(f'plan/start_{room}.txt') else [(tuple(c['pos']),tuple(c['look']),c['lens']) for c in J['cams']]
m0=[mask(c,P) for c in cams]; e0=[mask(c,X) for c in cams] if X else [np.zeros(0,bool)]*len(cams); d0=[mask(c,D) for c in cams]
f=lambda n,s,c:f"{n} near {s[0]:.1f} range {s[1]:.1f} layers {s[2]} blocked {s[3]*100:.0f}% yaw-off {ax(c):.0f}"
tot=lambda m:np.any(m,0).mean()*100 if len(m[0]) else 100
print(f"== {room} floor seen {tot(m0):.0f}% doors {tot(d0):.0f}% clues {tot(e0):.0f}%",flush=True)
rnd=random.Random(5); base=np.any(m0,0).mean(); best=list(cams); M=list(m0); E=list(e0); DD=list(d0); t0=time.time()
rx0,rz0=min(w[0] for w in walk)-.15,min(w[1] for w in walk)-.15; rx1,rz1=max(w[2] for w in walk)+.15,max(w[3] for w in walk)+.15
for i,c in enumerate(cams):
    oth=np.any([m for j,m in enumerate(M) if j!=i],0) if len(M)>1 else np.zeros(len(P),bool)
    oe=np.any([m for j,m in enumerate(E) if j!=i],0) if len(M)>1 else np.zeros(len(X),bool); od=np.any([m for j,m in enumerate(DD) if j!=i],0) if len(M)>1 else np.zeros(len(D),bool)
    needE=E[i]&~oe; needD=DD[i]&~od; s0=stat(view(*c)); b=(val(s0,c,M[i].mean(),(M[i]&~oth).mean())+7*(DD[i]&~od).sum()+5*(E[i]&~oe).sum(),c,s0,M[i],E[i],DD[i])
    for _ in range(N):
        p,t,l=c; r=1.9
        q=(min(max(p[0]+rnd.uniform(-r,r),rx0),rx1),min(max(p[1]+rnd.uniform(-.45,.45),.6),2.6) if fy(p[0],p[2])<.1 and p[1]<3 else p[1],min(max(p[2]+rnd.uniform(-r,r),rz0),rz1))
        u=(t[0]+rnd.uniform(-1.8,1.8),t[1]+rnd.uniform(-.15,.2),t[2]+rnd.uniform(-1.8,1.8))
        if math.hypot(u[0]-q[0],u[2]-q[2])<2: continue
        n=(q,u,rnd.choice((28,30,32,34)))
        o=B(q)
        if min(cast(o,Vector((math.cos(a),math.sin(a),0)),1) for a in np.arange(0,6.28,.785))<.12: continue   # inside or touching something
        m=mask(n,P)
        if m.mean()<.6*M[i].mean() or (m|oth).mean()<base-.01: continue
        e,dd=mask(n,X) if X else E[i],mask(n,D)
        if (needE&~e).any() or (needD&~dd).any(): continue
        s=stat(view(*n)); v=val(s,n,m.mean(),(m&~oth).mean())+7*(dd&~od).sum()+5*(e&~oe).sum()
        for j,k in enumerate(best):
            if j!=i:
                g=math.hypot(k[0][0]-n[0][0],k[0][2]-n[0][2]); a=(B(k[1])-B(k[0])).normalized().dot((B(n[1])-B(n[0])).normalized())
                if g<1.6 and a>.75: v-=8
        if v>b[0]: b=(v,n,s,m,e,dd)
    print(f(f'{i+1} old',s0,c)); 
    if b[1] is not c: print(f(f'{i+1} new',b[2],b[1]),flush=True)
    best[i],M[i],E[i],DD[i]=b[1],b[3],b[4],b[5]
print(f"after: floor {tot(M):.0f}% doors {tot(DD):.0f}% clues {tot(E):.0f}%  {time.time()-t0:.0f}s")
R=lambda v:'('+', '.join(f'{x:.2f}' for x in v)+')'
line=f"    {room}=["+', '.join(f'({R(p)}, {R(t)}, {l})' for p,t,l in best)+'],'
open(f'plan/cams_{room}.txt','w').write(line+'\n'); print(line)
