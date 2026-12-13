# Original promo music, synthesised in numpy. usage: python3 music.py <style> <seconds> <out.wav> [endcard_t]
import os, numpy as np, scipy.signal as ss, scipy.io.wavfile as wf, sys
SR = 44100
rng = np.random.default_rng(7)

def T(d): return np.arange(int(d * SR)) / SR
def env(n, a=0.003, d=0.2, s=0.0, r=0.05, hold=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4))
    dec = s + (1 - s) * np.exp(-np.maximum(0, t - a) / max(d, 1e-4))
    e = e * dec
    if r and n > 0:
        k = min(n, int(r * SR)); e[-k:] *= np.linspace(1, 0, k)
    return e
def lp(x, f, o=2): return ss.lfilter(*ss.butter(o, min(0.99, f / (SR / 2))), x, axis=0)
def tvlp(x, fc, blk=256):
    out = np.zeros_like(x); zi = None
    for i in range(0, len(x), blk):
        f = float(np.atleast_1d(fc)[min(i, len(np.atleast_1d(fc)) - 1)])
        b, a = ss.butter(2, min(0.99, max(20, f) / (SR / 2)))
        if zi is None: zi = np.zeros(2)
        out[i:i + blk], zi = ss.lfilter(b, a, x[i:i + blk], zi=zi)
    return out
def hp(x, f, o=2): return ss.lfilter(*ss.butter(o, f / (SR / 2), 'high'), x, axis=0)
def bp(x, f0, f1, o=2): return ss.lfilter(*ss.butter(o, [f0 / (SR / 2), min(0.99, f1 / (SR / 2))], 'band'), x, axis=0)
def saw(f, t, ph=0): return 2 * ((f * t + ph) % 1) - 1
def sq(f, t, w=0.5): return np.where((f * t) % 1 < w, 1.0, -1.0)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)

def kick(g=1, f0=150, f1=45, d=0.35, click=0.3, drive=1.5):
    t = T(d); f = f1 + (f0 - f1) * np.exp(-t * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    v = np.tanh(np.sin(ph) * drive) * np.exp(-t * 7)
    v[:200] += rng.standard_normal(200) * click * np.linspace(1, 0, 200)
    return v * g
def snare(g=1, d=0.22, tone=190, bright=6000):
    t = T(d); n = hp(lp(rng.standard_normal(len(t)), bright), 900) * np.exp(-t * 18)
    o = np.sin(2 * np.pi * tone * t) * np.exp(-t * 30) * 0.6
    return (n + o) * g
def hat(g=1, d=0.05, f=7000):
    t = T(d); return hp(rng.standard_normal(len(t)), f) * np.exp(-t * 70) * g
def clap(g=1):
    t = T(0.25); n = bp(rng.standard_normal(len(t)), 900, 3500)
    e = np.zeros(len(t))
    for o in (0, 0.011, 0.022): i = int(o * SR); e[i:] += np.exp(-(t[: len(t) - i]) * (60 if o < 0.02 else 14))
    return n * e * g
def tom(g=1, f=90, d=0.5):
    t = T(d); fr = f * (1 + 0.6 * np.exp(-t * 20)); ph = 2 * np.pi * np.cumsum(fr) / SR
    return (np.tanh(1.6 * np.sin(ph)) * np.exp(-t * 6) + lp(rng.standard_normal(len(t)), 2000) * np.exp(-t * 40) * 0.3) * g
def anvil(g=1, f=320, d=0.6):  # metallic FM hit
    t = T(d); m = np.sin(2 * np.pi * f * 1.414 * t) * 4 * np.exp(-t * 9)
    v = np.sin(2 * np.pi * f * t + m) * np.exp(-t * 7) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 14)
    return v * g
def impact(g=1, d=2.5):
    t = T(d); f = 28 + 60 * np.exp(-t * 6); ph = 2 * np.pi * np.cumsum(f) / SR
    v = np.tanh(2.2 * np.sin(ph)) * np.exp(-t * 1.8)
    n = lp(rng.standard_normal(len(t)), 900) * np.exp(-t * 3) * 0.6
    return (v + n) * g
def riser(d=1.5, g=1):
    t = T(d); n = rng.standard_normal(len(t)); o = np.zeros_like(n); k = len(t)
    for i in range(0, k, 1024):
        fc = 300 + 7000 * (i / k) ** 2; o[i:i + 1024] = bp(n[i:i + 1024], fc * 0.6, fc * 1.5)
    return o * (t / d) ** 2 * g
