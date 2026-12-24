import sys,struct,json,numpy as np
sys.path[:0]=['/home/user/machine_vision-test/game/tools/people','/home/user/machine_vision-test/game/tools/motion']
from retarget import mul,turn; from body import skeleton
b=open('assets/clips.bin','rb').read(); hl=struct.unpack('<I',b[:4])[0]; H=json.loads(b[4:4+hl]); BN=H['bones']; B=skeleton(); par={k:a for k,(a,_) in B.items()}; pos={k:p for k,(_,p) in B.items()}
def clip(n,m=60):
    c=next(c for c in H['clips'] if c['name']==n); o=4+hl+c['at']; q=np.frombuffer(b,'<i2',c['n']*len(BN)*4,o).reshape(c['n'],-1,4)/32767.; h=np.frombuffer(b,'<i2',c['n']*3,o+c['n']*len(BN)*8).reshape(-1,3)/8000.
    x=np.linspace(0,c['n']-1,m+1); i=np.minimum(x.astype(int),c['n']-2); f=(x-i)[:,None]; s=np.where((q[i]*q[i+1]).sum(-1,keepdims=True)<0,-1,1); r=q[i]*(1-f[...,None])+q[i+1]*s*f[...,None]; return r/np.linalg.norm(r,axis=-1,keepdims=True),h[i]*(1-f)+h[i+1]*f
def mix(a,c,w): s=np.where((a[0]*c[0]).sum(-1,keepdims=True)<0,-1,1); q=a[0]*(1-w)+c[0]*s*w; return q/np.linalg.norm(q,axis=-1,keepdims=True),a[1]*(1-w)+c[1]*w
def feet(P):
    q,h=P; o=[]
    for e in 'LR':
        G=q[:,BN.index('hips')]; X=pos['hips']+h; prev='hips'
        for k in ('thigh','shin','foot','toe'): X=X+turn(G,np.tile(pos[k+e]-pos[prev],(len(q),1))); G=mul(G,q[:,BN.index(k+e)]); prev=k+e
        o.append(X)
    return np.stack(o,1)
def info(P):
    f=feet(P); y=f[:-1,:,1]; on=y<y.min(0)+.02; v=-np.diff(f[...,2],axis=0)*60; return np.median(v[on]),on[:,0].mean(),y.min(0),[int(np.argmax(f[:-1,i,2])) for i in (0,1)]
for n in ('walk','jog','sprint','zWalk'): L,d,y,fr=info(clip(n)); print(n,'stride %.2f m duty %.2f low'%(L,d),y.round(3),'front at frame',fr)
for a,c in (('walk','jog'),('walk','sprint'),('idle','jog'),('zWalk','jog')):
    for w in (.2,.35,.5,.65,.8): L,d,y,fr=info(mix(clip(a),clip(c),w)); print(a,c,w,'stride %.2f duty %.2f cycle@3.1 %.2fs @2.75 %.2fs'%(L,d,L/3.1,L/2.75),y.round(3),fr)
