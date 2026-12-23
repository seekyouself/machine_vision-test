import sys,glob,os; from PIL import Image,ImageDraw
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]; h=w*9//16; r=-(-len(fs)//cols); s=Image.new('RGB',(cols*w,r*h))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((6,4),os.path.basename(f)[:-5],fill=(255,255,0)); s.paste(im,(i%cols*w,i//cols*h))
s.save(out,quality=88)
