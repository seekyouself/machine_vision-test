import sys
from PIL import Image
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); f=sys.argv[4:]; h=w*9//16
W=Image.new('RGB',(cols*w,-(-len(f)//cols)*h))
for i,p in enumerate(f): W.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),((i%cols)*w,i//cols*h))
W.save(out,quality=88)
