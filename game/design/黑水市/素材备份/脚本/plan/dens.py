"""dens.py <assets> <room...>: finds free wall, floor, table tops and ceiling in a finished set and chooses what belongs there -> G/tools/rooms_dress.json"""
import sys,json,math,random; G='/home/user/machine_vision-test/game/tools/'; sys.path.insert(0,G); sys.path.insert(0,'/tmp/claude-0/s/546979038065/scratchpad/plan')
import numpy as np,bpy,interiors as I,rooms_mall as R1,rooms_dress as D,find
import render_rooms
from scipy.ndimage import distance_transform_edt as edt,distance_transform_cdt as cdt,label
from mathutils import Vector
TH=json.load(open('/tmp/claude-0/s/546979038065/scratchpad/plan/themes.json')); OUT=G+'rooms_dress.json'
SOFT=('linen','dlinen','mblanket','cloth','gown','mcot','pillow','curtain','wbB_','seat','garment','bodybag','plastic','fabric','corpse','skin','hair','rubber','chrome','tubing','mgold','throw','sofa','Sofa','bed','Chair','chair','leaves','plant','glass','canvas','wbB','pillow')
PROT=('ml_','sg_','bw','qa_','qb_','lower_','doc','photo','poster','screen','calendar','citymap','mk_','claws','spatter','hand','w_','kid','lab_','mlampw','mlit','clockface','mirror','ntube','newspaper','mdusk','hole','black_')
LIT={'clinic':['tape','gloves','bandage','swabs','cloth'],'shop':['cans','beans','cup','mag','cloth'],'office':['notes','mag','binder','cigs','cup'],'cinema':['papercups','mag','beans','cloth'],'hall':['cloth','cans','mag','papercups'],'store':['tin','spray','box'],'work':['tin','wrench','spray'],'dock':['tin','spray','cigs','box'],'kitchen':['beans','cans','cloth','papercups'],'lab':['gloves','clip','bandage'],'police':['notes','cup','binder']}
def main(room):
    rec=[]
    for m in list(sys.modules.values()):
        if getattr(m,'__name__','').startswith('rooms_') and getattr(m,'shell',None) is R1_shell:
            m.shell=lambda *a,_o=R1_shell,**k:(rec.append((a,k)),_o(*a,**k))[1]
    old=D.plan(); D.plan=lambda:{}
    I.build(room,sys.argv[1]); bpy.context.view_layer.update(); D.plan=lambda:old
    m=R1.META[room]; ox,oz=R1.OFF[room]; conf=TH[room]; th=set(conf['t']); rg=random.Random(conf.get('seed',room)); out=[]; used={}; ban=set(conf.get('no',()))
    fy=I.FLOOR_Y.get(room); W=m['walk']; x0,z0,x1,z1=[f(r[i] for r in W) for i,f in enumerate((min,min,max,max))]
    H=rec[0][0][4] if rec else conf.get('H',3); v=.05 if (x1-x0)*(z1-z0)<420 else .08
    obs=[o for o in bpy.data.objects if o.type in('MESH','CURVE','FONT')and o.name in bpy.context.view_layer.objects]; g,org=find.voxels(x0-1.2,x1+1.2,z0-1.2,z1+1.2,-.2,H+.3,v); nx,nz,nh=g.shape
    name=['']+[(o.data.name+'|'+(o.material_slots[0].material.name if o.material_slots and o.material_slots[0].material else '')) for o in obs]
    prot=np.array([bool(n) and (n.split('|')[1].startswith(PROT) or (i>0 and obs[i-1].type=='FONT')) for i,n in enumerate(name)]); soft=np.array([any(s in n for s in SOFT) for n in name])
    K=lambda h:int((h-org[2])/v); ix=lambda x:int((x-org[0])/v); iz=lambda z:int((z-org[1])/v)
    lo=K(.07)+1; body=(g[:,:,lo:K(1.9)]>0); blk=body.any(2); X,Z=np.meshgrid(org[0]+(np.arange(nx)+.5)*v,org[1]+(np.arange(nz)+.5)*v,indexing='ij')
    walk=np.zeros((nx,nz),bool)
    for a,b,c,d in W: walk|=(X>a-.05)&(X<c+.05)&(Z>b-.05)&(Z<d+.05)
    fz=np.zeros((nx,nz),bool)
    for d in m['doors']:
        a=math.radians(d['yaw']); dx,dz=math.sin(a),math.cos(a); t=(X-d['x'])*dx+(Z-d['z'])*dz; s=(X-d['x'])*dz-(Z-d['z'])*dx; fz|=(np.abs(t)<1.35)&(np.abs(s)<d['w']/2+.22)
    for e in m['items']: fz|=np.hypot(X-e['x'],Z-e['z'])<.55
    for e in m['examine']: fz|=np.hypot(X-e['x'],Z-e['z'])<.6
    for e in m['enemies']: fz|=np.hypot(X-e['x'],Z-e['z'])<.6
    for a in conf.get('keep',()): fz|=(X>a[0]+ox)&(Z>a[1]+oz)&(X<a[2]+ox)&(Z<a[3]+oz)
    pts=[(d['x'],d['z']) for d in m['doors']]+[(e['x'],e['z']) for e in m['items']+m['examine']]
    def reach(b,r):
        q=walk&(edt(~(b|~walk))*v>r); lb,n=label(q); s=set()
        dd=m['doors'][0]; k=np.where(q,np.hypot(X-dd['x'],Z-dd['z']),99); L0=lb.flat[k.argmin()] if n else 0; q=lb==L0 if L0 else q&False
        for i,(x,z) in enumerate(pts):
            if q.any() and np.hypot(X-x,Z-z)[q].min()<r+1.05: s.add(i)
        return s,q.sum()
    base,ar=reach(blk,.52); base3,ar3=reach(blk,.33)
    def ok(b):
        s,a=reach(b,.52); s3,a3=reach(b,.33); return base<=s and base3<=s3 and a3>.55*ar3
    def rect(cx,cz,rot,w,d,back):                                  # footprint in the frame: x -w/2..w/2, y -d..0 (wall) or centred
        a=math.radians(rot); ex=(math.cos(a),-math.sin(a)); # local x in game x,z ; blender (cos,sin)->z=-sin
        ey=(-math.sin(a),-math.cos(a)); s=(X-cx)*ex[0]+(Z-cz)*ex[1]; t=(X-cx)*ey[0]+(Z-cz)*ey[1]; return (np.abs(s)<w/2)&((t<(-.06 if back else d/2))&(t>(-d if back else -d/2)))
    def hfree(R,h): return not (g[:,:,lo:K(max(.3,h))][R]>0).any()
    def pick(L,cond,cap=1):
        c=[k for k,e in L.items() if k not in ban and (th&set(e[1])) and used.get(k,0)<min(e[5],conf.get('max',9)) and cond(e)]
        if not c: return None
        w=[(2 if used.get(k,0)==0 else .5)*(1.6 if conf['t'][0] in L[k][1] else .8)*(1.5 if k in conf.get('like',()) else 1) for k in c]; return rg.choices(c,w)[0]
    sides=[]
    for a,k in rec:
        sx0,sz0,sx1,sz1=a[:4]
        for s in 'NSWE': sides.append((s,sx0,sz0,sx1,sz1,a[4]))
    for q in conf.get('walls',()): sides.append(tuple(q))
    ups=[]
    def wallpt(s,b,u): x0_,z0_,x1_,z1_=b; return {'N':(x0_+u,z0_,0),'S':(x1_-u,z1_,180),'W':(x0_,z1_-u,90),'E':(x1_,z0_+u,-90)}[s]
    nv=0
    for s,*b,h_ in sides:
        Ln=b[2]-b[0] if s in 'NS' else b[3]-b[1]; u=.12+rg.uniform(0,.2)
        cover=[]                                                       # u ranges taken by furniture and their height
        def protmask(u0,u1,h0,h1,dep=.12):
            """anything meant to be read or seen on this stretch of wall?"""
            n=0
            for uu in np.arange(u0,u1+.01,v):
                x,z,r=wallpt(s,b,uu); a=math.radians(r); ix0=[(ix(x+ox-math.sin(a)*t),iz(z+oz-math.cos(a)*t*-1 if False else z+oz+math.cos(a)*t)) for t in np.arange(-.02,dep,v*.8)]
                for i,j in ix0:
                    if 0<=i<nx and 0<=j<nz: n+=prot[g[i,j,K(h0):K(h1)]].sum()
            return n
        while u<Ln-.35:
            done=False
            for _ in range(14):
                run=Ln-u; k=pick(D.V,lambda e:e[2]<=run-.05 and e[4]<h_-.1)
                if not k: break
                e=D.V[k]; c=u+e[2]/2; x,z,r=wallpt(s,b,c); R=rect(x+ox,z+oz,r,e[2]+.06,e[3]+.03,True)
                if (R&fz).any() or not hfree(R,e[4]) or protmask(c-e[2]/2,c+e[2]/2,.35,e[4])>3: continue
                b2=blk|R
                if not ok(b2): continue
                blk[:]=b2; a=math.radians(r); out.append(['wall',k,round(x-math.sin(a)*-.0+math.sin(a)*.025*-1*-1,3),round(z+math.cos(a)*.025,3),0,r,rg.randrange(9999)]); used[k]=used.get(k,0)+1; cover.append((c-e[2]/2,c+e[2]/2,e[4])); u=c+e[2]/2+rg.uniform(.04,.30); done=True; nv+=1; break
            if not done: u+=.15
        u=.35+rg.uniform(0,.4)
        while u<Ln-.3:
            for _ in range(10):
                k=pick(D.UP,lambda e:e[2]<=2*min(u,Ln-u)); 
                if not k: break
                e=D.UP[k]; hh=(h_-.42) if k in('camera','ventgrille','pipes') else min(h_-.45,2.15) if k in('alarm','clock','lamp') else rg.uniform(1.5,1.75); u0,u1=u-e[2]/2,u+e[2]/2; ht=e[4]/2
                if any(a<u1 and q>u0 and t>hh-ht-.05 for a,q,t in cover) or protmask(u0-.03,u1+.03,hh-ht,min(hh+ht,h_-.02),.14)>0: continue
                x,z,r=wallpt(s,b,u); a=math.radians(r); nrm=(math.sin(a)*-1*-1,math.cos(a)); nrm={0:(0,1),180:(0,-1),90:(1,0),-90:(-1,0)}[r]
                bad=False; ds=[]
                for du in (-.45,0,.45):
                    for dh in (-.4,.4):
                        xx,zz,_r=wallpt(s,b,u+du*e[2]); o=R1.V3(xx+ox+nrm[0]*.6,hh+dh*e[4],zz+oz+nrm[1]*.6); hit,loc,no,_,ob,_=bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(),o,R1.V3(-nrm[0],0,-nrm[1]),distance=1.2)
                        dist=(loc-o).length if hit else 9; ds.append(.6-dist)
                if min(ds)<-.02 or max(ds)>.10 or max(ds)-min(ds)>.05: continue
                q=max(ds)+.002; ups.append(k); used[k]=used.get(k,0)+1; out.append(['up',k,round(x+nrm[0]*q,3),round(z+nrm[1]*q,3),round(hh,2),r,rg.randrange(9999)]); u=u1; break
            u+=rg.uniform(.45,.95)
    # free-standing groups where more than 3 x 3 m of floor is bare
    ni=0; cap=conf.get('isles',3 if not m['enemies'] else 2)
    while ni<cap:
        fr=walk&~blk&~fz; c=cdt(np.pad(walk&~blk,1),'chessboard')[1:-1,1:-1]*v; cand=np.argwhere((c>1.1)&~fz)
        if not len(cand): break
        good=False
        for _ in range(60):
            i,j=cand[rg.randrange(len(cand))]; k=pick(D.ISL,lambda e:True)
            if not k: break
            e=D.ISL[k]; r=rg.choice((0,90,180,270))+rg.uniform(-25,25); x,z=X[i,j],Z[i,j]; R=rect(x,z,r,e[2],e[3],False)
            if (R&(fz|blk|~walk)).any() or not ok(blk|R): continue
            blk|=R; out.append(['isle',k,round(x-ox,2),round(z-oz,2),0,round(r,1),rg.randrange(9999)]); used[k]=used.get(k,0)+1; good=True; break
        ni+=1
        if not good: break
    # the open middle: things spilled and rolled away, nothing one could trip over in the game
    q=np.pad(walk&~blk,1); fd=edt(q)[1:-1,1:-1]*v; sp=[]; ns_=int(conf.get('spill',max(1,min(5,round((walk&~blk).sum()*v*v/9)))))
    for _ in range(ns_):
        f2=fd.copy()
        for a,b in sp: f2=np.minimum(f2,np.hypot(X-a,Z-b)-.45)
        i,j=np.unravel_index(f2.argmax(),f2.shape)
        if f2[i,j]<.6: break
        k=pick(D.SC,lambda e:True)
        if not k: break
        x,z=X[i,j],Z[i,j]; sp.append((x,z)); used[k]=used.get(k,0)+1; out.append(['spill',k,round(x-ox,2),round(z-oz,2),0,rg.randrange(360),rg.randrange(9999)])
    # table tops
    dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene; ns=0
    def down(x,z,h): 
        hit,loc,no,_,ob,_=sc.ray_cast(dg,R1.V3(x,h,z),R1.V3(0,-1,0),distance=.5); return (loc.z,no.z,ob) if hit else (None,0,None)
    occ=g>0; cl=int(.26/v); seen=[]; sm=lambda kk,rm: [k for k in D.SM if k not in ban and (th&set(D.SM[k][1]) or 'any' in D.SM[k][1]) and used.get(k,0)<conf.get('smax',3) and D.SM[k][2]<rm]
    for kk in range(K(.38),K(1.4)):
        top=occ[:,:,kk]&~occ[:,:,kk+1:kk+1+cl].any(2)&~soft[g[:,:,kk]]
        lb,n=label(top)
        for q in range(1,n+1):
            C=lb==q; a=C.sum()*v*v
            if a<.12: continue
            ed=edt(np.pad(C,1))[1:-1,1:-1]*v; ii=np.argwhere(C); n0=min(11,max(2,int(a/.075))); put_=[]; loc={}
            for _ in range(n0*14):
                if len(put_)>=n0: break
                i,j=ii[rg.randrange(len(ii))]; ks=[k for k in sm(0,ed[i,j]*1.25+.03) if loc.get(k,0)<1]
                if not ks: continue
                k=rg.choice(ks); rad=D.SM[k][2]; x,z=X[i,j]+rg.uniform(-.02,.02),Z[i,j]+rg.uniform(-.02,.02)
                if any(math.hypot(x-p,z-r_)<(rad+w)*.95 for p,r_,w in put_) or any(math.hypot(x-e['x'],z-e['z'])<rad+.12 for e in m['items']): continue
                hs=[down(x+dx*rad*.8,z+dz*rad*.8,org[2]+(kk+1)*v+.12) for dx,dz in((0,0),(1,0),(-1,0),(0,1),(0,-1))]
                if any(t[0] is None or t[1]<.95 for t in hs) or max(t[0] for t in hs)-min(t[0] for t in hs)>.012: continue
                if hs[0][2] and any(s_ in hs[0][2].data.name+(hs[0][2].active_material.name if hs[0][2].active_material else '') for s_ in SOFT): continue
                hz=min(t[0] for t in hs)
                if hz<.36 or any(abs(hz-p[2])<.02 and math.hypot(x-p[0],z-p[1])<(rad+p[3])*.9 for p in seen): continue
                put_.append((x,z,rad)); seen.append((x,z,hz,rad)); loc[k]=1; used[k]=used.get(k,0)+1; ns+=1; out.append(['small',k,round(x-ox,3),round(z-oz,3),round(hz,3),round(rg.uniform(0,360)),rg.randrange(9999)])
    # what has been dropped, near furniture and walls
    li=[x for t in conf['t'] for x in LIT.get(t,[]) if x not in ban]; nl=0; near=edt(~blk)*v; cand=np.argwhere(walk&~blk&(near>.14)&(near<.55)&~fz)
    for _ in range(int(min(14,walk.sum()*v*v/3.2))):
        if not len(cand) or not li: break
        i,j=cand[rg.randrange(len(cand))]; k=rg.choice(li); y=down(X[i,j],Z[i,j],.4)[0]
        if y is None or y>.02: continue
        out.append(['small',k,round(X[i,j]-ox,2),round(Z[i,j]-oz,2),round(max(y,.002),3),rg.randrange(360),rg.randrange(9999)]); nl+=1
    # ceiling
    nc=0
    for a,k in rec:
        area=(a[2]-a[0])*(a[3]-a[1]); pc=[]
        if k.get('ceil',True) is False: continue
        for _ in range(60):
            if len(pc)>=min(9,area/7): break
            kk=pick(D.CEIL,lambda e:True)
            if not kk: break
            e=D.CEIL[kk]; r=rg.choice((0,90)); x,z=rg.uniform(a[0]+.5,a[2]-.5),rg.uniform(a[1]+.5,a[3]-.5); R=rect(x+ox,z+oz,r,e[2],e[3],False)
            w2,d2=(e[2],e[3]) if r==0 else (e[3],e[2])
            if x-w2/2<a[0]+.1 or x+w2/2>a[2]-.1 or z-d2/2<a[1]+.1 or z+d2/2>a[3]-.1 or any(math.hypot(x-p,z-q)<1.3 for p,q in pc) or (g[:,:,K(a[4]-max(.12,e[4])):K(a[4]-.045)][R]>0).any(): continue
            pc.append((x,z)); used[kk]=used.get(kk,0)+1; out.append(['ceil',kk,round(x,2),round(z,2),a[4]-.004,r,rg.randrange(9999)]); nc+=1
    fl=(cdt(np.pad(walk&~blk,1),'chessboard')[1:-1,1:-1]*v).max()*2
    print(room,'wall',nv,'upper',len(ups),'isles',sum(o[0]=='isle' for o in out),'small',ns,'spills',len(sp),'dropped',nl,'ceiling',nc,'largest free square %.1f m'%fl,sorted(k for k in used if k in D.V or k in D.ISL),flush=True)
    old[room]=out; json.dump(old,open(OUT,'w'),separators=(',',':'))
R1_shell=R1.shell
if __name__=='__main__':
    main(sys.argv[2])
