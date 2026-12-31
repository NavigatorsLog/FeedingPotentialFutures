"""E-544: the check looked at each leaf in seven positions. Here every leaf turns degree by degree past every new thing. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np
from scipy.spatial import cKDTree
from lib544 import pts
P = json.load(open(sys.argv[1])); out = {}   # the leaf as it is once the lever has turned (15 degrees), turned back to 0 and on to 90; samples 12 to 20 mm apart
def samp(t):   # points on a thing and the radius around them
    r = (t.get("d", 0) / 2 + t.get("foam", 0)); s = []
    if "pts" in t:
        for a, b in zip(t["pts"], t["pts"][1:]):
            n = max(2, int(np.linalg.norm(np.subtract(b, a)) / .01)); s.append(np.array(a) + np.linspace(0, 1, n)[:, None] * np.subtract(b, a))
        if "w" in t: r = max(t["w"], t["h"]) / 2   # flat box: cautious
        return np.concatenate(s), r
    c, w = np.array(t["c"]), np.array(t["s"]); g = [np.linspace(-w[i] / 2, w[i] / 2, max(2, int(w[i] / .02))) for i in range(3)]; return c + np.stack(np.meshgrid(*g), -1).reshape(-1, 3), 0.
S = {t["id"]: samp(t) for t in P["things"]}
for n in ("HT-C1-01", "HT-G1-01", "HT-G2-01", "HT-G3-01", "HT-G4-01", "HT-SP-01", "HT-SP-02", "HT-SP-03", "HT-SP-04"):
    a = np.load(f"doors0/{n}.npy"); m = json.load(open(f"doors0/{n}.json")); i = 0; pose = {}
    for e in m: pose.setdefault((e["leaf"], e["deg"]), []).append(a[i:i + e["n"]]); i += e["n"]
    A, B = np.concatenate(pose[(True, 15)]).reshape(-1, 3), np.concatenate(pose[(True, 90)]).reshape(-1, 3); da, db = A[:, [0, 2]], B[:, [0, 2]]
    best = None
    for s in (1, -1):   # x' = h + R(x - h)
        R = np.array([[0, -s], [s, 0]]); h = np.linalg.solve(np.eye(2) - R, (db - da @ R.T).mean(0)); er = np.abs((da - h) @ R.T + h - db).max(); best = min([b for b in (best, (er, s, h)) if b], key=lambda q: q[0])
    er, s, h = best; L = pts(np.concatenate(pose[(True, 15)]), .02); L = L[np.unique(np.round(L / .012).astype(int), axis=0, return_index=True)[1]]; res = {}
    hx = np.array([h[0], h[1]]); ids = []; Pn = []; Rn = []
    for k, (p, r) in S.items():
        q = p[(np.hypot(p[:, 0] - hx[0], p[:, 2] - hx[1]) < 1.45 + r) & (p[:, 1] < 2.55 + r)]
        if len(q): ids += [k] * len(q); Pn.append(q); Rn += [r] * len(q)
    Pn = np.concatenate(Pn); Rn = np.array(Rn); ids = np.array(ids)
    for deg in range(0, 91):
        t = s * np.radians(deg - 15); R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); Q = L.copy(); Q[:, [0, 2]] = (L[:, [0, 2]] - h) @ R.T + h
        d = cKDTree(Q).query(Pn)[0] - Rn
        for j in np.argsort(d)[:400]:
            if d[j] < res.get(ids[j], (9,))[0]: res[ids[j]] = (round(float(d[j]), 4), deg)
    out[n] = dict(fit_error=round(float(er), 5), top_of_leaf=round(float(L[:, 1].max()), 3), closest=sorted(([*v, k] for k, v in res.items()))[:5]); print(n, out[n])
json.dump(out, open(sys.argv[2], "w"), indent=1)
