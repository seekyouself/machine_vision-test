import numpy as np, io; from PIL import Image
A='/home/user/machine_vision-test/game/web/assets/'
tot={}
for c in ('police1','street','lab1','ward1','sewer1'):
    a=np.array(Image.open(A+c+'_depth.webp').convert('RGB')).astype(np.uint16); q=(a[...,0]<<8)|a[...,1]
    def size(q):
        b=io.BytesIO(); Image.fromarray(np.dstack([q>>8,q&255,q*0]).astype(np.uint8)).save(b,'WEBP',lossless=True,quality=100,method=6); return b.tell()
    for bits in (16,14,13):
        s=16-bits; r=np.minimum(((q.astype(np.int64)+(1<<s>>1))>>s)<<s,65535).astype(np.uint16); tot.setdefault(bits,[]).append(size(r))
    # split: value of 13 bits as hi 5 / lo 8 so the low channel is smooth
    v=(q>>3); tot.setdefault('13split',[]).append(size(v))
    # log-ish: horizontal+vertical second difference stored
    print(c,{k:v[-1]//1000 for k,v in tot.items()})
print({k:sum(v)//1000 for k,v in tot.items()})
