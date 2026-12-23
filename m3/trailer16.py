# 16:9 site trailer in the style of the Stable Stack trailer.
# usage: python3 trailer16.py <game> [still]
import sys, os, glob, subprocess, math, json, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 30
CAP = '/home/claude/promo/cap/'
FU = '/home/claude/stable-src/promo/fonts/unbounded-latin.ttf'
FM = '/home/claude/stable-src/promo/fonts/JetBrainsMono-Regular.ttf'
FS = '/home/claude/stable-src/promo/fonts/InstrumentSans-Bold.ttf'
HERE = os.path.dirname(os.path.abspath(__file__))

GAMES = {
 'crusher': dict(name='Crusher Run', sub='Quarry Simulator', icon='/home/claude/release/icons/crusher-512.png',
   accent=(255, 204, 0), music='crush2', tagline=['How much rock', 'can it eat?'],
   scenes=[
    dict(d='crusher_t2', a=300, b=375, z=(1.25, 1.12), c=(.38, .38), k='QUARRY SIMULATOR', t=['Feed it', 'boulders.'], s='Tip shot rock into a 1998 jaw crusher.'),
    dict(d='crusher', a=240, b=340, z=(1.1, 1.2), c=(.4, .4), k='REAL PHYSICS', t=['Every rock', 'breaks.'], s='No two rocks shatter the same way.'),
    dict(d='c6_t1', a=0, b=140, z=(1.05, 1.1), c=(.35, .4), k='TOO BIG?', t=['Grab the', 'sledge.'], s='Break oversize blocks before they jam the jaw.'),
    dict(d='crusher_t', a=240, b=320, k='KEEP IT RUNNING', t=['Mind the', 'amps.'], s='Keep the motor out of the red.'),
    dict(d='c3_a', a=224, b=374, z=(1.1, 1.15), c=(.3, .35), k='BIGGER BITES', t=['How big a rock', 'can it crush?'], s='Bigger crushers, bigger blocks.'),
    dict(d='crusher', a=540, b=640, z=(1.0, 1.08), c=(.5, .3), k='YOUR COMPANY', t=['Run your own', 'quarry.'], s='Deliver orders, earn, upgrade – crush more.'),
   ]),
 'molten': dict(name='Molten Mill Idle', sub='Steel Tycoon', icon='/home/claude/release/icons/molten-512.png',
   accent=(255, 150, 40), music='molten2', tagline=['How far can', '1 furnace go?'],
   scenes=[
    dict(d='../m3/cap/pour', a=2, b=70, k='1880', t=['Pour', 'steel.'], s='It all starts with one furnace.'),
    dict(d='../m3/cap/eaf', a=0, b=60, k='GROW', t=['Run the', 'whole mill.'], s='Melt, cast, roll and sell.'),
    dict(d='../m3/cap/fut', a=0, b=60, k='THE FUTURE', t=['From 1880', 'to robots.'], s='Fifteen eras of steelmaking.'),
    dict(d='../m3/cap/m1', a=0, b=48, k='THEN…', t=['Land on', 'Mars.'], s='Melt the frost. Build the first homes.'),
    dict(d='../m3/cap/m7', a=0, b=48, k='10 MILLION PEOPLE', t=['Turn it into', 'a city.'], s='The red planet turns green.'),
    dict(d='../m3/cap/launch', a=12, b=132, k='CITY SHIP', t=['How far will', 'you go?'], s='A whole city, ready to launch.'),
   ]),
 'dirtshot': dict(name='Dirtshot', sub='Drill Dive', icon='/home/claude/release/icons/dirtshot-512.png',
   accent=(255, 190, 40), music='dirt2', tagline=['Drill through', 'everything.'],
   scenes=[
    dict(d='dss_c', a=470, b=560, z=(1.1, 1.0), c=(.5, .4), k='LAUNCH', t=['From the sky', 'into the ground.'], s='Steer a heavy drill straight down.'),
    dict(d='dss_b', a=60, b=150, z=(1.12, 1.04), c=(.5, .55), k='DIG', t=['Soil, rock', 'and magma.'], s='Tear through it, burst out, dive back in.'),
    dict(d='d2_d', a=270, b=370, z=(1.12, 1.02), c=(.5, .45), k='MACH 1', t=['Right through', 'a whole city.'], s=''),
    dict(d='sp_p', a=0, b=130, z=(1.08, 1.0), c=(.5, .42), k='MACH 3', t=['Straight through', 'a comet.'], s='Build a rocket to new planets.'),
    dict(d='sp_p', a=211, b=300, z=(1.0, 1.08), c=(.5, .42), k='ALL THE WAY', t=['…and right into', 'the Moon.'], s='Bring your gems home and upgrade the drill.'),
   ]),
 'quack': dict(name='Quackpocalypse', sub='Duck Survivor', icon='/home/claude/release/icons/quack-512.png',
   accent=(255, 210, 60), music='quack2', tagline=['One duck', 'vs. everything.'],
   scenes=[
    dict(d='quack', a=300, b=390, z=(1.6, 1.45), c=(.5, .5), k='ARENA SURVIVOR', t=['One brave', 'rubber duck.'], s='Swim and dodge – your weapons fire by themselves.'),
    dict(d='quack2', a=0, b=90, z=(1.5, 1.35), c=(.5, .5), k='LEVEL UP', t=['Evolve your', 'weapons.'], s='Into something ridiculous.'),
    dict(d='quack', a=480, b=600, z=(1.35, 1.2), c=(.6, .45), k='TEN SOAPY WORLDS', t=['From the bathtub', 'to the tide pool.'], s=''),
    dict(d='q2_0', a=30, b=80, z=(1.4, 1.5), c=(.5, .32), k='BOSS', t=['The Loofah', 'King.'], s='The Bathtub'),
    dict(d='q2_2', a=30, b=80, z=(1.4, 1.5), c=(.5, .32), k='BOSS', t=['The Inflatable', 'Shark.'], s='Swimming Pool'),
    dict(d='q2_6', a=30, b=105, z=(1.4, 1.55), c=(.5, .32), k='FORTY BOSSES', t=['Can you beat', 'them all?'], s=''),
   ]),
}

