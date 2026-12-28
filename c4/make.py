import cv2,numpy as np,json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/f28/';W,H=1080,1920;U=D+'../promo/fonts/Unbounded800.ttf';B=D+'../promo/fonts/Barlow700.ttf';Y=(255,204,0)
m=json.load(open(D+'cap/s1/mark.json'));print(m)
def pill(lines,cy,sz,col='white',bg=(16,18,22,215),gap=16):
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);n=len(lines);y=cy-(n-1)*(sz*1.5+gap)/2
    for i,l in enumerate(lines):
        s=sz;f=ImageFont.truetype(U,s)
        while d.textlength(l,font=f)>820:s-=2;f=ImageFont.truetype(U,s)
        w=d.textlength(l,font=f)/2+44;h=s*.75;c=col[i] if isinstance(col,list) else col;b=(255,204,0,245) if c=='black' else bg
        d.rounded_rectangle((W/2-w,y-h,W/2+w,y+h),28,fill=b);d.text((W/2,y),l,font=f,fill=c,anchor='mm');y+=sz*1.5+gap
    return im
def prep(im):
    a=np.array(im);ys=np.where(a[...,3].any(1))[0];y0,y1=ys[0],ys[-1]+1;a=a[y0:y1].astype(np.float32);al=a[...,3:]/255;return y0,y1,a[...,:3][...,::-1]*al,1-al
