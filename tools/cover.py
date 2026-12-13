# cover.py frame.jpg out.jpg "Line one|Line two" icon.png "Game name" zoom cx cy [accent r,g,b]
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
fr, out, hl, icon, name = sys.argv[1:6]
z, cx, cy = float(sys.argv[6]), float(sys.argv[7]), float(sys.argv[8])
acc = tuple(int(v) for v in (sys.argv[9] if len(sys.argv) > 9 else '255,200,40').split(','))
W, H = 1080, 1920
img = cv2.cvtColor(cv2.imread(fr), cv2.COLOR_BGR2RGB)
if z > 1:
    cw, ch = W / z, H / z; x0 = (W - cw) * cx; y0 = (H - ch) * cy
    img = cv2.resize(img[int(y0):int(y0 + ch), int(x0):int(x0 + cw)], (W, H), interpolation=cv2.INTER_LINEAR)
im = Image.fromarray(img).convert('RGBA')
# soft dark band behind the title (upper third, inside the 4:5 grid crop)
band = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = np.zeros((H, W), np.float32)
for y in range(H):
    d = abs(y - 640) / 330; g[y] = max(0, 1 - d * d) * 0.62
a = Image.fromarray((g * 255).astype(np.uint8)); band.putalpha(a)
im = Image.alpha_composite(im, band)
d = ImageDraw.Draw(im)
F = '/home/claude/promo/fonts/Unbounded800.ttf'
lines = hl.split('|'); size = 112
f = ImageFont.truetype(F, size)
while max(f.getlength(l) for l in lines) > 960: size -= 4; f = ImageFont.truetype(F, size)
y = 640 - (len(lines) * size * 1.18) / 2
for l in lines:
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((W // 2, y + 6), l, font=f, fill=(0, 0, 0, 200), anchor='ma')
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.text((W // 2, y), l, font=f, fill=(255, 255, 255), anchor='ma', stroke_width=3, stroke_fill=(20, 20, 28))
    y += size * 1.18
# bottom chip: icon + name + store line, inside the grid crop
ic = Image.open(icon).convert('RGBA').resize((150, 150), Image.LANCZOS)
m = Image.new('L', ic.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 149, 149], 34, fill=255); ic.putalpha(m)
f1 = ImageFont.truetype(F, 46); f2 = ImageFont.truetype('/home/claude/promo/fonts/Barlow700.ttf', 46)
while f1.getlength(name) > 700: f1 = ImageFont.truetype(F, f1.size - 2)
tw = max(f1.getlength(name), f2.getlength('Free on the App Store')); cw = int(150 + 36 + tw + 80); chh = 210
card = Image.new('RGBA', (cw, chh), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
cd.rounded_rectangle([0, 0, cw - 1, chh - 1], 40, fill=(10, 12, 20, 225))
card.alpha_composite(ic, (30, 30)); cd.text((30 + 150 + 30, 52), name, font=f1, fill=(255, 255, 255))
cd.text((30 + 150 + 30, 118), 'Free on the App Store', font=f2, fill=acc)
im.alpha_composite(card, ((W - cw) // 2, 1420))
im.convert('RGB').save(out, quality=92)
print('cover', out)
