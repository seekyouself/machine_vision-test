import sys,os,numpy as np
from PIL import Image
for c in sys.argv[1:]:
    p=[x for x in (f'pv/{c}.png',f'/home/user/machine_vision-test/game/web/assets/{c}.webp') if os.path.exists(x)]
    if not p: print(f'{c}: 没有图'); continue
    a=np.asarray(Image.open(p[0]).convert('L'),float)/255
    m,p90,v=np.median(a),np.percentile(a,90),(a>.18).mean()
    print(f"{c:10} 中位 {m:.3f} 亮部 {p90:.3f} 看得见的面积 {v*100:4.1f}%  {'× 太黑' if p90<.16 or v<.08 else ''}")