g = GAMES[sys.argv[1]]; ACC = g['accent']
OUT = os.path.join(HERE, sys.argv[1] + '-trailer.mp4')

def font(p, s): return ImageFont.truetype(p, s)

# ---------- background (navy radial + slow rays)
yy, xx = np.mgrid[0:H, 0:W]
def radial(cx, cy, c_in, c_out, r):
    d = np.clip(np.hypot(xx - cx, yy - cy) / r, 0, 1)[..., None]
    return (np.array(c_in) * (1 - d) + np.array(c_out) * d)
BASE = radial(W * .5, H * .45, (60, 35, 28), (28, 12, 10), 900).astype(np.float32)  # BGR navy
S = 2000; ry, rx = np.mgrid[0:S, 0:S]; ang = np.arctan2(ry - S / 2, rx - S / 2)
RAYS = ((np.sin(ang * 14) > 0.35).astype(np.float32) * 0.07)
def background(t, cx):
    M = cv2.getRotationMatrix2D((S / 2, S / 2), t * 4, 1); M[0, 2] += cx - S / 2; M[1, 2] += H * .5 - S / 2
    r = cv2.warpAffine(RAYS, M, (W, H))
    return BASE * (1 + r[..., None] * 3.2)

def pil_layer(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))
def comp(f, lay, alpha=1.0):
    a = np.asarray(lay).astype(np.float32); m = a[..., 3:4] / 255 * alpha
    f[:] = f * (1 - m) + a[..., 2::-1] * m

# ---------- phone
PH_H = 640; SCR_H = PH_H - 28; SCR_W = int(SCR_H * 9 / 16); PH_W = SCR_W + 28
def rounded_mask(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255); return np.asarray(m).astype(np.float32)[..., None] / 255
MPH = rounded_mask(PH_W, PH_H, 52); MSC = rounded_mask(SCR_W, SCR_H, 40)
_cache = {}
def capframe(sc, u):
    fs = _cache.get(sc['d']) or sorted(glob.glob(CAP + sc['d'] + '/f*.jpg')); _cache[sc['d']] = fs
    i = min(len(fs) - 1, sc['a'] + int(u * (sc['b'] - sc['a'] - 1)))
    im = cv2.imread(fs[i]); h, w = im.shape[:2]
    z0, z1 = sc.get('z', (1, 1)); e = u * u * (3 - 2 * u); z = z0 + (z1 - z0) * e
    cw, ch = w / z, w / z * 16 / 9
    if ch > h: ch = h / z; cw = ch * 9 / 16
    cx, cy = sc.get('c', (.5, .5))
    x0 = int(np.clip(cx * w - cw / 2, 0, w - cw)); y0 = int(np.clip(cy * h - ch / 2, 0, h - ch))
    return cv2.resize(im[y0:y0 + int(ch), x0:x0 + int(cw)], (SCR_W, SCR_H), interpolation=cv2.INTER_AREA)
