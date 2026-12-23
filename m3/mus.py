import sys; sys.path.insert(0,'/home/claude/promo/tools')
import numpy as np, scipy.io.wavfile as wf
from music2 import *
from music import *
F=1/30
def make(dur,cuts,out):
    # cuts: dict of frame marks
    M=Mix(dur);D=Mix(dur);S=Mix(dur);k=[];b=.5
    root=[38,38,38,41,36]
    # sizzle of the pour
    n=T(1.7);r=rng.standard_normal(len(n));cr=(rng.random(len(n))<.0012)*rng.standard_normal(len(n))*14
    S.add((hp(r,3500)*.5+hp(lp(cr,9000),1500))*np.minimum(1,(1.7-n)/.3),0,.12)
    D.add(impact(1,1.6),0,.8)
    # part 1+2: 0..cuts['crowd'], everything grows
    e=cuts['crowd']*F;nb=int(round(e/b))
    for i in range(nb):
        t=i*b;l=i/nb;rt=root[(i//4)%5]
        D.add(kick(1,130,42,.4,drive=2.6),t,.75);k.append(t)
        if i%2:D.add(clap(1),t,.28+.15*l);D.add(snare(1,.25,190),t,.3*l+.1)
        for q in range(4):
            M.add(reese(rt-0,b/4*.9,cut=350+1500*l),t+q*b/4,.2+.08*l);D.add(hat(1,.03),t+q*b/4,.05+.07*l,.3 if q%2 else -.3)
            if i>=3:M.add(pluck(rt+24+[0,3,7,10,12,10,7,3][(i*4+q)%8]+(12 if l>.7 else 0),.2,cut=1500+4000*l),t+q*b/4,.06+.08*l,-.4 if q%2 else .4)
    for j,c in enumerate(cuts['hits']):
        t=c*F;D.add(taiko(1,55+6*j),t,.7);D.add(anvil(1,200+45*j),t,.12)
        M.add(brass([50+[0,0,3,3,5,7,8,10][min(j,7)],57+[0,0,3,3,5,7,8,10][min(j,7)]],.45),t,.16+.012*j)
    M.add(riser(1.6),e-1.6,.3)
    # counter ticks
    for a,z in cuts['count']:
        for q in range(8):S.add(pluck(86+q,.05,cut=7000,kind='sq'),a*F+q*(z-a)*F/8,.08)
    # crowd: the air goes out
    D.add(kick(1,90,30,.9,drive=3),e,.8);t=T(.9);f=500*np.exp(-t*2.4);M.add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.2),e+.02,.2)
    # build: 12 clanks, then the drop
    a=cuts['build']*F
    for q in range(12):
        S.add(anvil(1,230*2**(q/12),.5),a+q*5*F,.3,(-.3 if q%2 else .3));D.add(kick(1,120,45,.2,drive=2),a+q*5*F,.4+.02*q)
    M.add(riser(2.0),a,.4)
    d=cuts['launch']*F;q=cuts['end']*F
    D.add(impact(1,3),d,.9)
    ch=[[50,57,62,65,69],[46,53,58,62,65],[53,60,65,69,72],[48,55,60,64,67]]
    i=0;t=d
    while t<q-.01:
        c=ch[(i//2)%4];
        if i%2==0:M.add(chord(c,b*2*.98,cut=4200),t,.3);M.add(sub(c[0]-12,b*1.9),t,.4)
        D.add(kick(1,140,42,.45,drive=2.8),t,.85);k.append(t)
        if i%2:D.add(snare(1,.35,185,7000),t,.5);D.add(clap(1),t,.3)
        for z in range(4):D.add(hat(1,.035),t+z*b/4,.1);M.add(pluck(c[(z*2+i)%5]+24,.3,cut=6500),t+z*b/4,.13,.4 if z%2 else -.4)
        t+=b;i+=1
    bo=cuts['boost']*F;t=T(1.8);S.add(lp(rng.standard_normal(len(t)),500)*np.minimum(1,t/.5)*np.exp(-np.maximum(0,t-.8)*2),bo-.2,.55)
    S.add(riser(.7),cuts['jump']*F-.7,.45);D.add(impact(1,2),cuts['jump']*F,.7)
    D.add(impact(1,3),q,.9);M.add(chord([50,57,62,66,69],dur-q,cut=3000,rel=1.2),q,.33);M.add(sub(26,dur-q),q,.35)
    for s,m in enumerate([74,78,81,86]):M.add(pluck(m,.5,cut=6000),q+s*.125,.14)
    x=reverb(sidechain(M.out(),k,.5,.2),2,.2)+reverb(D.out(),1.1,.1)+reverb(S.out(),1.4,.18)
    n=int(.6*SR);x[-n:]*=np.linspace(1,0,n)[:,None]
    wf.write(out,SR,(master(x)*32767).astype(np.int16))
