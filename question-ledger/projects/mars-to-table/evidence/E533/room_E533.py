"""E-533 G7: is there room for a clamp and a hand on each plant food pipe? Uses the Rev GF route list and the solids of E-527's clash test. AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, math, numpy as np
sys.path.insert(0, '/home/claude/e529m/new')
from clash_E527 import *
RING, HAND, WIDE = .020, .080, 3      # metres; directions next to each other out of 12 (a quarter turn)
def near(a, b, c, h, m=.25): return bool(((np.minimum(a, b) - m < c + h) & (np.maximum(a, b) + m > c - h)).all())
def solids(r, L, me, a, b):
    """what stands within 0.25 m of this straight piece (amendment A1: speed only)"""
    B = [(c, h) for n, c, h in BX[r] if near(a, b, c, h)]; T = [(x, z, rr, y0, y1) for n, x, z, rr, y0, y1 in CYL(r) if near(a, b, np.array([x, (y0 + y1) / 2, z]), np.array([rr, (y1 - y0) / 2, rr]))]; S = []
    for k, p in enumerate(L):
        if k == me: continue
        for u, v in zip(p["pts"], p["pts"][1:]):
            u, v = np.array(u, float), np.array(v, float)
            if near(a, b, (u + v) / 2, np.abs(u - v) / 2 + p["od"] / 2000): S.append((u, v - u, p["od"] / 2000))
    return B, T, S
def inside(Q, B, T, S):
    out = np.zeros(len(Q), bool)
    for c, h in B: out |= (np.abs(Q - c) < h).all(1)
    for x, z, rr, y0, y1 in T: out |= (np.hypot(Q[:, 0] - x, Q[:, 2] - z) < rr) & (Q[:, 1] > y0) & (Q[:, 1] < y1)
    for a, e, rr in S: w = np.clip(((Q - a) @ e) / max(e @ e, 1e-12), 0, 1); out |= np.linalg.norm(Q - a - w[:, None] * e, axis=1) < rr
    zz = np.maximum(np.abs(Q[:, 2]) - 6.8335, 0) / 1.825; out |= np.hypot(Q[:, 0], Q[:, 1] - 1.275) > 3.699 * np.sqrt(np.maximum(1 - zz ** 2, 0)); return out
def spots(r, i, L):
    p = L[i]; R = p["od"] / 2000; good = []
    for a, b in zip(p["pts"], p["pts"][1:]):
        a, b = np.array(a, float), np.array(b, float); n = np.linalg.norm(b - a)
        if n < .10: continue
        e = (b - a) / n; u = np.cross(e, [0, 1, 0] if abs(e[1]) < .9 else [1, 0, 0]); u /= np.linalg.norm(u); v = np.cross(e, u); D = np.array([math.cos(t) * u + math.sin(t) * v for t in np.arange(12) * math.pi / 6]); s = np.arange(.05, n - .04, .05); C = a + s[:, None] * e; Z = solids(r, L, i, a, b)
        f = lambda G: inside((C[:, None, None] + D[None, :, None] * (R + np.array(G))[None, None, :, None]).reshape(-1, 3), *Z).reshape(len(s), 12, len(G)).any(2)
        ring = f([.007, .014, RING]); free = ~f(np.arange(.03, RING + HAND + .001, .01)); q = np.zeros(len(s), bool)
        for k in range(12): q |= free[:, k] & free[:, (k + 1) % 12] & free[:, (k + 2) % 12]
        good += [(float(x), bool(o), bool(o and h)) for x, o, h in zip(s, ~ring.any(1), q)]
    return good
BX = {}
def run(rooms=("G1", "G2", "G3", "G4")):
    T = {}
    for r in rooms:
        BX[r] = boxes(r); L = [dict(p) for p in routes(r) if p["kind"] != "drip"]
        for i, p in enumerate(L):
            if p["kind"] == "gutter": continue
            g = spots(r, i, L); t = T.setdefault(p["what"], dict(od=p["od"], pipes=0, too_short=0, no_ring=0, no_hand=0, points=0, hand_points=0))
            t["pipes"] += 1
            if not g: t["too_short"] += 1; continue
            t["points"] += len(g); t["hand_points"] += sum(x[2] for x in g); t["no_ring"] += not any(x[1] for x in g); t["no_hand"] += not any(x[2] for x in g)
    return T
if __name__ == "__main__":
    T = run(); json.dump(T, open("room_E533.json", "w"), indent=1)
    for k, v in T.items(): print(k, v)
