"""Turn a raw EXR render into the final plate: fog, bloom, film curve, grade, grain.

    python grade.py <render.exr> <out.png>
"""
import sys
from pathlib import Path

import numpy as np
import OpenEXR
from PIL import Image
from scipy.ndimage import gaussian_filter


def load(path):
    ch = {n: c for part in OpenEXR.File(path, separate_channels=True).parts for n, c in part.channels.items()}
    pick = lambda end: next(c.pixels for n, c in ch.items() if n.endswith(end))
    rgb = np.stack([pick(f"Combined.{c}") for c in "RGB"], -1).astype(np.float32)
    depth = next(c.pixels for n, c in ch.items() if "Depth" in n).astype(np.float32)
    return rgb, depth


def blur(img, sigma):
    return np.stack([gaussian_filter(img[..., i], sigma, mode="nearest", truncate=3) for i in range(3)], -1)


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def grade(rgb, depth, target=0.15, fog=0.008, sat=1.0, black=0.010, warm=1.0, key=1.0, hue=0.30, sharp=0.18):
    """Exposes for the lit part of the frame and lets the rest fall to black. target: brightness of that part; fog: haze per metre; warm: split between
    cold shadows and warm highlights; key: how far unlit parts sink; hue: how much all tones lean to the colour of the main light."""
    L, target, sat = np.array([0.2126, 0.7152, 0.0722]), target * 0.62, sat * 1.15
    h,w=depth.shape;k=w/1920
    l=rgb@L; e=np.clip(target/max(np.percentile(l,86),1e-4),.35,3.2); rgb=rgb*e; lights=np.minimum(rgb,9)
    near,mid,far=blur(lights,5*k),blur(lights,30*k),blur(lights,130*k)
    f=(1-np.exp(-fog*np.maximum(np.minimum(depth,60)-3,0)))[...,None]
    img=rgb*(1-f)+(np.array([.003,.005,.007])+.40*far+.12*mid)*f+.05*near+.055*mid+.03*far
    # pools of light: what gets little light around it sinks further, what is lit stays
    a=(blur(np.minimum(img,2),70*k)@L)[...,None]; m=np.median(a); img=img*(np.clip((a/m),.25,2.2)**(.42*key))
    # one dominant colour per picture: every tone leans to the colour of the main light, its shadows to the cold side
    lum=(img@L)[...,None]; wgt=np.clip(lum,0,1); c=(img*wgt).sum((0,1))/wgt.sum(); c=c/(c@L); img=img*(1-hue)+hue*(lum*(.55*c+.45))
    lum=(img@L)[...,None]; img=lum+(img-lum)*sat
    img=np.maximum(img-black,0); img=img*(2.51*img+.03)/(img*(2.43*img+.59)+.14)
    lum=np.clip(img@L,0,1)[...,None]; img=img+(1-lum)**5*np.array([-.0025,.0006,.004])*warm+smooth(.2,.9,lum)*np.array([.016,.004,-.018])*warm
    y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; img=img*(1-.62*np.clip((x**2*.9+y**2*1.1)/2,0,1)**1.05)[...,None]
    img=np.clip(img,0,1); img=np.where(img>.55,.55+(1-np.exp(-(img-.55)*1.7))*.30,img)**(1/2.2)
    img=img+(img-blur(img.astype(np.float32),1.4*k))*sharp
    img=img+np.random.default_rng(1).normal(0,1,(h,w,1))*(.006+.007*(1-lum))
    return (np.clip(img,0,1)*255+.5).astype(np.uint8)


LOOKS = {}                                                      # room (camera name without its number) -> settings for grade()


def look(cam):
    return LOOKS.get(cam.rstrip("0123456789"), {})


if __name__ == "__main__":
    Image.fromarray(grade(*load(sys.argv[1]), **look(Path(sys.argv[1]).stem))).save(sys.argv[2])
