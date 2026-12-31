"""E-544, E-545: does a layout (places_E544.json) keep the nine rules of prereg_E544.md? python3 check_E544.py PLACES.json DUMP_DIR DOORS_DIR OUT.json
Every new thing is a chain of capsules (round), a chain of boxes (flat) or a box; every old thing is the triangles of the 3D model, sampled at 1 cm. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, math, numpy as np
from lib544 import load, door, pts, halve, FL, VES
I = json.load(open("inputs_E544.json")); V = lambda *k: __import__("functools").reduce(lambda a, b: a[b], k, I)[0]
DX = {"C1": 4.35, "G1": 4.35, "G2": 13.05, "G3": 13.05, "G4": 21.75}; SG = {k: (1 if v[1] > 0 else -1) for k, v in VES.items()}; PZ = 1.929
# ---- shapes: signed distance and surface points
def seg_d(P, a, b): ab = b - a; t = np.clip(((P - a) @ ab) / max(1e-12, ab @ ab), 0, 1); return np.linalg.norm(P - a - t[:, None] * ab, axis=1)
class Round:
    def __init__(s, p, R): s.p = np.array(p, float); s.R = R; s.lo = s.p.min(0) - R; s.hi = s.p.max(0) + R
    def d(s, P):   # A1: flat at both ends, as a cut tube is; round at the bends
        o = []
        for i, (a, b) in enumerate(zip(s.p, s.p[1:])):
            q = seg_d(P, a, b) - s.R; L = np.linalg.norm(b - a); u = (b - a) / max(L, 1e-9); t = (P - a) @ u; r = np.linalg.norm(P - a - t[:, None] * u, axis=1)
            if i == 0: q = np.where(t < 0, np.hypot(np.maximum(r - s.R, 0), t), q)
            if i == len(s.p) - 2: q = np.where(t > L, np.hypot(np.maximum(r - s.R, 0), t - L), q)
            o.append(q)
        return np.min(o, 0)
    def surf(s, c=.012):
        o = []
        for a, b in zip(s.p, s.p[1:]):
            L = np.linalg.norm(b - a)
            if L < 1e-6: continue
            t = (b - a) / L; u = np.cross(t, [0, 1, 0] if abs(t[1]) < .9 else [1, 0, 0]); u /= np.linalg.norm(u); w = np.cross(t, u); n = max(8, int(2 * math.pi * s.R / c)); m = max(2, int(L / c) + 1); A = np.linspace(0, 2 * math.pi, n, endpoint=False); r = (np.cos(A)[:, None] * u + np.sin(A)[:, None] * w) * s.R; o.append((a + np.linspace(0, 1, m)[:, None, None] * (b - a) + r[None]).reshape(-1, 3))
        P = np.concatenate(o); return P[s.d(P) > -.002]
class Box:   # centre, half sizes, three unit axes
    def __init__(s, c, h, ax=np.eye(3)): s.c = np.array(c, float); s.h = np.array(h, float); s.ax = np.array(ax, float); k = np.array([[i, j, l] for i in (-1, 1) for j in (-1, 1) for l in (-1, 1)]) * s.h; q = s.c + k @ s.ax; s.lo = q.min(0); s.hi = q.max(0)
    def d(s, P): q = np.abs((P - s.c) @ s.ax.T) - s.h; return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0)
    def surf(s, c=.012):
        o = []; g = [np.linspace(-h, h, max(2, int(2 * h / c) + 2)) for h in s.h]
        for a in range(3):
            b, e = [i for i in range(3) if i != a]; B, E = np.meshgrid(g[b], g[e], indexing="ij")
            for q in (-1, 1): K = np.zeros(B.shape + (3,)); K[..., b] = B; K[..., e] = E; K[..., a] = q * s.h[a]; o.append(K.reshape(-1, 3))
        return s.c + np.concatenate(o) @ s.ax
class Many:
    def __init__(s, l): s.l = l; s.lo = np.min([a.lo for a in l], 0); s.hi = np.max([a.hi for a in l], 0)
    def d(s, P): return np.min([a.d(P) for a in s.l], 0)
    def surf(s, c=.012): P = np.concatenate([a.surf(c) for a in s.l]); return P[s.d(P) > -.002]
def shape(t):
    if t["shape"] == "round": return Round(t["pts"], t["d"] / 2 + t.get("foam", 0))
    if t["shape"] == "flat":   # w along x, h across, path in the y-z plane
        o = []
        for a, b in zip(t["pts"], t["pts"][1:]):
            a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); u = (b - a) / L; w = np.array(t.get("wide", [1., 0, 0])); o.append(Box((a + b) / 2, [t["w"] / 2, t["h"] / 2, L / 2], [w, np.cross(u, w), u]))
        return Many(o)
    return Box(t["c"], np.array(t["s"]) / 2)
def dist(A, B, PA, PB):
    lo, hi = np.maximum(A.lo, B.lo) - .06, np.minimum(A.hi, B.hi) + .06
    if (lo > hi).any(): return 9.
    m = 9.
    for S, P in ((A, PB), (B, PA)):
        q = P[((P > lo) & (P < hi)).all(1)]
        if len(q): m = min(m, float(S.d(q).min()))
    return m
def old_near(S, C, g=.06):
    lo, hi = S.lo - g, S.hi + g; o = {}
    for part, (P, a, b) in C.items():
        if (a > hi).any() or (b < lo).any(): continue
        P = P[np.searchsorted(P[:, 0], lo[0]):np.searchsorted(P[:, 0], hi[0])]   # sorted along the corridor (A1)
        q = P[((P > lo) & (P < hi)).all(1)]
        if len(q): d = S.d(q); k = int(d.argmin()); o[part] = (float(d[k]), q[k].round(3).tolist())
    return o
def legs(v, m=1.0):
    if isinstance(v, Many): return [q for a in v.l for q in legs(a)]
    if not isinstance(v, Round): return [(v.lo, v.hi)]
    o = []
    for a, b in zip(v.p, v.p[1:]):
        n = max(1, int(np.ceil(np.linalg.norm(b - a) / m)))
        for i in range(n): u, w = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; o.append((np.minimum(u, w) - v.R, np.maximum(u, w) + v.R))
    return o
def group(L, c=.75):
    """legs that lie in the same little place share one box, so that there are fewer boxes to ask"""
    d = {}
    for a, b in L: d.setdefault(tuple(np.floor(np.concatenate([a, b]) / c).astype(int)), []).append((a, b))
    return [([a for a, _ in l], [b for _, b in l]) for l in d.values()]
def inside(p, LS, g=.07):
    k = np.zeros(len(p), bool)
    for a, b in LS: k |= ((p > a - g) & (p < b + g)).all(1)
    return k
def split(t, LS, n=8):
    """cut a big triangle in four again and again, keep the pieces near a new thing"""
    done = []
    for _ in range(n):
        a, b, c = t[:, 0], t[:, 1], t[:, 2]; d, e, f = (a + b) / 2, (b + c) / 2, (c + a) / 2; t = np.concatenate([np.stack(q, 1) for q in ((a, d, f), (d, b, e), (f, e, c), (d, e, f))]); lo, hi = t.min(1), t.max(1); k = np.zeros(len(t), bool)
        for u, v in LS: k |= ((lo < v + .07) & (hi > u - .07)).all(1)
        t = t[k]
        if not len(t): break
        m = np.linalg.norm(t.max(1) - t.min(1), axis=1) > .4; done.append(t[~m]); t = t[m]
        if not len(t): break
    return np.concatenate(done + [t]) if done else t
def fill(P):
    """cables in each tray at every place: used area, allowed area"""
    AT = V("cables", "at_x"); OD = V("cables", "OD_mm"); T = [(int(k), v) for k, v in V("cables", "fill_mm2").items()]; X = lambda n: AT.get(n, DX.get(n)); o = {}
    for tr in P.get("trays", []):
        worst = [0, 0]
        for x in np.arange(tr["x"][0] + .05, tr["x"][1], .1):
            a = sum(2 * n * math.pi / 4 * OD[s] ** 2 for i, f, t, n, s, g in V("cables", "feeders") if i in tr["lines"] and min(X(f), X(t)) < x < max(X(f), X(t)))
            if a > worst[0]: worst = [a, x]
        o[tr["id"]] = dict(mm2=round(worst[0]), at=round(float(worst[1]), 1), allowed=dict(T)[int(tr["w"] * 1000)])
    placed = [l for tr in P.get("trays", []) for l in tr["lines"]]; miss = [f[0] for f in V("cables", "feeders") if f[0] not in placed]; return o, miss
def run(P, dump, doors):
    bad = {k: [] for k in ("1 there and back", "2 nothing touches", "3 people", "4 doors", "5 hands", "6 speed", "7 smoke and leaks", "8 power", "9 plate")}; rep = {}
    T = {t["id"]: t for t in P["things"]}; S = {k: shape(t) for k, t in T.items()}; Q = {k: s.surf() for k, s in S.items()}; gone = [(np.array(a), r) for a, r in P.get("gone_lines", [])]; G = V("gaps", "between")
    # old things, without what the layout replaces
    C = {}
    LS = [q for v in S.values() for q in legs(v)]; LS = [(np.min(a_, 0), np.max(b_, 0)) for a_, b_ in group(LS)]   # A1: leg by leg, not one box round a whole pipe
    lo = np.min([s.lo for s in S.values()], 0) - .3; hi = np.max([s.hi for s in S.values()], 0) + .3
    for r in ["SP"] + list(VES):
        for part, t in load(dump, r).items():
            if (r == "SP" and part in P.get("gone_parts", [])) or part.startswith(("HT", "?", "MPEV", "PDT", "SBA")) and r != "SP": continue
            if r == "SP" and part.startswith("HT"): continue
            k = (t.max(1) > lo).all(1) & (t.min(1) < hi).all(1); t = t[k]
            if len(t): t = halve(t, .5); a0, b0 = t.min(1), t.max(1); k = np.zeros(len(t), bool)   # A1: only triangles near a new thing, and big ones cut to it, so that it fits in memory
            for s_ in (LS if len(t) else []): k |= ((a0 < s_[1] + .07) & (b0 > s_[0] - .07)).all(1)
            t = t[k] if len(t) else t
            if r != "SP" and part.startswith(("RK", "TRY", "LED", "MUSH", "BIN", "DINING", "GJ")): t = t[(t[:, :, 2].min(1) > -99)]
            if not len(t): continue
            p = [pts(t, .012)[:]] if len(t) else []
            if not p: continue
            p = np.concatenate(p); p = p[inside(p, LS)] if len(p) > 2000000 else p
            for a, R in gone: 
                k = (p > a.min(0) - R - .05).all(1) & (p < a.max(0) + R + .05).all(1)
                if k.any(): i = np.where(k)[0]; p = np.delete(p, i[Round(a, R).d(p[i]) < .006], 0)
            if len(p): p = p[np.argsort(p[:, 0])]; C[r + ":" + part] = (p, p.min(0), p.max(0))
    D = {}
    for n in ("HT-C1-01", "HT-G1-01", "HT-G2-01", "HT-G3-01", "HT-G4-01", "HT-SP-01", "HT-SP-02", "HT-SP-03", "HT-SP-04"): D[n] = {}; [D[n].__setitem__(k, (lambda q: q[np.argsort(q[:, 0])])(pts(t, .012))) for k, t in door(doors, n).items()]
    # 2 nothing touches
    ids = list(T); near = []
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if b in T[a].get("joins", []) or a in T[b].get("joins", []): continue
            d = dist(S[a], S[b], Q[a], Q[b])
            if d < G: bad["2 nothing touches"].append([a, b, round(d, 4)])
        if T[a].get("as_before"): continue   # A1: the old deck and the pipes through the shell, drawn again as they were
        for part, (d, q) in old_near(S[a], C).items():
            if any(part.split(":")[1].startswith(j) for j in T[a].get("joins_old", [])): continue
            if d < G: bad["2 nothing touches"].append([a, part, round(d, 4), q])
            elif d < .03: near.append([a, part, round(d, 4)])
        for n, h in D.items():
            for k, p in h.items():
                p = p[np.searchsorted(p[:, 0], S[a].lo[0] - .05):np.searchsorted(p[:, 0], S[a].hi[0] + .05)]
                if not len(p): continue
                m = ((p > S[a].lo - .05) & (p < S[a].hi + .05)).all(1)
                if m.any():
                    d = S[a].d(p[m]); j = int(d.argmin())
                    if k == "leaf" and d[j] < V("gaps", "leaf") and not T[a].get("as_before"): bad["4 doors"].append([a, n + " leaf", round(float(d[j]), 4), p[m][j].round(3).tolist()])
                    if k == "frame" and d[j] < G and not T[a].get("through_plate"): bad["2 nothing touches"].append([a, n + " frame", round(float(d[j]), 4), p[m][j].round(3).tolist()])
        # liner of the corridor
        if T[a].get("space", "SP") == "SP" and not T[a].get("as_before"):
            p = Q[a]; p = p[(p[:, 0] > 0) & (p[:, 0] < 26.1) & (abs(p[:, 2]) < 1.93)]; r = np.hypot(p[:, 1] - 1.275, p[:, 2]); out = r > 1.62 - G
            for r_, x in DX.items(): out &= ~((np.hypot(p[:, 0] - x, p[:, 1] - 1.275) < 1.27 - G) & (p[:, 2] * SG[r_] > .9))
            if len(p) and out.any(): bad["2 nothing touches"].append([a, "corridor liner", round(float(1.62 - r[out].max()), 4), p[out][r[out].argmax()].round(3).tolist()])
        for r_, x in DX.items():   # wall of the neck
            p = Q[a]; m = (p[:, 2] * SG[r_] > 1.62) & (p[:, 2] * SG[r_] < 2.03) & (abs(p[:, 0] - x) < 1.4) & (abs(p[:, 1] - 1.275) < 1.4)
            if m.any():
                r = np.hypot(p[m, 0] - x, p[m, 1] - 1.275).max()
                if r > 1.27 - G: bad["2 nothing touches"].append([a, "neck wall " + r_, round(float(1.27 - r), 4)])
    rep["within 30 mm"] = sorted(near, key=lambda q: q[2])[:25]
    # 3 people
    H = V("people", "headroom"); low = [9, None]
    for a in ids:
        p = Q[a]; k = (p[:, 0] > 0) & (p[:, 0] < 26.1) & (abs(p[:, 2]) <= .5) & (p[:, 1] > FL + .02)
        if k.any():
            m = float(p[k, 1].min() - FL); low = min(low, [m, a])
            if m < H: bad["3 people"].append([a, "over the walkway", round(m, 3)])
        for r_, x in DX.items():
            z = p[:, 2] * SG[r_]; k = (abs(p[:, 0] - x) < .51) & (z > .5) & (z < 4.2) & (p[:, 1] > FL * (z < 2.0) + .02) & (p[:, 1] < FL + 2.03)
            if k.any(): bad["3 people"].append([a, "in the way through " + r_, p[k][0].round(3).tolist()])
    rep["lowest over the walkway"] = [round(low[0], 3), low[1]]
    Z = np.concatenate([p for q, (p, _, _) in C.items() if q.startswith("SP:") and not q.startswith("SP:SHL")] + [Q[a] for a in ids]); Z = Z[(Z[:, 1] > FL + .05) & (Z[:, 1] < FL + 2.0) & (Z[:, 0] > 0) & (Z[:, 0] < 26.1) & (abs(Z[:, 2]) < 1.6)]; Z = Z[np.argsort(Z[:, 0])]; w = [9, 0]
    for x in np.arange(.1, 26, .05):
        z = np.sort(np.concatenate([[-1.5, 1.5], Z[np.searchsorted(Z[:, 0], x - .03):np.searchsorted(Z[:, 0], x + .03), 2]])); w = min(w, [float(np.diff(z).max()), float(x)])
    rep["narrowest walkway"] = [round(w[0], 3), round(w[1], 2)]
    if w[0] < V("people", "way_width"): bad["3 people"].append(["walkway", round(w[0], 3), round(w[1], 2)])
    # 4 air valves
    r0, dep = V("gaps", "air_valve")
    for r_, x in DX.items():
        for a in ids:
            p = Q[a]; z = p[:, 2] * SG[r_]; k = (np.hypot(p[:, 0] - (x - .87), p[:, 1] - FL - 1.15) < r0) & (((z < PZ) & (z > PZ - .05 - dep)) | ((z > PZ + .03) & (z < PZ + .03 + .193 + dep)))
            if k.any(): bad["4 doors"].append([a, "in front of the air valve of " + r_, p[k][0].round(3).tolist()])
    # 5 hands
    for l in P["levers"]:
        h = l["p"][1] - l["floor"]; s = math.hypot(l["p"][0] - l["stand"][0], l["p"][2] - l["stand"][1])
        if not (V("people", "reach_low") <= h <= V("people", "reach_up")) or s > V("people", "reach_side"): bad["5 hands"].append([l["id"], round(h, 2), round(s, 2)])
    need = {t["id"] for t in P["things"] if t.get("kind") in ("valve", "stop")}; bad["5 hands"] += [[k, "no lever listed"] for k in sorted(need - {l["id"] for l in P["levers"]})]
    # 6 speed
    sp = {}
    for a, t in T.items():
        if "m3_h" in t: A = t["w"] * t["h"] if t["shape"] == "flat" else math.pi / 4 * t["d"] ** 2; v = t["m3_h"] / 3600 / A; lim = V("air", "speed_in_valve") if t.get("kind") in ("valve", "damper", "reducer") else V("air", "speed_most"); sp[a] = round(v, 2)
        elif "kg_s" in t: A = math.pi / 4 * (t["d"] - 2 * V("pipes", "wall_mm") / 1000) ** 2; v = t["kg_s"] / 1000 / A; lim = V("pipes", "speed_header") if t.get("header") else V("pipes", "speed_branch"); sp[a] = round(v, 2)
        else: continue
        if v > lim + .005: bad["6 speed"].append([a, round(v, 2), lim])
    rep["speeds"] = sp
    # 7 devices
    for c in P["crossings"]:
        for k in ("valve", "second"):
            q = c.get(k); 
            if not q or q not in T: bad["7 smoke and leaks"].append([c["duct"], c["wall"], "no " + k]); continue
            d = np.linalg.norm(np.array(T[q]["at"]) - c["at"]); 
            if k == "valve" and d > .35: bad["7 smoke and leaks"].append([c["duct"], c["wall"], "valve stands %.2f m from the wall" % d])
    # 8 power
    f, miss = fill(P); rep["trays"] = f; bad["8 power"] += [[k, v] for k, v in f.items() if v["mm2"] > v["allowed"]] + [["not in a tray", m] for m in miss]
    ho = {}
    for h in P["holes"]: ho.setdefault(h["door"], []).append(h)
    for r_, l in ho.items():
        A = [h for h in l if h.get("group") == "A"]; B = [h for h in l if h.get("group") == "B"]
        if not A or not B: bad["8 power"].append([r_, "A or B has no hole"]); continue
        d = min(math.hypot(a["dx"] - b["dx"], a["h"] - b["h"]) for a in A for b in B)
        if d < V("gaps", "AB") or any(a["dx"] * b["dx"] > 0 for a in A for b in B): bad["8 power"].append([r_, "A to B", round(d, 2)])
    for a, t in T.items():
        if not t.get("liquid"): continue
        for tr in P.get("trays", []):
            s = S[tr["id"]]; p = Q[a]; k = (p[:, 0] > s.lo[0]) & (p[:, 0] < s.hi[0]) & (p[:, 2] > s.lo[2]) & (p[:, 2] < s.hi[2]) & (p[:, 1] > s.hi[1]) & (p[:, 1] < FL)
            if k.any(): bad["8 power"].append([a, "above " + tr["id"], p[k][0].round(2).tolist()])
    # 9 the plate
    g = V("gaps", "holes")
    def hd(a, b):
        ax, ay = (0, 0) if "r" in a else (a["w"] / 2, a["hh"] / 2); bx, by = (0, 0) if "r" in b else (b["w"] / 2, b["hh"] / 2); return math.hypot(max(0, abs(a["dx"] - b["dx"]) - ax - bx), max(0, abs(a["h"] - b["h"]) - ay - by)) - a.get("r", 0) - b.get("r", 0)
    fixed = [dict(id="air valve bore", dx=-.87, h=1.15, r=.125), dict(id="door opening", dx=0, h=1.046, w=1.02, hh=2.032)]
    for r_, l in ho.items():
        q = l + fixed
        for i, a in enumerate(q):
            for b in q[i + 1:]:
                if hd(a, b) < g - 1e-9 and not (a in fixed and b in fixed): bad["9 plate"].append([r_, a["id"], b["id"], round(hd(a, b), 3)])
        for a in l:
            R = math.hypot(a["dx"], a["h"] - 1.08) + a["r"] if "r" in a else max(math.hypot(a["dx"] + i * a["w"] / 2, a["h"] + j * a["hh"] / 2 - 1.08) for i in (-1, 1) for j in (-1, 1))
            if R > V("corridor", "plate_r") - g: bad["9 plate"].append([r_, a["id"], "edge of the plate", round(1.27 - R, 3)])
    # 1 there and back
    def at(ref, p, R):
        if "wall" in ref: return abs(p[0] - ref["wall"]) < .06
        if "thing" in ref: return ref["thing"] in S and float(S[ref["thing"]].d(p[None])[0]) - R < .03
        if "open" in ref: return True
        if "part" in ref: c = C.get(ref["part"]); return c is not None and float(np.linalg.norm(c[0] - p, axis=1).min()) - R < .03
        return False
    for a, t in T.items():
        for k, i in (("from", 0), ("to", -1)):
            if k in t:
                p = np.array(t["pts"][i], float); R = t.get("d", max(t.get("w", 0), t.get("h", 0))) / 2 + t.get("foam", 0)
                if not at(t[k], p, R): bad["1 there and back"].append([a, k, t[k], p.round(2).tolist()])
            elif t.get("kind") in ("duct", "pipe", "cable") and "pts" in t: bad["1 there and back"].append([a, "no " + k])
    for n in P["needs"]:
        c = [x for x in P["chains"] if x["need"] == n]
        if not c: bad["1 there and back"].append([n, "no way listed"]); continue
        for x in c:
            for u, v in zip(x["way"], x["way"][1:]):
                if u not in T or v not in T: bad["1 there and back"].append([n, "not drawn", u if u not in T else v]); continue
                if dist(S[u], S[v], Q[u], Q[v]) > .03: bad["1 there and back"].append([n, u, v, "do not meet"])
    rep["things"] = len(ids); ok = {k: not v for k, v in bad.items()}; return dict(passes=all(ok.values()), rules=ok, bad=bad, report=rep)
if __name__ == "__main__":
    P = json.load(open(sys.argv[1])); r = run(P, sys.argv[2], sys.argv[3]); json.dump(r, open(sys.argv[4], "w"), indent=1)
    print("PASS" if r["passes"] else "FAIL", {k: len(v) for k, v in r["bad"].items() if v})
