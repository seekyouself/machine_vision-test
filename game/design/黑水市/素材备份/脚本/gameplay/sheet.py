import sys; from PIL import Image
o,n,*f=sys.argv[1:]; n=int(n); w=1280//n; h=w*9//16; im=Image.new('RGB',(w*n,h*((len(f)+n-1)//n)))
for i,p in enumerate(f): im.paste(Image.open(p).convert('RGB').resize((w,h)),(i%n*w,i//n*h))
im.save(o)
