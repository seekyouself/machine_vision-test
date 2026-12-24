import sys
from PIL import Image,ImageDraw
out,cols,*L=sys.argv[1:]; cols=int(cols); w,h=480,270
im=Image.new('RGB',(cols*w,-(-len(L)//cols)*(h+18)))
for i,n in enumerate(L):
    x,y=i%cols*w,i//cols*(h+18); im.paste(Image.open(f'pv/{n}.png').convert('RGB').resize((w,h)),(x,y+18)); ImageDraw.Draw(im).text((x+4,y+3),n,fill='white')
im.save(out)
