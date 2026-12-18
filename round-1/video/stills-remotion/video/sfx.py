# Sound effects made from scratch with numpy (same approach as demo-kit/scripts/sounds.py): nothing downloaded, no license.
from pathlib import Path
import numpy as np, soundfile as sf
R = 44100; rng = np.random.default_rng(3)
OUT = Path("../public/sfx"); OUT.mkdir(parents=True, exist_ok=True)
T = lambda s: np.arange(int(R * s)) / R

def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(x.size, 1 / R)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, x.size)

def norm(x, peak): return peak * x / (np.abs(x).max() + 1e-9)

def fade(x, a=0.3, b=0.3):
    n = x.size; e = np.ones(n); ia, ib = int(R * a), int(R * b)
    e[:ia] = np.linspace(0, 1, ia); e[n - ib:] = np.linspace(1, 0, ib); return x * e

def w(name, x): sf.write(OUT / f"{name}.wav", x.astype(np.float32), R)

# Night outside: wind + far traffic rumble + one distant siren
t = T(8); night = norm(band(rng.normal(size=t.size), 60, 400), 0.25) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.15 * t))
sir = np.sin(2 * np.pi * np.cumsum(700 + 250 * np.sin(2 * np.pi * 0.5 * t)) / R) * 0.04 * np.clip((t - 2) / 3, 0, 1) * np.clip((8 - t) / 2, 0, 1)
w("night", fade(night + sir, 1, 1.5))
# Fluorescent hallway hum
t = T(16); hum = sum(np.sin(2 * np.pi * 60 * k * t) / k for k in (1, 2, 3, 5)) * 0.05 + norm(band(rng.normal(size=t.size), 2000, 6000), 0.008)
w("hum", fade(hum, 1, 1))
# Soft footstep
t = T(0.25); w("step", norm(band(rng.normal(size=t.size), 80, 500) * np.exp(-t * 30), 0.35))
# UI blip (log line pops up)
t = T(0.12); w("blip", 0.25 * np.sin(2 * np.pi * 1320 * t) * np.exp(-t * 35))
# Error alert: two-tone descending beep x2
t = T(0.18); tone = lambda f: np.sin(2 * np.pi * f * t) * np.minimum(1, (0.18 - t) * 40) * np.minimum(1, t * 200)
gap = np.zeros(int(R * 0.06)); a = np.concatenate([tone(880), gap, tone(660), np.zeros(int(R * 0.25))])
w("alert", 0.3 * np.concatenate([a, a]))
# Desk phone ring: 440+480 Hz, warbled, 2 rings
t = T(1.2); ring = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * t)))
r1 = fade(ring, 0.01, 0.05) * 0.12; w("ring", np.concatenate([r1, np.zeros(int(R * 0.8)), r1]))
# Low tense drone
t = T(20); dr = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((55, 0), (55.4, 1), (82.4, 2), (110.3, 0.5))) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t))
w("drone", fade(norm(dr, 0.18), 3, 3))
# Whoosh (card change)
t = T(0.55); n = band(rng.normal(size=t.size), 300, 3000); w("whoosh", norm(n, 0.3) * np.sin(np.pi * t / t[-1]) ** 2)
# Keyboard typing burst (3 s)
t3 = T(3); kb = np.zeros(t3.size); k = T(0.03)
key = band(rng.normal(size=k.size), 1500, 7000) * np.exp(-k * 250)
pos = 0.0
while pos < 2.9:
    i = int(pos * R); kb[i:i + k.size] += key * rng.uniform(0.5, 1); pos += rng.uniform(0.06, 0.18)
w("typing", norm(kb, 0.22))
# Blocked buzz
t = T(0.35); w("buzz", 0.18 * np.sign(np.sin(2 * np.pi * 110 * t)) * np.minimum(1, (0.35 - t) * 30))
# Approve ding
t = T(1.0); w("ding", 0.22 * (np.sin(2 * np.pi * 1046.5 * t) + 0.5 * np.sin(2 * np.pi * 1568 * t)) * np.exp(-t * 4))
# Phone notification ping
t = T(0.5); w("ping", 0.2 * np.concatenate([np.sin(2 * np.pi * 1318 * T(0.1)) * np.exp(-T(0.1) * 20), np.sin(2 * np.pi * 1760 * t) * np.exp(-t * 8)]))
# Morning birds over light air
t = T(10); amb = norm(band(rng.normal(size=t.size), 100, 800), 0.05)
for s in rng.uniform(0.3, 9.3, 14):
    c = T(rng.uniform(0.08, 0.16)); f0 = rng.uniform(2800, 4200)
    ch = np.sin(2 * np.pi * np.cumsum(f0 + 1500 * np.sin(np.pi * c / c[-1])) / R) * np.sin(np.pi * c / c[-1]) * 0.05
    i = int(s * R); amb[i:i + c.size] += ch
w("birds", fade(amb, 1, 1.5))
# Data "pickup" chime for the canary code
t = T(0.8); w("pickup", 0.2 * sum(np.sin(2 * np.pi * f * t) * np.exp(-(t - d).clip(0) * 6) * (t >= d) for f, d in ((784, 0), (988, 0.08), (1175, 0.16))))
print(sorted(p.name for p in OUT.iterdir()))
# --- Dec 18 additions ---
# Impact: low boom + noise crack
t = T(1.4); boom = np.sin(2 * np.pi * (45 + 60 * np.exp(-t * 8)) * t) * np.exp(-t * 3.5)
crack = band(rng.normal(size=t.size), 800, 8000) * np.exp(-t * 25)
w("impact", norm(boom + 0.35 * norm(crack, 1), 0.8))
# Digital glitch: bit-crushed noisy bursts
t = T(0.9); g = np.zeros(t.size)
for s0 in np.arange(0, 0.85, 0.07):
    n = int(R * rng.uniform(0.02, 0.06)); i = int(s0 * R)
    seg = np.sign(np.sin(2 * np.pi * rng.uniform(200, 2400) * np.arange(n) / R)) * rng.uniform(0.3, 1)
    g[i:i + n] += np.round(seg * 4) / 4
w("glitch", norm(g + 0.3 * rng.normal(size=t.size) * (g != 0), 0.35))
# Marker on whiteboard: squeaky strokes
t = T(0.7); mk = band(rng.normal(size=t.size), 1200, 5000) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * np.sin(np.pi * t / t[-1])
mk += 0.15 * np.sin(2 * np.pi * np.cumsum(2400 + 500 * np.sin(2 * np.pi * 3 * t)) / R) * np.sin(np.pi * t / t[-1])
w("marker", norm(mk, 0.25))
# Phone vibrating on a wooden desk
t = T(0.6); vb = np.sign(np.sin(2 * np.pi * 160 * t)) * (0.5 + 0.5 * np.sin(2 * np.pi * 27 * t)) * np.minimum(1, t * 30) * np.minimum(1, (0.6 - t) * 30)
w("vibrate", norm(band(vb + 0.2 * rng.normal(size=t.size), 80, 2500), 0.45))
