"""try-out of the new print: python grade2.py <exr> <out.png>"""
import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import numpy as np; from grade import load, blur; from PIL import Image
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def grade(rgb, depth, target=.150, fog=.008, sat=1.0, black=.018, warm=1.0):
    h,w=depth.shape; k=w/1920
    lum0=rgb@np.array([.2126,.7152,.0722]); key=np.percentile(lum0,88); ex=np.clip(target/max(key,1e-4),.7,4.0)
    L=np.minimum(rgb*ex,9.0); near,mid,far=blur(L,5*k),blur(L,26*k),blur(L,120*k)
    f=(1-np.exp(-fog*np.maximum(np.minimum(depth,60)-4,0)))[...,None]
    img=rgb*ex*(1-f)+(np.array([.006,.009,.012])+.42*far+.10*mid)*f+.045*near+.05*mid+.035*far
    lum=(img@np.array([.2126,.7152,.0722]))[...,None]
    s=sat*(.70+.36*smooth(.02,.30,lum)-.30*smooth(.8,3.0,lum)); img=np.maximum(lum+(img-lum)*s,0)
    img=np.maximum(img-black,0)                                   # shadows really close
    img=(img*(2.51*img+.03))/(img*(2.43*img+.59)+.14)
    lum=np.clip(img@np.array([.2126,.7152,.0722]),0,1)[...,None]
    img=img+(1-lum)**4*np.array([-.003,.002,.007])*warm+smooth(.25,.9,lum)*np.array([.012,.004,-.012])*warm
    y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; img=img*(1-.46*np.clip((x**2*.9+y**2*1.1)/2,0,1)**1.15)[...,None]
    img=np.clip(img,0,1)**(1/2.2); det=img-blur(img.astype(np.float32),1.1*k*1.5); img=img+det*.55
    g=np.random.default_rng(1).normal(0,1,(h,w,1)); img+=g*(.004+.006*(1-lum)); return (np.clip(img,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__': Image.fromarray(grade(*load(sys.argv[1]))).save(sys.argv[2])
