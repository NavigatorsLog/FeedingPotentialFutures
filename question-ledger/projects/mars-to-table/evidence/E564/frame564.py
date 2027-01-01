"""E-564 rule 8: weight, heat and cold on the new pipes of one room, as beams in space. python3 frame564.py LAY.json OUT.json   AI safety gate not yet passed; human review required (DR-25).
Clamps guide a pipe and let it slide along itself; lamps, cabinets and the room's own cooling pipes are fixed to the frame. The frame is aluminium. Cases and limits of E-562."""
import json, sys, math, numpy as np
from scipy.sparse import coo_matrix; from scipy.sparse.linalg import splu
E, NU, AT, AF, T0 = 105e9, .37, 8.6e-6, 23.6e-6, 20.; SC = 115.; SA = 1.5 * SC; WALL = {.0095: .5, .0159: .5, .0318: .71,  .0127: .5, .01905: .71, .0222: .71, .0254: .5, .0286: .71, .0381: .71}
CASES = {"running": dict(frame=23, cyan=19, blue=24, teal=14), "emergency loop on": dict(frame=30, cyan=30, blue=30, teal=30), "no power": dict(frame=-61, cyan=-61, blue=-61, teal=-61)}
def build(Y, step=.15):
    X = []; idx = {}; EL = []; G = []; TU = [t for t in Y["tubes"] if "hose" not in t["id"]]
    for j in Y["jets"]:   # the jet: one stiff piece from drive to feed main, with a short link to the return main
        TU.append(dict(id=j["id"], P=[[j["x"], j["y"], j["z0"]], [j["x"], j["y"], j["z1"]]], r=.0191, mat="cyan", jet=1)); TU.append(dict(id=j["id"] + " link", P=[[j["x"], j["y"], (j["z0"] + j["z1"]) / 2], [j["to"], j["y"], (j["z0"] + j["z1"]) / 2]], r=.0143, mat="blue", jet=1))
    def node(p):
        k = tuple(np.round(p, 4))
        if k not in idx: idx[k] = len(X); X.append(np.array(p, float))
        return idx[k]
    ends = [(t["id"], np.array(p), t["r"]) for t in TU for p in (t["P"][0], t["P"][-1])]; near = {}; best = {}
    for i, p, r in ends:   # every end joins the widest pipe that it lies on; of two equal ones the one that runs on
        for t in TU:
            if t["id"] == i: continue
            P = np.array(t["P"], float)
            for k, (a, b) in enumerate(zip(P, P[1:])):
                L = np.linalg.norm(b - a); d = (b - a) / L; w = float(np.clip((p - a) @ d, 0, L)); h = np.linalg.norm(a + d * w - p); inner = (w > .002 or k > 0) and (w < L - .002 or k < len(P) - 2)
                if h < .0065 and (t["r"], inner, t["id"]) > best.get((i, tuple(np.round(p, 4))), ((0, False, ""), None))[0]: best[(i, tuple(np.round(p, 4)))] = ((t["r"], inner, t["id"]), t["id"])
    for t in TU:
        P = np.array(t["P"], float); cuts = []
        for a, b in zip(P, P[1:]):
            L = np.linalg.norm(b - a); d = (b - a) / L; u = {0., L}
            for h in Y["holds"]:
                c, e = np.array(h["c"]), np.array(h["h"]); w = np.clip((c - a) @ d, 0, L); q = a + d * w
                if (abs(q - c) <= e + .001).all(): u.add(round(float(w), 4)); cuts.append((tuple(np.round(a + d * round(float(w), 4), 4)), d, h["id"]))
            for i, p, r in ends:
                if i == t["id"] or best.get((i, tuple(np.round(p, 4))), (0, None))[1] != t["id"]: continue
                w = (p - a) @ d
                if -.006 <= w <= L + .006 and np.linalg.norm(a + d * w - p) < .0065: w = round(float(np.clip(w, 0, L)), 4); u.add(w); near[tuple(np.round(p, 4))] = tuple(np.round(a + d * w, 4))
            u = sorted(u); o = [u[0]]
            for p, q in zip(u, u[1:]):
                if q - p < 1e-4: continue
                n = max(1, math.ceil((q - p) / step)); o += [p + (q - p) * k / n for k in range(1, n + 1)]
            for p, q in zip(o, o[1:]): EL.append([t, a + d * p, a + d * q])
        G += cuts
    ren = lambda p: near.get(tuple(np.round(p, 4)), tuple(np.round(p, 4)))
    EL = [(t, node(ren(p)), node(ren(q))) for t, p, q in EL if ren(p) != ren(q)]; return TU, X, EL, [(node(ren(p)), d, i) for p, d, i in G], node
