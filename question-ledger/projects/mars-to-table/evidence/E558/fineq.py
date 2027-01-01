"""E-558: questions to the finely sampled corridor. AI safety gate not yet passed; human review required (DR-25)."""
import json, numpy as np
from scipy.spatial import cKDTree
import frame as F
PX = np.load("fine5_x.npy", mmap_mode="r"); PN = np.load("fine5_n.npy", mmap_mode="r"); NM = json.load(open("fine5.json")); XS = np.array(PX[:, 0]); ID = {k: i for i, k in enumerate(NM)}
FRAME = [i for i, k in enumerate(NM) if k.startswith("HT") and "frame" in k or k.endswith(("SHL-Gn", "SHL-C1"))]
def near(lo, hi):
    a, b = np.searchsorted(XS, np.array([lo[0], hi[0]], np.float32)); p = np.asarray(PX[a:b]); k = ((p[:, 1] > lo[1]) & (p[:, 1] < hi[1]) & (p[:, 2] > lo[2]) & (p[:, 2] < hi[2])); return p[k].astype(float), np.asarray(PN[a:b])[k]
def own_d(p, a):
    d = np.full(len(p), 9.)
    for i in range(len(a.P) - 1): q, e = a.P[i], a.P[i + 1] - a.P[i]; t = np.clip((p - q) @ e / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(p - q - t[:, None] * e, axis=1))
    return d
def kind(p, n):
    """what a point belongs to, if a foot may stand on it"""
    o = np.full(len(p), "", object); s = (n == ID["SP:SHL-SP"]) | (n == ID["SP:DL-M-01"]) & (p[:, 0] < .06); r = np.hypot(p[:, 1] - 1.275, p[:, 2])
    o[s & (r > 1.595)] = "shell"; o[s & (r <= 1.595) & (p[:, 1] > .135) & (p[:, 1] < .255) & (abs(p[:, 2]) < 1.35)] = "deck"; o[s & (np.min([abs(p[:, 0] - w) for w in (0, 8.7, 17.4, 26.1)], 0) < .06) & (r <= 1.595) & (o == "")] = "wall"; o[np.isin(n, FRAME)] = "plate"
    t = (n == ID["SP:SV-E"]) & (p[:, 1] > .045) & (p[:, 1] < .135) & (((p[:, 2] < -.235) & (p[:, 2] > -.695) & (p[:, 0] > 2.21) & (p[:, 0] < 23.89)) | ((p[:, 2] > .235) & (p[:, 2] < .695) & ((p[:, 0] > 2.21) & (p[:, 0] < 21.89) | (p[:, 0] > 22.11) & (p[:, 0] < 23.89)))); o[t] = "tray"; return o
def ray(a, p, d, out, P, n, K, reach):
    """first thing met by a foot 20 mm wide that goes from the pipe in direction out"""
    q = P - p; t = q @ out; s = np.cross(d, out); k = (t > a.r + .0005) & (t < a.r + reach) & (abs(q @ d) < .019) & (abs(q @ s) < .014) if abs(d @ out) < .2 else (t > a.r) & (t < a.r + reach) & (np.linalg.norm(q - t[:, None] * out, axis=1) < .018)
    if not k.any(): return None
    i = np.where(k)[0]; j = i[t[i].argmin()]
    if not K[j]: return None
    same = i[K[i] == K[j]]; return float(np.median(t[same][t[same] < t[j] + .006])) - a.r, K[j]
