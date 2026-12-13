# Compose a 1080x1920 30 fps promo from captured frame folders.
# usage: python3 compose.py film.json
import json, sys, os, glob, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
cfg = json.load(open(sys.argv[1]))
W, H, FPS = 1080, 1920, 30
FONT = '/home/claude/promo/fonts/Unbounded800.ttf'
FONT2 = '/home/claude/promo/fonts/Barlow700.ttf'

# ---- frame list
frames = []  # (path, zoom, cx, cy)
for sg in cfg['segments']:
    fs = sorted(glob.glob(sg['dir'] + '/f*.jpg'))
    n = sg['b'] - sg['a']
    for k in range(n):
        u = k / max(1, n - 1)
        z0, z1 = sg.get('zoom', [1, 1]) if isinstance(sg.get('zoom'), list) else (sg.get('zoom', 1),) * 2
        e = u * u * (3 - 2 * u)
        frames.append((fs[min(len(fs) - 1, sg['a'] + k)], z0 + (z1 - z0) * e, sg.get('cx', 0.5), sg.get('cy', 0.5)))
NG = len(frames)
OUTRO = cfg.get('outro')
if OUTRO:
    ofs = sorted(glob.glob('/home/claude/promo/cap/intro/f*.jpg'))[:int(OUTRO.get('frames', 99))]
    for f in ofs: frames.append((f, 1, .5, .5))
N = len(frames); DUR = N / FPS
PREV = os.environ.get('PREV') == '1'
END = 1e9 if (PREV or OUTRO) else cfg.get('end_at', DUR - 3.4)

