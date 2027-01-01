"""E-558: what a clamp may not touch. AI safety gate not yet passed; human review required (DR-25)."""
import pickle, numpy as np
from scipy.spatial import cKDTree
import frame as F
GAP = .005; HW = .015; WALK = (.50, .195, 2.05)   # half width of the way, its floor and the height kept free [CL]
class Occ:
    def __init__(s, path="occ.pkl"):
        o = pickle.load(open(path, "rb")); s.P = []; s.n = []; s.K = list(o)
        for i, k in enumerate(s.K):
            p = o[k].astype(np.float64)
            if k == "SP:SHL-SP": r = np.hypot(p[:, 1] - 1.275, p[:, 2]); p = p[(r < 1.60) & (p[:, 0] > -1.6) & (p[:, 0] < 26.2)]
            if k == "SP:HT": p = p[abs(p[:, 2]) < 1.95]
            s.P.append(p); s.n.append(np.full(len(p), i, np.int16))
        s.P = np.concatenate(s.P); s.n = np.concatenate(s.n)
    def near(s, a):
        """tree of everything around line a, without the line itself"""
        k = ((s.P > a.P.min(0) - .5) & (s.P < a.P.max(0) + .5)).all(1); p, n = s.P[k], s.n[k]; d = np.full(len(p), 9.)
        for i in range(len(a.P) - 1):
            q, e = a.P[i], a.P[i + 1] - a.P[i]; t = np.clip((p - q) @ e / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(p - q - t[:, None] * e, axis=1))
        k = d > a.r + .012; return cKDTree(p[k]), p[k], n[k]
def body(a, u, kind, out, g):
    """surface points of a clamp: ring, foot and base plate; w: how far each point is from the firm thing"""
    p = a.at(u); d = a.dirn(u); e = out - (out @ d) * d; e = e / np.linalg.norm(e) if np.linalg.norm(e) > .2 else np.cross(d, [0, 1., 0]); s = np.cross(d, e); R = a.r + .008; o = []; w = []
    for x in (-HW, 0, HW):
        for t in np.linspace(0, 2 * np.pi, 20, endpoint=False): q = p + d * x + R * (np.cos(t) * e + np.sin(t) * s); o.append(q); w.append(g + a.r - (q - p) @ out)
        for h in np.linspace(a.r, a.r + g, max(2, int(g / .012) + 2)):
            for y in (-.010, .010): o.append(p + d * x + out * h + s * y); w.append(a.r + g - h)
        for y in (-.03, 0, .03): o.append(p + d * x + out * (a.r + g) + s * y); w.append(0.)
    return np.array(o), np.array(w)
def free(a, u, f, T):
    g, kind, out = f; P, w = body(a, u, kind, out, g); tree, q, n = T; worst = (9., None)
    if ((abs(P[:, 2]) < WALK[0]) & (P[:, 1] > WALK[1]) & (P[:, 1] < WALK[2])).any(): return (-1., "walkway")
    dd, ii = tree.query(P, k=6, distance_upper_bound=.05)
    for x in range(6):
        k = np.isfinite(dd[:, x])
        for c in np.where(k)[0]:
            m = q[ii[c, x]]
            if kind == "deck" and m[1] > .135 and abs(m[2]) < 1.35 and m[1] < .25: continue
            if kind == "wall" and min(abs(m[0] - z) for z in (0, 8.7, 17.4, 26.1)) < .03: continue
            if dd[c, x] < worst[0]: worst = (float(dd[c, x]), int(n[ii[c, x]]))
    return worst
