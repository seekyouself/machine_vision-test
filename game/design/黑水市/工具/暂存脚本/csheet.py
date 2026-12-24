import sys
from PIL import Image, ImageDraw
out,cols,w,*n=sys.argv[1:]; cols=int(cols); w=int(w); h=w*9//16
s=Image.new('RGB',(cols*w,-(-len(n)//cols)*h)); d=ImageDraw.Draw(s)
for i,f in enumerate(n):
    s.paste(Image.open(f).convert('RGB').resize((w,h)),((i%cols)*w,(i//cols)*h)); d.text(((i%cols)*w+6,(i//cols)*h+4),f.split('/')[-1].split('.')[0],fill='yellow')
s.save(out,quality=86)
