import os,re
src=open('/tmp/pt/m3/shots.py').read();exec(src[:src.index("for d in('ios'")].split('S=[')[0]);exec(src[src.index('def make'):src.index("for d in('ios'")])
Y=(255,204,0);R=(255,120,80);B=(120,205,255)
S=[('s2/big3',['HOW MUCH ROCK','CAN IT EAT?'],Y),('s2/blockH0',['TOO BIG?','GRAB THE SLEDGE'],Y),('s2/jaw4',['FILL THE JAW','TO THE TOP'],Y),('s2/cone4',['CONE CRUSHERS','GRIND IT FINER'],R),('s2/hsi1',['IMPACT CRUSHERS','SMASH IT'],R),('s2/yard_all3',['BUILD YOUR','WHOLE QUARRY'],B),('s2/shop',['BUY BIGGER','CRUSHERS'],Y)]
for d in('ios','play'):os.makedirs('out/'+d,exist_ok=True)
for i,(n,l,c) in enumerate(S,1):
    make(n+'.jpg',l,c,1179,2556).save(f'out/ios/{i:02d}.png');make(n+'.jpg',l,c,1080,1920).save(f'out/play/phone-{i}.png')
# feature graphic: full jaw left, red cone right
W,H=1024,500
def cut(n,w,x,y,cw):
    s=Image.open(n+'.jpg').convert('RGB');s=s.resize((w,int(s.height*w/s.width)),Image.LANCZOS);return s.crop((x,y,x+cw,y+H))
a=cut('s2/jaw4',640,0,150,560);b=cut('s2/cone4',640,0,240,640)
o=Image.new('RGB',(W,H));o.paste(b,(400,0));m=Image.new('L',(560,H),255);ImageDraw.Draw(m).polygon([(560,0),(560,H),(430,H),(520,0)],fill=0);o.paste(a,(0,0),m);d=ImageDraw.Draw(o);d.line([(520,-5),(430,505)],fill=Y,width=9)
sh=Image.new('L',(W,H));ImageDraw.Draw(sh).rounded_rectangle([170,310,854,480],60,fill=200);o.paste((8,10,18),(0,0),sh.filter(ImageFilter.GaussianBlur(26)))
for t,s,y,c in(('CRUSHER RUN',92,310,Y),('HOW MUCH ROCK CAN IT EAT?',38,416,W3)):
    f=ImageFont.truetype(F,s);d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c,stroke_width=5,stroke_fill=(10,10,16))
o.save('out/play/feature-1024x500.png')
c=Image.new('RGB',(1900,1560),(30,30,30))
for i in range(8):c.paste(Image.open(f'out/ios/{i+1:02d}.png').resize((230,499)),(5+i*236,5));c.paste(Image.open(f'out/play/phone-{i+1}.png').resize((230,409)),(5+i*236,515))
c.paste(o,(430,1000));c.save('/tmp/p.png')
