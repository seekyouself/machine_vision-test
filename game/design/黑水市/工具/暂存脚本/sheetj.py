import sys
from PIL import Image
n=sys.argv[2:]; c=2; w,h=960,540
W=Image.new('RGB',(w*c,h*((len(n)+c-1)//c)))
for i,k in enumerate(n): W.paste(Image.open(f'out/shots/r_{k}.jpg').resize((w,h)),((i%c)*w,(i//c)*h))
W.save('out/'+sys.argv[1]+'.jpg',quality=88)
