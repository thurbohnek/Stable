import sys;sys.path.insert(0,'/home/claude/promo/tools')
from music2 import *
import json,subprocess
m=json.load(open('/home/claude/f28/cap/s1/mark.json'));F=30.;DUR=820/F
STUCK=m['stuck']/F;CR=(m['hit6']+3)/F;CONE=440/F;CARD=605/F;END=715/F
M=Mix(DUR);D=Mix(DUR);kicks=[]
def groove(t0,nb,bar,prog,lv,chug=True):
    b=bar/4
    for i in range(nb):
        t=t0+i*bar;r=prog[i%len(prog)];l=lv(i)
        M.add(sub(r-12,bar*.98,glide=.4),t,.38)
        for s in range(8):
            if chug and i>=lv.from_ and (s in(0,3,6) or l>.8):
                x=T(b/2*.8);v=sum(saw(mtof(q),x,rng.random()) for q in(r+12,r+19,r+24));v=np.tanh(lp(v,1800)*5)*np.exp(-x*9);M.add(lp(v,3500),t+s*b/2,.11+.06*l)
        for k,g in((0,.75),(1.5,.55)):D.add(kick(1,110,38,.55,drive=3),t+k*b,g);kicks.append(t+k*b)
        D.add(snare(1,.35,180,6000),t+2*b,.5);D.add(clap(1),t+2*b,.22)
        for k in range(8):D.add(hat(1,.035),t+k*b/2,.08)
        if l>.8:
            for k in range(6):D.add(hat(1,.02),t+3*b+k*b/6,.07)
        M.add(anvil(1,180),t,.06+.07*l)
class L:
    def __init__(s,f,fr):s.f=f;s.from_=fr
    def __call__(s,i):return s.f(i)
# A: a bigger rock every time, then it jams and the music stops dead
groove(0,4,STUCK/4,[36,36,39,34],L(lambda i:i/4,1))
for k in('b','c','d'):D.add(taiko(1,60),m[k]/F,.35)
t=T(1.1);f=400*np.exp(-t*2.5);M.add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2),STUCK+.05,.16);D.add(kick(1,90,30,.8,drive=3),STUCK,.7)
# B: the sledgehammer alone, a low note and a rise
M.add(sub(24,CR-STUCK-.4),STUCK+.4,.18);M.add(riser(1.6,1),CR-1.6,.22)
# C: CRACK - everything in, straight to the end card
D.add(impact(1,3.0),CR,.8);bar=(END-CR)/8;groove(CR,8,bar,[36,36,39,34,36,41,39,43],L(lambda i:1,0))
for x in(CONE,CARD):D.add(impact(1,1.8),x,.35)
for i in range(4,8):
    r=[36,41,39,43][i-4]
    for s in range(8):M.add(pluck([r+24,r+31,r+27,r+34][s%4],.2,cut=3800,kind='sq'),CR+i*bar+s*bar/8,.05,pan=(.3 if s%2 else -.3))
M.add(riser(bar,1),END-bar,.2)
D.add(impact(1,3.0),END,.75);M.add(chord([48,55,60,63],DUR-END,cut=2000,a=.02,rel=1.2),END,.22);M.add(sub(24,DUR-END),END,.3)
x=reverb(sidechain(M.out(),kicks,.45,.2),2.4,.2)+reverb(D.out(),1.2,.12);x=master(x)
g=np.fromfile('/home/claude/f28/a.f32','<f4').reshape(-1,2)
assert SR==44100,SR
n=min(len(x),len(g));x=x[:n];g=g[:n]
r=lambda a:np.sqrt((a**2).mean());a,b=int(CR*SR),int(END*SR)
x*=.11/r(x[a:b]);g=g*(.095/r(g[:a]))
# game sound leads while the sledge works; a little lower under the groove and the cards
e=np.interp(np.arange(n)/SR,[0,STUCK,STUCK+.2,CR+.5,CR+.9,CONE,CARD,CARD+.1,END],[.85,.85,1.25,1.25,.85,.8,.8,.5,.5]);mix=x+g*e[:,None];k=SR//2;mix[-k:]*=np.linspace(1,0,k)[:,None]
print('music/game rms per part',[(round(r(x[int(p*SR):int(q*SR)]),3),round(r((g*e[:,None])[int(p*SR):int(q*SR)]),3)) for p,q in((0,STUCK),(STUCK,CR),(CR,CONE),(CONE,CARD),(CARD,END),(END,DUR))])
mix.astype('<f4').tofile('/home/claude/f28/mix.f32')
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/f28/crusher-round-3-no-music.mp4','-f','f32le','-ar','44100','-ac','2','-i','/home/claude/f28/mix.f32','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.9,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','/home/claude/f28/crusher-round-3.mp4'],check=True)
