# App preview 886x1920 + website/YouTube trailer 1280x720, from cap/, game sound + music
import sys,glob,json,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'/home/claude/promo/tools')
from music2 import *
W,H=886,1920;FX='/home/claude/promo/fonts/Unbounded800.ttf';OR=(255,204,0);WH=(255,255,255)
hits=json.load(open('cap/block.json'));sb=70
seg=[('big',0,110,'How much rock can it eat?'),('block',sb,150,'Too big? Break it'),('jaw',40,110,'Fill the jaw to the top'),('cone',10,100,'Cone crushers'),('hsi',10,80,'Impact crushers'),('yard',45,125,'Build your whole quarry')]
if __name__=='__main__':
    st=list(np.cumsum([0]+[s[2] for s in seg]));N=st[-1]
    def lab(tx):
        s=54;f=ImageFont.truetype(FX,s);ws=tx.split(' ');L=[tx]
        if f.getlength(tx)>760:
            k=min(range(1,len(ws)),key=lambda k:abs(len(' '.join(ws[:k]))-len(' '.join(ws[k:]))));L=[' '.join(ws[:k]),' '.join(ws[k:])]
        w=int(max(f.getlength(l) for l in L)+70);im=Image.new('RGBA',(w,len(L)*68+40));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,w-1,im.height-1],30,fill=(8,10,18,215))
        for i,l in enumerate(L):d.text((w/2,20+i*68+34),l,font=f,fill=OR if i==len(L)-1 else WH,anchor='mm')
        return np.array(im)
    LB=[lab(s[3]) for s in seg]
    rd=lambda j,k:cv2.cvtColor(cv2.imread(f'cap/{seg[j][0]}/f{seg[j][1]+k:05d}.jpg'),cv2.COLOR_BGR2RGB)
    still=len(sys.argv)>1 and sys.argv[1]=='still'
    p=None if still else subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-profile:v','high','-level','4.0','-preset','medium','-b:v','11M','-maxrate','12M','-bufsize','12M','-pix_fmt','yuv420p','/tmp/pv.mp4'],stdin=subprocess.PIPE)
    S0=[]
    for i in ([s+50 for s in st[:-1]] if still else range(N)):
        j=max(q for q in range(len(seg)) if st[q]<=i);k=i-st[j];img=rd(j,k)
        if j and k<5:img=cv2.addWeighted(img,(k+1)/6,rd(j-1,seg[j-1][2]-1),1-(k+1)/6,0)
        o=LB[j];al=min(1,(k+1)/5 if j else 1)*min(1,(seg[j][2]-k)/4);h,w=o.shape[:2];x=(W-w)//2;y=1500;q=o[:,:,3:]/255*al;img[y:y+h,x:x+w]=(img[y:y+h,x:x+w]*(1-q)+o[:,:,:3]*q).astype(np.uint8)
        S0.append(img) if still else p.stdin.write(img.tobytes())
    if still:cv2.imwrite('/tmp/pvs.png',cv2.cvtColor(cv2.resize(np.hstack(S0),None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR));sys.exit()
    p.stdin.close();p.wait()
    dur=N/30;n=int(dur*SR);g=np.zeros((n,2));rms=lambda a:np.sqrt((a**2).mean())+1e-9
    for j,s in enumerate(seg):
        a=np.fromfile(f'cap/{s[0]}/a.raw','<i2').reshape(-1,2)/32768;sg=json.load(open(f'cap/{s[0]}/seg.json'))
        f0=0;t0=0
        for x in sg:
            if s[1]<f0+x[2]:t0=x[0]+(s[1]-f0)/30;break
            f0+=x[2]
        q=a[int(t0*SR):int((t0+s[2]/30)*SR)].copy();print(s[0],q.shape,round(float(rms(q)),4));q*=min(4,.09/rms(q));e=int(.06*SR);q[:e]*=np.linspace(0,1,e)[:,None];q[-e:]*=np.linspace(1,0,e)[:,None]
        o=int(st[j]/30*SR);m=min(len(q),n-o);g[o:o+m]+=q[:m]
    M=Mix(dur);D=Mix(dur);kicks=[];nb=10;bar=(dur-1.2)/nb;b=bar/4;prog=[36,36,39,34,36,41,39,43,36,34]
    for i in range(nb):
        t=i*bar;r=prog[i];l=min(1,.4+i/6);M.add(sub(r-12,bar*.98,glide=.4),t,.36)
        for s in range(8):
            if s in(0,3,6) or l>.8:
                x=T(b/2*.8);v=sum(saw(mtof(q),x,rng.random()) for q in(r+12,r+19,r+24));v=np.tanh(lp(v,1800)*5)*np.exp(-x*9);M.add(lp(v,3500),t+s*b/2,.11+.06*l)
        for k,z in((0,.75),(1.5,.55)):D.add(kick(1,110,38,.55,drive=3),t+k*b,z);kicks.append(t+k*b)
        D.add(snare(1,.35,180,6000),t+2*b,.5);D.add(clap(1),t+2*b,.22)
        for k in range(8):D.add(hat(1,.035),t+k*b/2,.08)
    for s in st[1:-1]:D.add(impact(1,1.6),s/30,.3)
    D.add(impact(1,3.0),dur-1.2,.7);M.add(chord([48,55,60,63],1.2,cut=2000,a=.02,rel=1),dur-1.2,.2)
    x=master(reverb(sidechain(M.out(),kicks,.45,.2),2.2,.18)+reverb(D.out(),1.2,.1));x=x[:n] if len(x)>=n else np.pad(x,((0,n-len(x)),(0,0)));x*=.085/rms(x);mix=x+g;k=SR//2;mix[-k:]*=np.linspace(1,0,k)[:,None]
    mix.astype('<f4').tofile('/tmp/pv.f32')
    subprocess.run(f'ffmpeg -y -v error -i /tmp/pv.mp4 -f f32le -ar {SR} -ac 2 -i /tmp/pv.f32 -map 0:v -map 1:a -c:v copy -af alimiter=limit=0.9,loudnorm=I=-16:TP=-2:LRA=9 -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart out/preview.mp4'.split(),check=True);print(dur)
