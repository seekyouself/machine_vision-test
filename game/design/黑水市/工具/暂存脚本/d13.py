import sys,numpy as np; from PIL import Image
for f in sys.argv[1:]:
    a=np.array(Image.open(f).convert('RGB')).astype(np.int64); q=(a[...,0]<<8)|a[...,1]; q=np.minimum((q+4)//8*8,65535)
    Image.fromarray(np.dstack([q>>8,q&255,q*0]).astype(np.uint8)).save(f,'WEBP',lossless=True,quality=100,method=6)
