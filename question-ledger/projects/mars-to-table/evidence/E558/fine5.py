"""E-558: points 5 mm apart on everything in the corridor and on the doors in all their positions, sorted by x. AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, numpy as np
sys.path.insert(0, "/home/claude/e544w"); from lib544 import load, door, pts, halve
LO, HI = np.array([-1.75, -.45, -1.965]), np.array([26.25, 2.95, 1.965]); X = []; N = []; names = []
def put(k, t):
    global X, N
    i = len(names); names.append(k); print(k, len(t), sum(map(len, X)), flush=True); t = t[(t.max(1) > LO).all(1) & (t.min(1) < HI).all(1)]
    if not len(t): return
    for c in (1., .4, .15): t = halve(t, c); t = t[(t.max(1) > LO).all(1) & (t.min(1) < HI).all(1)]
    c = .012 if "SHL" in k or "DL-M" in k or k.startswith("HT") else .008; P = []; K = []
    for ch in np.array_split(t, max(1, len(t) // 8000)):
        p = pts(ch, .006); p = p[((p > LO) & (p < HI)).all(1)]
        if k in ("SP:SHL-SP", "SP:DL-M-01"): p = p[np.hypot(p[:, 1] - 1.275, p[:, 2]) < 1.632]
        q = np.floor((p - LO) / c).astype(np.int64); q = (q[:, 0] * 1100 + q[:, 1]) * 1100 + q[:, 2]; q, j = np.unique(q, return_index=True); P.append(p[j].astype(np.float32)); K.append(q)   # one true point in every small cell
    P = np.concatenate(P); j = np.unique(np.concatenate(K), return_index=True)[1]; X.append(P[j]); N.append(np.full(len(j), i, np.int16))
for r in ("SP", "C1", "G1", "G2", "G3", "G4"):
    for k, t in load("/tmp/dl_s4", r).items():
        if not (r == "SP" and k.startswith("HT") or r != "SP" and k.startswith("?")): put(r + ":" + k, t)
for n in [f"HT-{k}-01" for k in ("C1", "G1", "G2", "G3", "G4")] + [f"HT-SP-0{i}" for i in (1, 2, 3, 4)]:
    for k, t in door("/home/claude/e549w/doors", n).items(): put(f"{n} {k}", t)
X = np.concatenate(X); N = np.concatenate(N); o = np.argsort(X[:, 0]); np.save("fine5_x.npy", X[o]); np.save("fine5_n.npy", N[o]); json.dump(names, open("fine5.json", "w")); print(X.shape, len(names)); import collections; c = np.bincount(N); print(sorted(((int(c[i]), names[i]) for i in range(len(c))), reverse=True)[:12])