C=440
clips=[];n1=m
seq=[('s1',i) for i in range(C)]+[('s2',i) for i in range(165)]+[('card',i) for i in range(110)]+[('s4',i) for i in range(105)]
o2=C;o3=C+165;o4=o3+110;N=len(seq)
imp=m['hit6']+3
T=[(0,m['c']-2,pill(['How big a rock','can it crush?'],330,64)),(m['c'],m['stuck']-2,pill(['NEW GRAPHICS'],235,64,'black')),
(0,m['b']-1,pill(['30 cm'],1400,112)),(m['b'],m['c']-1,pill(['60 cm'],1400,112)),(m['c'],m['d']-1,pill(['90 cm'],1400,112)),(m['d'],m['stuck']-1,pill(['1.2 m…'],1400,112)),(m['stuck'],m['sl']-1,pill(['Stuck.'],1400,112)),
(m['sl'],imp-1,pill(['Sledgehammer!'],1400,92)),(imp,m['crush']-1,pill(['CRACK!'],1400,120,'black')),(m['crush'],m['crush']+36,pill(['Two halves.'],1400,96)),(m['crush']+37,C-1,pill(["It's in!"],1400,112)),
(o2,o2+99,pill(['NEW:','Cone crusher'],1530,84,['black','white'])),(o2+100,o3-1,pill(['You run it.'],330,92,'black'))]
T=[(a,b,)+prep(p) for a,b,p in T]
# coming later
names=['Impact crusher','VSI sand crusher','Hammer mill','Twin-shaft sizer','Four-roll crusher','Gyratory crusher']
bg=cv2.GaussianBlur(cv2.imread(D+'cap/s4/f00060.jpg'),(0,0),22);bg=(bg*.38).astype(np.uint8);cards=[]
base=Image.fromarray(bg[...,::-1]);d=ImageDraw.Draw(base);d.text((W/2,285),'COMING LATER',font=ImageFont.truetype(U,72),fill=Y,anchor='mm')
cw,ch=430,272
for i,nm in enumerate(names):
    p=Image.open(D+f'cap/soon{i}.png').convert('RGB');r=max(cw/p.width,ch/p.height);p=p.resize((round(p.width*r),round(p.height*r)),Image.LANCZOS);p=p.crop(((p.width-cw)//2,(p.height-ch)//2,(p.width-cw)//2+cw,(p.height-ch)//2+ch))
    c=Image.new('RGB',(cw,ch+62),(24,27,32));c.paste(p,(0,0));q=ImageDraw.Draw(c);q.text((cw/2,ch+31),nm,font=ImageFont.truetype(B,38),fill='white',anchor='mm');cards.append((90+i%2*(cw+40),370+i//2*(ch+62+18),np.array(c)[...,::-1]))
cb=np.array(base)[...,::-1].copy();which=prep(pill(['Which one first?'],1500,72,'black'))
end=Image.new('RGBA',(W,H));q=ImageDraw.Draw(end);ic=Image.open('/home/claude/release/icons/crusher-512.png').convert('RGBA').resize((230,230),Image.LANCZOS);mk=Image.new('L',(230,230));ImageDraw.Draw(mk).rounded_rectangle((0,0,229,229),52,fill=255);end.paste(ic,(425,300),mk)
def t(y,s,sz,f,c):q.text((W/2,y),s,font=ImageFont.truetype(f,sz),fill=c,anchor='mm',stroke_width=8,stroke_fill=(16,18,22))
t(610,'CRUSHER RUN',96,U,Y);t(705,'Quarry Simulator',50,U,'white');t(1330,'Big update. Out now.',60,U,'white');t(1440,'Free on the App Store',58,B,Y);t(1510,'and Google Play',58,B,Y);endp=prep(end)
def blend(f,p,a=1.0):
    y0,y1,c,k=p;r=f[y0:y1].astype(np.float32);f[y0:y1]=(r*(1-a)+(r*k+c)*a) if a<1 else r*k+c
def frame(i):
    s,k=seq[i]
    if s=='card':
        f=cb.copy()
        for j,(x,y,c) in enumerate(cards):
            z=k-6-j*7
            if z>=0:
                e=min(1,(z+1)/6);dy=int((1-e)**2*60);h,w=c.shape[:2];r=f[y+dy:y+dy+h,x:x+w];r[:]=cv2.addWeighted(c,e,r,1-e,0)
        if k>=52:blend(f,which,min(1,(k-51)/5))
        return f
    f=cv2.imread(D+f'cap/{s}/f{k:05d}.jpg')
    if s=='s1' and imp<=k<imp+7:   # a short push on the blow that splits it
        z=1+.05*(1-(k-imp)/7);M=cv2.getRotationMatrix2D((500,520),0,z);f=cv2.warpAffine(f,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    for a,b,*p in T:
        if a<=i<=b:blend(f,p,min(1,(i-a+2)/4) if i>4 else 1)
    if s=='s4':blend(f,endp,min(1,(k+1)/8))
    return f
# sound: exactly the pieces of time the pictures come from
SR=44100
def snd(s,n):
    x=np.fromfile(D+f'cap/{s}/a.raw','<i2').reshape(-1,2).astype(np.float32)/32768;o=[];left=n
    for a,b,k in json.load(open(D+f'cap/{s}/seg.json')):
        k2=min(k,left);p=x[int(a*SR):int(a*SR)+round(k2/30*SR)].copy();r=min(220,len(p)//2);w=np.linspace(0,1,r)[:,None];p[:r]*=w;p[-r:]*=w[::-1];o.append(p);left-=k2
        if left<=0:break
    return np.concatenate(o)
A=[snd('s1',C),snd('s2',165)];s4=snd('s4',105);y=np.fromfile(D+'cap/s4/a.raw','<i2').reshape(-1,2).astype(np.float32)/32768
q0=json.load(open(D+'cap/s4/seg.json'))[0][0];L3=round(110/30*SR);A.append(y[int(q0*SR)-L3:int(q0*SR)]*.55);A.append(s4*.8);au=np.concatenate(A);au[-SR//2:]*=np.linspace(1,0,SR//2)[:,None]
print('sound',len(au)/SR,'video',N/30,'peak',abs(au).max());au.astype('<f4').tofile(D+'a.f32')
if len(sys.argv)>1:
    P=[int(v) for v in sys.argv[1].split(',')]
    for v in P:cv2.imwrite(D+f'st/m{v:04d}.jpg',frame(v))
    sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-f','f32le','-ar','44100','-ac','2','-i',D+'a.f32','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',D+'tmp.mp4'],stdin=subprocess.PIPE)
for i in range(N):p.stdin.write(frame(i).tobytes())
p.stdin.close();print('rc',p.wait())