def draw_phone(f, scr, x, y, alpha):
    # shadow
    sh = np.zeros((H, W), np.float32); cv2.rectangle(sh, (x + 10, y + 24), (x + PH_W - 10, y + PH_H + 10), 1, -1)
    sh = cv2.GaussianBlur(sh, (0, 0), 22)[..., None] * .55 * alpha; f[:] = f * (1 - sh)
    reg = f[y:y + PH_H, x:x + PH_W]
    body = np.full((PH_H, PH_W, 3), (22, 18, 16), np.float32)
    s = np.zeros_like(body); s[14:14 + SCR_H, 14:14 + SCR_W] = scr
    m2 = np.zeros((PH_H, PH_W, 1), np.float32); m2[14:14 + SCR_H, 14:14 + SCR_W] = MSC
    body = body * (1 - m2) + s * m2
    a = MPH * alpha; reg[:] = reg * (1 - a) + body * a

# ---------- text
def text_layer(sc, side, prog):
    lay = pil_layer(); d = ImageDraw.Draw(lay)
    x = 110 if side == 'L' else 690
    lines = sc['t']; size = 64
    fb = font(FU, size)
    while max(fb.getlength(l) for l in lines) > 500: size -= 2; fb = font(FU, size)
    nb = len(lines) * size * 1.02 + (40 if sc['s'] else 0) + 34
    y = H / 2 - nb / 2
    def slide(k): return max(0, min(1, (prog - k * .06) / .3))
    def ease(v): return 1 - (1 - v) ** 3
    v = ease(slide(0)); km = font(FM, 15)
    kx = x
    for ch in sc['k']:
        d.text((kx - (1 - v) * 30, y), ch, font=km, fill=ACC + (int(255 * v),)); kx += km.getlength(ch) + 3.2
    y += 34
    for i, l in enumerate(lines):
        v = ease(slide(1 + i)); d.text((x - (1 - v) * 40, y), l, font=fb, fill=(245, 244, 250, int(255 * v))); y += size * 1.02
    if sc['s']:
        v = ease(slide(3)); fs_ = font(FS, 21)
        d.text((x - (1 - v) * 30, y + 14), sc['s'], font=fs_, fill=(176, 182, 205, int(255 * v)))
    return lay

def tagline_layer(lines, prog):
    lay = pil_layer(); d = ImageDraw.Draw(lay); f = font(FU, 76)
    words = ' '.join(lines).split(' '); n = max(1, int(len(words) * min(1, prog / .55)) )
    shown = words[:n]; out = []; k = 0
    for l in lines:
        ws = l.split(' '); out.append(' '.join(shown[k:k + len(ws)])); k += len(ws)
    y = H / 2 - len(lines) * 84 / 2
    for l in out:
        if l: d.text((W / 2, y), l, font=f, fill=(245, 244, 250, 255), anchor='mt')
        y += 84
    return lay

ICON = Image.open(g['icon']).convert('RGBA').resize((168, 168), Image.LANCZOS)
im_mask = Image.new('L', (168, 168), 0); ImageDraw.Draw(im_mask).rounded_rectangle([0, 0, 167, 167], 38, fill=255)
ICON.putalpha(Image.fromarray(np.minimum(np.asarray(ICON.split()[3]), np.asarray(im_mask))))
def end_layer(prog):
    lay = pil_layer(); d = ImageDraw.Draw(lay)
    v = min(1, prog / .25); a = int(255 * v)
    ic = ICON.copy(); ic.putalpha(Image.fromarray((np.asarray(ic.split()[3]) * v).astype(np.uint8)))
    lay.alpha_composite(ic, (int(W / 2 - 84), int(150 + (1 - v) * 20)))
    d.text((W / 2, 350), g['name'], font=font(FU, 54), fill=(245, 244, 250, a), anchor='mt')
    d.text((W / 2, 418), g['sub'].upper(), font=font(FM, 18), fill=(176, 182, 205, a), anchor='mt')
    v2 = max(0, min(1, (prog - .12) / .25)); a2 = int(255 * v2)
    txt = 'FREE ON THE APP STORE & GOOGLE PLAY'; km = font(FM, 16)
    tw = sum(km.getlength(c) + 3.2 for c in txt); kx = W / 2 - tw / 2
    for c in txt: d.text((kx, 500), c, font=km, fill=ACC + (a2,)); kx += km.getlength(c) + 3.2
    d.text((W / 2, 540), 'studio.grane.app', font=font(FU, 30), fill=(245, 244, 250, a2), anchor='mt')
    return lay

