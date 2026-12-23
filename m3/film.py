import sys,os,glob,subprocess,numpy as np,cv2,json
from PIL import Image,ImageDraw,ImageFont
import mus
W,H=1080,1920;C='cap/';FX='/home/claude/promo/fonts/Unbounded800.ttf';FB='/home/claude/promo/fonts/Barlow700.ttf';OR=(255,170,50);WH=(255,255,255)
VAR=sys.argv[1] if len(sys.argv)>1 else 'A';STILL=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
ap=[('pour',2,45),('eaf',12,30),('fut',14,30)];ms=[('m0',4,30),('m1',4,30),('m3',4,30),('m5',4,30),('m7',0,45)]
tail=[('crowd',0,30),('build',0,60),('launch',12,75),('launch',196,45),('jump',28,45),('jump',73,75)]
seg=ap+ms+tail
st=[];t=0
for s in seg:st.append(t);t+=s[2]
N=t;ix={('launch2' if s[0]=='launch' and s[1]>100 else 'end' if s==tail[-1] else s[0]):a for s,a in zip(seg,st)}
fs={s[0]:sorted(glob.glob(C+s[0]+'/f*.jpg')) for s in seg}
def fit(font,size,txt,mx):
    f=ImageFont.truetype(font,size)
    while f.getlength(txt)>mx:size-=2;f=ImageFont.truetype(font,size)
    return f
def lab(lines):# [(text,size,color)] big outlined text on soft plate
    ims=[]
    for tx,s,c in lines:
        f=fit(FX,s,tx,930);b=f.getbbox(tx);im=Image.new('RGBA',(int(b[2]-b[0]+76),int(b[3]-b[1]+46)),(0,0,0,0));d=ImageDraw.Draw(im)
        d.rounded_rectangle([0,0,im.width-1,im.height-1],36,fill=(8,10,18,190));d.text((38-b[0],23-b[1]),tx,font=f,fill=c);ims.append(im)
    w=max(i.width for i in ims);h=sum(i.height for i in ims)+12*(len(ims)-1);o=Image.new('RGBA',(w,h));y=0
    for i in ims:o.alpha_composite(i,((w-i.width)//2,y));y+=i.height+12
    return np.array(o)
_c={}
def L(*l):
    if l not in _c:_c[l]=lab(l)
    return _c[l]
def over(img,o,cx,y,a=1,s=1):
    if a<=0:return
    if abs(s-1)>.003:o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
    h,w=o.shape[:2];x=int(cx-w/2);y=int(y);x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h);q=o[y0-y:y1-y,x0-x:x1-x];al=q[:,:,3:4].astype(np.float32)/255*a
    img[y0:y1,x0:x1]=(img[y0:y1,x0:x1]*(1-al)+q[:,:,:3]*al).astype(np.uint8)
def pop(i,a,b):# alpha, scale at frame i of a..b
    if not a<=i<b:return 0,1
    k=min(1,(i-a+1)/5);return (1 if a==0 else k)*min(1,(b-i)/4),1+.18*(1-k)**2 if a else 1
def end():
    o=Image.new('RGBA',(W,1100));d=ImageDraw.Draw(o);ic=Image.open('/home/claude/release/icons/molten-512.png').convert('RGBA').resize((290,290),Image.LANCZOS);m=Image.new('L',(290,290));ImageDraw.Draw(m).rounded_rectangle([0,0,289,289],64,fill=255);ic.putalpha(m)
    o.alpha_composite(ic,(395,0));d.text((540,345),'Molten Mill Idle',font=fit(FX,88,'Molten Mill Idle',960),fill=WH,anchor='ma',stroke_width=8,stroke_fill=(8,10,24))
    f=ImageFont.truetype(FX,56);tx='FREE';d.text((540,480),'Start with 1 furnace.',font=ImageFont.truetype(FB,64),fill=(255,205,130),anchor='ma',stroke_width=6,stroke_fill=(8,10,24))
    t='FREE on iPhone & Android';f=fit(FX,56,t,860);w=f.getlength(t);d.rounded_rectangle([540-w/2-44,600,540+w/2+44,716],58,fill=OR);d.text((540,658),t,font=f,fill=(20,14,6),anchor='mm')
    d.text((540,770),'studio.grane',font=ImageFont.truetype(FB,46),fill=(225,230,245),anchor='ma',stroke_width=5,stroke_fill=(8,10,24));return np.array(o)
EN=end()
pops=[3,40,5000,80000,10000000]
def fmtn(v):return f'{int(v):,}'
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);R=np.hypot(xx-540,(yy-900));Rm=R.max()
def src(j,k):
    s=seg[j];return cv2.cvtColor(cv2.imread(fs[s[0]][max(0,min(len(fs[s[0]])-1,s[1]+k))]),cv2.COLOR_BGR2RGB)