def bassnote(m, d, kind='saw', cut=600, drive=2.5, g=1):
    t = T(d); f = mtof(m)
    v = saw(f, t) + 0.6 * saw(f * 1.005, t, 0.3) if kind == 'saw' else sq(f, t, 0.3) + 0.5 * np.sin(2 * np.pi * f / 2 * t)
    v = tvlp(v, cut + 2500 * np.exp(-t * 18))
    v = np.tanh(v * drive) * env(len(t), 0.004, d * 0.9, 0.5, 0.02)
    return v * g
def lead(m, d, kind='sq', cut=3500, g=1, vib=0.0):
    t = T(d); f = mtof(m) * (1 + vib * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t * 4))
    ph = np.cumsum(f) / SR
    if kind == 'sq': v = np.where(ph % 1 < 0.5, 1.0, -1.0) * 0.6 + np.where((ph * 1.004) % 1 < 0.25, 1.0, -1.0) * 0.4
    else: v = 2 * (ph % 1) - 1 + (2 * ((ph * 1.007) % 1) - 1)
    v = lp(v, cut, 2) * env(len(t), 0.005, d * 0.7, 0.6, 0.03)
    return v * g
def pad(ms, d, cut=1400, g=1):
    t = T(d); v = np.zeros(len(t))
    for m in ms:
        for dt in (-0.12, 0, 0.11): v += saw(mtof(m) * 2 ** (dt / 12), t, rng.random())
    v = lp(v / len(ms) / 3, cut, 2) * env(len(t), 0.25, 10, 1, 0.3)
    return v * g
def power(m, d, g=1, drive=4):  # distorted power chord
    t = T(d); v = sum(saw(mtof(x), t, rng.random()) for x in (m, m + 7, m + 12))
    v = np.tanh(lp(v, 3000) * drive); v = lp(v, 4500) * env(len(t), 0.005, d, 0.7, 0.04)
    return v * g

class Mix:
    def __init__(s, dur): s.N = int(dur * SR); s.L = np.zeros(s.N); s.R = np.zeros(s.N)
    def add(s, sig, at, g=1.0, pan=0.0):
        i = int(at * SR)
        if i >= s.N or i < 0: return
        k = min(len(sig), s.N - i); a = sig[:k] * g
        s.L[i:i + k] += a * (1 - max(0, pan)); s.R[i:i + k] += a * (1 + min(0, pan))
    def out(s): return np.stack([s.L, s.R], 1)

