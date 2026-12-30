import cv2,numpy as np,json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
src=open('make.py').read()
D='/home/claude/f28/';C5=D+'cap5/';W,H=1080,1920;U='/home/claude/promo/fonts/Unbounded800.ttf';B='/home/claude/promo/fonts/Barlow700.ttf';Y=(255,204,0);RED=(255,92,72)
a=src[src.index('def pill'):src.index('C=440')];exec(a)
seq=[('a',i) for i in range(80)]+[('a',i) for i in range(212,254)]+[('r',i) for i in range(222)]+[('c',i) for i in range(6,150)]+[('d',i) for i in range(20,108)]+[('e',i) for i in range(110)]+[('z',i) for i in range(255,328)]+[('z',327)]*14
P={};
for i,(s,k) in enumerate(seq):P.setdefault(s+('2' if s=='a' and k>=212 else ''),i)
N=len(seq);print(P,N,N/30)
json.dump(dict(P,N=N),open(D+'p5.json','w'))
new=json.load(open(C5+'new.json'));worn=json.load(open(C5+'worn.json'));cj=json.load(open(C5+'c.json'))
T=[(0,P['a2']-1,pill(['Do the teeth','even matter?'],330,72)),(P['a2'],P['r']-1,pill(['They bite.'],330,92,'black')),
(P['r'],P['c']-1,pill(['Same jaw. Same rock.','3x speed'],1500,54)),
(P['c'],P['d']-1,pill(['Every rock','wears them down'],330,66)),
(P['d'],P['d']+41,pill(['Never turned?','Never replaced?'],330,66)),(P['d']+42,P['e']-1,pill(['Nothing bites.'],330,84,RED)),
(P['e'],P['e']+41,pill(['Worn at the bottom?'],330,60)),(P['e']+42,P['z']-1,pill(['TURN THE PLATE'],330,72,'black')),(P['e']+56,P['z']-1,pill(['Fresh teeth. Back to work.'],1500,52))]
T=[(x,y)+prep(p) for x,y,p in T]
end=Image.new('RGBA',(W,H),(0,0,0,0));q=ImageDraw.Draw(end);q.rectangle((0,0,W,H),fill=(10,12,16,120));ic=Image.open('/home/claude/release/icons/crusher-512.png').convert('RGBA').resize((230,230),Image.LANCZOS);mk=Image.new('L',(230,230));ImageDraw.Draw(mk).rounded_rectangle((0,0,229,229),52,fill=255);end.paste(ic,(425,300),mk)
def t(y,s,sz,f,c):q.text((W/2,y),s,font=ImageFont.truetype(f,sz),fill=c,anchor='mm',stroke_width=8,stroke_fill=(16,18,22))
t(610,'CRUSHER RUN',96,U,Y);t(705,'Quarry Simulator',50,U,'white');t(1010,'Turn it in time,',68,U,'white');t(1100,'or run it flat?',68,U,'white');t(1400,'Free on the App Store',62,B,Y);t(1475,'and Google Play',62,B,Y);endp=prep(end)
def blend(f,p,a=1.0):
    y0,y1,c,k=p;r=f[y0:y1].astype(np.float32);f[y0:y1]=(r*(1-a)+(r*k+c)*a) if a<1 else r*k+c
fB=ImageFont.truetype(U,46);fN=ImageFont.truetype(U,84);fS=ImageFont.truetype(B,40);cache={}
def num(txt,cy,col):
    if (txt,cy) not in cache:cache[(txt,cy)]=prep(pill([txt],cy,84,col))
    return cache[(txt,cy)]
def zoom(f,z,cx,cy):
    M=np.float32([[z,0,W/2-z*cx if 0 else cx-z*cx],[0,z,cy-z*cy]]);return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC)
rd=lambda s,k:cv2.imread(f'{C5}{s}/f{k:05d}.jpg');ez=lambda u:u*u*(3-2*u)
def race(k):
    f=np.full((H,W,3),(22,18,16),np.uint8);im=Image.new('RGB',(W,430),(16,18,22));d=ImageDraw.Draw(im)
    for j,(n,m,l,c) in enumerate((('new',new,'NEW TEETH',Y),('worn',worn,'WORN FLAT',RED))):
        s=rd(n,k)[60:1849,110:800];f[430:430+1400,j*540:j*540+540]=cv2.resize(s,(540,1400),interpolation=cv2.INTER_AREA)
        x=270+j*540;d.text((x,262),l,font=fB,fill=c,anchor='mm');d.text((x,352),f'{m[k]:.0f} t',font=fN,fill='white',anchor='mm')
    f[:430]=np.array(im)[...,::-1];f[430:1830,537:543]=(22,18,16)
    f[1830:]=(22,18,16);return f
def frame(i):
    s,k=seq[i]
    if s=='r':f=race(k)
    elif s=='a':
        f=rd('a',k)
        if k<80:f=zoom(f,1+.38*ez(k/79),770,900)
        else:f=zoom(f,1.55+.25*(k-212)/42,800,1150)
    elif s=='z':f=rd('a',k)
    else:
        f=rd(s,k)
        if s=='c':f=zoom(f,1.12+.33*ez((k-6)/143),800,1050)
        if s=='d':f=zoom(f,1.1+.35*ez((k-20)/87),800,1000)
        if s=='e':f=zoom(f,1.2+(.12*(1-(k-42)/8) if 42<=k<50 else 0),760,1050)
        if s=='c':
            g=cj[k][1];blend(f,num(f'Gap {g:.0f} mm',1480,'white' if g<85 else (255,170,60) if g<100 else RED))
        if s=='d':blend(f,num('Gap 117 mm',1480,RED))
    for x,y,*p in T:
        if x<=i<=y:blend(f,p,min(1,(i-x+2)/4) if i>4 else 1)
    if s=='z':blend(f,endp,min(1,(i-P['z']+1)/8))
    return f
SR=44100
def snd(s,k0,n):
    x=np.fromfile(C5+f'{s}/a.raw','<i2').reshape(-1,2).astype(np.float32)/32768;q0=json.load(open(C5+f'{s}/seg.json'))[0][0]+k0/30
    p=x[int(q0*SR):int(q0*SR)+round(n/30*SR)].copy();L=round(n/30*SR);p=np.pad(p,((0,L-len(p)),(0,0)));w=np.linspace(0,1,300)[:,None];p[:300]*=w;p[-300:]*=w[::-1];return p
if __name__=='__main__':
    if len(sys.argv)>1:
        for v in map(int,sys.argv[1].split(',')):cv2.imwrite(D+f'st/m{v:04d}.jpg',frame(v))
        sys.exit()
    A=[snd('a',0,80),snd('a',212,42),snd('a',60,222)*.8,snd('c',6,144),snd('d',20,88),snd('e',0,110),snd('a',243,87)*.5]
    au=np.concatenate(A);L=round(N/30*SR);au=np.pad(au,((0,max(0,L-len(au))),(0,0)))[:L];au.astype('<f4').tofile(D+'a.f32');print('lyd',len(au)/SR,abs(au).max())
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-colorspace','bt709','-movflags','+faststart',D+'v5.mp4'],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex:
        for j in range(0,N,16):
            for f in ex.map(frame,range(j,min(N,j+16))):p.stdin.write(f.tobytes())
    p.stdin.close();print('ffmpeg',p.wait())
