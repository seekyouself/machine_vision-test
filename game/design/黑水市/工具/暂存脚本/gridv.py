import json,sys,numpy as np
from PIL import Image,ImageDraw
A='/home/user/machine_vision-test/game/web/assets/'; out=sys.argv[1]; L=sys.argv[2:]; cols=4; w,h=480,270
W=Image.new('RGB',(w*cols,h*((len(L)+cols-1)//cols)))
for i,c in enumerate(L):
    j=json.load(open(A+c+'.json')); Mi=np.linalg.inv(np.array(j['matrix']).reshape(4,4)); im=Image.open(A+c+'.webp').convert('RGB').resize((w,h)); t=np.tan(np.radians(j['fovX'])/2); d=ImageDraw.Draw(im)
    for x in range(-20,12):
        for z in range(-21,6):
            q=Mi@np.array([x,-z,0.02,1])
            if q[2]>-0.6: continue
            u=q[0]/-q[2]/t; v=q[1]/-q[2]/t; X=(u+1)/2*w; Y=(1-v*w/h)/2*h
            if 0<X<w and 0<Y<h and -q[2]<13: d.point((X,Y),fill=(255,255,0)); (x%2==0 and z%2==0) and d.text((X+1,Y-5),f'{x},{z}',fill=(255,255,0))
    d.text((3,3),c,fill=(0,255,255)); W.paste(im,(i%cols*w,i//cols*h))
W.save(out,quality=88)
