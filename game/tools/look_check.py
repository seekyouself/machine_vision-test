"""画面闸门：按基准（后巷 alley2、公寓走廊 a_win1）检查一张画面够不够细。
用法：python3 tools/look_check.py <图名或路径> ...     例：python3 tools/look_check.py m_arcade2 hotel1
不合格的不要标 look2，也不要进正式渲染。"""
import sys, os
from PIL import Image, ImageFilter
import numpy as np

A = os.path.join(os.path.dirname(__file__), '..', 'web', 'assets')
LIM = dict(detail=4.80, mid=5.20, flat=66.0, dark=0.015, p50lo=0.075, p50hi=0.200)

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
    return name, bad, s

if __name__ == '__main__':
    args = sys.argv[1:] or ['alley2', 'a_win1']
    n_bad = 0
    for a in args:
        name, bad, s = check(a)
        if s is None:
            print(f"? {name}: 找不到图"); n_bad += 1; continue
        mark = '×' if bad else '√'
        print(f"{mark} {name:14} 细节 {s['detail']:.2f}  中频 {s['mid']:.2f}  无纹理 {s['flat']:.0f}%  中位亮度 {s['p50']:.3f}")
        for b in bad:
            print('    -', b)
        n_bad += bool(bad)
    print(f"\n{len(args) - n_bad}/{len(args)} 通过。基准：后巷 alley2、公寓走廊 a_win1。")
    sys.exit(1 if n_bad else 0)