def build(style, dur, endt):
    M = Mix(dur); D = Mix(dur)  # music, drums (for sidechain)
    if style == 'dirtshot':
        bpm = 150; b = 60 / bpm; root = 40  # E2
        prog = [0, 0, -4, -2, 0, 0, 3, -2]   # E E C D E E G D (per bar)
        riff = [0, 0, 12, 0, 0, 10, 0, 7]
        nb = int(dur / (4 * b)) + 1
        for bar in range(nb):
            t0 = bar * 4 * b; r = root + prog[bar % 8]; endish = t0 >= endt
            for k in range(8):
                tt = t0 + k * b / 2
                if tt >= dur: break
                if not endish: M.add(bassnote(r + riff[k], b / 2 * 0.95, cut=500, drive=3), tt, 0.33)
            for q in range(4):
                tt = t0 + q * b
                D.add(kick(1, 160, 42, drive=2.2), tt, 0.85)
                if q % 2 == 1: D.add(snare(1, tone=210), tt, 0.55, 0)
                D.add(hat(1), tt + b / 2, 0.22, 0.3)
            if bar % 2 == 0 and not endish: M.add(power(r + 12, 4 * b * 0.5, drive=5), t0, 0.16, -0.3); M.add(power(r + 12, 4 * b * 0.5, drive=5), t0 + 0.012, 0.16, 0.3)
            if not endish:
                ar = [0, 7, 12, 15, 12, 7, 19, 15]
                for k in range(16): M.add(lead(r + 24 + ar[k % 8], b / 4 * 0.9, 'saw', 2400), t0 + k * b / 4, 0.045, 0.4 if k % 2 else -0.4)
        M.add(riser(1.2), max(0, endt - 1.2), 0.18); D.add(impact(), endt, 0.6)
        M.add(power(root + 12, 3.0, drive=5), endt, 0.2)
    elif style == 'quack':
        bpm = 172; b = 60 / bpm; root = 38  # D2
        prog = [0, 0, -2, -4, 0, 0, 5, 3]
        mel = [12, 15, 17, 15, 12, 10, 12, None, 15, 17, 20, 19, 17, 15, 17, None]
        nb = int(dur / (4 * b)) + 1
        for bar in range(nb):
            t0 = bar * 4 * b; r = root + prog[bar % 8]; endish = t0 >= endt
            for k in range(8):
                tt = t0 + k * b / 2
                if not endish: M.add(bassnote(r + (12 if k % 2 else 0), b / 2 * 0.9, 'sq', cut=900, drive=2), tt, 0.26)
            for q in range(4):
                tt = t0 + q * b
                D.add(kick(1, 140, 48, d=0.25), tt, 0.75)
                if q % 2 == 1: D.add(snare(1, d=0.18, tone=230, bright=8000), tt, 0.5)
                for e in (0.25, 0.5, 0.75): D.add(hat(1, 0.03, 8000), tt + e * b, 0.12 if e != 0.5 else 0.2, 0.4)
            if bar % 4 == 3: D.add(snare(1, 0.12), t0 + 3.5 * b, 0.35); D.add(snare(1, 0.12), t0 + 3.75 * b, 0.4)
            if not endish:
                for k in range(8):
                    m = mel[(bar % 2) * 8 + k]
                    if m is not None: M.add(lead(r + 24 + m, b / 2 * 0.85, 'sq', 4200, vib=0.004), t0 + k * b / 2, 0.075, 0.15)
                M.add(pad([r + 12, r + 15, r + 19], 4 * b, 1100), t0, 0.07)
        M.add(riser(1.0), max(0, endt - 1.0), 0.16); D.add(impact(1, 2), endt, 0.5)
        M.add(lead(root + 36, 1.5, 'sq', 3000, vib=0.01), endt, 0.08)
    elif style == 'crusher':
        bpm = 98; b = 60 / bpm; root = 36  # C2
        nb = int(dur / (4 * b)) + 1
        for bar in range(nb):
            t0 = bar * 4 * b; endish = t0 >= endt
            pat = [1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0]
            for k in range(16):
                tt = t0 + k * b / 4
                if pat[k]: D.add(kick(1, 120, 38, d=0.45, drive=3.0), tt, 0.9)
                if k in (4, 12): D.add(clap(1), tt, 0.45); D.add(anvil(1, 410, 0.5), tt, 0.13, 0.3)
                if k % 2 == 1: D.add(hat(1, 0.04, 6000), tt, 0.14, -0.35)
                if k in (3, 10, 14): D.add(anvil(1, 260 + 40 * (k % 3), 0.4), tt, 0.09, -0.4)
            if not endish:
                line = [0, 0, 3, 0, -2, 0, 5, 3]
                for k in range(8):
                    M.add(bassnote(root + line[k] + (0 if bar % 4 < 2 else -2), b / 2 * 0.98, cut=260, drive=5), t0 + k * b / 2, 0.4)
                M.add(pad([root + 24, root + 27, root + 31], 4 * b, 700), t0, 0.08)
                g = lp(rng.standard_normal(int(4 * b * SR)), 220) * 0.5
                M.add(g * env(len(g), 0.4, 10, 1, 0.4), t0, 0.12)
        M.add(riser(1.4), max(0, endt - 1.4), 0.2); D.add(impact(1, 3), endt, 0.75); D.add(anvil(1, 180, 2.0), endt, 0.2)
    elif style == 'molten':
        bpm = 124; b = 60 / bpm; root = 33  # A1
        prog = [[0, 3, 7], [-4, 0, 3], [-7, -4, 0], [-5, -1, 2]]  # Am F Dm E(ish)
        nb = int(dur / (4 * b)) + 1
        for bar in range(nb):
            t0 = bar * 4 * b; ch = prog[bar % 4]; r = root + ch[0]; endish = t0 >= endt
            for q in range(4):
                tt = t0 + q * b
                D.add(kick(1, 130, 40, d=0.4, drive=2), tt, 0.8)
                if q % 2 == 1: D.add(snare(1, 0.3, 180, 5000), tt, 0.45); D.add(clap(1), tt, 0.2)
                D.add(hat(1, 0.06, 6500), tt + b / 2, 0.16, 0.3)
            for tq, f in ((2.5, 110), (3.0, 90), (3.5, 75)):
                if bar % 2 == 1: D.add(tom(1, f), t0 + tq * b, 0.35, -0.2)
            if not endish:
                for k in range(16): M.add(bassnote(r + 12 + (12 if k % 4 == 2 else 0), b / 4 * 0.9, cut=450, drive=2.5), t0 + k * b / 4, 0.22)
                M.add(pad([root + 24 + x for x in ch] + [root + 36 + ch[0]], 4 * b, 1600 if bar % 8 < 4 else 2400), t0, 0.12)
                if bar % 2 == 0:
                    for j, x in enumerate([12, 15, 19, 24]): M.add(lead(root + 36 + ch[0] + (x - 12), b * 0.9, 'saw', 2600), t0 + j * b, 0.05, 0.3 * (1 if j % 2 else -1))
        M.add(riser(1.6), max(0, endt - 1.6), 0.2); D.add(impact(1, 3), endt, 0.7)
        M.add(pad([root + 24, root + 31, root + 36, root + 40], 3.0, 1800), endt, 0.18)
    elif style == 'forge':  # (9.12) heavy industrial: half-time drums, distorted power chords, anvils, one big drop at the reveal
        bpm = 100; b = 60 / bpm; root = 28  # E1
        drop = float(os.environ.get('DROP', '10.2'))
        prog = [0, 0, 3, 5, 0, 0, 7, 6]
        nb = int(dur / (4 * b)) + 2
        for bar in range(nb):
            t0 = bar * 4 * b
            if t0 >= endt: break
            r = root + prog[bar % 8]; big = t0 >= drop - 0.01
            for q in range(4):
                tt = t0 + q * b
                if q in (0, 2) or (big and q == 3): D.add(kick(1, 120, 38, d=0.5, drive=3), tt, 0.95)
                if q in (1, 3): D.add(snare(1, 0.35, 170, 4200), tt, 0.55); D.add(clap(1), tt, 0.18)
                D.add(hat(1, 0.05, 7000), tt + b / 2, 0.12 if not big else 0.2, 0.25)
                if big: D.add(hat(1, 0.03, 9000), tt + b / 4, 0.08, -0.25); D.add(hat(1, 0.03, 9000), tt + 3 * b / 4, 0.08, -0.25)
            D.add(anvil(1, 300 if bar % 2 else 240, 0.7), t0, 0.22 if not big else 0.3, 0.2)
            if bar % 2 == 1: D.add(anvil(1, 410, 0.4), t0 + 2.5 * b, 0.15, -0.3)
            M.add(power(r + 12, 2 * b * 0.95, drive=5 if big else 3.5), t0, 0.16 if not big else 0.22)
            M.add(power(r + 12 + (0 if bar % 2 == 0 else 3), 2 * b * 0.95, drive=5 if big else 3.5), t0 + 2 * b, 0.16 if not big else 0.22)
            for k in range(8): M.add(bassnote(r, b / 2 * 0.8, cut=300, drive=3), t0 + k * b / 2, 0.25)
            if big:
                for j, x in enumerate([12, 15, 17, 19, 22, 19, 17, 15]): M.add(lead(r + 24 + x, b / 2 * 0.9, 'saw', 3000, vib=0.2), t0 + j * b / 2, 0.06, 0.3 * (1 if j % 2 else -1))
        M.add(riser(1.8), max(0, drop - 1.8), 0.25); D.add(impact(1, 2.5), drop, 0.8); D.add(anvil(1, 160, 2.2), drop, 0.3)
        M.add(riser(1.4), max(0, endt - 1.4), 0.2); D.add(impact(1, 3), endt, 0.8); D.add(anvil(1, 180, 2.0), endt, 0.25)
        M.add(pad([root + 24, root + 31, root + 36, root + 40], 3.4, 1500), endt, 0.2)
    # sidechain music on drum kicks
    ds = D.out(); ms = M.out()
    envk = lp(np.abs(ds).mean(1), 8); envk = envk / (envk.max() + 1e-9)
    ms = ms * (1 - 0.45 * envk)[:, None]
    x = ms + ds
    x = np.tanh(x * 1.1) / 1.1
    # fade out the last 1.2 s
    k = int(1.2 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.5
    return x

if __name__ == '__main__':
    style, dur, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    endt = float(sys.argv[4]) if len(sys.argv) > 4 else dur - 4
    x = build(style, dur, endt)
    extra = sys.argv[5] if len(sys.argv) > 5 else ''
    # optional sfx list "kind@t,kind@t"
    if extra:
        M = Mix(dur)
        for it in extra.split(','):
            kd, t = it.split('@'); t = float(t)
            if kd == 'boom': M.add(impact(1, 3.5), t, 0.9)
            if kd == 'thud': M.add(kick(1, 90, 30, d=0.6, drive=3), t, 0.7)
            if kd == 'whoosh': M.add(riser(0.6), t, 0.3)
        x = x + M.out()
    x = x / (np.abs(x).max() + 1e-9) * 0.89
    wf.write(out, SR, (x * 32767).astype(np.int16))
    print('ok', out, x.shape)
