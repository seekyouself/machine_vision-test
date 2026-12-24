import json
from PIL import Image,ImageDraw
M=json.load(open('photo/act1/m2.json')); n=len(M); im=Image.new('RGB',(8*240,-(-n//8)*190)); d=ImageDraw.Draw(im)
for i,(f,t,dt,_) in enumerate(M):
    x,y=i%8*240,i//8*190; q=Image.open(f).convert('RGB'); q.thumbnail((236,172)); im.paste(q,(x,y+14)); d.text((x,y),f.split('/')[-1][:-4],fill='white')
    if 'sd_' not in f: print(f.split('/')[-1],(t or '')[:80],dt)
im.save('plan/view/act1ph2.png')
