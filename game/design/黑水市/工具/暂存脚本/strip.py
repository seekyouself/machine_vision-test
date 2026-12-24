import sys,glob
from PIL import Image,ImageDraw
S='/tmp/claude-0/s/546979038065/scratchpad/vid/'; out=sys.argv[1]; cols=int(sys.argv[2]); rows=[]
for n in sys.argv[3:]:
    f=sorted(glob.glob(S+f't_{n}/*.jpg')); 
    for i in range(0,len(f),cols): rows.append((n,i,f[i:i+cols]))
w,h=320,180; W=Image.new('RGB',(w*cols,h*len(rows)))
for r,(n,i0,fs) in enumerate(rows):
    for i,f in enumerate(fs):
        W.paste(Image.open(f).resize((w,h)),(i*w,r*h)); ImageDraw.Draw(W).text((i*w+4,r*h+4),f'{n} {i0+i+1}',fill=(255,255,0))
W.save(out,quality=85); print(W.size)