def solve(Y):
    TU, X, EL, G, node = build(Y); X = np.array(X); n = len(X); R, C, V = [], [], []; K = []; deg = np.zeros(n, int)
    for t, i, j in EL: deg[i] += 1; deg[j] += 1
    for t, i, j in EL:
        D = 2 * t["r"]; w = WALL.get(round(D, 4), .71) / 1000 * (4 if t.get("jet") else 1); d = D - 2 * w; A = math.pi * (D * D - d * d) / 4; I = math.pi * (D ** 4 - d ** 4) / 64; L = np.linalg.norm(X[j] - X[i]); x = (X[j] - X[i]) / L; y = np.cross(x, [0, 1, 0] if abs(x[1]) < .9 else [1, 0, 0]); y /= np.linalg.norm(y); z = np.cross(x, y); T = np.kron(np.eye(4), np.array([x, y, z])); k = np.zeros((12, 12)); GJ = E / 2 / (1 + NU) * 2 * I
        for a, b, s in ((0, 6, E * A / L), (3, 9, GJ / L)): k[a, a] += s; k[b, b] += s; k[a, b] -= s; k[b, a] -= s
        for p, r, sg in ((1, 5, 1), (2, 4, -1)):
            q = E * I / L ** 3; m = np.array([[12, 6 * L * sg, -12, 6 * L * sg], [6 * L * sg, 4 * L * L, -6 * L * sg, 2 * L * L], [-12, -6 * L * sg, 12, -6 * L * sg], [6 * L * sg, 2 * L * L, -6 * L * sg, 4 * L * L]]) * q; ix = [p, r, p + 6, r + 6]; k[np.ix_(ix, ix)] += m
        kg = T.T @ k @ T; dof = [6 * i + a for a in range(6)] + [6 * j + a for a in range(6)]; K.append((t, i, j, k, T, dof, A, I, D, L, w, d)); a, b = np.meshgrid(dof, dof, indexing="ij"); R += a.ravel().tolist(); C += b.ravel().tolist(); V += kg.ravel().tolist()
    fix = {}; S = 1e9                                  # springs to the frame: clamps across the pipe, fixed ends in all directions
    def spring(i, M, rot=False):
        for a in range(3):
            for b in range(3):
                if M[a][b]: R.append(6 * i + a); C.append(6 * i + b); V.append(S * M[a][b])
            if rot: R.append(6 * i + 3 + a); C.append(6 * i + 3 + a); V.append(1e6)
    guides = [(i, np.diag([0., 1., 0.]) if h == "drives plate" else np.eye(3) - np.outer(d, d), h) for i, d, h in G]; free = []
    for i, M, h in guides: spring(i, M)
    joined = {e for t, i, j in EL for e in (i, j)}; anchors = []
    for t in TU:
        for p in (t["P"][0], t["P"][-1]):
            k = min(range(n), key=lambda q: np.linalg.norm(X[q] - np.array(p)))
            if deg[k] == 1:
                lamp = t["id"].endswith((" feed", " back")) and ("riser" in t["id"]) and t["r"] < .008 and p is t["P"][-1]; cab = "cabinet" in t["id"]; own = "main back" in t["id"] or "drive 2" in t["id"] or "drive 1" in t["id"] and p[0] > 1.9; cab |= "drive 1" in t["id"] and p[0] < 1.9
                if own: continue   # a braided hose of 0.3 m stands between these ends and the room's own cooling pipes
                if lamp or cab: anchors.append((k, np.eye(3), t["id"])); spring(k, np.eye(3), True)
                elif not (t["id"].endswith((" feed", " back")) and p[1] > 2 and p is t["P"][-1]): free.append((t["id"], p))
    M = splu(coo_matrix((V, (R, C)), shape=(6 * n, 6 * n)).tocsc()); xm = np.array([0, 0, 0.]); res = {}
    def case(c):
        f = np.zeros(6 * n); uf = np.zeros((n, 3))
        if c == "weight":
            for t, i, j, k, T, dof, A, I, D, L, w, d in K: q = (A * 4510 + math.pi * d * d / 4 * 998) * 9.81 * L / 2; f[6 * i + 1] -= q; f[6 * j + 1] -= q
        else:
            uf = AF * (CASES[c]["frame"] - T0) * (X - xm)
            for i, Q, h in guides + anchors: f[6 * i:6 * i + 3] += S * Q @ uf[i]
            for t, i, j, k, T, dof, A, I, D, L, w, d in K: e = E * A * AT * (CASES[c][t["mat"]] - T0); g = np.zeros(12); g[0] = -e; g[6] = e; f[dof] += T.T @ g
        u = M.solve(f); s = []
        for t, i, j, k, T, dof, A, I, D, L, w, d in K:
            q = k @ T @ u[dof]
            if c != "weight": e = E * A * AT * (CASES[c][t["mat"]] - T0); q[0] += e; q[6] -= e
            s.append(q)
        push = {h: 0. for _, _, h in guides + anchors}
        for i, Q, h in guides + anchors: push[h] = max(push[h], float(np.linalg.norm(S * Q @ (uf[i] - u[6 * i:6 * i + 3]))))
        return u, s, push
    U = {c: case(c) for c in ("weight", *CASES)}
    def stress(a, b):
        o = {}
        for e, (t, i, j, k, T, dof, A, I, D, L, w, d) in enumerate(K):
            if t.get("jet"): continue
            q = a[e] - b[e] if b is not None else a[e]
            for o6, nd in ((0, i), (6, j)):
                sif = 1.6 if deg[nd] > 2 or any(np.linalg.norm(X[nd] - np.array(p)) < 1e-3 for p in t["P"][1:-1]) else 1.; m = math.hypot(q[o6 + 4], q[o6 + 5]) * D / 2 / I * sif; ax = abs(q[o6]) / A; tt = abs(q[o6 + 3]) * D / 4 / I; v = math.sqrt((m + ax) ** 2 + 4 * tt * tt) / 1e6
                if v > o.get(t["id"], (0,))[0]: o[t["id"]] = (round(v, 1), X[nd].round(3).tolist())
        return o
    ST = {}; raws = {"built": None, **{c: U[c][1] for c in CASES}}; nm = list(raws)
    for a in range(1, len(nm)):
        for b in range(a):
            for k, x in stress(raws[nm[a]], raws[nm[b]]).items():
                if x[0] > ST.get(k, (0,))[0]: ST[k] = (*x, nm[b] + " to " + nm[a])
    w = U["weight"]; sag = np.linalg.norm(w[0].reshape(-1, 6)[:, :3], axis=1) * 1000; k = int(sag.argmax()); WS = stress(w[1], None)
    top = lambda d, q=5: sorted(((x[0], k, *x[1:]) for k, x in d.items()), key=lambda y: -y[0])[:q]; PU = {}
    for c in CASES:
        for h, x in U[c][2].items():
            if x > PU.get(h, (0,))[0]: PU[h] = (round(x), c)
    return dict(room=Y["room"], nodes=n, free_ends=free, stress_range_MPa=top(ST, 8), limit_MPa=SA, over=sum(x[0] > SA for x in ST.values()), weight_MPa=top(WS, 3), sag_mm=[round(float(sag[k]), 2), X[k].round(2).tolist()], push_N=top(PU, 6), over_push=sum(x[0] > 500 for x in PU.values()), weight_on_clamps=top({h: (round(x), "weight") for h, x in w[2].items()}, 3))
if __name__ == "__main__":
    R = solve(json.load(open(sys.argv[1]))); json.dump(R, open(sys.argv[2], "w"), indent=1, default=str); print({k: R[k] for k in ("room", "nodes", "over", "over_push", "sag_mm", "free_ends")}); [print("  ", x) for x in R["stress_range_MPa"] + R["weight_MPa"] + R["push_N"]]
