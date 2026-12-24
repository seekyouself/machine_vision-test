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


HOUSE = np.array([1.265, .952, .640])                            # the colour of the whole game: picture a_win1, chosen by the owner on 24 December
OWN = .16                                                       # how much of its own light colour a place may add to it


def wash_of(x, wash=None):
    """The colour a picture is steeped in: the same old brown everywhere, leaning a little to the picture's own main light."""
    own = own_wash(x, wash)
    w = HOUSE * (1 - OWN) + own * OWN
    return w / (w @ np.array([0.2126, 0.7152, 0.0722]))


def own_wash(x, wash=None):
    """Warm sepia, sick green or cold blue-green, after the main light in the picture."""
    L = np.array([0.2126, 0.7152, 0.0722])
    if wash is None:
        l = (x @ L)[..., None]
        w = np.clip(l, .03, .5) * np.clip((x.max(2) - x.min(2))[..., None] / np.maximum(l, .05), .05, 1)
        c = np.clip((x * w).sum((0, 1)) / w.sum(), 1e-4, None)
        c = c / (c @ L)
        t = np.clip((c[0] - c[2]) / .5, -1, 1)                                    # 1 warm, 0 neutral, -1 cold
        base = np.array([1.17, .975, .70]) * max(t, 0) + np.array([.80, 1.055, 1.00]) * max(-t, 0) + np.array([.96, 1.02, .88]) * (1 - abs(t))
        wash = .75 * base + .25 * np.clip(c, .55, 1.5)
    wash = np.asarray(wash, float)
    return wash / (wash @ L)


def film(x, k, wash=None, mix=.80, clar=.55, lift=.030, grain=1.0):
    """Old print: one wash of colour that also tints the blacks, large areas closer together, small relief stronger, soft highlights, fine grain.
    wash: rgb to force a colour; mix: how far everything goes into it; strong lit colours (fire, blood, signs) keep most of their own."""
    L = np.array([0.2126, 0.7152, 0.0722])
    x = x.astype(np.float32)
    wash, l = wash_of(x, wash), (x @ L)[..., None]
    sat = (x.max(2) - x.min(2))[..., None] / np.maximum(x.max(2)[..., None], .02)
    m = mix * (1 - .30 * smooth(.55, .90, sat) * smooth(.10, .35, l))
    m = m + (1 - m) * (1 - smooth(.0, .16, l)) * .75                              # dark tones have no colour of their own
    m = m * (1 - .85 * smooth(1.95, 2.9, x[..., :1] / np.maximum(x[..., 1:].max(2)[..., None], .012)) * smooth(.03, .08, x[..., :1]))   # but blood stays red
    x = x * (1 - m) + l * wash * m
    q = np.sqrt(np.clip(x @ L, 0, None))[..., None]
    q3 = np.repeat(q, 3, 2).astype(np.float32)
    fine, wide = blur(q3, 1.2 * k)[..., :1], blur(q3, 14 * k)[..., :1]
    t = np.clip(wide + (.28 - wide) * .10 + (fine - wide) * (1 + clar) + (q - fine) * .75, 0, None)
    t = np.where(t > .66, .66 + (1 - np.exp(-(t - .66) * 2.6)) * .20, t)
    x = x * np.clip(t ** 2 / np.maximum(q ** 2, 1e-4), 0, 5)
    hot = np.clip(x - .30, 0, 1).astype(np.float32)
    x = lift * wash + (x + blur(hot, 22 * k) * .28 + blur(hot, 6 * k) * .12) * (1 - lift)
    g = np.repeat(np.random.default_rng(3).normal(0, 1, x.shape[:2])[..., None], 3, 2).astype(np.float32)
    return x + (.45 * g + .9 * blur(g, .7 * k)) * (.0055 + .0045 * (1 - smooth(0, .4, (x @ L)[..., None]))) * grain


def grade(rgb, depth, target=0.15, fog=0.008, sat=1.0, black=0.010, warm=1.0, key=1.0, hue=0.12, sharp=0.0, wash=None, mix=0.80, clar=0.55):
    """Exposes for the lit part of the frame and lets the rest fall to black. target: brightness of that part; fog: haze per metre; warm: split between
    cold shadows and warm highlights; key: how far unlit parts sink; hue: how much all tones lean to the colour of the main light."""
    L, target, sat = np.array([0.2126, 0.7152, 0.0722]), target * 0.54, sat * 1.15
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
    lum=np.clip(img@L,0,1)[...,None]; img=img+(1-lum)**5*0*warm+smooth(.2,.9,lum)*np.array([.016,.004,-.018])*warm
    y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; img=img*(1-.62*np.clip((x**2*.9+y**2*1.1)/2,0,1)**1.05)[...,None]
    img=np.clip(img,0,1); img=np.where(img>.55,.55+(1-np.exp(-(img-.55)*1.7))*.30,img)**(1/2.2)
    img = film(img, w / 1280, wash, mix, clar)
    med = float(np.median(np.clip(img, 1e-3, 1) @ L)); aim = float(np.clip(med, .090, .165)) ** .75 * med ** .25      # every place in the same half-light
    img = np.clip(img, 0, 1) ** float(np.clip(np.log(aim) / np.log(med), .78, 1.35))
    return (np.clip(img,0,1)*255+.5).astype(np.uint8)


LOOKS = {}                                                      # room (camera name without its number) -> settings for grade()


def look(cam):
    return LOOKS.get(cam.rstrip("0123456789"), {})


if __name__ == "__main__":
    Image.fromarray(grade(*load(sys.argv[1]), **look(Path(sys.argv[1]).stem))).save(sys.argv[2])
