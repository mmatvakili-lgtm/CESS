"""Sound design. Every element that appears gets its own short sound:
- the pitch depends on the element's group name (stable per element, walks up a pentatonic scale for r0,r1,r2...)
- the timbre depends on the element kind (tile / pill / icon / text)
No beat, no loop. The last page (logo) is silent."""
import re, wave
import numpy as np

SR = 44100
SC = [0, 2, 4, 7, 9]

class Sig(np.ndarray):
    def __add__(a, b):
        n = max(len(a), len(b)); o = np.zeros(n).view(Sig)
        o[:len(a)] += np.asarray(a); o[:len(b)] += np.asarray(b); return o

def _env(n, dec, att=.004):
    x = np.arange(n) / SR
    return np.exp(-dec * x) * np.minimum(1, x / att)

def tone(f, d, v, dec, f2=None, att=.004):
    n = int(SR * d); x = np.arange(n) / SR
    ph = 2 * np.pi * (f * x + ((f2 - f) * x * x / (2 * d) if f2 else 0))
    return (v * np.sin(ph) * _env(n, dec, att) * np.minimum(1, (d - x) / .03)).view(Sig)

def noise(d, v, sm=20, rng=np.random.default_rng(21)):
    n = int(SR * d)
    return (v * np.convolve(rng.standard_normal(n), np.ones(sm) / sm, 'same') * np.sin(np.pi * np.linspace(0, 1, n)) ** 2).view(Sig)

def element_kind(w, h, fill):
    if fill > .55 and w >= 500: return "tile"
    if fill > .55 and h <= 140: return "pill"
    if abs(w - h) < 8 and w <= 320 and fill > .25: return "icon"
    if fill > .55: return "icon"
    return "text"

def freq(name, kind, k=0):
    base = re.sub(r'[^A-Za-z]', '', name) or 'x'
    idx = sum(ord(c) for c in base) % 5
    m = re.findall(r'\d+', name)
    step = int(m[0]) if m and name.startswith("(") else (int(m[-1]) if m else 0)
    n = idx + k + step
    semi = SC[n % 5] + 12 * (n // 5)
    return 261.63 * 2 ** ((semi + {'tile': 0, 'pill': 12, 'icon': 12, 'text': 7}[kind]) / 12)

def element_sound(name, kind):
    f = freq(name, kind, 0 if kind != 'text' else 2)
    if kind == 'tile': return tone(f, .22, .2, 16) + tone(f * 1.5, .2, .06, 22) + noise(.012, .04, 2)
    if kind == 'pill': return tone(f, .18, .16, 20, f * 1.12) + tone(f * 2, .12, .04, 30)
    if kind == 'icon': return tone(f, .5, .15, 7) + tone(f * 2.76, .3, .05, 12) + tone(f * 1.5, .35, .05, 9)
    return tone(f, .12, .1, 32)

EFFECTS = {
    "thud":  lambda: tone(120, .5, .3, 9, 70) + noise(.08, .25, 3) + tone(300, .3, .1, 14),
    "click": lambda: tone(1300, .04, .2, 70) + tone(900, .2, .1, 18),
    "sting": lambda: tone(784, .4, .12, 6) + tone(1175, .5, .1, 6),
    "boom":  lambda: tone(90, .5, .3, 6) + tone(60, .7, .2, 5),
    "flow":  lambda: noise(.5, .22, 10) + tone(500, .5, .05, 4, 900),
}

def build(events, manual, transitions, silent_from, warp, dur_internal, path, pad=True):
    """events: [(t, name, w, h, fill)] in internal time. Everything is scaled by warp."""
    A = np.zeros(int(SR * dur_internal * warp))
    def add(at, s):
        if at >= silent_from - .05 or at < 0: return
        i = int(at * warp * SR); n = min(len(s), len(A) - i)
        if n > 0: A[i:i + n] += np.asarray(s)[:n]
    for t, name, w, h, fill in events: add(t, element_sound(name, element_kind(w, h, fill)))
    for c in transitions: add(c - .3, noise(.55, .45) + tone(220, .55, .06, 3, 660))
    add(silent_from - .45, tone(660, .4, .08, 6))
    for t, eff in manual: add(t, EFFECTS[eff]())
    if pad:   # extremely quiet pad so silence does not feel empty
        ch = [(147, 175, 220), (131, 165, 196), (117, 147, 175), (131, 165, 196)]
        for k in range(int(silent_from / 3.4) + 1):
            for f in ch[k % 4]: add(k * 3.4, tone(f, 3.9, .012, .35, att=1.2))
    L0 = int((silent_from - 1.0) * warp * SR); A[L0:] *= np.linspace(1, 0, len(A) - L0); A[int(silent_from * warp * SR):] = 0
    A *= .72 / max(np.abs(A).max(), 1e-6)
    with wave.open(str(path), 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((A * 32767).astype(np.int16).tobytes())