def pill_text(txt, font, size, pad=(46, 26), fill=(255, 255, 255), bg=(10, 12, 20, 170), maxw=980):
    f = ImageFont.truetype(font, size)
    while f.getlength(txt) > maxw - 2 * pad[0]:
        size -= 2; f = ImageFont.truetype(font, size)
    bb = f.getbbox(txt); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    im = Image.new('RGBA', (int(tw + 2 * pad[0]), int(th + 2 * pad[1])), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=min(im.height // 2, 44), fill=bg)
    d.text((pad[0] - bb[0], pad[1] - bb[1]), txt, font=f, fill=fill)
    return im

def headline(lines, sizes=None):
    ims = [pill_text(l, FONT, (sizes[k] if sizes else cfg.get('hl_size', 80)), fill=(tuple(cfg.get('accent')) if (sizes and k == 0 and len(lines) > 1 and cfg.get('cap_accent')) else (255, 255, 255))) for k, l in enumerate(lines)]
    w = max(i.width for i in ims); h = sum(i.height for i in ims) + 14 * (len(ims) - 1)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); y = 0
    for i in ims: im.alpha_composite(i, ((w - i.width) // 2, y)); y += i.height + 14
    return im

def endcard():
    icon = Image.open(cfg['icon']).convert('RGBA').resize((220, 220), Image.LANCZOS)
    m = Image.new('L', icon.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 219, 219], 48, fill=255)
    icon.putalpha(m)
    f1 = ImageFont.truetype(FONT, 60); f3 = ImageFont.truetype(FONT2, 42)
    name = cfg['name']; sub = cfg.get('sub', '')
    while f1.getlength(name) > 880: f1 = ImageFont.truetype(FONT, f1.size - 2)
    cw = 960; ch = 220 + 40 + 30 + 84 + (56 if sub else 0) + 130
    im = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, cw - 1, ch - 1], 48, fill=(10, 12, 20, 238))
    im.alpha_composite(icon, ((cw - 220) // 2, 40))
    y = 40 + 220 + 30
    d.text((cw // 2, y), name, font=f1, fill=(255, 255, 255), anchor='ma'); y += 84
    if sub: d.text((cw // 2, y), sub, font=f3, fill=(200, 205, 215), anchor='ma'); y += 56
    b = pill_text('Free on the App Store', FONT2, 54, pad=(40, 16), fill=(16, 16, 20), bg=tuple(cfg.get('accent', [255, 200, 40])) + (255,))
    im.alpha_composite(b, ((cw - b.width) // 2, y + 6))
    return im

def outro_layers():
    acc = tuple(cfg.get('accent', [255, 200, 40]))
    top = Image.new('RGBA', (W, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(top)
    f = ImageFont.truetype(FONT, 118)
    d.text((W // 2 + 5, 175 + 7), 'OUT NOW', font=f, fill=(0, 0, 0, 150), anchor='ma')
    d.text((W // 2, 175), 'OUT NOW', font=f, fill=acc + (255,), anchor='ma')
    icon = Image.open(cfg['icon']).convert('RGBA').resize((190, 190), Image.LANCZOS)
    m = Image.new('L', icon.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 189, 189], 42, fill=255); icon.putalpha(m)
    top.alpha_composite(icon, ((W - 190) // 2, 345))
    f1 = ImageFont.truetype(FONT, 66); name = cfg['name'].split(':')[0]
    while f1.getlength(name) > 980: f1 = ImageFont.truetype(FONT, f1.size - 2)
    d.text((W // 2, 560), name, font=f1, fill=(255, 255, 255), anchor='ma')
    bot = Image.new('RGBA', (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(bot)
    f3 = ImageFont.truetype(FONT2, 46)
    d.text((W // 2, 0), cfg['outro'].get('small', 'FREE ON THE APP STORE  ·  iPHONE & iPAD'), font=f3, fill=(205, 212, 235), anchor='ma')
    b = pill_text(cfg['outro'].get('cta', 'Search "' + cfg['name'].split(':')[0] + '"'), FONT2, 58, pad=(54, 22), fill=(16, 16, 20), bg=acc + (255,))
    bot.alpha_composite(b, ((W - b.width) // 2, 80))
    return np.array(top), np.array(bot)
if OUTRO: OT, OB = outro_layers()

HL = headline(cfg['headline']); HLY = cfg.get('hl_y', 330)
EC = endcard(); ECY = cfg.get('ec_y', 560)

def over(base, ov, x, y, a):
    if a <= 0: return
    x, y = int(x), int(y); h, w = ov.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    o = ov[y0 - y:y1 - y, x0 - x:x1 - x]
    al = o[:, :, 3:4].astype(np.float32) / 255 * a
    base[y0:y1, x0:x1] = (base[y0:y1, x0:x1] * (1 - al) + o[:, :, :3] * al).astype(np.uint8)
HLn = np.array(HL); ECn = np.array(EC)

def scaled(arr, s):
    if abs(s - 1) < 1e-3: return arr
    return cv2.resize(arr, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)

out = cfg['out'].replace('.mp4', '-preview.mp4') if PREV else cfg['out']; tmp = out + '.v.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
hl_t0, hl_t1 = cfg.get('hl_t', [0, 3.0]); hl_t1 = min(hl_t1, NG / FPS - 0.32) if OUTRO else hl_t1
GE = NG / FPS - 0.32 if OUTRO else 1e9
CAPS = [(np.array(headline(c[0], c[4] if len(c) > 4 else None)), c[1], min(c[2], GE), c[3]) for c in cfg.get('captions', [])]
hl_t1_ = None
for i, (fp, z, cx, cy) in enumerate(frames):
    t = i / FPS
    img = cv2.cvtColor(cv2.imread(fp), cv2.COLOR_BGR2RGB)
    if img.shape[1] != W or img.shape[0] != H: img = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
    orig = img
    if z > 1.001:
        cw, chh = W / z, H / z; x0 = (W - cw) * cx; y0 = (H - chh) * cy
        img = cv2.resize(img[int(y0):int(y0 + chh), int(x0):int(x0 + cw)], (W, H), interpolation=cv2.INTER_LINEAR)
    img = np.ascontiguousarray(img)
    hk = cfg.get('hud_keep')
    if hk and z > 1.001:
        a = np.ones((hk, 1, 1), np.float32); f = 70; a[hk - f:] = np.linspace(1, 0, f)[:, None, None]
        img[:hk] = (orig[:hk] * a + img[:hk] * (1 - a)).astype(np.uint8)
    # headline: pops in, holds, fades
    if hl_t0 <= t < hl_t1 + 0.3:
        k = min(1, 0.75 + (t - hl_t0) / 0.3); a = min(1, k) * (1 if t < hl_t1 else max(0, 1 - (t - hl_t1) / 0.3))
        s = 0.9 + 0.1 * (1 - (1 - k) ** 3)
        o = scaled(HLn, s); over(img, o, (W - o.shape[1]) / 2, HLY + (HLn.shape[0] - o.shape[0]) / 2, a)
    for (cim, c0, c1, cy_) in CAPS:
        if c0 <= t < c1 + 0.3:
            k = min(1, 0.75 + (t - c0) / 0.3); a = min(1, k) * (1 if t < c1 else max(0, 1 - (t - c1) / 0.3))
            s = 0.9 + 0.1 * (1 - (1 - k) ** 3)
            o = scaled(cim, s); over(img, o, (W - o.shape[1]) / 2, cy_ + (cim.shape[0] - o.shape[0]) / 2, a)
    if OUTRO and i >= NG:
        to = (i - NG) / FPS
        if i < NG + 8:
            pf = cv2.cvtColor(cv2.imread(frames[NG - 1][0]), cv2.COLOR_BGR2RGB)
            if pf.shape[1] != W: pf = cv2.resize(pf, (W, H), interpolation=cv2.INTER_AREA)
            k = (i - NG + 1) / 9; img = cv2.addWeighted(img, k, pf, 1 - k, 0)
        a = min(1, max(0, (to - 0.25) / 0.35)); e = 1 - (1 - a) ** 3
        over(img, OT, 0, 40 * (1 - e) - 20, e)
        a2 = min(1, max(0, (to - 0.7) / 0.35)); e2 = 1 - (1 - a2) ** 3
        over(img, OB, 0, 1490 + 40 * (1 - e2), e2)
    if t >= END:
        k = min(1, (t - END) / 0.3); e = 1 - (1 - k) ** 3
        # gentle darkening so the card reads
        img = (img * (1 - 0.28 * e)).astype(np.uint8)
        o = scaled(ECn, 0.92 + 0.08 * e); over(img, o, (W - o.shape[1]) / 2, ECY + 40 * (1 - e), e)
    p.stdin.write(img.tobytes())
p.stdin.close(); p.wait()
# audio
aud = out + '.a.wav'
sfx = ','.join(f"{k}@{t}" for k, t in cfg.get('sfx', []))
if cfg.get('music2'): subprocess.run(['python3', '/home/claude/promo/tools/music2.py', cfg['music2'], f'{DUR:.3f}', aud, f'{NG / FPS:.3f}', sfx], check=True)
else: subprocess.run(['python3', '/home/claude/promo/tools/music.py', cfg['music'], f'{DUR:.3f}', aud, f'{(NG / FPS) if OUTRO else min(END, DUR):.3f}'] + ([sfx] if sfx else []), check=True)
if PREV:
    args = ['-filter_complex', '[0:v]split[a][b];[b]scale=886:1920:force_original_aspect_ratio=increase,crop=886:1920,boxblur=28:2,eq=brightness=-0.18[bg];[a]scale=886:-2[fg];[bg][fg]overlay=0:(H-h)/2[v];[1:a]loudnorm=I=-17:TP=-2:LRA=9[a2]',
            '-map', '[v]', '-map', '[a2]', '-c:v', 'libx264', '-profile:v', 'high', '-level', '4.0', '-preset', 'veryfast', '-b:v', '10M', '-maxrate', '12M', '-bufsize', '12M',
            '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '256k']
else:
    args = ['-filter_complex', '[1:a]loudnorm=I=-17:TP=-2:LRA=9[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k']
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', aud] + args + ['-ar', '48000', '-shortest', '-movflags', '+faststart', out], check=True)
os.remove(tmp); os.remove(aud)
print('done', out, f'{DUR:.2f}s', N, 'frames')
