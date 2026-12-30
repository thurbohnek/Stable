import json
s=open('/home/claude/f28/mus.py').read();P=json.load(open('/home/claude/f28/p5.json'));F=30.;C5='/home/claude/f28/cap5/'
exec(s.split("m=json.load",1)[0]);exec(s[s.index("def groove"):s.index("# A: a bigger")])
J=lambda n:json.load(open(C5+n+'.json'));inc=lambda m:[i for i in range(1,len(m)) if m[i]>m[i-1]]
DUR=P['N']/F;A2=P['a2']/F;R=P['r']/F;C=P['c']/F;DD=P['d']/F;E0=P['e']/F;TURN=(P['e']+42)/F;END=P['z']/F
M=Mix(DUR);D=Mix(DUR);kicks=[]
def crack(t,v=1):   # hver stein som sprekker
    D.add(taiko(1,70),t,.42*v);D.add(snare(1,.12,220,7000),t,.26*v)
def cracks(fr,off,v=1,gap=5):
    last=-99
    for k in fr:
        if k-last>=gap:crack((off+k)/F,v);last=k
# 1 kameraet kjorer inn: en stigende tone, slag for hver stein, og ett tungt slag nar tennene fyller bildet
M.add(sub(24,A2),0,.22);M.add(riser(A2,1),0,.30);D.add(impact(1,1.6),0,.45)
for i in range(8):D.add(hat(1,.03),A2*(1-2.0**(-i/2.2)),.10+.015*i)
cracks(inc(J('a')),0);D.add(impact(1,2.6),A2,.8);D.add(anvil(1,180),A2,.3)
groove(A2,1,R-A2,[36],L(lambda i:.75,0))
# 2 lopet: en lysere tone for hver tiende tonn med nye tenner, et dovt dunk for de slitte
n=4;D.add(impact(1,1.6),R,.5);groove(R,n,(C-R)/n,[36,39,41,43],L(lambda i:.7+i*.1,0))
for nm,fn in(('new',lambda q,t:[M.add(pluck(60+[0,3,7,10,12,15][q-1]+o,.5,cut=5200,kind='sq'),t+o*.004,.13) for o in(0,12)]),('worn',lambda q,t:D.add(kick(1,60,26,.5,drive=2),t,.5))):
    m=J(nm)
    for q in range(1,6):
        h=[i for i in range(min(222,len(m))) if m[i]>=q*10]
        if h:fn(q,R+h[0]/F)
# 3 slitasjen: tonene synker trinn for trinn og trommene faller fra
st=[41,39,37,36,34,31];b=(DD-C)/6
for i,q in enumerate(st):
    t=C+i*b;w=1-i/6;M.add(sub(q-12,b*.98,glide=1.5),t,.40);x=T(b*.9);M.add(np.tanh(lp(saw(mtof(q+12),x,.3)+saw(mtof(q+12.12),x,.7),500+2200*w)*3)*np.exp(-x*3),t,.13)
    D.add(kick(1,110,38,.5,drive=3),t,.6*w+.15);kicks.append(t)
    if i<4:D.add(snare(1,.3,180,6000),t+b/2,.38*w)
    for k in range(int(8*w)):D.add(hat(1,.03),t+k*b/8,.08*w)
cracks([c for c in [i for i in inc([x[2] for x in J('c')])] if c>=6],P['c']-6,.8)
# 4 helt slitt: musikken er borte. Tungt hjerteslag, skjev lav klang og metall som gnisser uten a fa tak
t=T(1.2);f=300*np.exp(-t*1.8);M.add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2),DD,.2)
M.add(chord([31,32,37],E0-DD,cut=500,a=.3,rel=.4),DD,.16)
for k in range(5):
    q=DD+k*(E0-DD)/5;D.add(kick(1,62,28,.6,drive=2),q,.62);D.add(kick(1,55,26,.4,drive=2),q+.16,.35)
    x=T(.38);v=np.sin(2*np.pi*np.cumsum(620+60*k+260*np.sin(x*31)*x)/SR);M.add(v*np.sin(np.pi*x/.38)**2*.5,q+.3,.05)
# 5 platen snus: opptrapping, metallklang, og alt inn igjen
M.add(sub(26,TURN-E0),E0,.2);M.add(riser(TURN-E0,1),E0,.3);z=TURN-E0
for k in range(14):D.add(snare(1,.08,200,6000),E0+z*(1-(1-k/14)**1.0),.06+.022*k)
D.add(impact(1,3.0),TURN,.9);D.add(anvil(1,220),TURN,.5);groove(TURN,2,(END-TURN)/2,[36,41],L(lambda i:1,0));cracks([k for k in inc(J('e')) if k>=43],P['e'],.8)
for i in range(16):M.add(pluck([60,67,63,70][i%4],.2,cut=4200,kind='sq'),TURN+i*(END-TURN)/16,.07,pan=(.3 if i%2 else -.3))
# 6 slutt
D.add(impact(1,3.0),END+14/F,.8);M.add(chord([48,55,60,63],DUR-END-.4,cut=2200,a=.02,rel=1.2),END+14/F,.24);M.add(sub(24,DUR-END),END,.3)
x=reverb(sidechain(M.out(),kicks,.4,.2),2.0,.16)+reverb(D.out(),1.1,.10);x=master(x)
g=np.fromfile('/home/claude/f28/a.f32','<f4').reshape(-1,2);n=min(len(x),len(g));x=x[:n];g=g[:n];r=lambda a:np.sqrt((a**2).mean())
x*=.115/r(x[int(A2*SR):int(C*SR)]);g=g*(.08/max(1e-6,r(g[:int(R*SR)])))
e=np.interp(np.arange(n)/SR,[0,A2,A2+.2,R,R+.2,C,C+.2,DD,DD+.2,TURN,TURN+.2,END,END+.2],[1.2,1.2,1,1,.45,.45,.8,.8,1.3,1.1,.8,.8,.45]);mix=x+g*e[:,None];k=SR//2;mix[-k:]*=np.linspace(1,0,k)[:,None];mix.astype('<f4').tofile('/home/claude/f28/mix.f32')
print({a:round(float(r(x[int(p*SR):int(q*SR)])),3) for a,p,q in(('zoom',0,A2),('bitt',A2,R),('lop',R,C),('slitasje',C,DD),('slitt',DD,E0),('opp',E0,TURN),('snudd',TURN,END),('slutt',END,DUR))})
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/f28/v5.mp4','-f','f32le','-ar','44100','-ac','2','-i','/home/claude/f28/mix.f32','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.9,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','/home/claude/f28/crusher-teeth.mp4'],check=True)
