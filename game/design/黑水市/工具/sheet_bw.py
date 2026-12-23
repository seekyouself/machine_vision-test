import sys
from PIL import Image,ImageDraw,ImageFont
out,cols,*it=sys.argv[1:]; cols=int(cols); f=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',24); W,H=640,360
im=Image.new('RGB',(cols*W,-(-len(it)//cols)*(H+36)),'#14110d'); d=ImageDraw.Draw(im)
for i,a in enumerate(it):
    p,n=a.split('=',1); x,y=i%cols*W,i//cols*(H+36); im.paste(Image.open(p).convert('RGB').resize((W,H)),(x,y+36)); d.text((x+8,y+4),n,font=f,fill='#f6ecd4')
im.save(out,quality=88)
