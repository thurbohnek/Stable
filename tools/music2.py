# New promo music (10.12), synthesised. usage: python3 music2.py <style> <seconds> <out.wav> <outro_t> [sfx]
# Every style is laid out in bars so cuts in the films can sit on bar lines; the outro (logo) gets its own hit + tail.
import os, sys, numpy as np, scipy.signal as ss, scipy.io.wavfile as wf
sys.path.insert(0, os.path.dirname(__file__))
from music import (SR, T, env, lp, hp, bp, saw, sq, mtof, kick, snare, hat, clap, tom, anvil, impact, riser, Mix, rng)

def reverb(x, sec=2.2, mix=0.25, pre=0.02, damp=5000, seed=3):
    r = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    out = np.zeros_like(x)
    for ch in range(2):
        ir = r.standard_normal(n) * np.exp(-t * 6.9 / sec); ir = lp(ir, damp); ir[: int(pre * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        out[:, ch] = ss.fftconvolve(x[:, ch], ir)[: len(x)]
    return x * (1 - mix) + out * mix * 2.2

def sat(x, d=1.5): return np.tanh(x * d) / np.tanh(d)

def supersaw(m, d, g=1, cut=2500, a=0.01, rel=0.1, n=7, det=0.18):
    t = T(d); v = np.zeros(len(t))
    for k in range(n):
        dt = (k - (n - 1) / 2) / ((n - 1) / 2) * det
        v += saw(mtof(m) * 2 ** (dt / 12), t, rng.random())
    v = lp(v / n, cut, 2) * env(len(t), a, 10, 1, rel)
    return v * g

def chord(ms, d, **kw): return sum(supersaw(m, d, **kw) for m in ms) / max(1, len(ms)) ** 0.5

def pluck(m, d=0.25, g=1, cut=3000, kind='saw'):
    t = T(d); f = mtof(m)
    v = saw(f, t) if kind == 'saw' else sq(f, t, 0.25)
    v = lp(v, cut) * np.exp(-t * 14)
    return v * g

def sub(m, d, g=1, glide=0):
    t = T(d); f = mtof(m) * (1 + glide * np.exp(-t * 30)); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env(len(t), 0.004, 10, 1, 0.03) * g

def reese(m, d, g=1, cut=900):
    t = T(d); f = mtof(m)
    v = saw(f, t) + saw(f * 1.012, t, 0.4) + 0.5 * saw(f / 2, t, 0.2)
    v = np.tanh(lp(v, cut, 2) * 2.2) * env(len(t), 0.005, 10, 1, 0.03)
    return v * g

def brass(ms, d, g=1):
    t = T(d); v = np.zeros(len(t))
    for m in ms:
        for dt in (-0.07, 0.07): v += saw(mtof(m) * 2 ** (dt / 12), t, rng.random())
    cut = 600 + 3200 * np.minimum(1, t / 0.08) * np.exp(-t * 2.5)
    out = np.zeros(len(t))
    for i in range(0, len(t), 512):
        out[i:i + 512] = lp(v[i:i + 512], float(cut[i]), 1)
    return np.tanh(out / len(ms) * 1.8) * env(len(t), 0.02, 10, 1, 0.08) * g

def taiko(g=1, f=70):
    t = T(0.9); fr = f * (1 + 0.8 * np.exp(-t * 25)); ph = 2 * np.pi * np.cumsum(fr) / SR
    body = np.sin(ph) * np.exp(-t * 5)
    skin = lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 30) * 0.5
    return np.tanh((body + skin) * 1.8) * g

def shaker(g=1): t = T(0.08); return bp(rng.standard_normal(len(t)), 5000, 12000) * np.exp(-t * 50) * g

def sidechain(x, hits, depth=0.55, rel=0.18):
    g = np.ones(len(x))
    for h in hits:
        i = int(h * SR); n = int(rel * SR)
        if i >= len(g): continue
        k = min(n, len(g) - i); g[i:i + k] = np.minimum(g[i:i + k], 1 - depth * (1 - np.arange(k) / n) ** 2)
    return x * g[:, None]

def master(x):
    x = hp(x, 28)
    # gentle glue compression (rms follower)
    e = np.sqrt(np.maximum(lp((x ** 2).mean(1), 8), 0) + 1e-9); gr = np.minimum(1, (0.3 / (e + 1e-6)) ** 0.2)
    x = x * gr[:, None]
    x = sat(x / (np.abs(x).max() + 1e-9) * 1.25, 1.2)
    return x / (np.abs(x).max() + 1e-9) * 0.9

# ------------------------------------------------------------------ styles
def molten2(dur, ot):
    """Epic cinematic build, 144 bpm, D minor. One bar per furnace era; bar 7 = MAXED drop; logo hit at ot."""
    bpm = 144; b = 60 / bpm; bar = 4 * b
    M = Mix(dur); D = Mix(dur); kicks = []
    prog = [[50, 53, 57], [46, 50, 53], [53, 57, 60], [48, 52, 55], [50, 53, 57], [46, 50, 53], [43, 46, 50], [45, 49, 52]]
    bass = [38, 34, 41, 36, 38, 34, 31, 33]
    nb = int(ot / bar + 0.001)
    for i in range(nb):
        t0 = i * bar; c = prog[i % 8]; lvl = min(1, i / 6); M_g = 0.55 + 0.45 * lvl
        # strings ostinato (8ths), grows
        for s in range(8):
            M.add(pluck(c[s % 3] + 12, 0.22, cut=1800 + 2500 * lvl), t0 + s * b / 2, 0.10 + 0.08 * lvl, pan=(-0.3 if s % 2 else 0.3))
        M.add(chord([m + 12 for m in c], bar, cut=900 + 2600 * lvl, a=0.15), t0, 0.05 + 0.1 * lvl)
        M.add(sub(bass[i % 8], bar * 0.98), t0, 0.32)
        M.add(anvil(1, 420), t0, 0.12 + 0.08 * lvl, pan=0.25)
        if i >= 1:
            for k in range(4): D.add(kick(1, 120, 42, 0.4, drive=2), t0 + k * b, 0.55); kicks.append(t0 + k * b)
        if i >= 2:
            for k in range(8): D.add(hat(1, 0.04), t0 + k * b / 2 + b / 4, 0.10, pan=0.2)
        if i >= 3:
            for k in (1, 3): D.add(snare(1, 0.25, 200, 7000), t0 + k * b, 0.38)
        if i >= 4:
            M.add(brass([m + 12 for m in c], b * 0.9), t0, 0.16); M.add(brass([m + 12 for m in c], b * 0.45), t0 + 2.5 * b, 0.12)
            for k in (0, 1.5, 2, 3.5): D.add(taiko(1, 65), t0 + k * b, 0.35)
        if i == nb - 1: D.add(impact(1, 2.5), t0, 0.55); M.add(brass([62, 65, 69], bar * 0.95), t0, 0.2)
        if i == nb - 2:
            M.add(riser(bar, 1), t0, 0.22)
            for k in range(16): D.add(snare(1, 0.12, 220, 8000), t0 + 2 * b + k * b / 8, 0.12 + 0.2 * k / 16)
    # outro: big hit + held chord + reverb tail
    D.add(impact(1, 3.5), ot, 0.8); D.add(taiko(1, 55), ot, 0.6); M.add(anvil(1, 220, 2.0), ot, 0.2)
    M.add(chord([50, 57, 62, 65, 69], dur - ot, cut=2400, a=0.02, rel=1.2), ot, 0.22)
    M.add(sub(26, dur - ot), ot, 0.3)
    return M, D, kicks


def dirt2(dur, ot):
    """Electro/drum&bass, 144 bpm grid (half-time intro, double-time drums from bar 2), E minor; BOOM bar at nb-2."""
    bpm = float(os.environ.get('BPM', 144)); b = 60 / bpm; bar = 4 * b; nb = int(os.environ.get('NB') or int(ot / bar + 0.001))
    M = Mix(dur); D = Mix(dur); kicks = []
    prog = [40, 40, 36, 38, 40, 40, 43, 38]
    for i in range(nb):
        t0 = i * bar; r = prog[i % 8]; boom = (i == nb - 2); after = (i == nb - 1)
        if boom:
            D.add(impact(1, 3.0), t0 + 0.05, 1.0); M.add(sub(r - 12, bar, glide=1.5), t0, 0.45); continue
        if after:
            M.add(chord([r + 12, r + 19, r + 24], bar, cut=1200, a=0.3), t0, 0.18)
            for s in range(4): M.add(pluck(r + 24 + [0, 3, 7, 10][s], 0.3, cut=2500, kind='sq'), t0 + s * b, 0.09)
            continue
        # reese bass, 8th pulses
        for s in range(8): M.add(reese(r if s % 4 else r - 12, b / 2 * 0.95, cut=700 + 900 * (i / nb)), t0 + s * b / 2, 0.22)
        # arp lead
        if i >= 1:
            arp = [r + 24, r + 31, r + 27, r + 34]
            for s in range(16): M.add(pluck(arp[s % 4], 0.12, cut=4000, kind='sq'), t0 + s * b / 4, 0.06, pan=(0.35 if s % 2 else -0.35))
        if i == 0:
            for k in (0, 2.5): D.add(kick(1, 140, 45, 0.45, drive=2.5), t0 + k * b, 0.6); kicks.append(t0 + k * b)
            D.add(snare(1, 0.3, 190, 7000), t0 + 2 * b, 0.4)
            M.add(riser(bar, 1), t0, 0.12)
        else:
            for k in (0, 1.25, 2.5, 3.5): D.add(kick(1, 150, 45, 0.35, drive=2.5), t0 + k * b, 0.6); kicks.append(t0 + k * b)
            for k in (1, 3): D.add(snare(1, 0.22, 200, 8000), t0 + k * b, 0.45)
            for k in range(16): D.add(hat(1, 0.03), t0 + k * b / 4, 0.07 if k % 2 else 0.11, pan=0.25)
        if i == nb - 3:
            M.add(riser(bar, 1), t0, 0.25)
            for k in range(8): D.add(snare(1, 0.1, 230, 9000), t0 + 2 * b + k * b / 4, 0.15 + 0.2 * k / 8)
    D.add(taiko(1, 55), ot, 0.6); M.add(chord([52, 59, 64, 67, 71], dur - ot, cut=2600, a=0.02, rel=1.2), ot, 0.22); M.add(sub(28, dur - ot), ot, 0.3)
    return M, D, kicks

def quack2(dur, ot):
    """Bouncy chiptune-funk, 144 bpm, F major; one bar per boss, comment-bait bar at the end."""
    bpm = 144; b = 60 / bpm; bar = 4 * b; nb = int(ot / bar + 0.001)
    M = Mix(dur); D = Mix(dur); kicks = []
    prog = [[53, 57, 60], [50, 53, 57], [46, 50, 53], [48, 52, 55]]
    mel = [77, 79, 81, 84, 81, 79, 77, 74, 72, 74, 77, 79, 77, 74, 72, 69]
    for i in range(nb):
        t0 = i * bar; c = prog[i % 4]; last = (i == nb - 1)
        for s in range(8):  # bouncy octave bass
            M.add(pluck(c[0] - 12 + (12 if s % 2 else 0), b / 2 * 0.9, cut=1400, kind='sq'), t0 + s * b / 2, 0.18)
        for s in (0.5, 1.5, 2.5, 3.5): M.add(chord([m + 12 for m in c], b * 0.35, cut=3000, a=0.005, rel=0.05), t0 + s * b, 0.09)
        if i >= 1 and not last:
            for s in range(8): M.add(pluck(mel[(i * 8 + s) % 16] - (0 if i % 2 else 5), b / 2 * 0.9, cut=5000, kind='sq'), t0 + s * b / 2, 0.08, pan=0.15)
        for k in range(4): D.add(kick(1, 130, 50, 0.3, drive=1.6), t0 + k * b, 0.5 if not last else 0.25); kicks.append(t0 + k * b)
        if i >= 1:
            for k in (1, 3): D.add(clap(1), t0 + k * b, 0.4)
            for k in range(8): D.add(hat(1, 0.04), t0 + k * b / 2 + b / 4, 0.1)
            for k in range(16): D.add(shaker(1), t0 + k * b / 4, 0.04)
        if i == nb - 2: M.add(riser(bar, 1), t0, 0.15)
    D.add(impact(1, 2.0), ot, 0.5); M.add(chord([65, 69, 72, 77], dur - ot, cut=3500, a=0.01, rel=1.0), ot, 0.2)
    for s, m in enumerate([77, 81, 84, 89]): M.add(pluck(m, 0.4, cut=6000, kind='sq'), ot + s * b / 2, 0.1)
    return M, D, kicks

def crush2(dur, ot):
    """Heavy half-time trap/rock, 144 bpm grid (72 felt), C minor; every bar a bigger rock; the last bar stops dead."""
    bpm = 144; b = 60 / bpm; bar = 4 * b; nb = int(ot / bar + 0.001)
    M = Mix(dur); D = Mix(dur); kicks = []
    prog = [36, 36, 39, 34, 36, 36, 41, 43]
    for i in range(nb):
        t0 = i * bar; r = prog[i % 8]; lvl = min(1, i / 5); last = (i == nb - 1)
        if last:  # the crusher trips: everything stops, one low thud and a falling tone
            D.add(kick(1, 90, 30, 0.8, drive=3), t0 + 0.1, 0.7)
            t = T(1.2); f = 400 * np.exp(-t * 2.5); v = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2)
            M.add(v, t0 + 0.15, 0.15); continue
        M.add(sub(r - 12, bar * 0.98, glide=0.4), t0, 0.4)
        # distorted chug (power chord 8ths, palm-muted feel)
        for s in range(8):
            if i >= 2 and (s in (0, 3, 6) or lvl > 0.8):
                t = T(b / 2 * 0.8); v = sum(saw(mtof(x), t, rng.random()) for x in (r + 12, r + 19, r + 24))
                v = np.tanh(lp(v, 1800) * 5) * np.exp(-t * 9); M.add(lp(v, 3500), t0 + s * b / 2, 0.12 + 0.06 * lvl)
        D.add(kick(1, 110, 38, 0.6, drive=3), t0, 0.75); kicks.append(t0)
        D.add(kick(1, 110, 38, 0.5, drive=3), t0 + 1.5 * b, 0.55); kicks.append(t0 + 1.5 * b)
        D.add(snare(1, 0.35, 180, 6000), t0 + 2 * b, 0.55); D.add(clap(1), t0 + 2 * b, 0.25)
        for k in range(8): D.add(hat(1, 0.035), t0 + k * b / 2, 0.08)
        if i >= 3:
            for k in range(6): D.add(hat(1, 0.02), t0 + 3 * b + k * b / 6, 0.07)
        M.add(anvil(1, 180), t0, 0.07 + 0.08 * lvl)
        if i == nb - 3: M.add(riser(bar, 1), t0, 0.2)
    D.add(impact(1, 3.0), ot, 0.75); M.add(chord([48, 55, 60, 63], dur - ot, cut=2000, a=0.02, rel=1.2), ot, 0.2); M.add(sub(24, dur - ot), ot, 0.3)
    return M, D, kicks

STYLES = {'molten2': molten2, 'dirt2': dirt2, 'quack2': quack2, 'crush2': crush2}

if __name__ == '__main__':
    style, dur, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    ot = float(sys.argv[4]) if len(sys.argv) > 4 else dur - 3.3
    M, D, kicks = STYLES[style](dur, ot)
    m = sidechain(M.out(), kicks, 0.45, 0.2)
    x = reverb(m, 2.4, 0.22) + reverb(D.out(), 1.2, 0.12)
    if len(sys.argv) > 5 and sys.argv[5]:
        S = Mix(dur)
        for it in sys.argv[5].split(','):
            kd, t = it.split('@'); t = float(t)
            if kd == 'boom': S.add(impact(1, 3.5), t, 0.8)
            if kd == 'thud': S.add(kick(1, 90, 30, d=0.6, drive=3), t, 0.7)
            if kd == 'whoosh': S.add(riser(0.6), t, 0.3)
            if kd == 'hit': S.add(taiko(1, 60), t, 0.6)
        x = x + reverb(S.out(), 1.5, 0.2)
    k = int(1.0 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.5
    x = master(x)
    wf.write(out, SR, (x * 32767).astype(np.int16)); print('ok', out)
