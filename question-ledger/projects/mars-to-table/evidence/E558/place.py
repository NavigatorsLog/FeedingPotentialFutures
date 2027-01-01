"""E-558: where supports go. Proposes; judge558.py decides. python3 place.py WAY OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, numpy as np, random, time
import frame as F
v = F.v; DECK = .145; HALF = 1.2
def firm(a, u):
    """nearest firm thing: shell, underside of the deck, or an inner wall"""
    p = a.at(u); d = a.dirn(u); c = []
    rr = math.hypot(p[1] - 1.275, p[2]); out = np.array([0, p[1] - 1.275, p[2]]) / max(rr, 1e-9); g = F.LIN - rr - a.r
    if abs(out @ d) < .5 and g > 0: c.append((g, "shell", out))
    if p[1] < DECK and abs(p[2]) < HALF and abs(d[1]) < .5: c.append((DECK - p[1] - a.r, "deck", np.array([0, 1., 0])))
    for x in (0., 8.7, 17.4, 26.1):
        s = np.sign(x - p[0]) or 1.; g = abs(x - p[0]) - a.r - .005
        if g > 0 and abs(d[0]) < .5: c.append((g, "wall", np.array([s, 0, 0])))
    c = [q for q in c if q[0] >= -.002]; return min(c, key=lambda q: q[0]) if c else None
def candidates(a, reach=.40):
    bend = [0.] + [a.S[i] for i in range(1, len(a.P) - 1) if (a.P[i] - a.P[i - 1]) @ (a.P[i + 1] - a.P[i]) / np.linalg.norm(a.P[i] - a.P[i - 1]) / np.linalg.norm(a.P[i + 1] - a.P[i]) < .9] + [a.S[-1]]
    o = []
    for u in np.arange(.05, a.S[-1] - .04, .05):
        if np.ptp(a.P[:, 0]) > 1 and any(abs(a.at(u)[0] - x) < .12 for x in F.WALLS): continue
        if min(abs(u - b) for b in bend) < max(.05, .6 * a.OD / 1000): continue
        f = firm(a, u)
        if f and f[0] <= reach: o.append((round(float(u), 3), f))
    return o
def spread(a, k, held):
    """as few supports as the span allows; held: which ends are firm; k shifts the pattern"""
    sp = F.span(a.OD); C = [u for u, _ in a.cand]; L = a.S[-1]; lo = 0. if held[0] else -1e9
    out = []; pos = 0. if held[0] else None
    if not C: return []
    lim = sp * k; u0 = C[0] if pos is None else None
    if u0 is not None: out.append(u0); pos = u0
    while True:
        nxt = [u for u in C if pos + .1 < u <= pos + lim]
        if L - pos <= lim and held[1]: break
        if not nxt: nxt = [u for u in C if u > pos + .1][:1]
        if not nxt: break
        pos = nxt[-1]; out.append(pos)
        if not held[1] and L - pos < .25 * sp + .05: break
    return out
def prepare(path):
    L = F.load(path); J = F.links(L)
    for a in L:
        for e, u in ((0, 0.), (-1, a.S[-1])):
            p = a.P[e]; firm_end = abs(p[2]) >= 1.9 or p[0] <= -.5 or p[0] >= 26 or a.id.startswith("FC-") or a.id == "CD-SP-01"
            if not a.ends[e] and not firm_end: a.ends[e] = "free"
        a.cand = candidates(a)
    return L, J
def groups(L, J):
    p = {id(a): id(a) for a in L}
    def f(i):
        while p[i] != i: i = p[i]
        return i
    for a, u, b, w in J: p[f(id(a))] = f(id(b))
    G = {}; [G.setdefault(f(id(a)), []).append(a) for a in L]; return [(g, [j for j in J if any(j[0] is a for a in g)]) for g in G.values()]
CASES = v("cases_degC"); SA = 1.25 * 115 + .25 * 115
def heat(g, j, way, anchor, hard=()):
    S = F.solve(g, j, way, anchor, CASES, hard=hard); R = {}; zero = [np.zeros(12) for _ in S["EE"]]; raws = {"built": zero, **S["raw"]}; nm = list(raws); E = {}
    for x in range(len(nm)):
        for y in range(x + 1, len(nm)):
            d = [p - q for p, q in zip(raws[nm[x]], raws[nm[y]])]
            for k, s in F.stress(S, d).items():
                if s[0] > R.get(k, (0,))[0]: R[k] = (*s, f"{nm[x]} to {nm[y]}")
            if nm[x] == "built":
                for k, w in F.ends(S, raws[nm[y]]).items(): E[k] = max(E.get(k, 0), w)
    return R, E, S
def weight(g, j, way, anchor):
    S = F.solve(g, j, way, anchor, {"weight": {}}); U = S["U"]["weight"]; sag = {}
    for (a, k, T, dof, *_r) in S["EE"]:
        for n in (dof[0] // 6, dof[6] // 6): sag[a.id] = max(sag.get(a.id, 0), float(np.linalg.norm(U[6 * n:6 * n + 3])) * 1000)
    return F.stress(S, S["raw"]["weight"], "weight"), sag
if __name__ == "__main__":
    way, outp = sys.argv[1:3]; L, J = prepare("services_RevGR.json"); random.seed(558); tot = {}; t0 = time.time()
    for g, j in groups(L, J):
        main = max(g, key=lambda a: np.ptp(a.P[:, 0])); anc = None
        for a in g: a.clamps = spread(a, .95, [a.ends[0] is not False and a.ends[0] != "free", a.ends[-1] is not False and a.ends[-1] != "free"] if False else [True if a.ends[0] != "free" else False, True if a.ends[-1] != "free" else False])
        fixed_end = any(main.ends[e] is False and abs(main.dirn(u_)[0]) > .9 for e, u_ in ((0, .01), (-1, main.S[-1] - .01)))
        if np.ptp(main.P[:, 0]) > 5 and way == "B" and not fixed_end and main.clamps: u = min(main.clamps, key=lambda u: abs(main.at(u)[0] - 13.05)); anc = {id(main): u}
        def score(R, E, sg): return sum(max(0, s[0] - .95 * SA) for s in R.values()) + sum(max(0, x - 1900) / 50 for x in E.values()) + 20 * sum(max(0, x - 4.7) for x in sg.values())
        R, E, S = heat(g, j, way, anc); W, sg = weight(g, j, way, anc); best = score(R, E, sg); n = 0
        while best > 0 and n < 400 and time.time() - t0 < 540:
            n += 1; bad = [a for a in g if R.get(a.id, (0,))[0] > .95 * SA or sg.get(a.id, 0) > 4.7 or any(k[0] == a.id and x > 1900 for k, x in E.items())]; a = random.choice(bad); pool = [a] + [b for x in j for b in (x[0], x[2]) if a in (x[0], x[2]) and b is not a and b is not main]; b = random.choice(pool) if pool else a; old = list(b.clamps); C = [u for u, _ in b.cand]; m = random.random()
            if m < .25 and old: b.clamps = sorted(set(old) - {random.choice(old)})
            elif m < .6 and C: b.clamps = sorted(set(old) | {random.choice(C)})
            elif old and C: q = random.choice(old); b.clamps = sorted((set(old) - {q}) | {random.choice(C)})
            if anc and id(b) in anc and anc[id(b)] not in b.clamps: b.clamps = old; continue
            R2, E2, S2 = heat(g, j, way, anc); W2, sg2 = weight(g, j, way, anc); s2 = score(R2, E2, sg2)
            if s2 < best: best, R, E, W, sg = s2, R2, E2, W2, sg2
            else: b.clamps = old
        W, sag = weight(g, j, way, anc); tot[main.id] = dict(lines=len(g), supports=sum(len(a.clamps) for a in g), worst=max(((round(s[0], 1), k, s[1], s[3]) for k, s in R.items()), default=None), wall_N=max(((round(x), k[0]) for k, x in E.items()), default=None), weight=max(((round(s[0], 1), k) for k, s in W.items()), default=None), sag=max(((round(s, 1), k) for k, s in sag.items()), default=None), tries=n, left=round(best, 2)); print(main.id, tot[main.id], round(time.time() - t0), flush=True)
    json.dump(dict(way=way, clamps={a.id: [[u, *[x for x in next(f for w, f in a.cand if w == u)][:2], [round(float(q), 3) for q in next(f for w, f in a.cand if w == u)[2]]] for u in a.clamps] for a in L}, no_candidates=[a.id for a in L if not a.cand], summary=tot), open(outp, "w"), indent=1, default=float)
