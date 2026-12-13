import sys,glob
from PIL import Image
d=sys.argv[1];idx=[int(x) for x in sys.argv[2].split(',')];o=sys.argv[3]
fs=sorted(glob.glob(d+'/f*.jpg'))
ims=[Image.open(fs[min(i,len(fs)-1)]).resize((360,640)) for i in idx]
W=Image.new('RGB',(360*len(ims),640));[W.paste(m,(i*360,0)) for i,m in enumerate(ims)];W.save(o,quality=85)
