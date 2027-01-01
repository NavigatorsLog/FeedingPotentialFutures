"""E-558: pipes as chains of beams. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
I = json.load(open("inputs_E558.json")); v = lambda k: I[k]["v"]; AX = np.array([0., 1.275, 0.]); LIN = 1.62; WALLS = (0., 8.7, 17.4)
SIZE = {129.6: (101.6, .89), 104.2: (76.2, .89), 76.8: (50.8, .71), 57.8: (31.8, .71), 64.2: (38.1, .71), 51.4: (25.4, .71), 32.8: (12.7, .71), 12.6: (12.7, .71)}
def metal(part, name): return v("metal_of")[part] if part != "SV-W" else v("metal_of")[name.split("-")[0]]
class Line:
    def __init__(s, e):
        s.id, _, s.part, s.mat, r, pts = e; s.P = np.array(pts, float) / 1000; s.r = r / 1000; k = round(2 * r, 1); s.OD, s.t = (SIZE[k] if s.part != "WM-SP" and k in SIZE else (25.4, 1.65) if s.part == "WM-SP" and k > 20 else (19.05, 1.24) if s.part == "WM-SP" else (25.4, .71)); s.m = v("metal")[metal(s.part, s.id)]; s.S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(s.P, axis=0), axis=1))]; s.clamps = []
    def at(s, u): i = min(max(np.searchsorted(s.S, u) - 1, 0), len(s.P) - 2); w = (u - s.S[i]) / (s.S[i + 1] - s.S[i]); return s.P[i] + w * (s.P[i + 1] - s.P[i])
    def dirn(s, u): i = min(max(np.searchsorted(s.S, u) - 1, 0), len(s.P) - 2); d = s.P[i + 1] - s.P[i]; return d / np.linalg.norm(d)
    def near(s, p):
        a, d = s.P[:-1], np.diff(s.P, axis=0); w = np.clip(((p - a) * d).sum(1) / np.maximum((d * d).sum(1), 1e-12), 0, 1); q = a + w[:, None] * d; h = np.linalg.norm(q - p, axis=1); i = h.argmin(); return h[i], s.S[i] + w[i] * np.linalg.norm(d[i])
def span(od): return next(m for d, m in v("span_mm_to_m") if od <= d + .05)
def load(path): return [Line(e) for e in json.load(open(path))["sp"] if e[1] == "pipe" and e[2] in ("SV-CW", "SV-EM", "SV-W", "WM-SP", "CD-SP")]
def links(L, tol=.03):
    """ends that lie on another line of the same kind"""
    J = []
    for a in L:
        for e, u in ((0, 0.), (-1, a.S[-1])):
            best = None
            for b in L:
                if b is a or b.part != a.part or b.mat != a.mat: continue
                h, w = b.near(a.P[e]); lim = tol + b.r * .6
                if h <= lim and (best is None or h < best[0]): best = (h, b, w)
            a.__dict__.setdefault("ends", {})[e] = best is not None
            if best: J.append((a, u, best[1], best[2]))
    return J
def rdp(P, keep, tol):
    idx = [0, len(P) - 1] + [i for i, k in enumerate(keep) if k]; out = set(idx); idx = sorted(out)
    def go(a, b):
        if b - a < 2: return
        d = P[b] - P[a]; n = np.linalg.norm(d); q = P[a + 1:b] - P[a]; h = np.linalg.norm(q - np.outer(q @ d / n ** 2, d), axis=1) if n > 1e-9 else np.linalg.norm(q, axis=1)
        i = h.argmax()
        if h[i] > tol: out.add(a + 1 + i); go(a, a + 1 + i); go(a + 1 + i, b)
    for a, b in zip(idx, idx[1:]): go(a, b)
    return sorted(out)
def solve(L, J, way, anchor, cases, tol=.045, hard=(), water=True):
    N = []; key = {}; El = []; fix = {}; guide = []; node_line = {}
    def node(p): N.append(np.array(p, float)); return len(N) - 1
    must = {id(a): {0.: None, a.S[-1]: None} for a in L}
    for a, u, b, w in J: must[id(b)][w] = None
    for a in L:
        for u in a.clamps: must[id(a)][u] = None
        if a.P[:, 0].max() - a.P[:, 0].min() > 1:
            for x in WALLS:
                for i in range(len(a.P) - 1):
                    x0, x1 = a.P[i, 0], a.P[i + 1, 0]
                    if min(x0, x1) < x - .05 and max(x0, x1) > x + .05 and abs(x1 - x0) > 1: u = a.S[i] + (x - x0) / (x1 - x0) * (a.S[i + 1] - a.S[i]); must[id(a)][u] = None; a.__dict__.setdefault("walls", {})[u] = x
    chain = {}
    for a in L:
        us = sorted(set(list(a.S) + list(must[id(a)]))); us = [u for i, u in enumerate(us) if i == 0 or u - us[i - 1] > 1e-6]; P = np.array([a.at(u) for u in us]); kp = [any(abs(u - m) < 1e-6 for m in must[id(a)]) for u in us]; ix = rdp(P, kp, tol); chain[id(a)] = [(us[i], P[i], kp[i]) for i in ix]
    for a in L:
        c = chain[id(a)]; o = a.OD / 1000; t = a.t / 1000; r2 = (o - t) / 2; Rb = v("elbow")["R_over_D"] * o; h = t * Rb / r2 ** 2; kf = max(1, 1.65 / h); si = max(1, .9 / h ** (2 / 3)); kf, si = (1, 1) if v("elbow").get("plain") else (kf, si); A = math.pi * (o - t) * t; Iz = math.pi / 64 * (o ** 4 - (o - 2 * t) ** 4); Z = Iz / (o / 2); ids = [node(p) for _, p, _ in c]
        for n, (u, p, k) in zip(ids, c): key[(id(a), round(u, 6))] = n; node_line[n] = a
        corner = {}
        for i in range(1, len(c) - 1):
            d1 = c[i][1] - c[i - 1][1]; d2 = c[i + 1][1] - c[i][1]; an = math.acos(np.clip(d1 @ d2 / np.linalg.norm(d1) / np.linalg.norm(d2), -1, 1)); corner[i] = an
        for i in range(len(c) - 1):
            p, q = c[i][1], c[i + 1][1]; ln = np.linalg.norm(q - p); ca, cb = corner.get(i, 0), corner.get(i + 1, 0); la = min(Rb * math.tan(min(ca, 2.4) / 2), .45 * ln) if ca > .25 else 0; lb = min(Rb * math.tan(min(cb, 2.4) / 2), .45 * ln) if cb > .25 else 0; seq = [ids[i]] + ([node(p + (q - p) * la / ln)] if la else []) + ([node(q - (q - p) * lb / ln)] if lb else []) + [ids[i + 1]]; soft = [bool(la)] + [False] * (1 if (la or lb) else 0) + ([True] if lb else []); soft = ([True] if la else []) + [False] + ([True] if lb else [])
            for (m, n), s in zip(zip(seq, seq[1:]), soft): node_line[m] = node_line[n] = a; El.append((m, n, a, A, Iz / kf if s else Iz, Z, si if s else 1., Iz))
    par = list(range(len(N)))
    def f(i):
        while par[i] != i: i = par[i]
        return i
    tee = set()
    for a, u, b, w in J:
        m, n = key[(id(a), round(u, 6))], key[(id(b), round(w, 6))]; par[f(m)] = f(n); tee.add(f(n))
    use = sorted({f(i) for i in range(len(N))}); num = {k: i for i, k in enumerate(use)}; g = lambda i: num[f(i)]; n = len(use); X = np.zeros((n, 3))
    for i in range(len(N)): X[g(i)] = N[f(i)]
    for a in L:
        for e, u in ((0, 0.), (-1, a.S[-1])):
            if a.ends[e] is False: fix[g(key[(id(a), round(u, 6))])] = (a, u)
        for u in a.clamps: guide.append((g(key[(id(a), round(u, 6))]), a.dirn(u), (a, u) in hard or (a.id, round(u, 3)) in hard, a, u))
        for u, x in a.__dict__.get("walls", {}).items():
            k = g(key[(id(a), round(u, 6))]); (fix.__setitem__(k, (a, u)) if way == "S" else guide.append((k, a.dirn(u), False, a, u)))
    rows, cols, vals = [], [], []; EE = []
    for m, q, a, A, Iy, Z, si, I0 in El:
        i, j = g(m), g(q); d = X[j] - X[i]; l = np.linalg.norm(d)
        if l < 1e-6: continue
        ex = d / l; up = np.array([0, 1., 0]) if abs(ex[1]) < .9 else np.array([1., 0, 0]); ez = np.cross(ex, up); ez /= np.linalg.norm(ez); ey = np.cross(ez, ex); R = np.array([ex, ey, ez]); E = a.m["E_GPa"] * 1e9; G = E / 2.6; k = np.zeros((12, 12)); ea = E * A / l; gj = G * 2 * I0 / l; b = E * Iy
        for s, w in ((0, ea), (3, gj)): k[s, s] = k[s + 6, s + 6] = w; k[s, s + 6] = k[s + 6, s] = -w
        for y, rz, sg in ((1, 5, 1), (2, 4, -1)):
            k[y, y] = k[y + 6, y + 6] = 12 * b / l ** 3; k[y, y + 6] = k[y + 6, y] = -12 * b / l ** 3; k[rz, rz] = k[rz + 6, rz + 6] = 4 * b / l; k[rz, rz + 6] = k[rz + 6, rz] = 2 * b / l
            for c_, s_ in ((rz, 1), (rz + 6, 1)): k[y, c_] = k[c_, y] = sg * 6 * b / l ** 2; k[y + 6, c_] = k[c_, y + 6] = -sg * 6 * b / l ** 2
        T = np.zeros((12, 12)); [T.__setitem__((slice(3 * s, 3 * s + 3), slice(3 * s, 3 * s + 3)), R) for s in range(4)]; K = T.T @ k @ T; dof = [6 * i + s for s in range(6)] + [6 * j + s for s in range(6)]; EE.append((a, k, T, dof, A, E, l, Z, si, i, j, ex)); rr, cc = np.meshgrid(dof, dof, indexing="ij"); rows.append(rr.ravel()); cols.append(cc.ravel()); vals.append(K.ravel())
    pen = []; B = 1e9
    for k in fix: pen += [(6 * k + s, 6 * k + s, B if s < 3 else B / 10) for s in range(6)]
    gd = []
    for k, d, hd, a, u in guide:
        M = np.eye(3) - (0 if hd else 1) * np.outer(d, d)
        if anchor and way == "B" and anchor.get(id(a)) == u: M = np.eye(3)
        gd.append((k, M)); pen += [(6 * k + p, 6 * k + q, B / 10 * M[p, q]) for p in range(3) for q in range(3)]
    R_, C_, V_ = zip(*pen); K = sp.csc_matrix((np.concatenate([np.concatenate(vals), V_]), (np.concatenate([np.concatenate(rows), R_]), np.concatenate([np.concatenate(cols), C_]))), shape=(6 * n, 6 * n)) + sp.eye(6 * n) * 1e-3; lu = sl.splu(K.tocsc()); ref = np.array([13.05, 1.275, 0.]); out = {}; T0 = v("shell")["T_build"]; raw = {}
    for nm, c in cases.items():
        F = np.zeros(6 * n); th = []
        if nm != "weight":
            us = v("shell")["alpha"] * (c["shell"] - T0) * (X - ref)
            for k in fix: F[6 * k:6 * k + 3] += B * us[k]
            for k, M in gd: F[6 * k:6 * k + 3] += B / 10 * M @ us[k]
        for a, k, T, dof, A, E, l, Z, si, i, j, ex in EE:
            q = np.zeros(12)
            if nm != "weight": e = a.m["alpha"] * (c.get(f"{a.part} {a.mat}", c.get(a.part, c["other"])) - T0); q[0], q[6] = -E * A * e, E * A * e
            else:
                o, t = a.OD / 1e3, a.t / 1e3; w = 9.81 * (A * a.m["rho"] + math.pi / 4 * (o - 2 * t) ** 2 * 1000 * (0 if a.id.startswith("CO2") else 1)); gl = T[:3, :3] @ np.array([0, -w, 0]); q[0] = q[6] = gl[0] * l / 2; q[1] = q[7] = gl[1] * l / 2; q[2] = q[8] = gl[2] * l / 2; q[5], q[11] = gl[1] * l * l / 12, -gl[1] * l * l / 12; q[4], q[10] = -gl[2] * l * l / 12, gl[2] * l * l / 12
            th.append(q); F[dof] += T.T @ q
        U = lu.solve(F); raw[nm] = [(k @ (T @ U[dof]) - q) for (a, k, T, dof, *_), q in zip(EE, th)]; out[nm] = U
    return dict(EE=EE, raw=raw, U=out, X=X, fix=fix, gd=gd, tee={num[t] if t in num else -1 for t in tee}, n=n)
def stress(S, f, kind="range"):
    """largest code stress of every line, and where"""
    R = {}
    for (a, k, T, dof, A, E, l, Z, si, i, j, ex), q in zip(S["EE"], f):
        h = .9 / (4.4 * a.t / (a.OD / 2)) ** (2 / 3)
        for n, o in ((i, 0), (j, 6)):
            M = math.hypot(q[o + 4], q[o + 5]); s_ = max(si, h if n in S["tee"] else 1) if kind == "range" else 1.; x = (abs(q[o]) / A + math.sqrt((s_ * M / Z) ** 2 + (q[o + 3] / Z) ** 2)) / 1e6
            if x > R.get(a.id, (0,))[0]: R[a.id] = (x, S["X"][n].round(3).tolist(), round(abs(q[o]) / A / 1e6, 1))
    return R
def ends(S, f):
    """force on every fixed end"""
    W = {}
    for (a, k, T, dof, *_, i, j, ex), q in zip(S["EE"], f):
        for n, o in ((i, 0), (j, 6)):
            if n in S["fix"]: W[n] = W.get(n, 0) + T[:3, :3].T @ q[o:o + 3]
    return {(S["fix"][n][0].id, tuple(S["X"][n].round(2))): float(np.linalg.norm(w)) for n, w in W.items()}
