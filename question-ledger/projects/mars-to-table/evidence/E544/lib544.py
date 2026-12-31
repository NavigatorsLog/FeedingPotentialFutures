"""E-544: the model's triangles in world coordinates and simple space questions about them. AI safety gate not yet passed; human review required (DR-25)."""
import json, numpy as np
VES = {"C1": (4.35, -10.08), "G2": (13.05, -10.58), "G4": (21.75, -10.58), "G1": (4.35, 10.58), "G3": (13.05, 10.58)}
FL = .195   # corridor floor above the room floor
def world(r, t):
    x, z = VES[r]; o = t.astype(float).copy()
    if z > 0: o[..., 0] = x + t[..., 0]; o[..., 2] = z + t[..., 2]
    else: o[..., 0] = x - t[..., 0]; o[..., 2] = z - t[..., 2]
    return o
def load(dl, r):
    T = np.load(f"{dl}/{r}.npy"); J = json.load(open(f"{dl}/{r}.json")); i = 0; o = {}
    for m in J["meshes"]:
        t = T[i:i + m["n"]]; i += m["n"]; o.setdefault((m["part"] or "?") + ("*" if m["move"] else ""), []).append(t)
    return {k: (world(r, np.concatenate(v)) if r in VES else np.concatenate(v).astype(float)) for k, v in o.items()}
def door(d, n):
    T = np.load(f"{d}/{n}.npy"); J = json.load(open(f"{d}/{n}.json")); i = 0; o = {}
    for m in J: o.setdefault(("leaf" if m["leaf"] else "frame"), []).append(T[i:i + m["n"]]); i += m["n"]
    return {k: np.concatenate(v).astype(float) for k, v in o.items()}
def halve(t, m):
    """cut triangles at the middle of their longest side until no side is longer than m"""
    out = []
    while len(t):
        e = np.stack([np.linalg.norm(t[:, (i + 1) % 3] - t[:, i], axis=1) for i in range(3)], 1); k = e.argmax(1); big = e.max(1) > m; out.append(t[~big]); t, k = t[big], k[big]
        if not len(t): break
        r = np.arange(len(t)); a, b, q = t[r, k], t[r, (k + 1) % 3], t[r, (k + 2) % 3]; h = (a + b) / 2; t = np.concatenate([np.stack([a, h, q], 1), np.stack([h, b, q], 1)])
    return np.concatenate(out)
def pts(t, c=.02):
    t = halve(np.asarray(t, float), 8 * c); L = np.max([np.linalg.norm(t[:, (i + 1) % 3] - t[:, i], axis=1) for i in range(3)], 0); n = np.clip(np.ceil(L / c).astype(int), 1, 9); o = []
    for nn in np.unique(n):
        s = t[n == nn]; u = np.array([(x / nn, y / nn) for x in range(nn + 1) for y in range(nn + 1 - x)]); o.append((s[:, None, 0] + (s[:, None, 1] - s[:, None, 0]) * u[None, :, :1] + (s[:, None, 2] - s[:, None, 0]) * u[None, :, 1:]).reshape(-1, 3))
    return np.concatenate(o)
def vox(t, c=.03, v=.02):
    """as pts, but one point in each little cube of side v: enough to mark a grid, and small"""
    o = []
    for ch in np.array_split(np.asarray(t, float), max(1, len(t) // 4000)):
        if len(ch): o.append(np.unique(np.floor(pts(ch, c) / v).astype(np.int32), axis=0))
    return (np.unique(np.concatenate(o), axis=0) + .5) * v
def clusters(t, c=.06):
    """boxes of the separate pieces of one part"""
    from scipy.ndimage import label
    P = pts(t, c / 2); lo = P.min(0); I = ((P - lo) / c).astype(int); G = np.zeros(I.max(0) + 1, bool); G[tuple(I.T)] = 1; L, n = label(G, np.ones((3, 3, 3))); k = L[tuple(I.T)]; return [(P[k == i].min(0).round(2).tolist(), P[k == i].max(0).round(2).tolist()) for i in range(1, n + 1)]
