import json,struct,sys,numpy as np
k=sys.argv[1]; b=open(f'assets/people/{k}.bin','rb').read(); n=struct.unpack('<I',b[:4])[0]; h=json.loads(b[4:4+n]); B=h['bones']; names=[x[0] for x in B]; at={x[0]:np.array(x[2]) for x in B}
m=h['meshes'][0]; o=4+n+m['at']; N=m['n']
def take(t,c):
    global o; a=np.frombuffer(b,t,c,o); o+=(a.nbytes+3)//4*4; return a
p=take('<u2',N*3).reshape(-1,3)/65535; uv=take('<u2',N*2); nor=take('i1',N*3); si=take('u1',N*4).reshape(-1,4); sw=take('u1',N*4).reshape(-1,4)
lo,hi=np.array(m['lo']),np.array(m['hi']); p=lo+(hi-lo)*p; dom=si[np.arange(N),sw.argmax(1)]
for bn in sys.argv[2:]:
    q=p[dom==names.index(bn)]-at[bn]; print(bn,len(q),q.min(0).round(3),q.max(0).round(3))
    if bn.startswith('hand'):
        for y in np.arange(-.10,.02,.01):
            s=q[(q[:,1]>y)&(q[:,1]<=y+.01)]
            if len(s): print('  y %.2f x %.3f..%.3f z %.3f..%.3f'%(y,s[:,0].min(),s[:,0].max(),s[:,2].min(),s[:,2].max()))
