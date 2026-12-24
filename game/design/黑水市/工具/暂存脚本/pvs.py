import sys
from PIL import Image
n=sys.argv[2:]; W=Image.new('RGB',(1280,360*((len(n)+1)//2)))
for i,k in enumerate(n): W.paste(Image.open(f'out/pv/{k}.png').convert('RGB').resize((640,360)),((i%2)*640,(i//2)*360))
W.save('out/pv/'+sys.argv[1]+'.jpg',quality=88)
