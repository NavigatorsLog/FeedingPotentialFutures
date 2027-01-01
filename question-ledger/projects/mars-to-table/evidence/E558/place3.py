"""E-558: where supports go, with room round every clamp, the racks beside the doors and the air ducts' hoops. Proposes; judge558.py decides.
python3 place3.py WAY OUT.json [SEED]   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, time, random, numpy as np
import frame as F, clash as C
import place as P0
FINE = ("W-G3-01", "W-G2-01", "NS-G3-06", "CO2-SP-01", "WM-4.35+e", "CD-SP-01"); v = F.v; SA = P0.SA; RK = json.load(open("racks.json")); DUCT = lambda z: [(.324, 8.725, .1435), (9.024, 17.425, .125), (17.724, 25.40 if z > 0 else 22.95, .125)]
def hoop(a, u):
    p = a.at(u); d = a.dirn(u)
    if a.part != "WM-SP" or p[1] < 2.3 or abs(d[0]) < .9: return None
    for x0, x1, R in DUCT(p[2]):
        if x0 + .06 < p[0] < x1 - .06:
            o = np.array([0, 2.719 - p[1], math.copysign(.165, p[2]) - p[2]]); g = np.linalg.norm(o) - R - a.r
            if -.001 < g < .12: return (g, "hoop", o / np.linalg.norm(o))
def cands(a, O, reach=.40):
    T = O.near(a); T2 = None; bend = [0.] + [a.S[i] for i in range(1, len(a.P) - 1) if (a.P[i] - a.P[i - 1]) @ (a.P[i + 1] - a.P[i]) / np.linalg.norm(a.P[i] - a.P[i - 1]) / np.linalg.norm(a.P[i + 1] - a.P[i]) < .9] + [a.S[-1]]; o = []
    for u in np.arange(.05, a.S[-1] - .04, .02 if a.id in FINE else .05):
        if np.ptp(a.P[:, 0]) > 1 and any(abs(a.at(u)[0] - x) < .12 for x in F.WALLS): continue
        if min(abs(u - b) for b in bend) < max(.05, .6 * a.OD / 1000): continue
        f = None; h = hoop(a, u)
        if h:
            if T2 is None: k = T[2] != O.K.index("SP:A-SP"); from_ = (T[1][k], T[2][k]); T2 = (P0.F.sp and __import__("scipy.spatial").spatial.cKDTree(from_[0]), *from_)
            if C.free(a, u, h, T2)[0] >= C.GAP: f = h
        if f is None: f = next((q for q in firms(a, u) if q[0] <= (.5 if q[1] == "hull" else reach) and C.free(a, u, q, T)[0] >= C.GAP), None)
        if f: o.append((round(float(u), 3), f))
    for u in np.arange(.05, a.S[-1], .01) if a.id == "CO2-SP-01" else ():   # where a line goes through the hull it is welded into a sleeve
        r0, r1 = (math.hypot(a.at(w)[1] - 1.275, a.at(w)[2]) for w in (u - .01, u))
        if (r0 - 1.66) * (r1 - 1.66) < 0: o.append((round(float(u), 3), (0., "sleeve", np.array([0, 0, 1.]))))
    for r in RK:
        for k in ("fronts", "arms", "singles"):
            for b in r[k]:
                if a.id in b["holds"]: u, g, d = b["holds"][a.id][:3]; [o.append((round(float(u) + w, 3), (g, "rack", np.array(d, float)))) for w in ((-.008, 0, .008) if a.id == "NS-G3-06" else (0,))]   # a clip may sit 8 mm off the middle of its bar
    return sorted({u: f for u, f in o}.items())
def firms(a, u):
    p = a.at(u); d = a.dirn(u); c = []; rr = math.hypot(p[1] - 1.275, p[2]); out = np.array([0, p[1] - 1.275, p[2]]) / max(rr, 1e-9); g = F.LIN - rr - a.r
    if abs(out @ d) < .5 and g > 0: c.append((g, "shell", out))
    if g <= 0 and p[0] < -.5 and abs(out @ d) < .95: c.append((max(0., -g - .08), "hull", -out))   # E-558: the CO2 line outside, on a strut from the hull
    if p[1] < P0.DECK and abs(p[2]) < P0.HALF and abs(d[1]) < .5: c.append((P0.DECK - p[1] - a.r, "deck", np.array([0, 1., 0])))
    for x in (0., 8.7, 17.4, 26.1):
        s = np.sign(x - p[0]) or 1.; g = abs(x - p[0]) - a.r - .005
        if g > 0 and abs(d[0]) < .5: c.append((g, "wall", np.array([s, 0, 0])))
    return sorted([q for q in c if q[0] >= -.002], key=lambda q: q[0])
class Room:
    """the clamps that stand already, so that no two touch"""
    def __init__(s): s.B = {}
    def pts(s, a, u):
        f = a.F[u]
        if f[1] in ("rack", "sleeve", "hull"): return None
        b = C.body(a, u, f[1], f[2], f[0])[0]; return b, b.min(0) - .006, b.max(0) + .006
    def ok(s, a, u, skip=None):
        if u not in a.BP: a.BP[u] = s.pts(a, u)
        q = a.BP[u]
        if q is None: return True
        for (i, w), e in s.B.items():
            if i == a.id or (i, w) == skip or e is None: continue
            if (q[1] < e[2]).all() and (e[1] < q[2]).all():
                if np.linalg.norm(q[0][:, None] - e[0][None], axis=2).min() < .007: return False
        return True
    def set(s, a, us):
        for k in [k for k in s.B if k[0] == a.id]: del s.B[k]
        for u in us:
            if u not in a.BP: a.BP[u] = s.pts(a, u)
            s.B[(a.id, u)] = a.BP[u]
def spread(a, room):
    sp = .95 * F.span(a.OD); L = a.S[-1]; h0, h1 = a.ends[0] != "free", a.ends[-1] != "free"; U = [u for u in a.F if room.ok(a, u)]; out = []; pos = 0. if h0 else None
    if not U: return []
    if pos is None: out.append(U[0]); pos = U[0]
    while True:
        if h1 and L - pos <= sp: break
        n = [u for u in U if pos + .1 < u <= pos + sp] or [u for u in U if u > pos + .1][:1]
        if not n: break
        pos = n[-1]; out.append(pos)
        if not h1 and L - pos < .25 * sp + .05: break
    return out
def gaps(a):
    """longest way without a hold, against the span allowed"""
    w = sorted(list(a.clamps) + ([0.] if a.ends[0] != "free" else []) + ([a.S[-1]] if a.ends[-1] != "free" else []) + list(a.__dict__.get("walls", {})))
    g = [y - x for x, y in zip(w, w[1:])]; e = ([2 * w[0]] if a.ends[0] == "free" else []) + ([2 * (a.S[-1] - w[-1])] if a.ends[-1] == "free" else []); return max(g + e + [0.]) - F.span(a.OD)
def prepare(path="services_RevGR.json"):
    L = F.load(path); J = F.links(L); O = C.Occ()
    for a in L:
        for e in (0, -1):
            p = a.P[e]; firm = abs(p[2]) >= 1.9 or p[0] <= -.5 or p[0] >= 26 or a.id.startswith("FC-") or a.id == "CD-SP-01"
            if not a.ends[e] and not firm: a.ends[e] = "free"
        a.F = dict(cands(a, O)); a.BP = {}; a.cand = list(a.F.items())
    return L, J
if __name__ == "__main__":
    way, outp = sys.argv[1:3]; t0 = time.time(); L, J = prepare(); random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 558); room = Room(); tot = {}; print("places", sum(len(a.F) for a in L), round(time.time() - t0), flush=True)
    for a in sorted(L, key=lambda a: -a.OD): a.clamps = spread(a, room); room.set(a, a.clamps)
    for g, j in sorted(P0.groups(L, J), key=lambda q: len(q[0])):
        main = max(g, key=lambda a: np.ptp(a.P[:, 0])); anc = None; fixed = any(main.ends[e] is False and abs(main.dirn(u_)[0]) > .9 for e, u_ in ((0, .01), (-1, main.S[-1] - .01)))
        if np.ptp(main.P[:, 0]) > 5 and way == "B" and not fixed: u = min(main.clamps, key=lambda u: abs(main.at(u)[0] - 13.05)); anc = {id(main): u}
        def score(R, E, sg): return sum(max(0, s[0] - .95 * SA) for s in R.values()) + sum(max(0, x - 1900) / 50 for x in E.values()) + 20 * sum(max(0, x - 4.7) for x in sg.values()) + 30 * sum(max(0, gaps(a)) for a in g)
        def run(): R, E, S = P0.heat(g, j, way, anc); W, sg = P0.weight(g, j, way, anc); return R, E, W, sg, score(R, E, sg)
        R, E, W, sg, best = run(); n = 0; t1 = time.time()
        while best > 0 and n < 900 and time.time() - t1 < 130:
            n += 1; bad = [a for a in g if R.get(a.id, (0,))[0] > .95 * SA or sg.get(a.id, 0) > 4.7 or any(k[0] == a.id and x > 1900 for k, x in E.items()) or gaps(a) > 0]; a = random.choice(bad); pool = [a, a] + [b for x in j for b in (x[0], x[2]) if a in (x[0], x[2]) and b is not a and b is not main]; b = random.choice(pool); old = list(b.clamps); m = random.random(); U = [u for u in b.F if u not in old and room.ok(b, u)]
            if m < .25 and old: b.clamps = sorted(set(old) - {random.choice(old)})
            elif m < .6 and U: b.clamps = sorted(set(old) | {random.choice(U)})
            elif old and U: q = random.choice(old); b.clamps = sorted((set(old) - {q}) | {random.choice(U)})
            if b.clamps == old or anc and id(b) in anc and anc[id(b)] not in b.clamps: b.clamps = old; continue
            r = run()
            if r[4] < best: R, E, W, sg, best = r; room.set(b, b.clamps)
            else: b.clamps = old
        tot[main.id] = dict(lines=len(g), supports=sum(len(a.clamps) for a in g), worst=max((round(s[0], 1), k) for k, s in R.items()), wall_N=max(((round(x), k[0]) for k, x in E.items()), default=None), weight=max((round(s[0], 1), k) for k, s in W.items()), sag=max((round(s, 1), k) for k, s in sg.items()), too_long={a.id: round(float(gaps(a)), 2) for a in g if gaps(a) > 0}, tries=n, left=round(float(best), 2), anchor=anc and round(float(main.at(anc[id(main)])[0]), 2)); print(main.id, {k: str(x).replace("np.float64", "") for k, x in tot[main.id].items()}, round(time.time() - t0), flush=True)
        json.dump(dict(way=way, clamps={a.id: [[u, a.F[u][0], a.F[u][1], [round(float(q), 3) for q in a.F[u][2]]] for u in a.clamps] for a in L}, no_candidates=[a.id for a in L if not a.F], summary=tot), open(outp, "w"), indent=1, default=float)
