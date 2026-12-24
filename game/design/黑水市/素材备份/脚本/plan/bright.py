"""bright.py <cam>...: the coordinator's two numbers, measured at 800x450 as the owner plays."""
import sys
import numpy as np
from PIL import Image
for n in sys.argv[1:]:
    im = Image.open(f'pv/{n}.png').convert('RGB').resize((800, 450), Image.LANCZOS)
    l = np.asarray(im, np.float32) @ [.2126, .7152, .0722] / 255
    hi, leg = np.percentile(l, 99.5), (l > .055).mean() * 100
    print(f"{'OK ' if hi >= .16 and leg >= 8 else 'BAD'} {n:10s} 最亮 {hi:.3f}  看得清 {leg:4.1f}%")
