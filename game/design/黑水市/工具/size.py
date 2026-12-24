"""Height of the player on the screen, in % of the frame, per room and camera: python size.py [room ...]"""
import json,glob,sys,numpy as np
R='/home/user/machine_vision-test/game/design/黑水市/房间/'; H={};
for f in ([R+a+'.json' for a in sys.argv[1:]] or glob.glob(R+'*.json')):
    j=json.load(open(f)); C=[]
    for c in j['cams']:
        p=np.array(c['pos'],float); d=np.array(c['look'],float)-p; d/=np.linalg.norm(d); r=np.cross(d,[0,1,0]); r/=np.linalg.norm(r); C.append((c,p,d,r,np.cross(r,d),c['lens']/36*1280))
    hs={c['id']:[] for c in j['cams']}
    for x0,z0,x1,z1 in j['walk']:
        for x in np.arange(x0+.3,x1,.5):
            for z in np.arange(z0+.3,z1,.5):
                b=0
                for c,p,d,r,u,F in C:
                    q=np.array([x,.9,z])-p; w=q@d
                    if w<.8: continue
                    X,Y=q@r*F/w,q@u*F/w
                    if abs(X)<600 and abs(Y)<330: b=max(b,1.68*F/w/720); hs[c['id']].append(1.68*F/w/720)
                if b: H.setdefault(j['id'],[]).append(b)
    if sys.argv[1:]: print(j['id'],{k:f'{np.median(v)*100:.0f}% of {len(v)}' for k,v in hs.items() if v})
v=np.concatenate([x for x in H.values() if isinstance(x,list)]); print('人物占画面高度 中位 %.0f%%  四分位 %.0f%%-%.0f%%  小于25%%的地方 %.0f%%'%(np.median(v)*100,*(np.percentile(v,[25,75])*100),(v<.25).mean()*100))
s=sorted((np.median(x),k) for k,x in H.items() if isinstance(x,list)); print([f'{k}:{a*100:.0f}' for a,k in s])
l=[c['lens'] for f in glob.glob(R+'*.json') for c in json.load(open(f))['cams']]; h=[c['pos'][1] for f in glob.glob(R+'*.json') for c in json.load(open(f))['cams']]; print('焦距',np.percentile(l,[10,50,90]),'机高',np.percentile(h,[10,50,90]))
