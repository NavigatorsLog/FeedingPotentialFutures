"""E-558 A3: as place3.py, but every clamp is tried as the solids that will be drawn, against the finely sampled model with the doors in all positions, and a foot ends where something firm is really met.
python3 place4.py WAY OUT.json [SEED]   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, time, random, pickle, os, numpy as np
from scipy.spatial import cKDTree
import frame as F, fineq as Q, place as P0, place3 as P3, extras as X
SLOT = json.load(open("/home/claude/e502_walk/src/services.json"))["slots"]; GAP = .0065; RK = json.load(open("racks.json"))
def solids(name, own, p, d, r, out, g, **k): n = len(X.sol); X.clamp(name, own, p, d, r, out, g, **k); o = X.sol[n:]; del X.sol[n:]; return o
import judge558 as JD
def surf(ss, c=.008): return np.concatenate([JD.surf(s, c) for s in ss])
def clear(ss, own, to, P, n, K, gone=()):
    """smallest distance of the solids to anything but what they hold and stand on; P, n, K without the pipe itself"""
    for s in ss:   # the deck plate itself, 50 mm thick, sampled too coarsely to trust
        q = JD.surf(s, .008)
        if ((q[:, 1] > (.1405 if s["role"] == "clamp" or to != "deck" else .1455)) & (q[:, 1] < .2005) & (abs(q[:, 2]) < 1.205) & (q[:, 0] > .01)).any() and not any(a0 < q[:, 0].mean() < b0 and q[:, 2].mean() * sg > .86 for a0, b0, sg in SLOT): return -1.
    m = (K != to) & ~np.isin(n, gone) if to in ("shell", "deck", "wall", "plate", "tray") else ~np.isin(n, gone)
    if not m.any(): return 9.
    S = surf(ss, .010); lo, hi = S.min(0) - .03, S.max(0) + .03; m &= ((P > lo) & (P < hi)).all(1); return float(min(JD.sd(s, P[m]).min() for s in ss)) if m.any() else 9.
def cands(a, step=.05, reach=.40, hoops=True):
    bend = [0.] + [a.S[i] for i in range(1, len(a.P) - 1) if (a.P[i] - a.P[i - 1]) @ (a.P[i + 1] - a.P[i]) / np.linalg.norm(a.P[i] - a.P[i - 1]) / np.linalg.norm(a.P[i + 1] - a.P[i]) < .9] + [a.S[-1]]; o = []
    for u in np.arange(.05, a.S[-1] - .04, step):
        p = a.at(u); d = a.dirn(u)
        if np.ptp(a.P[:, 0]) > 1 and any(abs(p[0] - x) < .12 for x in F.WALLS) or min(abs(u - b) for b in bend) < max(.05, .6 * a.OD / 1000): continue
        if p[1] < -.45 or abs(p[2]) > 1.93: continue
        W = a.r + reach + .06; P, n = Q.near(p - W, p + W); k = Q.own_d(P, a) > a.r + .006; P, n = P[k], n[k]; K = Q.kind(P, n); best = None
        h = P3.hoop(a, u) if hoops else None
        if h:
            g, _, out = h; ss = solids("x", a.id, p, d, a.r, out, g, to="hoop"); z = math.copysign(.165, p[2]); R = next(R for x0, x1, R in P3.DUCT(p[2]) if x0 < p[0] < x1); c = np.array([p[0], 2.719, z]); e = np.array([0, 2.719 - 1.275, z]); e /= np.linalg.norm(e); ss += solids("xh", "A-SP", c, [1, 0, 0], R, e, 1.62 - math.hypot(2.719 - 1.275, z) - R, to="shell")
            if clear(ss, a, "shell", P, n, K, [Q.ID["SP:A-SP"]]) >= GAP: best = (g, "hoop", out)
        if best is None:
            rr = math.hypot(p[1] - 1.275, p[2]); rad = np.array([0, p[1] - 1.275, p[2]]) / max(rr, 1e-9); opt = []
            for out in (rad, np.array([0, 1., 0]), np.array([0, -1., 0]), np.array([0, 0, 1.]), np.array([0, 0, -1.]), np.array([1., 0, 0]), np.array([-1., 0, 0])):
                if abs(out @ d) > .3: continue
                out = out - (out @ d) * d; out /= np.linalg.norm(out); h = Q.ray(a, p, d, out, P, n, K, reach)
                if h and h[1] == "tray" and (a.OD > 13 or out[1] < .9): continue   # only the 12.7 mm lines, from below
                if h: opt.append((max(h[0], 0.), h[1], out))
            for g, to, out in sorted(opt, key=lambda q: q[0]):
                if clear(solids("x", a.id, p, d, a.r, out, g, to=to), a, to, P, n, K) >= GAP: best = (g, to, out); break
        if best and not (abs(p[2]) < .5 and .195 < p[1] < 2.3): o.append((round(float(u), 3), best))
    if a.id == "CO2-SP-01": o += [q for q in P3.cands(a, P3.C.Occ()) if q[1][1] in ("hull", "sleeve")]
    if a.id == "CW-SP-01R": u = next(u for u in np.arange(0, a.S[-1], .005) if a.at(u)[1] > 1.25 and abs(a.at(u)[2]) > 1.5); o.append((round(float(u), 3), (.0276, "pair", np.array([-1., 0, 0]))))   # the return hose is clipped to the clamp of its sister
    for r in RK:
        for k in ("fronts", "arms", "singles", "extra"):
            for b in r.get(k, []):
                if a.id in b["holds"]: u, g, d = b["holds"][a.id][:3]; [o.append((round(float(u) + w, 3), (g, "rack", np.array(d, float)))) for w in ((-.008, 0, .008) if a.id == "NS-G3-06" else (0,))]
    return sorted({u: f for u, f in o}.items())
class Room(P3.Room):
    def pts(s, a, u):
        f = a.F[u]
        if f[1] in ("sleeve", "hull"): return None
        ss = solids("x", a.id, a.at(u), a.dirn(u), a.r, f[2], f[0], **(dict(t=.003, w=.02, fw=.016, plate=False, to="RK") if f[1] == "rack" else dict(to=f[1]))); b = surf(ss, .012); return b, b.min(0) - .007, b.max(0) + .007
    def ok(s, a, u, skip=None):
        if u not in a.BP: a.BP[u] = s.pts(a, u)
        q = a.BP[u]
        if q is None: return True
        for (i, w), e in s.B.items():
            if i == a.id and (w == u or abs(w - u) > 1.) or e is None or {i, a.id} == {"CW-SP-01S", "CW-SP-01R"} and abs(a.at(u)[1] - 1.25) < .1: continue
            if (q[1] < e[2]).all() and (e[1] < q[2]).all() and cKDTree(e[0]).query(q[0])[0].min() < .009: return False
        for lo, hi, p in RBOX:
            if a.F[u][1] != "rack" and (q[1] < hi).all() and (lo < q[2]).all() and cKDTree(p).query(q[0])[0].min() < .009: return False
        return True
def set1(s, a, u):
    if u not in a.BP: a.BP[u] = s.pts(a, u)
    s.B[(a.id, u)] = a.BP[u]
Room.set1 = set1
RBOX = []; MUST = {}
def racks():
    n = len(X.sol); X.rack_solids(); o = X.sol[n:]; del X.sol[n:]
    for s in o: p = JD.surf(s, .01); RBOX.append((p.min(0) - .007, p.max(0) + .007, p))
def prepare(path="services_RevGR.json"):
    L = F.load(path); J = F.links(L); racks(); key = "cand4.pkl"; old = pickle.load(open(key, "rb")) if os.path.exists(key) else {}
    for a in L:
        for e in (0, -1):
            p = a.P[e]; firm = abs(p[2]) >= 1.9 or p[0] <= -.5 or p[0] >= 26 or a.id.startswith("FC-") or a.id == "CD-SP-01"
            if not a.ends[e] and not firm: a.ends[e] = "free"
        if a.id not in old: old[a.id] = cands(a, .02 if a.S[-1] < 4 or a.id in P3.FINE else .05, .50 if a.id in ("CW-SP-01R", "CW-SP-01S") else .40); pickle.dump(old, open(key, "wb"))
        a.F = dict(old[a.id]); a.BP = {}; a.cand = list(a.F.items())
    pickle.dump(old, open(key, "wb")); return L, J
def duct_lines():
    S = json.load(open("services_RevGR.json"))["sp"]; [F.v("metal_of").setdefault(k, "Ti-2") for k in ("SV-E", "A-SP", "A-BR")]; D = []; E = []
    for e in S:
        if e[1] == "duct" and e[2] in ("A-SP", "A-BR") or e[1] == "pipe" and e[2] == "SV-E":
            a = F.Line([e[0], "pipe", e[2], "x", e[4], e[5]]); a.OD = 2000 * a.r; a.ends = {0: True, -1: False}; a.BP = {}; (E if e[2] == "SV-E" else D).append(a)
    return D, E
def others(room, held, hx):
    """hoops for the ducts, clips for the cables; greedy, as few as the spans allow"""
    D, E = duct_lines(); key = "cand4x.pkl"; old = pickle.load(open(key, "rb")) if os.path.exists(key) else {}; out = {}
    for a in D + E:
        if a.id not in old: old[a.id] = cands(a, .05, .45, hoops=False); pickle.dump(old, open(key, "wb"))
        a.F = dict(old[a.id]); cab = a.part == "SV-E"; lim = 1.4 if cab else 1.5 if a.r > .1 else 2.5; main = a.r > .1 and len(a.P) == 2 and a.S[-1] > 1.2 and a.P[0, 0] >= 0; have = [x - a.P[0, 0] for x in hx["-" if a.P[0, 2] < 0 else "+"] if a.P[0, 0] < x < a.P[1, 0]] if main else []; C = sorted([u for u in a.F if room.ok(a, u) and not any(abs(u - h) < .05 for h in have)] + have); pos = 0.; us = []
        if not cab and a.S[-1] < .9: continue
        while a.S[-1] - pos > (.6 if main else lim) or not us and not cab:
            c = [u for u in C if pos + .1 < u <= pos + lim]
            if not c: print("  no place", a.id, round(pos, 2), a.at(pos).round(2).tolist(), flush=True); pos += .5; continue
            pick = [u for u in c if u in have]; u = max(pick) if pick else c[-1] if a.S[-1] - pos > 2 * lim else min(c, key=lambda q: abs(q - (pos + a.S[-1]) / 2)) if a.S[-1] - pos <= 1.9 * lim and not main else c[-1]
            pos = u; us.append(u)
            if u not in have: room.set1(a, u)
            if us.count(u) > 1: break
        out[a.id] = [[u, a.F[u][0], a.F[u][1], [round(float(q), 3) for q in a.F[u][2]]] for u in us if u not in have]; held[a.id] = us
    return out
if __name__ == "__main__":
    way, outp = sys.argv[1:3]; t0 = time.time(); L, J = prepare(); random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 558); by = {a.id: a for a in L}; room = Room(); tot = {}
    sis, ret = by["CW-SP-01S"], by["CW-SP-01R"]; um = min((u for u in sis.F if 1. < sis.at(u)[1] < 1.42), key=lambda u: abs(sis.at(u)[1] - 1.25)); y = sis.at(um)[1]; old = next(u for u, f in ret.F.items() if f[1] == "pair"); f = ret.F.pop(old); up = min(np.arange(0, ret.S[-1], .002), key=lambda u: abs(ret.at(u)[1] - y) + (abs(ret.at(u)[2]) < 1.5)); ret.F[round(float(up), 3)] = f; MUST.update({sis.id: um, ret.id: round(float(up), 3)})
    print("places", sum(len(a.F) for a in L), round(time.time() - t0), flush=True); WM = P3.gaps
    for a in sorted(L, key=lambda a: (-a.OD, a.id)):
        a.clamps = P3.spread(a, room)
        if a.id in MUST: a.clamps = sorted(set(a.clamps) | {MUST[a.id]})
        room.set(a, a.clamps)
    for g, j in sorted(P0.groups(L, J), key=lambda q: len(q[0])):
        main = max(g, key=lambda a: np.ptp(a.P[:, 0])); anc = None; fixed = any(main.ends[e] is False and abs(main.dirn(u_)[0]) > .9 for e, u_ in ((0, .01), (-1, main.S[-1] - .01)))
        if np.ptp(main.P[:, 0]) > 5 and way == "B" and not fixed: u = min((u for u in main.clamps if main.F[u][1] != "tray"), key=lambda u: abs(main.at(u)[0] - 13.05)); anc = {id(main): u}
        def score(R, E, sg): return sum(max(0, s[0] - .95 * P0.SA) for s in R.values()) + sum(max(0, x - 1900) / 50 for x in E.values()) + 20 * sum(max(0, x - 4.7) for x in sg.values()) + 30 * sum(max(0, P3.gaps(a) - .001) for a in g)
        def run(): R, E, S = P0.heat(g, j, way, anc); W, sg = P0.weight(g, j, way, anc); return R, E, W, sg, score(R, E, sg)
        start = {a.id: list(a.clamps) for a in g}; top = None
        for turn in range(5):
            if turn:
                for a in g: a.clamps = list(start[a.id]); room.set(a, a.clamps)
            R, E, W, sg, best = run(); n = 0; t1 = time.time()
            while best > 0 and n < 900 and time.time() - t1 < 100:
                n += 1; bad = [a for a in g if R.get(a.id, (0,))[0] > .95 * P0.SA or sg.get(a.id, 0) > 4.7 or any(k[0] == a.id and x > 1900 for k, x in E.items()) or P3.gaps(a) > .001]; a = random.choice(bad); pool = [a, a] + [b for x in j for b in (x[0], x[2]) if a in (x[0], x[2]) and b is not a and b is not main]; b = random.choice(pool); old = list(b.clamps); m = random.random(); U = [u for u in b.F if u not in old and room.ok(b, u)]; w_ = [0.] + old + [b.S[-1]]; big = max(zip(w_[1:], w_), key=lambda q: q[0] - q[1]); M = [u for u in U if big[1] + .25 * (big[0] - big[1]) < u < big[0] - .25 * (big[0] - big[1])]
                if P3.gaps(b) > .001 and M and m < .5: b.clamps = sorted(set(old) | {random.choice(M)})
                elif m < .25 and old: b.clamps = sorted(set(old) - {random.choice(old)})
                elif m < .6 and U: b.clamps = sorted(set(old) | {random.choice(U)})
                elif old and U: q = random.choice(old); b.clamps = sorted((set(old) - {q}) | {random.choice(U)})
                if b.clamps == old or anc and id(b) in anc and anc[id(b)] not in b.clamps or b.id in MUST and MUST[b.id] not in b.clamps: b.clamps = old; continue
                r = run()
                if r[4] < best: R, E, W, sg, best = r; room.set(b, b.clamps)
                else: b.clamps = old
            if top is None or best < top[0]: top = (best, {a.id: list(a.clamps) for a in g})
            if best <= 0: break
        for a in g: a.clamps = top[1][a.id]; room.set(a, a.clamps)
        R, E, W, sg, best = run()
        tot[main.id] = dict(lines=len(g), supports=sum(len(a.clamps) for a in g), worst=max((round(s[0], 1), k) for k, s in R.items()), wall_N=max(((round(x), k[0]) for k, x in E.items()), default=None), weight=max((round(s[0], 1), k) for k, s in W.items()), sag=max((round(s, 1), k) for k, s in sg.items()), too_long={a.id: round(float(P3.gaps(a)), 3) for a in g if P3.gaps(a) > .001}, tries=n, left=round(float(best), 2), anchor=anc and round(float(main.at(anc[id(main)])[0]), 2)); print(main.id, str(list(tot[main.id].values())).replace("np.float64", ""), round(time.time() - t0), flush=True)
    held = {}; hx = {"-": [], "+": []}
    for a in L:
        for u in a.clamps:
            if a.F[u][1] == "hoop": p = a.at(u); hx["-" if p[2] < 0 else "+"].append(float(p[0]))
    more = others(room, held, hx)
    json.dump(dict(way=way, clamps={a.id: [[u, a.F[u][0], a.F[u][1], [round(float(q), 3) for q in a.F[u][2]]] for u in a.clamps] for a in L}, more=more, more_held=held, summary=tot), open(outp, "w"), indent=1, default=float); print("done", round(time.time() - t0))