# ---------- timeline
INTRO = sorted(glob.glob('/home/claude/work/trailer/intro/f*.jpg'))[1:81]
TAG_T = 2.0; XF = 0.3; END_T = 4.5
scenes = g['scenes']
sd = [(s['b'] - s['a']) / FPS for s in scenes]
t_scenes = len(INTRO) / FPS + TAG_T
starts = []; t = t_scenes
for x in sd: starts.append(t); t += x
t_end = t; DUR = t_end + END_T; N = int(DUR * FPS)

def scene_frame(i, t):
    sc = scenes[i]; u = (t - starts[i]) / sd[i]; side = 'L' if i % 2 == 0 else 'R'
    phx = 860 - PH_W // 2 if side == 'L' else 400 - PH_W // 2
    f = background(t, phx + PH_W / 2).copy()
    draw_phone(f, capframe(sc, max(0, min(1, u))).astype(np.float32), phx, (H - PH_H) // 2 + int((1 - min(1, u * 6)) * 30), 1)
    comp(f, text_layer(sc, side, min(1, (t - starts[i]) / 1.0)), 1 - max(0, (t - (starts[i] + sd[i] - .35)) / .35))
    return f

def frame(n):
    t = n / FPS
    if n < len(INTRO): return cv2.imread(INTRO[n]).astype(np.float32)
    if t < t_scenes:
        u = (t - len(INTRO) / FPS) / TAG_T
        f = background(t, W / 2).copy(); comp(f, tagline_layer(g['tagline'], u))
        if u < .12: f = f + (255 - f) * (1 - u / .12) * .9  # white flash like the Stable cut
        if u > .85: f = f * (1 - (u - .85) / .15 * .0)
        return f
    if t < t_end:
        i = max(k for k in range(len(scenes)) if starts[k] <= t)
        f = scene_frame(i, t)
        if i + 1 < len(scenes) and t > starts[i + 1] - XF:
            pass
        if t - starts[i] < XF and i > 0:
            pf = scene_frame(i - 1, starts[i] - 1e-3); a = (t - starts[i]) / XF; f = pf * (1 - a) + f * a
        return f
    u = (t - t_end) / END_T
    f = background(t, W / 2).copy(); comp(f, end_layer(u))
    if u > .86: f = f * (1 - (u - .86) / .14)
    if t - t_end < XF:
        pf = scene_frame(len(scenes) - 1, t_end - 1e-3); a = (t - t_end) / XF; f = pf * (1 - a) + f * a
    return f

if len(sys.argv) > 2 and sys.argv[2] == 'still':
    ts = [len(INTRO) / FPS + 1.2] + [s + min(1.4, d * .6) for s, d in zip(starts, sd)] + [t_end + 2.5]
    tiles = [cv2.resize(np.clip(frame(int(t * FPS)), 0, 255).astype(np.uint8), (640, 360)) for t in ts]
    while len(tiles) % 3: tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[k:k + 3]) for k in range(0, len(tiles), 3)]
    cv2.imwrite(os.path.join(HERE, sys.argv[1] + '-sheet.jpg'), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
    print('dur', round(DUR, 1)); sys.exit()

aud = OUT.replace('.mp4', '.wav'); tmp = OUT.replace('.mp4', '.tmp.mp4')
subprocess.run(['python3', '/home/claude/promo/tools/music2.py', g['music'], f'{DUR:.3f}', aud, f'{t_end:.3f}'], check=True)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', aud,
    '-c:v', 'libx264', '-crf', '21', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
for n in range(N): enc.stdin.write(np.clip(frame(n), 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); os.replace(tmp, OUT); print(OUT, round(DUR, 1))