def frame(i):
    j=max(q for q in range(len(seg)) if st[q]<=i);k=i-st[j];nm=seg[j][0];img=src(j,k)
    if nm in('m1','m3','m5','m7') and k<9:# the new Mars spreads from the middle
        old=src(j-1,seg[j-1][2]+k);r=Rm*((k+1)/9)**1.3;m=np.clip((r-R)/70,0,1)[:,:,None];rim=np.clip(1-abs(r-R)/60,0,1)[:,:,None]*.75
        img=(old*(1-m)+img*m);img=np.clip(img+rim*np.array([255,215,150])*1.0,0,255).astype(np.uint8)
    elif j and k<6 and not(nm=='jump' and j==len(seg)-1):
        z=1+.10*(1-k/6)**2;M=np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]]);img=cv2.warpAffine(img,M,(W,H));f=(.5 if nm in('m0','launch','jump') else .28)*(1-k/6)**2;img=cv2.addWeighted(img,1-f,np.full_like(img,255),f,0)
    img=np.ascontiguousarray(img)
    a,s=pop(i,0,ix['m0']);over(img,L(('How far can',84,WH),('1 furnace go?',104,OR)),540,215,a,s)
    for x,y,t in((0,ix['eaf'],'1 furnace'),(ix['eaf'],ix['fut'],'1 steel mill'),(ix['fut'],ix['m0'],'Robots. Then…')):
        a,s=pop(i,x,y);over(img,L((t,100,WH)),540,1330,a,s)
    if ix['m0']<=i<ix['crowd']:
        q=[p for p in range(5) if st[3+p]<=i][-1];k2=i-st[3+q];n=pops[q]
        if q and k2<14:lo=pops[q-1];n=int(np.exp(np.log(lo)+(np.log(pops[q])-np.log(lo))*(k2+1)/14));n=pops[q] if k2>=13 else n
        s=1+.22*max(0,1-k2/7)**2;tx='10 million' if n>=1e7 else fmtn(n)
        over(img,L(('PEOPLE ON MARS',58,WH)),540,190,1);o=L((tx,170 if n<1e7 else 150,OR));over(img,o,540,300-(s-1)*o.shape[0]/2,1,s)
    for x,y,t in((ix['crowd'],ix['build'],(('Too crowded.',104,WH),)),(ix['build'],ix['launch'],(('So we build',90,WH),('a city ship',104,OR))),(ix['launch']+4,ix['launch2'],(('1.4 million',112,OR),('people on board',80,WH))),(ix['launch2'],ix['end'],(('Where would',88,WH),('YOU send them?',104,OR)))):
        a,s=pop(i,x,y);over(img,L(*t),540,250,a,s)
    if i>=ix['end']:
        k3=i-ix['end'];e=1-(1-min(1,k3/9))**3;img=(img*(1-.3*e)).astype(np.uint8);over(img,EN[:460],540,150+50*(1-e),e);over(img,EN[460:],540,1190-50*(1-e),e)
    return np.ascontiguousarray(img)
if STILL:
    for q in STILL:cv2.imwrite(f'/tmp/fs/{q:04d}.jpg',cv2.cvtColor(frame(q),cv2.COLOR_RGB2BGR))
    print(N,ix);sys.exit()
v='/tmp/m3v.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',v],stdin=subprocess.PIPE)
for i in range(N):p.stdin.write(frame(i).tobytes())
p.stdin.close();p.wait()
mus.make(N/30,dict(hits=st[:8],crowd=ix['crowd'],build=ix['build'],launch=ix['launch'],boost=ix['launch2'],jump=ix['jump'],end=ix['end'],count=[(a,a+14) for a in st[4:8]]),'/tmp/m3a.wav')
subprocess.run(['ffmpeg','-y','-v','error','-i',v,'-i','/tmp/m3a.wav','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','molten-how-far.mp4'],check=True);print(N/30,ix)
