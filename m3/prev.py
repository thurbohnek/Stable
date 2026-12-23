import glob,subprocess,numpy as np,cv2,mus
from PIL import Image,ImageDraw,ImageFont
W,H=886,1920;FX='/home/claude/promo/fonts/Unbounded800.ttf';OR=(255,170,50);WH=(255,255,255)
seg=[('pour',2,60),('eaf',4,54),('fut',4,54),('m0',2,36),('m1',2,36),('m3',2,36),('m5',2,36),('m7',0,48),('crowd',0,50),('build',0,60),('launch',12,75),('launch',196,45)]
st=[];t=0
for s in seg:st.append(t);t+=s[2]
N=t;fs={s[0]:sorted(glob.glob('capP/'+s[0]+'/f*.jpg')) for s in seg}
def lab(l):
    ims=[]
    for tx,s,c in l:
        f=ImageFont.truetype(FX,s)
        while f.getlength(tx)>780:s-=2;f=ImageFont.truetype(FX,s)
        b=f.getbbox(tx);im=Image.new('RGBA',(int(b[2]-b[0]+64),int(b[3]-b[1]+40)));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,im.width-1,im.height-1],30,fill=(8,10,18,205));d.text((32-b[0],20-b[1]),tx,font=f,fill=c);ims.append(im)
    w=max(i.width for i in ims);o=Image.new('RGBA',(w,sum(i.height+10 for i in ims)));y=0
    for i in ims:o.alpha_composite(i,((w-i.width)//2,y));y+=i.height+10
    return np.array(o)
T=[(0,1,[('Pour steel',84,OR)]),(1,2,[('Run the whole mill',70,OR)]),(2,3,[('From 1880 to robots',70,OR)]),(3,4,[('Land on Mars',80,OR)]),(4,5,[('40 people',84,OR)]),(5,6,[('5,000 people',84,OR)]),(6,7,[('80,000 people',84,OR)]),(7,9,[('10 million people',74,OR)]),(9,10,[('Build a city ship',74,OR)]),(10,12,[('How far will you go?',70,OR)])]
T=[(st[a],st[b] if b<len(st) else N,lab(l)) for a,b,l in T]
rd=lambda j,k:cv2.cvtColor(cv2.imread(fs[seg[j][0]][min(len(fs[seg[j][0]])-1,seg[j][1]+k)]),cv2.COLOR_BGR2RGB)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-profile:v','high','-level','4.0','-preset','medium','-b:v','11M','-maxrate','12M','-bufsize','12M','-pix_fmt','yuv420p','/tmp/pv.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    j=max(q for q in range(len(seg)) if st[q]<=i);k=i-st[j];img=rd(j,k)
    if j and k<6:a=(k+1)/7;img=cv2.addWeighted(img,a,rd(j-1,seg[j-1][2]+k),1-a,0)
    for a,b,o in T:
        if a<=i<b:
            al=min(1,(i-a+1)/5 if a else 1)*min(1,(b-i)/4);h,w=o.shape[:2];x=(W-w)//2;y=330 if a==st[9] else 1500;q=o[:,:,3:4].astype(np.float32)/255*al;img[y:y+h,x:x+w]=(img[y:y+h,x:x+w]*(1-q)+o[:,:,:3]*q).astype(np.uint8)
    p.stdin.write(img.tobytes())
p.stdin.close();p.wait()
mus.make(N/30,dict(hits=st[:8],crowd=st[8],build=st[9],launch=st[10],boost=st[11],jump=st[11]+20,end=N-20,count=[(a,a+12) for a in st[4:8]]),'/tmp/pv.wav')
subprocess.run('ffmpeg -y -v error -i /tmp/pv.mp4 -i /tmp/pv.wav -c:v copy -af loudnorm=I=-17:TP=-2:LRA=9 -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart out/preview.mp4'.split(),check=True);print(N/30)
