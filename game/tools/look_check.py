"""画面闸门（机位 + 材质）：按基准（后巷 alley2、公寓走廊 a_win1）检查一张画面够不够细。
用法：python3 tools/look_check.py <图名或路径> ...     例：python3 tools/look_check.py m_arcade2 hotel1
不合格的不要标 look2，也不要进正式渲染。"""
import sys, os
from PIL import Image, ImageFilter
import json
import numpy as np

A = os.path.join(os.path.dirname(__file__), '..', 'web', 'assets')
LIM = dict(detail=4.80, mid=5.20, flat=66.0, p50lo=0.075, p50hi=0.200)
# 构图门槛，按用户指定的基准（后巷 alley2、公寓走廊 a_win1）定
CAM = dict(near=2.20, rng=6.0, layers=8, axis=55.0, gradlo=0.70, gradhi=1.70)


def composition(name):
    """从深度图算机位：近景距离、纵深比、层次、正交边占比、大块光落差。"""
    dp = os.path.join(A, name + '_depth.webp'); jp = os.path.join(A, name + '.json')
    if not (os.path.exists(dp) and os.path.exists(jp)):
        return None
    a = np.asarray(Image.open(dp).convert('RGB')).astype(np.uint16)
    inv = (((a[..., 0] << 8) | a[..., 1]) / 8.0) / 8192.0
    near0 = json.load(open(jp)).get('near', 0.5)
    d = np.clip(np.where(inv > 1e-6, near0 / np.maximum(inv, 1e-6), 1e3), 0, 200)
    g = Image.open(os.path.join(A, name + '.webp')).convert('L')
    H, W = d.shape
    p5, p95 = np.percentile(d, 5), np.percentile(d, 95)
    sx = np.gradient(np.asarray(g, dtype=np.float32), axis=1)
    sy = np.gradient(np.asarray(g, dtype=np.float32), axis=0)
    mag = np.hypot(sx, sy); m = mag > np.percentile(mag, 88)
    ang = np.degrees(np.arctan2(sy[m], sx[m])) % 180
    axis = ((np.minimum(np.abs(ang), np.abs(ang - 180)) < 12) | (np.abs(ang - 90) < 12)).mean() * 100
    low = np.asarray(g.filter(ImageFilter.GaussianBlur(min(H, W) // 7)), dtype=np.float32) / 255
    grad = (np.percentile(low, 95) - np.percentile(low, 5)) / max(np.percentile(low, 50), .01)
    hh, _ = np.histogram(np.log(np.clip(d, .3, 80)), bins=24, range=(np.log(.3), np.log(80)))
    hh = hh / max(hh.sum(), 1)
    return dict(near=p5, far=p95, rng=p95 / max(p5, .01), layers=int((hh > .05).sum()), axis=axis, grad=grad)

def stats(p):
    im = Image.open(p).convert('RGB')
    g = im.convert('L')
    a = np.asarray(g, dtype=np.float32) / 255
    b2 = np.asarray(g.filter(ImageFilter.GaussianBlur(2)), dtype=np.float32) / 255
    b10 = np.asarray(g.filter(ImageFilter.GaussianBlur(10)), dtype=np.float32) / 255
    hi, mid = a - b2, b2 - b10
    c = np.asarray(im, dtype=np.float32) / 255
    l = c @ [.2126, .7152, .0722]
    return dict(detail=hi.std() * 100, mid=mid.std() * 100, flat=(np.abs(hi) < .012).mean() * 100,
                p1=np.percentile(l, 1), p50=np.percentile(l, 50))

def check(name):
    p = name if os.path.exists(name) else os.path.join(A, name + '.webp')
    if not os.path.exists(p):
        return name, ['找不到图'], None
    s = stats(p)
    bad = []
    if s['detail'] < LIM['detail'] and s['mid'] < LIM['mid']:
        bad.append(f"表面太平：细节 {s['detail']:.2f}（要 {LIM['detail']}）中频 {s['mid']:.2f}（要 {LIM['mid']}）")
    if s['flat'] > LIM['flat'] and s['mid'] < LIM['mid']:
        bad.append(f"无纹理面积 {s['flat']:.0f}%（要 {LIM['flat']:.0f}% 以下）")
    if s['p50'] < LIM['p50lo']:
        bad.append(f"整体太暗：中位亮度 {s['p50']:.3f}（要 {LIM['p50lo']}以上）")
    if s['p50'] > LIM['p50hi']:
        bad.append(f"整体太亮：中位亮度 {s['p50']:.3f}（要 {LIM['p50hi']}以下）")
    if s['p1'] > .060:
        bad.append(f"黑不下去：最暗 1% 为 {s['p1']:.3f}（要 0.060 以下）")
    c = composition(os.path.splitext(os.path.basename(p))[0])
    if c:
        s.update(c)
        if c['near'] > CAM['near']:
            bad.append(f"没有近景：最近的东西在 {c['near']:.1f} 米（要 {CAM['near']} 米以内，拿门框、柱子、栏杆、家具压住画面一角）")
        if c['rng'] < CAM['rng']:
            bad.append(f"纵深不够：最远／最近 = {c['rng']:.1f}（要 {CAM['rng']} 以上，机位要看得到远处）")
        if c['layers'] < CAM['layers']:
            bad.append(f"层次太少：深度上只有 {c['layers']} 层（要 {CAM['layers']} 层以上）")
        if c['axis'] > CAM['axis']:
            bad.append(f"机位正对着墙：正交边占 {c['axis']:.0f}%（要 {CAM['axis']:.0f}% 以下，斜过来，让墙角成对角线）")
        if c['grad'] < CAM['gradlo']:
            bad.append(f"光太平：画面大块明暗落差 {c['grad']:.2f}（要 {CAM['gradlo']} 以上，要有亮区和暗区）")
        if c['grad'] > CAM['gradhi']:
            bad.append(f"光太冲：画面大块明暗落差 {c['grad']:.2f}（要 {CAM['gradhi']} 以下，一边全白了）")
    return name, bad, s

if __name__ == '__main__':
    args = sys.argv[1:] or ['alley2', 'a_win1']
    n_bad = 0
    for a in args:
        name, bad, s = check(a)
        if s is None:
            print(f"? {name}: 找不到图"); n_bad += 1; continue
        mark = '×' if bad else '√'
        cam = (f"  近景 {s['near']:.1f}m  纵深 {s['rng']:.1f}  层次 {s['layers']}  正交边 {s['axis']:.0f}%  光落差 {s['grad']:.2f}") if 'near' in s else ''
        print(f"{mark} {name:14} 细节 {s['detail']:.2f}  中频 {s['mid']:.2f}  无纹理 {s['flat']:.0f}%  中位亮度 {s['p50']:.3f}{cam}")
        for b in bad:
            print('    -', b)
        n_bad += bool(bad)
    print(f"\n{len(args) - n_bad}/{len(args)} 通过。基准：后巷 alley2、公寓走廊 a_win1。")
    sys.exit(1 if n_bad else 0)
