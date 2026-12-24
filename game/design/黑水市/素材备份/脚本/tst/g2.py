import sys; sys.path.insert(0,'/home/user/machine_vision-test/game/tools')
import numpy as np; from grade import *
from PIL import Image
L=np.array([.2126,.7152,.0722])
def g2(rgb,depth,target=.085,fog=.010,sat=1.15,warm=1.0,key=1.0,hue=.30,sharp=.18):
    h,w=depth.shape;k=w/1920
    l=rgb@L; e=np.clip(target/max(np.percentile(l,86),1e-4),.35,3.2); rgb=rgb*e; lights=np.minimum(rgb,9)
    near,mid,far=blur(lights,5*k),blur(lights,30*k),blur(lights,130*k)
    f=(1-np.exp(-fog*np.maximum(np.minimum(depth,60)-3,0)))[...,None]
    img=rgb*(1-f)+(np.array([.003,.005,.007])+.40*far+.12*mid)*f+.05*near+.055*mid+.03*far
    # pools of light: what gets little light around it sinks further, what is lit stays
    a=(blur(np.minimum(img,2),70*k)@L)[...,None]; m=np.median(a); img=img*(np.clip((a/m),.25,2.2)**(.42*key))
    # one dominant colour per picture: every tone leans to the colour of the main light, its shadows to the cold side
    lum=(img@L)[...,None]; wgt=np.clip(lum,0,1); c=(img*wgt).sum((0,1))/wgt.sum(); c=c/(c@L); img=img*(1-hue)+hue*(lum*(.55*c+.45)*1.0+0)*1.0
    lum=(img@L)[...,None]; img=lum+(img-lum)*sat
    img=np.maximum(img-.010,0); img=img*(2.51*img+.03)/(img*(2.43*img+.59)+.14)
    lum=np.clip(img@L,0,1)[...,None]; img=img+(1-lum)**5*np.array([-.0025,.0006,.004])*warm+smooth(.2,.9,lum)*np.array([.016,.004,-.018])*warm
    y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; img=img*(1-.62*np.clip((x**2*.9+y**2*1.1)/2,0,1)**1.05)[...,None]
    img=np.clip(img,0,1); img=np.where(img>.55,.55+(1-np.exp(-(img-.55)*1.7))*.30,img)**(1/2.2)
    img=img+(img-blur(img.astype(np.float32),1.4*k))*sharp
    img=img+np.random.default_rng(1).normal(0,1,(h,w,1))*(.006+.007*(1-lum))
    return (np.clip(img,0,1)*255+.5).astype(np.uint8)
def st(im):
    im=im.astype(float)/255; l=im@L; hi=im.max(2); s=(hi-im.min(2))/np.maximum(hi,1e-3); return 'median %.3f <.04 %.2f <.1 %.2f >.5 %.3f sat %.2f p99 %.2f'%(np.median(l),(l<.04).mean(),(l<.1).mean(),(l>.5).mean(),s[l>.08].mean(),np.percentile(l,99))
if __name__=='__main__':
    for n in sys.argv[1:]:
        r,d=load(f'pv/{n}.exr'); a=grade(r,d,**look(n)); b=g2(r,d); print(n,'\n  old',st(a),'\n  new',st(b)); Image.fromarray(a).save(f'tst/o_{n}.png'); Image.fromarray(b).save(f'tst/n_{n}.png')
