import re,json
s=open('/home/claude/f28/mus.py').read();P=json.load(open('/home/claude/f28/p5.json'));F=30.
head,rest=s.split("m=json.load",1);exec(head)
DUR=P['N']/F;A2=P['a2']/F;R=P['r']/F;C=P['c']/F;DD=P['d']/F;TURN=(P['e']+42)/F;E0=P['e']/F;END=P['z']/F
M=Mix(DUR);D=Mix(DUR);kicks=[]
g0=s[s.index('def groove'):s.index('# A: a bigger')];exec(g0)
groove(0,2,R/2,[36,36],L(lambda i:.6,0));D.add(impact(1,2.0),A2,.5)
n=4;groove(R,n,(C-R)/n,[36,39,41,34],L(lambda i:.7+i*.1,0));D.add(impact(1,2.0),R,.6)
groove(C,2,(DD-C)/2,[34,33],L(lambda i:.5,0));D.add(impact(1,1.6),C,.4)
# worn flat: the music sinks and stops
t=T(1.4);f=400*np.exp(-t*2.2);M.add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.8),DD,.18);D.add(kick(1,90,30,.8,drive=3),DD,.7);M.add(sub(24,TURN-DD-.4),DD+.3,.18);M.add(riser(TURN-E0,1),E0,.2)
D.add(impact(1,3.0),TURN,.8);groove(TURN,2,(END-TURN)/2,[36,39],L(lambda i:1,0))
D.add(impact(1,3.0),END,.75);M.add(chord([48,55,60,63],DUR-END,cut=2000,a=.02,rel=1.2),END,.22);M.add(sub(24,DUR-END),END,.3)
x=reverb(sidechain(M.out(),kicks,.45,.2),2.4,.2)+reverb(D.out(),1.2,.12);x=master(x)
g=np.fromfile('/home/claude/f28/a.f32','<f4').reshape(-1,2);n=min(len(x),len(g));x=x[:n];g=g[:n];r=lambda a:np.sqrt((a**2).mean())
x*=.10/r(x[:int(C*SR)]);g=g*(.095/max(1e-6,r(g[:int(R*SR)])))
e=np.interp(np.arange(n)/SR,[0,R,R+.2,C,C+.2,DD,DD+.2,TURN,TURN+.2,END,END+.2],[1.1,1.1,.6,.6,.9,.9,1.3,1.3,.9,.9,.5]);mix=x+g*e[:,None];k=SR//2;mix[-k:]*=np.linspace(1,0,k)[:,None];mix.astype('<f4').tofile('/home/claude/f28/mix.f32')
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/f28/v5.mp4','-f','f32le','-ar','44100','-ac','2','-i','/home/claude/f28/mix.f32','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.9,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','/home/claude/f28/crusher-teeth.mp4'],check=True)
