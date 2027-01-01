"""E-558: does a layout of supports keep the ten rules of prereg_E558.md and amendment A1? python3 judge558.py LAYOUT.json OUT.json [FAULT]
FAULT: tee (a pipe clamped hard beside a tee), gone (a support left out of a 50 mm pipe), dip (a planted low point). AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, numpy as np
from collections import Counter
from scipy.spatial import cKDTree
sys.path.insert(0, "/home/claude/e544w"); from lib544 import load, door, pts, halve
import frame as F, place as P0
v = F.v; GAP = .005; AX = 1.275; FL = .195; DX = {"C1": (4.35, -1), "G1": (4.35, 1), "G2": (13.05, -1), "G3": (13.05, 1), "G4": (21.75, -1)}; DL = "/tmp/dl_s5n"; DOORS = "/home/claude/e549w/doors"
def surf(s, c=.008):
    if s["kind"] == "box":
        h, ax = np.array(s["h"]), np.array(s["ax"]); g = [np.linspace(-q, q, max(2, int(2 * q / c) + 2)) for q in h]; o = []
        for a in range(3):
            b, e = [i for i in range(3) if i != a]; B, E = np.meshgrid(g[b], g[e], indexing="ij")
            for q in (-1, 1): K = np.zeros(B.shape + (3,)); K[..., b] = B; K[..., e] = E; K[..., a] = q * h[a]; o.append(K.reshape(-1, 3))
        return np.array(s["c"]) + np.concatenate(o) @ ax
    d = np.array(s["d"], float); u = np.cross(d, [0, 1., 0] if abs(d[1]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); w = np.cross(d, u); n = max(16, int(2 * math.pi * s["r1"] / c)); t = np.linspace(0, 2 * math.pi, n, endpoint=False); ring = np.cos(t)[:, None] * u + np.sin(t)[:, None] * w
    return np.concatenate([np.array(s["c"]) + x * d + ring * s["r1"] for x in np.linspace(-s["w"] / 2, s["w"] / 2, max(2, int(s["w"] / c) + 1))])
def sd(s, P):
    """A3: true distance of points to a box or a ring, negative inside"""
    q = P - np.array(s["c"], float)
    if s["kind"] == "box": q = np.abs(q @ np.array(s["ax"], float).T) - np.array(s["h"], float); return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0)
    d = np.array(s["d"], float); d = d / np.linalg.norm(d); x = q @ d; r = np.linalg.norm(q - x[:, None] * d, axis=1); a = np.abs(x) - s["w"] / 2; b = np.maximum(s["r0"] - r, r - s["r1"]); return np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0)
def fine(t, lo, hi):
    """points 5 mm apart on the triangles, only where a new piece is within 3 cm (cut step by step, so that it fits in memory)"""
    for c in (.5, .2, .08):
        t = halve(t, c); a, b = t.min(1), t.max(1); k = np.zeros(len(t), bool)
        for q, e in zip(lo, hi): k |= ((a < e) & (b > q)).all(1)
        t = t[k]
        if not len(t): return np.zeros((0, 3))
    o = []
    for ch in np.array_split(t, max(1, len(t) // 20000)):
        p = pts(ch, .005); k = np.zeros(len(p), bool)
        for q, e in zip(lo, hi): k |= ((p < e) & (p > q)).all(1)
        o.append(p[k])
    return np.concatenate(o)
def own_d(p, a):
    d = np.full(len(p), 9.)
    for i in range(len(a.P) - 1): q, e = a.P[i], a.P[i + 1] - a.P[i]; t = np.clip((p - q) @ e / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, np.linalg.norm(p - q - t[:, None] * e, axis=1))
    return d
def main(path, outp, fault=None):
    Y = json.load(open(path)); SV = json.load(open("services_RevGR.json"))["sp"]; bad = {k: [] for k in ("1 held often enough", "2 weight and sag", "3 heat", "4 pull on the walls", "5 touches nothing", "6 leaks", "7 low points", "8 noise", "9 sheet bends", "10 cables")}; rep = {}
    L = F.load("services_RevGR.json"); J = F.links(L); by = {a.id: a for a in L}
    for a in L:
        for e in (0, -1):
            p = a.P[e]; firm = abs(p[2]) >= 1.9 or p[0] <= -.5 or p[0] >= 26 or a.id.startswith("FC-") or a.id == "CD-SP-01"
            if not a.ends[e] and not firm: a.ends[e] = "free"
        a.clamps = list(Y["held"].get(a.id, []))
    hard = set()
    if fault == "gone":   # A4: the support of a 50 mm pipe whose loss leaves the longest way
        def way(a, c): w = sorted(c + ([0.] if a.ends[0] != "free" else []) + ([a.S[-1]] if a.ends[-1] != "free" else [])); return max(y - x for x, y in zip(w, w[1:]))
        g_, a, k = max(((way(x, [q for q in x.clamps if q != c]), x, c) for x in L if abs(x.OD - 50.8) < .1 for c in x.clamps), key=lambda q: q[0]); a.clamps.remove(k); rep["planted"] = [a.id, "support left out at", a.at(k).round(2).tolist(), "longest way", round(float(g_), 2)]
    if fault == "tee":   # the branch of a fire pipe or cold line that stands nearest to its tee, held hard 10 cm from it
        j = max((q for q in J if q[2].id == "CW-SP-01" and q[0].OD > 30), key=lambda q: abs(q[2].at(q[3])[0] - 13.05)); a, u = j[0], j[1]; w = .10 if u == 0 else a.S[-1] - .10; a.clamps = sorted(a.clamps + [w]); hard.add((a.id, round(w, 3))); rep["planted"] = [a.id, "held hard at", a.at(w).round(2).tolist()]
    # 1 often enough, and every foot on something firm
    def holes(ids, P_, S_, at, lim, held, e0, e1, walls=()):
        w = sorted(list(held) + ([0.] if e0 else []) + ([S_] if e1 else []) + list(walls)); g = [y - x for x, y in zip(w, w[1:])] + ([] if e0 else [2 * w[0]] if w else [9]) + ([] if e1 else [2 * (S_ - w[-1])] if w else [9]); m = max(g + [0.])
        if m > lim + .002: bad["1 held often enough"].append([ids, round(float(m), 3), "m, allowed", lim])
        return m / lim
    use = {}
    for g, j in P0.groups(L, J): pass
    F.solve(L[:1], [], "B", None, {"running": v("cases_degC")["running"]})
    for a in L:
        W = [a.S[i] + (x - a.P[i, 0]) / (a.P[i + 1, 0] - a.P[i, 0]) * (a.S[i + 1] - a.S[i]) for i in range(len(a.P) - 1) for x in F.WALLS if min(a.P[i, 0], a.P[i + 1, 0]) < x - .05 and max(a.P[i, 0], a.P[i + 1, 0]) > x + .05 and abs(a.P[i + 1, 0] - a.P[i, 0]) > 1]; use[a.id] = holes(a.id, a.P, a.S[-1], a.at, F.span(a.OD), a.clamps, a.ends[0] != "free", a.ends[-1] != "free", W)
    for e in SV:
        h = Y["held"].get(e[0], []); P = np.array(e[5], float) / 1000
        if e[1] == "tray": x = sorted(h); m = max([b - a for a, b in zip(x, x[1:])]); use[e[0]] = m / 1.5; (m > 1.502) and bad["1 held often enough"].append([e[0], round(m, 2), "m, allowed", 1.5])
        elif e[1] in ("duct", "flat") and e[2] in ("A-SP", "A-BR") or e[2] == "SV-E":
            S_ = float(np.linalg.norm(np.diff(P, axis=0), axis=1).sum()); lim = 1.4 if e[2] == "SV-E" else 2.5 if e[1] == "duct" and e[4] < 100 else 1.5
            if len(P) == 2 and e[1] == "duct" and S_ > 1.2 and e[4] > 100 and P[0, 0] >= 0: h = list(h) + [x - P[0, 0] for x in Y["held"].get("duct" + ("-" if P[0, 2] < 0 else "+"), []) if P[0, 0] < x < P[1, 0]]
            use[e[0]] = holes(e[0], P, S_, None, lim, h, True, True)
    rep["longest way, share of what is allowed"] = sorted(((round(float(x), 3), k) for k, x in use.items()), reverse=True)[:6]
    # 2 to 4 by the frame
    sa = P0.SA; tot = {}; pull = {}
    for g, j in P0.groups(L, J):
        m = max(g, key=lambda a: np.ptp(a.P[:, 0])); anc = None; x = Y["anchors"].get(m.id)
        if x is not None and m.clamps: anc = {id(m): min(m.clamps, key=lambda u: abs(m.at(u)[0] - x))}
        R, E, S = P0.heat(g, j, Y.get("way", "B"), anc, hard); W, sag = P0.weight(g, j, Y.get("way", "B"), anc); w = max((q[0], k) for k, q in W.items()); s = max((q, k) for k, q in sag.items()); r = max((q[0], k, q[1], q[3]) for k, q in R.items()); f = max(((q, k[0]) for k, q in E.items()), default=(0, None)); sl = {}
        for a in g:
            for u, xw in a.__dict__.get("walls", {}).items(): n = int(np.argmin(np.linalg.norm(S["X"] - a.at(u), axis=1))); sl[f"{a.id} at {xw}"] = round(1000 * max(abs(S["U"][c][6 * n] - v("shell")["alpha"] * (P0.CASES[c]["shell"] - 22) * (xw - 13.05)) for c in P0.CASES), 1)
        pull.update(sl); tot[m.id] = dict(lines=len(g), supports=sum(len(a.clamps) for a in g), weight_MPa=[round(w[0], 1), w[1]], sag_mm=[round(s[0], 2), s[1]], heat_MPa=[round(r[0], 1), r[1], r[2], r[3]], wall_N=[round(f[0]), f[1]], fixed_at=anc and round(float(m.at(anc[id(m)])[0]), 2))
        if w[0] > v("metal")["Ti-2"]["S_MPa"]: bad["2 weight and sag"].append([m.id, w[1], round(w[0], 1), "MPa"])
        for k, q in sag.items():
            if q > v("sag_max_mm"): bad["2 weight and sag"].append([k, round(q, 2), "mm"])
        for k, q in R.items():
            if q[0] > sa: bad["3 heat"].append([k, round(q[0], 1), "MPa at", q[1], q[3]])
        for k, q in E.items():
            if q > v("wall_force_max_N"): bad["4 pull on the walls"].append([k[0], round(q), "N"])
    rep["systems"] = tot; rep["heat limit MPa"] = sa; rep["slide at the walls mm"] = pull
    if fault in ("gone", "tee"): out(bad, rep, outp, fault); return
    # 5 touches nothing
    for e in SV: 
        if e[1] in ("pipe", "duct") and e[0] not in by: F.v("metal_of").setdefault(e[2], "Ti-2"); by[e[0]] = F.Line([e[0], "pipe", e[2], "x", e[4], e[5]])
    N = Y["solids"]; Q = [surf(s) for s in N]; lo = np.array([q.min(0) for q in Q]); hi = np.array([q.max(0) for q in Q]); T = {}; cen = (lo[:, 0] + hi[:, 0]) / 2
    for r in ["SP"] + list(DX):
        for k, t in load(DL, r).items():
            if r == "SP" and k.startswith("HT") or r != "SP" and k.startswith("?"): continue
            t = t[(abs(t[:, :, 2]).min(1) < 2) & (t[:, :, 0].max(1) > -1.8) & (t[:, :, 0].min(1) < 26.3) & (t[:, :, 1].min(1) < 3)]
            if len(t): T[r + ":" + k] = t
    LEAF = {n: door(DOORS, n) for n in [f"HT-{k}-01" for k in DX] + [f"HT-SP-0{i}" for i in (1, 2, 3, 4)]}
    worst = [[9., None] for _ in N]; stand = [9.] * len(N); hoopT = {}
    bin_ = np.floor((cen + 1.9) / .6).astype(int); rep["pieces judged"] = [int(len(bin_)), len(N)]   # A3: whole numbers, so that no piece falls between two slices
    for x0 in sorted(set(bin_.tolist())):
        ids = [i for i in range(len(N)) if bin_[i] == x0]
        if not ids: continue
        a, b = lo[ids].min(0) - .03, hi[ids].max(0) + .03; PP = []; NN = []; names = []
        for src, D_ in (("m", T), ("d", {f"{n} {k}": t for n, h in LEAF.items() for k, t in h.items()})):
            for k, t in D_.items():
                m = (t.max(1) > a).all(1) & (t.min(1) < b).all(1)
                if not m.any(): continue
                p = fine(t[m], lo[ids] - .03, hi[ids] + .03)
                if k == "SP:SHL-SP" and not len(p): continue
                if len(p): PP.append(p); NN.append(np.full(len(p), len(names))); names.append(k)
        if not PP: continue
        PP = np.concatenate(PP); NN = np.concatenate(NN); nmA = np.array(names, object); rad = np.hypot(PP[:, 1] - AX, PP[:, 2]); isS = (NN == (names.index("SP:SHL-SP") if "SP:SHL-SP" in names else -1)) | (NN == (names.index("SP:DL-M-01") if "SP:DL-M-01" in names else -1)) & (PP[:, 0] < .06)   # A3: the lock at the habitat door has a hull and a floor of its own
        shell = isS & (rad > 1.58); deck = isS & (PP[:, 1] > .135) & (PP[:, 1] < .255) & (abs(PP[:, 2]) < 1.35); wall = np.min([abs(PP[:, 0] - w) for w in (0, 8.7, 17.4, 26.1)], 0) < .06; plate = np.isin(NN, [i for i, z in enumerate(names) if z.startswith("HT") and "frame" in z or z.endswith(("SHL-Gn", "SHL-C1"))]); duct = np.isin(NN, [i for i, z in enumerate(names) if z in ("SP:A-SP", "SP:A-BR")]); main_d = np.isin(NN, [i for i, z in enumerate(names) if z == "SP:A-SP"]); cab = np.isin(NN, [i for i, z in enumerate(names) if z == "SP:SV-E"]); tray = cab & (PP[:, 1] > .045) & (PP[:, 1] < .135) & (abs(PP[:, 2]) > .235) & (abs(PP[:, 2]) < .695)
        for i in ids:   # A3: what the piece holds or stands on is taken out first, then the nearest of the rest is found
            s = N[i]; own = s.get("own"); to = s.get("to"); role = s["role"]; m = ((PP > lo[i] - .03) & (PP < hi[i] + .03)).all(1)
            if not m.any(): continue
            m = np.where(m)[0]; p = PP[m]; firm = shell[m] if to == "shell" else deck[m] if to == "deck" else wall[m] if to == "wall" else plate[m] if to == "plate" else tray[m] if to == "tray" else own_d(PP[m], by["CW-SP-01S"]) < by["CW-SP-01S"].r + .006 if to == "pair" else deck[m] if role == "post" else plate[m] if role == "arm" else np.zeros(len(m), bool)
            if firm.any(): stand[i] = float(sd(s, p[firm]).min())
            keep = ~firm
            if own in by: keep &= own_d(p, by[own]) > by[own].r + .006
            if own and own.startswith("A-"): keep &= ~duct[m]
            if own and own.startswith("TR-"): keep &= ~cab[m]
            if to == "hoop" or s["name"].endswith(("h", "hf", "hp")): keep &= ~main_d[m]
            if keep.any():
                d = sd(s, p[keep]); c = int(d.argmin()); e = np.where(keep)[0][c]
                if d[c] < worst[i][0]: worst[i] = [float(d[c]), str(nmA[NN[m][e]]) + " " + str(p[e].round(3).tolist())]
    for i, s in enumerate(N):
        if worst[i][0] < GAP: bad["5 touches nothing"].append([s["name"], s["role"], s.get("own"), round(worst[i][0], 4), worst[i][1]])
        if s["role"] in ("post", "arm") or s["role"] in ("foot", "strap", "lug") and s.get("to") in ("shell", "deck", "wall", "plate", "tray", "pair"):
            if stand[i] > .012: bad["1 held often enough"].append([s["name"], s["role"], "stands on nothing", s.get("to"), round(stand[i], 3), np.round((lo[i] + hi[i]) / 2, 2).tolist()])
        q = Q[i]; w = (abs(q[:, 2]) < .5) & (q[:, 1] > FL + .02) & (q[:, 1] < FL + 2.1) & (q[:, 0] > 0) & (q[:, 0] < 26.1)
        if w.any(): bad["5 touches nothing"].append([s["name"], "in the walkway", q[w][0].round(2).tolist()])
        for r_, (x, sg) in DX.items():
            w = (abs(q[:, 0] - x) < .51) & (q[:, 2] * sg > .5) & (q[:, 1] > FL + .02) & (q[:, 1] < FL + 2.03)
            if w.any(): bad["5 touches nothing"].append([s["name"], "in the way through", r_])
    base = lambda s: s["name"].rstrip("abfph") if s["name"].startswith("CL") else s["name"][:4 + (s["name"][4:5].isdigit())]
    for i in np.argsort(lo[:, 0]):
        for j in np.where((lo[:, 0] < hi[i, 0] + GAP) & (lo[:, 0] >= lo[i, 0]) & (lo < hi[i] + GAP).all(1) & (hi > lo[i] - GAP).all(1))[0]:
            a, b = N[i], N[j]
            if i == j or base(a) == base(b) or "pair" in (a.get("to"), b.get("to")) and {a.get("own"), b.get("own")} == {"CW-SP-01S", "CW-SP-01R"} or a.get("to", "").startswith("RK") and a["to"] == base(b) or b.get("to", "").startswith("RK") and b["to"] == base(a): continue
            d = min(sd(a, Q[j]).min(), sd(b, Q[i]).min())
            if d < GAP: bad["5 touches nothing"].append([a["name"], b["name"], round(float(d), 4)])
    rep["closest"] = sorted(([round(w[0], 4), N[i]["name"], w[1]] for i, w in enumerate(worst) if w[1]), key=lambda w: w[0])[:10]; rep["pieces"] = Counter(s["role"] for s in N)
    # 6 every hole in an inner wall or a room's plate
    g = v("leak_each_g_day"); H = Counter()
    for e in SV:
        P = np.array(e[5], float) / 1000
        if e[1] == "tray": w = [(P[0, 0] - e[4][0] / 2000, P[0, 0] + e[4][0] / 2000)]; H["cables"] += 12 * sum(a < x < b for a, b in w for x in F.WALLS); continue
        if e[1] not in ("pipe", "duct"): continue
        c = sum(min(a[0], b[0]) < x < max(a[0], b[0]) for a, b in zip(P, P[1:]) for x in (0., 8.7, 17.4, 26.1)); r = sum(abs(p[2]) > 1.9 for p in (P[0], P[-1])); k = "ducts" if e[1] == "duct" else "cables" if e[2] == "SV-E" else "pipes"; H[k + " in walls"] += c; H[k + " to rooms"] += r
    leak = (H["ducts in walls"] + H["ducts to rooms"]) * g["duct flange, two rings"] + H["pipes to rooms"] * g["face seal, metal groove"] + (H["cables"] + 12 * H["cables to rooms"]) * g["cable plug, glass seal"]; rep["holes"] = H; rep["leak g a day"] = round(leak, 2); rep["leak allowed"] = 1000 * v("seal_leak_kg_day")
    if leak > 1000 * v("seal_leak_kg_day"): bad["6 leaks"].append(round(leak, 2))
    # 7 low points: every dip of a water line in the model
    WT = [a for a in L if not a.id.startswith(("CO2", "FC"))]; low = []; import networkx as nx; G = nx.Graph(); key = lambda a, u: (a.id, round(float(u), 4)); extra = {id(a): set(a.S.tolist()) for a in WT}
    for a, u, b, w in J:
        if b in WT and a in WT: extra[id(b)].add(w)
    if fault == "dip": a = by["W-SP-01"]; i = int(np.argmax(np.diff(a.S))); m = (a.P[i] + a.P[i + 1]) / 2; a.P = np.insert(a.P, i + 1, [m - [.3, 0, 0], m - [0, .2, 0], m + [.3, 0, 0]] if a.P[i + 1, 0] > a.P[i, 0] else [m + [.3, 0, 0], m - [0, .2, 0], m - [.3, 0, 0]], axis=0); a.S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(a.P, axis=0), axis=1))]; extra[id(a)] = set(a.S.tolist()); rep["planted"] = [a.id, "dip at", (m - [0, .2, 0]).round(2).tolist()]
    for a in WT:
        us = sorted(extra[id(a)]); [G.add_node(key(a, u), p=a.at(u), part=a.part) for u in us]; [G.add_edge(key(a, x), key(a, y)) for x, y in zip(us, us[1:])]
    for a, u, b, w in J:
        if a in WT and b in WT: G.add_edge(key(a, u), min((n for n in G if n[0] == b.id), key=lambda n: abs(n[1] - w)))
    seen = set(); tol = .012
    for n in G:
        if n in seen: continue
        h = G.nodes[n]["p"][1]; flat = {n}; st = [n]; up = True
        while st:
            x = st.pop()
            for y in G[x]:
                dy = G.nodes[y]["p"][1] - h
                if abs(dy) <= tol and y not in flat: flat.add(y); st.append(y)
                elif dy < -tol: up = False
        seen |= flat
        if up and len(G) > 1: c = min(flat, key=lambda q: (abs(G.nodes[q]["p"][2]), G.nodes[q]["p"][0])); low.append(dict(line=c[0], lines=len({q[0] for q in flat}), at=G.nodes[c]["p"].round(2).tolist(), y=round(float(h), 3), nodes=len(flat)))
    for l in low:
        x, y, z = l["at"]; l["reach"] = None if y < -.35 else "deck plate" if y < .145 and abs(z) < 1.25 else "by hand" if FL < y < FL + 2.1 and abs(z) < 1.3 else None   # A4: below the hull is outside, out of reach
        if l["reach"] is None and l["line"] in Y.get("blown", {}): l["reach"] = Y["blown"][l["line"]]
        if l["reach"] is None: bad["7 low points"].append(l)
    rep["low points"] = low; rep["low points by part"] = Counter(l["line"].split("-")[0] for l in low)
    # 8 noise at ear height, every piece of the corridor: the coolers of D-401 at medium speed, all of them, and the two ducts
    co = {(0, 8.7): [("D24", 1.61), ("D28", 2.47), ("D28", 6.42), ("D24", 7.32), ("D24", 8.05), ("D24", 8.13)], (8.7, 17.4): [("D24", 9.8), ("D15", 10.0), ("D24", 15.2)], (17.4, 26.1): [("D15", 18.45), ("D24", 18.3), ("D15", 21.5)]}; n_ = v("noise"); rep["noise"] = {}
    for (x0, x1), c in co.items():
        for A, q in ((n_["room_absorb_m2"][0], "hard walls"), (n_["room_absorb_m2"][1], "soft walls")):
            for sp, nm in ((0, "night"), (1, "medium"), (2, "high")):
                best = 0
                for x in np.arange(x0 + .5, x1 - .4, .25):
                    e = sum(10 ** ((v("cooler_sound_dBA")[k][sp]) / 10) * (2 / (4 * math.pi * max(.5, math.hypot(x - u, 1.0)) ** 2) + 4 / A) for k, u in c); w = .12 / .0491 if x0 > 0 else .12 / .0647; lw = 10 + 50 * math.log10(3.9) + 10 * math.log10(.0491); e += 2 * 10 ** (lw / 10) * 4 / A; best = max(best, 10 * math.log10(e))
                rep["noise"][f"{x0}-{x1} {q} {nm}"] = round(best, 1)
                if nm == "medium" and best > n_["limit_dBA"]: bad["8 noise"].append([x0, x1, q, round(best, 1)])
    # 9, 10
    b = v("bend"); rep["bend of five pieces"] = b["K_gore5_r15"]; (b["K_gore5_r15"] > b["K_used"]) and bad["9 sheet bends"].append(b["K_gore5_r15"]); rep["bend of three pieces would be"] = b["K_gore3_r15"]
    D5 = json.load(open("drop_D205.json")); rep["cables"] = {k: round(d * new / old, 3) for k, (old, new) in v("cables_m").items() for d in [D5[k]]}; w = round(1.83 + max(0, *[rep["cables"][k] - D5[k] for k in D5]), 3); rep["worst voltage drop"] = w   # D-205 prints 1.83 % for the worst path; the largest growth of any leg is added to it
    if w >= 2: bad["10 cables"].append(w)
    out(bad, rep, outp, fault)
def out(bad, rep, outp, fault):
    r = dict(_about="E-558. AI safety gate not yet passed; human review required (DR-25).", fault=fault, ok=not any(bad.values()), bad=bad, report=rep); json.dump(r, open(outp, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)); print("PASS" if r["ok"] else "FAIL", {k: (len(x), x[:14]) for k, x in bad.items() if x})
if __name__ == "__main__": main(*sys.argv[1:4])
