"""E-562 rules 4, 5, 6 and the reported figures: every line of a room as a chain of beams on its holds, with frame.py of E-558 (unchanged; no walls).
python3 frame562.py LAYOUT.json OUT.json [H|G]   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, os, sys, numpy as np
_d = os.getcwd(); os.chdir("/home/claude/e558w"); sys.path.insert(0, "/home/claude/e558w"); import frame as F, place as P0; os.chdir(_d)
import lines562 as LN
F.WALLS = (); v = LN.v; SA = 1.25 * v("metal")["Ti-2"]["S_MPa"] + .25 * v("metal")["Ti-2"]["S_MPa"]
CASES = {n: dict({k: t for k, t in c.items() if k not in ("frame", "air")}, shell=c["frame"], other=c["air"]) for n, c in v("cases_degC").items()}
def rdp(P, tol):
    keep = {0, len(P) - 1}
    def go(a, b):
        if b - a < 2: return
        d = P[b] - P[a]; n = np.linalg.norm(d); q = P[a + 1:b] - P[a]; h = np.linalg.norm(q - np.outer(q @ d / max(n, 1e-9) ** 2, d), axis=1); i = int(h.argmax())
        if h[i] > tol: keep.add(a + 1 + i); go(a, a + 1 + i); go(a + 1 + i, b)
    go(0, len(P) - 1); return P[sorted(keep)]
def line(a, r, step=.2):
    """a line of lines562 with the holds of the layout as one of frame.py"""
    x = F.Line([a.name, "pipe", "SV-EM", "x", 25.7, (1000 * a.P[[0, -1]]).tolist()]); Q = rdp(a.P, .03); o = [Q[0]]
    for p, q in zip(Q, Q[1:]): n = max(1, int(np.ceil(np.linalg.norm(q - p) / step))); o += [p + (q - p) * k / n for k in range(1, n + 1)]
    x.P = np.array(o); x.S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(x.P, axis=0), axis=1))]; x.OD, x.t, x.m, x.part, x.mat, x.r = a.od, a.t, v("metal")[a.metal], a.temp, a.part[:9], a.r; x.id = ("CO2 " if not a.wet else "") + a.name; x.src = a; x.clamps = []; x.on = {}
    for h in r["holds"]:
        d, w = x.near(a.at(h["u"])); w = min(max(float(w), .012), float(x.S[-1]) - .012); x.clamps.append(w); x.on[w] = h
    x.clamps = sorted(set(x.clamps)); x.mach = r["ends"]; return x
def pieces(x):
    """A3: a drain is cut by a slip sleeve at a bend that follows a straight run of more than 3 m; every piece then stands by itself"""
    a = x.src; x.w0 = 0.
    if not a.drain or a.len < 5: return [x]
    Q = rdp(a.P, .03); cut = []
    for i in range(1, len(Q) - 1):
        u, w = Q[i] - Q[i - 1], Q[i + 1] - Q[i]
        if np.linalg.norm(u) > 3 and u @ w / np.linalg.norm(u) / np.linalg.norm(w) < .94: cut.append(float(x.near(Q[i])[1]))
    o = []
    for lo, hi in zip([0.] + cut, cut + [float(x.S[-1])]):
        y = F.Line([a.name, "pipe", "SV-EM", "x", 25.7, (1000 * a.P[[0, -1]]).tolist()]); k = (x.S > lo + 1e-6) & (x.S < hi - 1e-6); y.P = np.vstack([x.at(lo), x.P[k], x.at(hi)]); y.S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(y.P, axis=0), axis=1))]
        for q in ("OD", "t", "m", "part", "mat", "r", "src", "mach"): setattr(y, q, getattr(x, q))
        y.id = x.id + (f" part {len(o) + 1}" if cut else ""); y.w0 = lo; y.clamps = sorted(c - lo for c in x.clamps if lo + .01 < c < hi - .01); o.append(y)
    return o
def links(L, tol=.08):
    """every end and the longest line of the same service that it lies on"""
    J = []
    for a in L:
        a.ends = {}
        for e, u in ((0, 0.), (-1, a.S[-1])):
            best = None
            for b in L if not LN.hose(a.src, e) else ():
                if b is a or b.part != a.part or b.mat != a.mat: continue
                h, w = b.near(a.P[e])
                if w < .1 and LN.hose(b.src, 0) or w > b.S[-1] - .1 and LN.hose(b.src, -1): continue
                if h <= tol + b.r * .6 and (best is None or b.S[-1] > best[1].S[-1]) and not any(q[0] is b and q[2] is a for q in J): best = (h, b, float(w))
            a.ends[e] = best is not None
            if best: J.append((a, u, best[1], best[2]))
    return J
def joints(L):
    """what is joined stiffly (A2, A3): pumped lines of one service; the wide last pieces of the collectors with each other. All other drains only by slip sleeves. A hose stands between a pipe and a pump"""
    J = links([a for a in L if not a.src.drain]) + links([a for a in L if a.src.drain and a.OD > 110])
    for a in L:
        if a.src.drain and a.OD <= 110: a.ends = {0: False, -1: False}
        for e, m in ((0, a.mach[0]), (-1, a.mach[-1])):
            if a.ends[e] is False and (m != "machine" or a.src.drain or LN.hose(a.src, e)): a.ends[e] = "free"
    return J
def build(Y):
    A = {a.name: a for a in LN.room(Y["room"])}; L = [p for r in Y["lines"] if A[r["line"]].kind not in ("air", "feeder") for p in pieces(line(A[r["line"]], r))]; return L, joints(L)
def grips(g):
    """places for the one grip, best guess first: on the widest long line, near its middle"""
    if any(a.ends[e] is False for a in g for e in (0, -1)): return []
    o = [(-a.OD * a.S[-1] ** .2, abs(u - a.S[-1] / 2), a, u) for a in g for u in a.clamps]; return [(a, u) for _, _, a, u in sorted(o, key=lambda q: q[:2])]
def solve(g, j, hard, cases, grip=None):
    """way G: one grip for all that is joined stiffly, and none where a machine or the end wall is the fixed point"""
    anc = {}
    if not hard:
        w = [grip] if grip else grips(g)[:1]
        if w:   # the grip also keeps the pipe from turning: a stub across the pipe, held at its end, stands for the bracket
            a, u = w[0]; anc = {id(a): u}; p, d = a.at(u), a.dirn(u); n = np.cross(d, [0, 1, 0] if abs(d[1]) < .9 else [1, 0, 0]); n /= np.linalg.norm(n); b = F.Line(["GRIP", "pipe", "SV-EM", "x", 25.7, (1000 * np.array([p, p + .12 * n])).tolist()]); b.P = np.array([p, p + .12 * n]); b.S = np.array([0, .12]); b.OD, b.t, b.m, b.part, b.mat, b.src, b.clamps, b.ends = 25.4, 1.65, a.m, a.part, a.mat, a.src, [.115], {0: True, -1: "free"}; g = list(g) + [b]; j = list(j) + [(b, 0., a, u)]
    hd = {(a, u) for a in g for u in a.clamps} if hard else set(); S = F.solve(g, j, "B", anc, cases, tol=-1, hard=hd); S["who"] = [(a, u) for a in g for u in a.clamps]; assert len(S["who"]) == len(S["gd"]); return S
def reactions(S, name, case):
    """N on every clamp, from the stiff springs that stand for it; case None: weight"""
    U, X = S["U"][name], S["X"]; al = F.v("shell")["alpha"] * (case["shell"] - F.v("shell")["T_build"]) if case else 0.; o = {}
    for (k, M), (a, u) in zip(S["gd"], S["who"]): f = 1e8 * M @ (al * (X[k] - np.array([13.05, 1.275, 0.])) - U[6 * k:6 * k + 3]); o[(a.id, round(float(u), 3))] = float(np.linalg.norm(f))
    return o
def sums(g, j, hard=False, grip=None):
    """largest stress range of every line, sag, push on every hold; and the solution itself"""
    S = solve(g, j, hard, {"weight": {}, **CASES}, grip); U = S["U"]["weight"]; zero = [np.zeros(12) for _ in S["EE"]]; raws = {"built": zero, **{k: q for k, q in S["raw"].items() if k != "weight"}}; nm = list(raws); ST, SG, PU = {}, {}, {}
    for (a, k, T, dof, *_r) in S["EE"]:
        for n in (dof[0] // 6, dof[6] // 6): SG[a.id] = max(SG.get(a.id, 0), float(np.linalg.norm(U[6 * n:6 * n + 3])) * 1000)
    for x in range(len(nm)):
        for y in range(x + 1, len(nm)):
            d = [p - q for p, q in zip(raws[nm[x]], raws[nm[y]])]
            for k, s in F.stress(S, d).items():
                if k != "GRIP" and s[0] > ST.get(k, (0,))[0]: ST[k] = (*s, f"{nm[x]} to {nm[y]}")
    SG.pop("GRIP", None)
    for c, q in CASES.items():
        for k, f in reactions(S, c, q).items():
            if f > PU.get(k, (0,))[0]: PU[k] = (round(f, 1), c)
    return ST, SG, PU, S
def run(path, hard):
    Y = json.load(open(path)); L, J = build(Y); R = dict(room=Y["room"], way="H" if hard else "G", lines=len(L)); ST, SG, WT, PU, FREE, SL, SLIP, ENDS, REL = {}, {}, {}, {}, {}, [], {}, {}, {}
    for g, j in P0.groups(L, J):
        if not any(a.clamps for a in g) and not any(a.ends[e] is False for a in g for e in (0, -1)): R.setdefault("held_by_nothing", []).append([(a.id, round(float(a.S[-1]), 2), a.mach) for a in g]); continue
        gr = None
        if not hard:   # the grip that the layout names
            for a in g:
                r = next(q for q in Y["lines"] if q["line"] == a.src.name)
                if r.get("grip") is not None and a.clamps: w = a.src.at(r["grip"]); u = min(a.clamps, key=lambda q: np.linalg.norm(a.at(q) - w)); gr = (a, u) if np.linalg.norm(a.at(u) - w) < .03 else gr
        st, sg, pu, S = sums(g, j, hard, gr); ST.update(st); SG.update(sg); PU.update(pu); U = S["U"]["weight"]; WT.update(F.stress(S, S["raw"]["weight"], "weight")); rw = reactions(S, "weight", None)
        if len(g) == 1 and g[0].src.drain:   # how far the open ends of a drain slide in their sleeves
            a = g[0]; al = F.v("shell")["alpha"]
            for c, q in CASES.items():
                us = al * (q["shell"] - F.v("shell")["T_build"]) * (S["X"] - np.array([13.05, 1.275, 0.]))
                for p in (a.P[0], a.P[-1]): n = int(np.linalg.norm(S["X"] - p, axis=1).argmin()); SLIP[a.id] = max(SLIP.get(a.id, 0), 1000 * float(np.linalg.norm(S["U"][c][6 * n:6 * n + 3] - us[n]))); ENDS.setdefault((a.id, tuple(p.round(3))), {})[c] = S["U"][c][6 * n:6 * n + 3] - us[n]
        for a in g:   # rule 5: the slope that is left in a drain, between its nodes
            if not a.src.drain: continue
            e = [(i, jn, l) for (b, k, T, dof, A, E, l, Z, si, i, jn, ex) in S["EE"] if b is a]; sg = math.copysign(1, a.P[-1, 1] - a.P[0, 1]) if abs(a.P[-1, 1] - a.P[0, 1]) > .01 else 0
            for i, jn, l in e:
                h = S["X"][jn] - S["X"][i]; flat = math.hypot(h[0], h[2])
                if flat < .05 or abs(h[1]) > flat: continue
                was = h[1] / flat; now = (h[1] + U[6 * jn + 1] - U[6 * i + 1]) / flat; SL.append((round(now / was, 3) if abs(was) > 1e-4 else 9., a.src.name, round(was, 4), round(now, 4), S["X"][i].round(2).tolist()))
        for k, f in rw.items(): FREE[k] = f
    for (i, p), q in ENDS.items():   # A4: what one end slides against the other end in the same sleeve; where no drain meets it (tank, gutter, wall) against that
        w = [r for (k, o), r in ENDS.items() if k != i and np.linalg.norm(np.array(o) - p) < .06]
        for c, u in q.items(): REL[(i, p)] = max(REL.get((i, p), 0), 1000 * max([float(np.linalg.norm(u - r[c])) for r in w] + ([] if w else [float(np.linalg.norm(u))])))
    REL = {f"{i} at {list(map(float, p))}": x for (i, p), x in REL.items()}
    top = lambda d, n=6: sorted(((round(x[0], 1) if isinstance(x, tuple) else round(x, 2), k, *(x[1:] if isinstance(x, tuple) else ())) for k, x in d.items()), key=lambda q: -q[0])[:n]
    R.update(stress_range_MPa=top(ST), limit_MPa=SA, push_N=top(PU), push_limit_N=v("push_on_hold_N"), sag_mm=top(SG), weight_stress_MPa=top(WT), slope_kept=sorted(SL, key=lambda q: q[0])[:8], slope_limit=v("slope_kept"), weight_on_hold_N=top(FREE), slip_mm=top(SLIP), slip_in_a_sleeve_mm=top(REL), slip_limit_mm=10)
    R["rules"] = {"4": max(SG.values()) <= v("sag_max_mm") and max(x[0] for x in WT.values()) <= v("metal")["Ti-2"]["S_MPa"], "5": min(x[0] for x in SL) >= v("slope_kept"), "6": max(REL.values()) <= 10 and max(x[0] for x in ST.values()) <= SA and max(x[0] for x in PU.values()) <= v("push_on_hold_N")}
    R["over"] = dict(stress=[(k, round(x[0]), x[1:]) for k, x in ST.items() if x[0] > SA], push=[(k, *x) for k, x in PU.items() if x[0] > v("push_on_hold_N")], sag=[(k, round(x, 1)) for k, x in SG.items() if x > v("sag_max_mm")], slope=[x for x in SL if x[0] < v("slope_kept")])
    return R
if __name__ == "__main__":
    R = run(sys.argv[1], (sys.argv[3:] or ["G"])[0] == "H"); json.dump(R, open(sys.argv[2], "w"), indent=1, default=str)
    for k in ("room", "way", "lines", "stress_range_MPa", "push_N", "sag_mm", "weight_stress_MPa", "slope_kept", "weight_on_hold_N", "slip_mm", "rules"): print(k, str(R[k])[:700])
    print("held by nothing", R.get("held_by_nothing"))
    print("over", {k: len(x) for k, x in R["over"].items()})
