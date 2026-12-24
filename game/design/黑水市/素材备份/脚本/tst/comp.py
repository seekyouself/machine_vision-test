import json,os,sys
import numpy as np
from PIL import Image, ImageFilter
A='/home/user/machine_vision-test/game/web/assets/'
def depth_of(n):
    a=np.asarray(Image.open(A+n+'_depth.webp').convert('RGB')).astype(np.uint16)
    q=(a[...,0]<<8)|a[...,1]; inv=q/8.0/8192.0
    j=json.load(open(A+n+'.json')); near=j.get('near',0.5)
    d=np.where(inv>1e-6, near/np.maximum(inv,1e-6), 1e3)
    return np.clip(d,0,200), j
def comp(n):
    d,j=depth_of(n)
    im=Image.open(A+n+'.webp').convert('RGB'); g=im.convert('L')
    l=np.asarray(g,dtype=np.float32)/255
    H,W=d.shape
    p5,p50,p95=np.percentile(d,[5,50,95])
    rng=p95/max(p5,.01)                                   # 纵深比
    b=int(min(H,W)*.13)
    border=np.concatenate([d[:,:b].ravel(),d[:,-b:].ravel(),d[:b].ravel(),d[-b:].ravel()])
    fg=(border<p5*1.6).mean()                             # 边缘的近景遮挡
    gx=np.asarray(g.filter(ImageFilter.FIND_EDGES),dtype=np.float32)
    sx=np.gradient(np.asarray(g,dtype=np.float32),axis=1); sy=np.gradient(np.asarray(g,dtype=np.float32),axis=0)
    mag=np.hypot(sx,sy); m=mag>np.percentile(mag,88)
    ang=np.degrees(np.arctan2(sy[m],sx[m]))%180
    axis=((np.minimum(np.abs(ang-0),np.abs(ang-180))<12)|(np.abs(ang-90)<12)).mean()   # 水平垂直边占比
    low=np.asarray(g.filter(ImageFilter.GaussianBlur(min(H,W)//7)),dtype=np.float32)/255
    grad=(np.percentile(low,95)-np.percentile(low,5))/max(np.percentile(low,50),.01)   # 大块光的落差
    # 分层：深度直方图里明显的峰
    hh,_=np.histogram(np.log(np.clip(d,.3,80)),bins=24,range=(np.log(.3),np.log(80)))
    hh=hh/hh.sum(); layers=int((hh>0.05).sum())
    return dict(near=p5,far=p95,rng=rng,fg=fg*100,axis=axis*100,grad=grad,layers=layers)
if __name__=='__main__':
    print(f"{'画面':14}{'最近m':>7}{'最远m':>7}{'纵深比':>7}{'近景遮挡%':>9}{'正交边%':>8}{'光落差':>7}{'层次':>5}")
    for n in sys.argv[1:]:
        try: c=comp(n)
        except Exception as e: print(n,'×',e); continue
        print(f"{n:14}{c['near']:7.1f}{c['far']:7.1f}{c['rng']:7.1f}{c['fg']:9.1f}{c['axis']:8.1f}{c['grad']:7.2f}{c['layers']:5d}")
