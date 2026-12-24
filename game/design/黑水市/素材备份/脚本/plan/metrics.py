"""The gate of 美术规范 on a picture we have in hand: surface numbers from the image, camera numbers from a depth array."""
import numpy as np
from PIL import Image, ImageFilter
LIM=dict(detail=4.80,mid=5.20,flat=66.0,p50lo=0.075,p50hi=0.200,near=2.20,rng=6.0,layers=8,axis=55.0,gradlo=0.70,gradhi=1.70)
def img(im):
    if isinstance(im,str): im=Image.open(im)
    im=im.convert('RGB'); g=im.convert('L'); a=np.asarray(g,np.float32)/255
    b2=np.asarray(g.filter(ImageFilter.GaussianBlur(2)),np.float32)/255; b10=np.asarray(g.filter(ImageFilter.GaussianBlur(10)),np.float32)/255
    hi,mid=a-b2,b2-b10; l=np.asarray(im,np.float32)/255@[.2126,.7152,.0722]
    sx=np.gradient(np.asarray(g,np.float32),axis=1); sy=np.gradient(np.asarray(g,np.float32),axis=0)
    m=np.hypot(sx,sy)>np.percentile(np.hypot(sx,sy),88); ang=np.degrees(np.arctan2(sy[m],sx[m]))%180
    axis=((np.minimum(np.abs(ang),np.abs(ang-180))<12)|(np.abs(ang-90)<12)).mean()*100
    H,W=a.shape; low=np.asarray(g.filter(ImageFilter.GaussianBlur(min(H,W)//7)),np.float32)/255
    grad=(np.percentile(low,95)-np.percentile(low,5))/max(np.percentile(low,50),.01)
    return dict(detail=hi.std()*100,mid=mid.std()*100,flat=(np.abs(hi)<.012).mean()*100,p1=float(np.percentile(l,1)),p50=float(np.percentile(l,50)),axis=axis,grad=grad)
def depth(d):
    d=np.clip(np.asarray(d,np.float64),.3,200); p5,p95=np.percentile(d,5),np.percentile(d,95)
    hh,_=np.histogram(np.log(np.clip(d,.3,80)),bins=24,range=(np.log(.3),np.log(80))); hh=hh/max(hh.sum(),1)
    return dict(near=float(p5),far=float(p95),rng=float(p95/max(p5,.01)),layers=int((hh>.05).sum()))
def bad(s):
    b=[]
    if s.get('detail',9)<LIM['detail'] and s.get('mid',9)<LIM['mid']: b.append('flat%.2f/%.2f'%(s['detail'],s['mid']))
    if s.get('flat',0)>LIM['flat'] and s.get('mid',9)<LIM['mid']: b.append('notex%.0f'%s['flat'])
    if s.get('p50',.1)<LIM['p50lo']: b.append('dark%.3f'%s['p50'])
    if s.get('p50',.1)>LIM['p50hi']: b.append('bright%.3f'%s['p50'])
    if s.get('p1',0)>.06: b.append('noblack%.3f'%s['p1'])
    if s.get('near',0)>LIM['near']: b.append('nofg%.1f'%s['near'])
    if s.get('rng',99)<LIM['rng']: b.append('shallow%.1f'%s['rng'])
    if s.get('layers',99)<LIM['layers']: b.append('layers%d'%s['layers'])
    if s.get('axis',0)>LIM['axis']: b.append('square%.0f'%s['axis'])
    if s.get('grad',1)<LIM['gradlo']: b.append('lightflat%.2f'%s['grad'])
    if s.get('grad',1)>LIM['gradhi']: b.append('lightharsh%.2f'%s['grad'])
    return b
def line(s): return 'det%.1f mid%.1f notex%.0f%% p50%.3f p1%.3f near%.1f rng%.1f lay%d ax%.0f%% grad%.2f'%(s.get('detail',0),s.get('mid',0),s.get('flat',0),s.get('p50',0),s.get('p1',0),s.get('near',0),s.get('rng',0),s.get('layers',0),s.get('axis',0),s.get('grad',0))
