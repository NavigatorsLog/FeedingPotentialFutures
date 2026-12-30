"""E-527: open channels and pumped lines by one friction law (Colebrook-White), valid at any gravity. AI safety gate not yet passed; human review required (DR-25)."""
import math
GR = dict(Earth=9.80665, Mars=3.71, Moon=1.62); NU = 1.0e-6; RHO = 1000.
def vel(R, S, g, ks): k = math.sqrt(8 * g * R * S); return -2 * k * math.log10(ks / (14.8 * R) + 2.51 * NU / (4 * R * k))
def half(d, S, g, ks=1.5e-4): return 1000 * math.pi * d * d / 8 * vel(d / 4, S, g, ks)
def rect(w, y, S, g, ks=1.5e-4): a = w * y; return 1000 * a * vel(a / (w + 2 * y), S, g, ks)
def bis(f, lo, hi):
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (lo, m) if f(m) else (m, hi)
    return hi
dmin = lambda q, S, g, ks=1.5e-4: bis(lambda d: half(d, S, g, ks) >= q, .002, 1.)
depth = lambda q, w, S, g, ks=1.5e-4: bis(lambda y: rect(w, y, S, g, ks) >= q, 1e-4, .3)
def dp(q, d, L, K=0., ks=1.5e-5):
    v = q / 1000 / (math.pi * d * d / 4); re = v * d / NU; f = .02
    if re < 2300: f = 64 / re
    else:
        for _ in range(40): f = (-2 * math.log10(ks / 3.7 / d + 2.51 / re / math.sqrt(f))) ** -2
    return (f * L / d + K) * RHO * v * v / 2000, v                          # kPa, m/s
if __name__ == "__main__":
    for ks in (1.5e-6, 1.5e-5, 4.5e-5, 1.5e-4): print(ks, {k: round(half(.0221, .01, g, ks), 4) for k, g in GR.items()}, {k: round(half(.0235, .01, g, ks), 4) for k, g in GR.items()})
