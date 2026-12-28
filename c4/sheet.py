from PIL import Image
import sys
o,n,*f=sys.argv[1:];n=int(n);ims=[Image.open(x).convert('RGB') for x in f]
w,h=270,int(270*ims[0].height/ims[0].width)
s=Image.new('RGB',(w*n,h*((len(f)+n-1)//n)))
for i,m in enumerate(ims):s.paste(m.resize((w,h)),(i%n*w,i//n*h))
s.save(o)
