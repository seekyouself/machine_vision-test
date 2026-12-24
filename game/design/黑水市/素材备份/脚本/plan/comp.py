"""Composition gate straight off the preview EXR (no web build needed). Mirrors look_check.composition()."""
import sys, numpy as np, OpenEXR
from PIL import Image, ImageFilter
CAM = dict(near=2.20, rng=6.0, layers=8, axis=55.0, gradlo=0.70, gradhi=1.70)
def one(name):
    exr, png = f'pv/{name}.exr', f'pv/{name}.png'
    ch = {n: c for part in OpenEXR.File(exr, separate_channels=True).parts for n, c in part.channels.items()}
    d = np.clip(next(c.pixels for n, c in ch.items() if "Depth" in n).astype(np.float32), 0, 200)
    g = Image.open(png).convert('L'); H, W = d.shape
    p5, p95 = np.percentile(d, 5), np.percentile(d, 95)
    a = np.asarray(g, dtype=np.float32)
    sx, sy = np.gradient(a, axis=1), np.gradient(a, axis=0)
    mag = np.hypot(sx, sy); m = mag > np.percentile(mag, 88)
    ang = np.degrees(np.arctan2(sy[m], sx[m])) % 180
    axis = ((np.minimum(np.abs(ang), np.abs(ang-180)) < 12) | (np.abs(ang-90) < 12)).mean()*100
    low = np.asarray(g.filter(ImageFilter.GaussianBlur(min(H, W)//7)), dtype=np.float32)/255
    grad = (np.percentile(low, 95)-np.percentile(low, 5))/max(np.percentile(low, 50), .01)
    hh, _ = np.histogram(np.log(np.clip(d, .3, 80)), bins=24, range=(np.log(.3), np.log(80))); hh = hh/max(hh.sum(), 1)
    lay = int((hh > .05).sum()); rng = p95/max(p5, .01)
    bad = []
    if p5 > CAM['near']: bad.append(f"近景 {p5:.1f}m")
    if rng < CAM['rng']: bad.append(f"纵深 {rng:.1f}")
    if lay < CAM['layers']: bad.append(f"层次 {lay}")
    if axis > CAM['axis']: bad.append(f"正交边 {axis:.0f}%")
    if not CAM['gradlo'] <= grad <= CAM['gradhi']: bad.append(f"光落差 {grad:.2f}")
    print(f"{'√' if not bad else '×'} {name:10s} 近景 {p5:.1f}m 纵深 {rng:5.1f} 层次 {lay} 正交边 {axis:4.0f}% 光落差 {grad:.2f}   " + " / ".join(bad))
for n in sys.argv[1:]: one(n)
