"""E-544: can the corridor's mist nozzles still see the walkway past the new ducts? Before (Rev GN model) and after. As cover_A2.py of E-541: straight lines from a nozzle to a place 1.0 m over the deck, at most 2.83 m to the side. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np
from lib544 import load, FL
def hit(T, o, d):
    a, b, c = T[:, 0], T[:, 1], T[:, 2]; e1, e2 = b - a, c - a; s = o - a; q = np.cross(s, e1); h = np.cross(d, e2); det = (e1 * h).sum(1); ok = np.abs(det) > 1e-12; inv = np.where(ok, 1 / np.where(ok, det, 1), 0); u = (s * h).sum(1) * inv; v = (d * q).sum(1) * inv; t = (e2 * q).sum(1) * inv; return bool((ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > .03) & (t < .97)).any())
X0 = (1.45, 4.35, 7.25, 10.15, 13.05, 15.95, 18.85, 21.75, 24.65); X1 = (1.45, 4.35, 7.55, 10.15, 13.05, 15.95, 18.85, 21.75, 24.95); B = (0, 8.7, 17.4, 26.6); o = {}
for n, dl, h, z in (("before", "dl0", 2.32, .02), ("after", "dl1", 2.29, .10)):
    D = load(dl, "SP"); T = np.concatenate([t for k, t in D.items() if not k.startswith(("WM", "HT", "CREW"))]); miss = []; tot = 0
    for x in np.arange(.25, 26.3, .25):
        for q in (-.7, -.35, 0, .35, .7):
            p = np.array([x, FL + 1.0, q]); tot += 1
            box = (T.min(1) < p + .02).all(1) & (T.max(1) > p - .02).all(1); seen = False
            for nx in (X0 if n == 'before' else X1):
                if np.searchsorted(B, nx) != np.searchsorted(B, x) or np.hypot(nx - x, q - z) > 2.83: continue
                N = np.array([nx, FL + h, z]); lo, hi = np.minimum(N, p) - .05, np.maximum(N, p) + .05; K = T[(T.max(1) > lo).all(1) & (T.min(1) < hi).all(1)]
                if not hit(K, N, p - N): seen = True; break
            if not seen: miss.append([round(float(v), 2) for v in p])
    o[n] = dict(places=tot, seen=tot - len(miss), missed=miss)
json.dump(o, open("cover_E544.json", "w")); print({k: (v["seen"], v["places"]) for k, v in o.items()}); b = {tuple(m) for m in o["before"]["missed"]}; new = [m for m in o["after"]["missed"] if tuple(m) not in b]; C = [(1.0, 3.35, -1.08, -.06), (5.72, 7.34, -.19, 1.08), (23.10, 24.72, -.19, 1.08)]; inside = lambda m: any(a <= m[0] <= b and c <= m[2] <= d for a, b, c, d in C)
for n in o: o[n]["missed outside the cabinets"] = [m for m in o[n]["missed"] if not inside(m)]
json.dump(o, open("cover_E544.json", "w")); print({n: len(o[n]["missed outside the cabinets"]) for n in o}, o["after"]["missed outside the cabinets"][:30]); print("newly hidden", len(new), new[:40])
