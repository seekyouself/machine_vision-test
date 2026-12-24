"""White-box pictures with true depth, straight from the room files, for every camera that has no picture. usage: ph.py <web dir>"""
import json,glob,os,sys,math,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,N=640,360,.5; web=sys.argv[1]; A=web+'/assets/'; made=0; rooms=0
F=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',26)
for f in sorted(glob.glob(web+'/../design/黑水市/房间/*.json')):
    r=json.load(open(f)); need=[]
    for c in r['cams']:
        try: m=json.load(open(A+c['id']+'.json'))['matrix']; ok=os.path.exists(A+c['id']+'_depth.webp') and os.path.exists(A+c['id']+'.webp') and math.dist((m[0][3],-m[1][3],m[2][3]),(c['pos'][0],c['pos'][2],c['pos'][1]))<.06
        except Exception: ok=False
        if not ok: need.append(c)
    if not need: continue
    rooms+=1; w=np.array(r['walk']); pad=.35; x0,z0=w[:,0].min()-pad,w[:,1].min()-pad; x1,z1=w[:,2].max()+pad,w[:,3].max()+pad; S=.05
    nx,nz=int((x1-x0)/S)+1,int((z1-z0)/S)+1; gx,gz=x0+np.arange(nx)*S,z0+np.arange(nz)*S; free=np.zeros((nz,nx),bool)
    for a in w: free|=((gx>=a[0]-.12)&(gx<=a[2]+.12))[None]&((gz>=a[1]-.12)&(gz<=a[3]+.12))[:,None]
    fy=r.get('floorY') or '0'; js=f"const x0={x0},z0={z0},o=[];for(let j=0;j<{nz};j+=2)for(let i=0;i<{nx};i+=2){{const x=x0+i*{S},z=z0+j*{S};o.push(+((() => ({str(fy).replace('Math.','Math.')}))()).toFixed(3))}}process.stdout.write(JSON.stringify(o))"
    p=subprocess.run(['node','-e',js],capture_output=True,text=True)
    fl=np.array(json.loads(p.stdout)).reshape((nz+1)//2,-1).repeat(2,0).repeat(2,1)[:nz,:nx] if p.returncode==0 else np.zeros((nz,nx))
    edge=np.zeros_like(free); e=int(.3/S); edge[:e]=edge[-e:]=True; edge[:,:e]=edge[:,-e:]=True
    top=fl+np.where(free,0,np.where(edge,3.2,.85))
    for c in need:
        P=np.array(c['pos'],float); d=np.array(c['look'],float)-P; d/=np.linalg.norm(d); R=np.cross(d,[0,1,0]); R/=np.linalg.norm(R); U=np.cross(R,d); tx=18/c['lens']
        X,Y=np.meshgrid((np.arange(W)+.5)/W*2-1,1-(np.arange(H)+.5)/H*2); D=(d+X[...,None]*tx*R+Y[...,None]*tx*H/W*U).astype(np.float32)
        Z=np.full((H,W),40.); sh=np.full((H,W),.07); done=np.zeros((H,W),bool); s=.3
        while s<40 and not done.all():
            q=P+D*s; i=((q[...,0]-x0)/S).astype(int); j=((q[...,2]-z0)/S).astype(int); inn=(i>=0)&(j>=0)&(i<nx)&(j<nz); i2,j2=np.clip(i,0,nx-1),np.clip(j,0,nz-1)
            t=np.where(inn,top[j2,i2],-9); hit=~done&(q[...,1]<t)&((s>.9)|free[j2,i2])
            if hit.any():
                isf=free[j2,i2]; g=(np.abs(q[...,0]%1-.5)>.48)|(np.abs(q[...,2]%1-.5)>.48); tp=(t-q[...,1])<.05
                v=np.where(isf,np.where(g,.34,.27),np.where(tp,.66,np.where(edge[j2,i2],.42,.50))); Z=np.where(hit,s,Z); sh=np.where(hit,v,sh); done|=hit
            s*=1.012; s+=.004
        sh*=np.clip(1.2-Z/30,.3,1.1); q=np.clip(np.round(N/np.maximum(Z,N)*8192)*8,0,65535).astype(np.uint16)
        Image.fromarray(np.dstack([q>>8,q&255,np.zeros_like(q)]).astype(np.uint8)).save(A+c['id']+'_depth.webp',lossless=True)
        im=Image.fromarray((np.clip(sh,0,1)[...,None]*[255,250,240]).astype(np.uint8)).resize((1280,720),1); ImageDraw.Draw(im).text((24,20),r['name']+'  白模',font=F,fill=(165,155,130)); im.save(A+c['id']+'.webp',quality=75)
        M=[[R[0],U[0],-d[0],P[0]],[-R[2],-U[2],d[2],-P[2]],[R[1],U[1],-d[1],P[1]],[0,0,0,1]]
        json.dump(dict(matrix=np.array(M,float).tolist(),fovX=2*math.degrees(math.atan(tx)),size=[1280,720],near=N,placeholder=True),open(A+c['id']+'.json','w')); made+=1
print('白模',made,'张，涉及',rooms,'间')
