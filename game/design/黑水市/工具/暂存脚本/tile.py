import sys
from PIL import Image
o,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); f=[Image.open(p).convert('RGB') for p in sys.argv[4:]]; h=w*9//16; r=-(-len(f)//cols)
S=Image.new('RGB',(cols*w,r*h)); [S.paste(i.resize((w,h),Image.LANCZOS),(k%cols*w,k//cols*h)) for k,i in enumerate(f)]; S.save(o,quality=90)
