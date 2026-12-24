"""find.py <assets> <room> [n] [--render]: looks for hidden viewpoints with long lenses in a finished set (voxels), and drafts them."""
import sys,json,math,time
G='/home/user/machine_vision-test/game/tools/'; sys.path.insert(0,G); S='/tmp/claude-0/s/546979038065/scratchpad/'
import numpy as np,bpy,interiors as I,render_rooms,rooms_mall as R1,rooms_look2 as LK,metrics as MM
from scipy.ndimage import distance_transform_edt as edt
from mathutils import Vector
CLEAR=("shaft","glass","dirtyglass","smoke","haze","dust","qpane","qmist","water","qwater")
def voxels(x0,x1,y0,y1,z0,z1,v):
    """game x, z, height -> grid of object numbers"""
    n=[int(math.ceil((b-a)/v)) for a,b in((x0,x1),(y0,y1),(z0,z1))]; g=np.zeros(n,np.int32); dg=bpy.context.evaluated_depsgraph_get(); cache={}; org=np.array([x0,y0,z0])
    for k,o in enumerate(o for o in bpy.data.objects if o.type in('MESH','CURVE','FONT')and o.name in bpy.context.view_layer.objects):
        e=o.evaluated_get(dg); key=o.data.name
        if key not in cache:
            try: me=e.to_mesh()
            except RuntimeError: continue
            if not me or not len(me.polygons): cache[key]=None; e.to_mesh_clear(); continue
            me.calc_loop_triangles(); m=len(me.loop_triangles); a=np.empty(m*3,np.int32); me.loop_triangles.foreach_get('vertices',a); mi=np.empty(m,np.int32); me.loop_triangles.foreach_get('material_index',mi); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co)
            ms=[s.material.name if s.material else '' for s in o.material_slots]or['']; ok=np.array([not s.startswith(CLEAR) for s in ms])[np.clip(mi,0,len(ms)-1)]; cache[key]=(co.reshape(-1,3),a.reshape(-1,3)[ok]); e.to_mesh_clear()
        c=cache[key]
        if not c or not len(c[1]): continue
        M=np.array(o.matrix_world); P=c[0]@M[:3,:3].T+M[:3,3]; t=np.stack([P[:,0],-P[:,1],P[:,2]],1)[c[1]]
        lo,hi=t.min(1),t.max(1); inb=((hi>org)&(lo<np.array([x1,y1,z1]))).all(1); t=t[inb]
        if not len(t): continue
        q=np.maximum(np.maximum(np.linalg.norm(t[:,1]-t[:,0],axis=1),np.linalg.norm(t[:,2]-t[:,0],axis=1)),np.linalg.norm(t[:,2]-t[:,1],axis=1)); nn=np.clip(np.ceil(q/v*1.3).astype(int),1,2000)
        nn=np.where(nn>8,(np.ceil(nn/8)*8).astype(int),nn)
        for m in np.unique(nn):
            tt=t[nn==m]; i,j=np.meshgrid(np.arange(m+1),np.arange(m+1),indexing='ij'); w=i+j<=m; a,b=(i[w]/m)[:,None],(j[w]/m)[:,None]
            step=max(1,int(4e6//len(a)))
            for s in range(0,len(tt),step):
                u=tt[s:s+step]; p=(u[:,None,0]+(u[:,None,1]-u[:,None,0])*a+(u[:,None,2]-u[:,None,0])*b).reshape(-1,3); r=((p-org)/v).astype(int); w2=((r>=0)&(r<n)).all(1); r=r[w2]; g[r[:,0],r[:,1],r[:,2]]=k+1
    return g,org
def march(g,org,v,A,B,stop=.0,first=False):
    """clear line from A to B? (N,3 each). first: distance and object number of the first hit."""
    d=B-A; L=np.linalg.norm(d,axis=1); d=d/L[:,None]; n=int(L.max()/(v*.9)); alive=np.ones(len(A),bool); dist=np.full(len(A),99.); ob=np.zeros(len(A),int); idx=np.arange(len(A)); sh=np.array(g.shape)
    for k in range(3,n):
        s=k*v*.9; idx=idx[s<L[idx]-stop]
        if not len(idx): break
        r=((A[idx]+d[idx]*s-org)/v).astype(int); w=((r>=0)&(r<sh)).all(1); h=np.zeros(len(idx),int); rr=r[w]; h[w]=g[rr[:,0],rr[:,1],rr[:,2]]; hit=h>0; alive[idx[hit]]=False; dist[idx[hit]]=s; ob[idx[hit]]=h[hit]; idx=idx[~hit&w] if first else idx[~hit]
    return (dist,ob) if first else alive
def search(room,nmax=6,fixed=(),lens=(34,40),hs=(.65,1.1,1.6,2.2),big=False,seed=0):
    m=R1.META[room]; W=m['walk']; fy=I.FLOOR_Y.get(room,lambda x,z:0.); x0,z0,x1,z1=min(r[0] for r in W),min(r[1] for r in W),max(r[2] for r in W),max(r[3] for r in W); area=(x1-x0)*(z1-z0); v=.05 if area<160 else .08 if area<900 else .12
    ys=[fy(x,z) for r in W for x in np.linspace(r[0]+.05,r[2]-.05,5) for z in np.linspace(r[1]+.05,r[3]-.05,5)]; lo,hi=min(ys)-.2,max(ys)+3.6
    T0=time.time(); g,org=voxels(x0-1.2,x1+1.2,z0-1.2,z1+1.2,lo,hi,v); occ=g>0; free=edt(~occ)*v
    st=.4 if area<160 else .6; C=[]
    for r in W:
        for x in np.arange(r[0]+.2,r[2],st):
            for z in np.arange(r[1]+.2,r[3],st):
                y=fy(x,z)
                if all(free[tuple(((np.array([x,z,y+h])-org)/v).astype(int))]>.2 for h in(.5,.95,1.4)) and not any(abs(x-c[0])<st*.6 and abs(z-c[1])<st*.6 for c in C): C.append((x,z,y))
    C=np.array(C); ps=.55 if area<120 else .9 if area<400 else 1.6; E=[]
    for x in np.arange(x0-.3,x1+.31,ps):
        for z in np.arange(z0-.3,z1+.31,ps):
            y=fy(min(max(x,x0),x1),min(max(z,z0),z1))
            for h in hs:
                i=tuple(((np.array([x,z,y+h])-org)/v).astype(int))
                if all(0<=a<b for a,b in zip(i,g.shape)) and free[i]>max(.17,2.2*v): E.append((x,z,y+h))
    E=np.array(E); print(room,'cells',len(C),'eyes',len(E),'v',v,g.shape,round(time.time()-T0),'s',flush=True)
    ox,oz=R1.OFF[room]; fx=[(np.array([p[0]+ox,p[2]+oz,p[1]]),np.array([q[0]+ox,q[2]+oz,q[1]]),l) for p,q,l in fixed]
    P=np.concatenate([E]+[p[None] for p,_,_ in fx]) if fx else E; far=16 if area<900 else 22; vis=np.zeros((len(P),len(C),3),bool)
    for a in range(0,len(P),40):
        A=np.repeat(P[a:a+40],len(C)*3,0); B=np.tile(np.stack([C+[0,0,h] for h in(.35,.95,1.55)],1).reshape(-1,3),(len(P[a:a+40]),1)); near=np.linalg.norm(A-B,axis=1)<far; w=np.zeros(len(A),bool); w[near]=march(g,org,v,A[near],B[near],.12); vis[a:a+40]=w.reshape(-1,len(C),3)
    V=vis.sum(2)
    def frame(e,look,l):
        d=look-e; d=d/np.linalg.norm(d); r=np.cross(d,[0,0,1]); r/=np.linalg.norm(r); r=-r if False else r; u=np.cross(r,d); F=l/36*2
        def pr(q): q=q-e; w=q@d; w=np.where(w>.3,w,np.nan); return q@r*F/w,q@u*F/w,w                    # x -1..1, y -.5625...5625
        return d,r,u,F,pr
    def score(i,look,l):
        d,r,u,F,pr=frame(P[i],look,l); x,y,w=pr(C+[0,0,.9]); _,y0,_=pr(C+[0,0,.1]); _,y2,_=pr(C+[0,0,1.6]); h=1.68*F/w/1.125; ok=(np.abs(x)<.93)&(y0>-.56)&(y2<.56)&(V[i]>=2); ok|=(np.abs(x)<.9)&(np.abs(y)<.5)&(V[i]>=2)&(h<1.25)
        q=(1 if P[i][2]-fy(min(max(P[i][0],x0),x1),min(max(P[i][1],z0),z1))>1.3 else .85)*np.clip((h-.18)/.27,0,1)*np.where(h>.95,.6,1); return np.where(ok,q,0),ok
    # directions: towards what is visible
    K=[]
    for i in range(len(E)):
        if V[i].astype(bool).sum()<max(4,.04*len(C)): continue
        for a in range(0,360,20):
            for t in(-.02,-.10,-.20,-.32):
                he=E[i][2]-fy(min(max(E[i][0],x0),x1),min(max(E[i][1],z0),z1))
                if he<1.2 and t<-.15 or he>1.3 and t>-.08: continue
                look=E[i]+np.array([math.cos(math.radians(a)),math.sin(math.radians(a)),t])*4
                for l in lens: K.append((i,look,l))
    SC=np.zeros((len(K),len(C)),np.float32); OK=np.zeros((len(K),len(C)),bool)
    for k,(i,q,l) in enumerate(K): SC[k],OK[k]=score(i,q,l)
    have=np.zeros(len(C)); hok=np.zeros(len(C),bool); out=[]
    for j in range(len(fx)):
        s,o=score(len(E)+j,fx[j][1],fx[j][2]); have=np.maximum(have,s); hok|=o; out.append((*fx[j],1))
    gx,gy=np.meshgrid(np.linspace(-.96,.96,25),np.linspace(-.54,.54,14)); print('candidates',len(K),round(time.time()-T0),'s')
    def art(k):
        i,q,l=K[k]; d,r,u,F,pr=frame(P[i],q,l); D=d*F+gx.reshape(-1,1)*r+gy.reshape(-1,1)*u; D/=np.linalg.norm(D,axis=1)[:,None]; A=np.repeat(P[i][None],len(D),0); ds,ob=march(g,org,v,A,A+D*far,0,True)
        near=(ds<1.5).mean(); vnear=(ds<.6).mean(); un,ct=np.unique(ob[ob>0],return_counts=True); div=len(un[ct<120]); sky=(ds>90).mean(); top=(ds.reshape(gx.shape)[9:]<1.2).mean()
        s=min(1,div/90)*.55+.45*min(1,ds[ds<90].std()/3.5 if (ds<90).any() else 0); H=(P[i]+D*ds[:,None])[:,2]; low=((H<lo+.45)&(ds<90)).mean() if hi-lo<4.2 else ((H<P[i][2]-.9)&(ds<90)).mean(); s*=min(1,low/.26); s*=1 if .04<=near<=.30 else .8 if near<.04 else max(.05,1-2.4*(near-.30)); s*=(1-1.2*vnear)*(1-.5*sky)
        m=MM.depth(np.where(ds<90,ds,far*1.6)); q=min(1,m['near'] and 2.2/max(m['near'],.4) or 0)*min(1,m['rng']/6.)*min(1,m['layers']/8.)   # the gate: foreground, depth, layers
        return s*(.25+.75*q), m
    rng=np.random.default_rng(seed)
    while len(out)<nmax and ((~hok).mean()>.025 or have.mean()<.78 or len(out)<3):
        gain=np.maximum(SC-have,0).sum(1)+.7*(OK&~hok).sum(1)
        for p,q,l,_ in out:
            dd=(q-p)/np.linalg.norm(q-p)
            for h_ in(0,): 
                same=np.array([np.linalg.norm(P[i]-p)<1.0 or abs(P[i][2]-p[2])<.2 and False for i,_,_ in K]); gain=gain*np.where(same,.35,1)
        top=np.argsort(-gain)[:140]; best=max(top,key=lambda k: gain[k]*(.35+art(k)[0])); 
        if gain[best]<.02*len(C): break
        i,q,l=K[best]; have=np.maximum(have,SC[best]); hok|=OK[best]; a_,m_=art(best); out.append((P[i],q,l,a_)); print('    cam near%.1f rng%.1f layers%d'%(m_['near'],m_['rng'],m_['layers']),flush=True)
    ox,oz=R1.OFF[room]; res=[]
    for p,q,l,a in out: res.append(((round(float(p[0]-ox),2),round(float(p[2]),2),round(float(p[1]-oz),2)),(round(float(q[0]-ox),2),round(float(q[2]),2),round(float(q[1]-oz),2)),l)); print('   ',res[-1],'art %.2f'%a)
    print('unseen %.1f%% size %.2f'%(100*(~hok).mean(),have.mean()),round(time.time()-T0),'s',flush=True); return res
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--')]; opt={k[2:]:float(x) for k,_,x in(s.partition('=') for s in sys.argv if s.startswith('--') and '=' in s)}
    for room in a[1:]:
        ts=time.time(); I.build(room,a[0]); print('build',round(time.time()-ts)); bpy.context.view_layer.update(); l2=LK.L2.get(room,{}); fixed=l2.get('cams',[]) if '--keep' in sys.argv or room=='m_beds' else l2.get('pre',[])
        res=search(room,int(opt.get('n',6)),fixed,tuple(l2.get('lens',(34,40))),tuple(l2.get('hs',(.65,1.1,1.6,2.2))))
        json.dump(res,open(S+f'pv/find_{room}.json','w'))
        if '--dry' in sys.argv: continue
        I.configure([480,270],6,2); ox,oz=R1.OFF[room]
        for i,(p,q,l) in enumerate(res):
            n=f'f_{room}_{i+1}'; I.CAMERAS[n]=((p[0]+ox,p[1],p[2]+oz),(q[0]+ox,q[1],q[2]+oz),l); I.camera(n); bpy.context.scene.render.filepath=S+f'pv/{n}.exr'; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True)
        q=bpy.context.scene.render; I.configure([1600,900],10,2); q.use_border=q.use_crop_to_border=True; q.border_min_x,q.border_max_x,q.border_min_y,q.border_max_y=.35,.65,.35,.65
        I.camera(f'f_{room}_1'); q.filepath=S+f'pv/fc_{room}.exr'; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); q.use_border=False
        import grade; from PIL import Image; ims=[Image.fromarray(grade.grade(*grade.load(S+f'pv/f_{room}_{i+1}.exr'),**R1.META[room]['look'])) for i in range(len(res))]
        for i,im_ in enumerate(ims): print(f'  {room}{i+1}',MM.line(MM.img(im_)),' '.join(MM.bad(MM.img(im_))),flush=True)
        ims.append(Image.fromarray(grade.grade(*grade.load(S+f'pv/fc_{room}.exr'),**R1.META[room]['look'])))
        print('black%',[int(100*(np.asarray(i.convert('L'))<18).mean()) for i in ims],'bright%',[int(100*(np.asarray(i.convert('L'))>150).mean()) for i in ims])
        o=Image.new('RGB',(480*3,270*-(-len(ims)//3)))
        for i,m_ in enumerate(ims): o.paste(m_,(480*(i%3),270*(i//3)))
        o.save(S+f'pv/F_{room}.png'); print('done',room,round(time.time()-ts),'s',flush=True)
