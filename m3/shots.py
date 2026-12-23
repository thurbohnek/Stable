import os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
F='/home/claude/promo/fonts/Rubik800.ttf';W3=(255,255,255)
S=[('pour',['HOW FAR CAN','1 FURNACE GO?'],(255,170,50)),('city',['TURN MARS','INTO A CITY'],(150,235,95)),('ship12',['BUILD A','CITY SHIP'],(110,205,255)),('eaf',['RUN THE','WHOLE MILL'],(255,170,50)),
('fut',['FROM 1880','TO ROBOTS'],(120,230,240)),('cast',['CAST. ROLL.','SELL.'],(255,205,60)),('red',['LAND ON THE','RED PLANET'],(255,150,85)),('start',['START WITH','ONE FURNACE'],(255,170,50))]
def make(src,lines,col,W,H,crop=None):
    s=Image.open(src).convert('RGB')
    if crop:s=s.crop(crop)
    b=s.resize((W//8,H//8)).filter(ImageFilter.GaussianBlur(14)).resize((W,H),Image.BICUBIC);b=ImageEnhance.Brightness(ImageEnhance.Color(b).enhance(1.5)).enhance(.42);im=b
    d=ImageDraw.Draw(im);fs=int(W*.125 if not crop else W*.095)
    f=ImageFont.truetype(F,fs)
    while max(d.textlength(l,font=f) for l in lines)>W*.9:fs-=3;f=ImageFont.truetype(F,fs)
    y=int(H*.032)
    for i,l in enumerate(lines):
        x=(W-d.textlength(l,font=f))/2;d.text((x,y+fs*.05),l,font=f,fill=(0,0,0));d.text((x,y),l,font=f,fill=W3 if i==0 else col);y+=int(fs*1.06)
    t=int(y+H*.022);m=int(W*.045);sw=W-2*m;sh=int(sw*s.height/s.width);r=int(W*.05)
    if crop:t=max(t,(t+H-sh)//2)
    s=s.resize((sw,sh),Image.LANCZOS);
    if not crop or t+sh>H-m:s=s.crop((0,0,sw,H-t+r));sh=s.height   # runs out of the bottom edge
    sd=Image.new('L',(W,H));ImageDraw.Draw(sd).rounded_rectangle([m-8,t,m+sw+8,t+sh+24],r,fill=170);im.paste((0,0,0),(0,0),sd.filter(ImageFilter.GaussianBlur(26)))
    k=max(4,W//220);ImageDraw.Draw(im).rounded_rectangle([m-k,t-k,m+sw+k-1,t+sh+k-1],r+k,fill=col);q=Image.new('L',(sw,sh));ImageDraw.Draw(q).rounded_rectangle([0,0,sw-1,sh-1],r,fill=255);im.paste(s,(m,t),q);return im
for d in('ios','ipad','play'):os.makedirs('out/'+d,exist_ok=True)
for i,(n,l,c) in enumerate(S,1):
    make(f'st/{n}.jpg',l,c,1179,2556).save(f'out/ios/{i:02d}.png');make(f'st/{n}.jpg',l,c,1080,1920).save(f'out/play/phone-{i}.png')
    make(f'ip/{n}.jpg',l,c,2048,2732,(56,432,1992,2270)).save(f'out/ipad/{i:02d}.png')
# Play feature graphic: the furnace on the left pours into the Mars city and the ship
W,H=1024,500
a=Image.open('cap/pour/f00006.jpg').convert('RGB').resize((620,1102),Image.LANCZOS).crop((60,170,620,670));b=Image.open('cap/m7/f00020.jpg').convert('RGB').resize((760,1351),Image.LANCZOS).crop((130,285,760,785))
im=b.copy().crop((0,0,630,500));o=Image.new('RGB',(W,H));o.paste(im,(394,0));m=Image.new('L',(560,H),255);dm=ImageDraw.Draw(m)
dm.polygon([(560,0),(560,H),(430,H),(520,0)],fill=0);o.paste(a,(0,0),m);d=ImageDraw.Draw(o);d.line([(520,-5),(430,505)],fill=(255,205,90),width=9)
sh=Image.new('L',(W,H));ImageDraw.Draw(sh).rounded_rectangle([150,300,874,480],60,fill=190);o.paste((8,10,18),(0,0),sh.filter(ImageFilter.GaussianBlur(26)))
f=ImageFont.truetype(F,92);t='MOLTEN MILL';x=(W-d.textlength(t,font=f))/2;d.text((x,305),t,font=f,fill=(255,170,50),stroke_width=6,stroke_fill=(10,10,16));f=ImageFont.truetype(F,40);t='FROM 1 FURNACE TO MARS';x=(W-d.textlength(t,font=f))/2;d.text((x,412),t,font=f,fill=W3,stroke_width=4,stroke_fill=(10,10,16));o.save('out/play/feature-1024x500.png')
