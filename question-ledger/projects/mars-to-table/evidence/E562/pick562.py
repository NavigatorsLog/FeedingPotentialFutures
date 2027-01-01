"""E-562: chooses among the places of cand562.py so that spans, heat, cold, weight and the push on every hold pass. It proposes; judge562.py and frame562.py decide.
python3 pick562.py ROOM OUT.json [REFUSED.json] [SEED]   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, pickle, random, sys, time, numpy as np
import lines562 as LN, place562 as P, frame562 as FR, firm562 as FM
v = LN.v; SA = FR.SA; DT = 91.; RED = .75
class Ln: pass
def corners(a):
    """(param, unit vector before, after) of every bend of more than 20 degrees"""
    Q = FR.rdp(a.P, .03); S = []; o = []
    for q in Q: k = np.linalg.norm(a.P - q, axis=1).argmin(); S.append(a.S[k])
    for i in range(1, len(Q) - 1):
        x, y = Q[i] - Q[i - 1], Q[i + 1] - Q[i]; x, y = x / np.linalg.norm(x), y / np.linalg.norm(y)
        if x @ y < .94: o.append((float(S[i]), x, y))
    return o
class Pick:
    def __init__(s, g, refuse, seed):
        D = pickle.load(open(f"cand_{g}.pkl", "rb")); s.g, s.F, s.D = g, D["F"], D["lines"]; s.rails = D["rails"]; s.A = {a.name: a for a in LN.room(g)}; s.rnd = random.Random(seed); s.sel = {}; s.C = {}; s.box = {}
        for n, r in s.D.items():
            a = s.A[n]; a.sp, a.ends = r["span"], ['hose' if LN.hose(a, e) else q for e, q in zip((0, -1), r["ends"])]; bad = refuse.get(n, []); s.C[n] = [c for c in r["C"] if not any(abs(c[0] - b) < .006 for b in bad)]; a.cor = corners(a)
            for i, c in enumerate(s.C[n]): b = [P.aabb(x) for x in c[2]]; s.box[(n, i)] = (np.min([q[0] for q in b], 0) - .006, np.max([q[1] for q in b], 0) + .006)
        s.surf = {}
    def sf(s, k):
        if k not in s.surf: s.surf[k] = [P.surf(x, .010) for x in s.C[k[0]][k[1]][2]]
        return s.surf[k]
    def hit(s, k, others):
        lo, hi = s.box[k]
        for q in others:
            if q == k: continue
            a, b = s.box[q]
            if (lo < b).all() and (a < hi).all():
                for x in s.C[k[0]][k[1]][2]:
                    if min(float(P.sd(x, z).min()) for z in s.sf(q)) < .0062: return q
                for x in s.C[q[0]][q[1]][2]:
                    if min(float(P.sd(x, z).min()) for z in s.sf(k)) < .0062: return q
        return None
    def lims(s, a):
        f = lambda e: a.sp if e == "machine" else a.sp / 2; return f(a.ends[0]), f(a.ends[1])
    def free(s, a):
        A, B = a.ends; return a.len <= (a.sp if A == B == "machine" else .75 * a.sp if "machine" in (A, B) and None not in (A, B) else a.sp / 2 if A is not None or B is not None else 0) + .004
    def lim(s, a, x, y): return a.sp * (RED if any(x < c[0] < y for c in a.cor) else 1.)
    def need(s, a, d): return math.sqrt(3 * v("metal")[a.metal]["E_GPa"] * 1e9 * a.od / 1000 * max(d, 0) / (.75 * SA * 1e6))
    def grow(s, a): return abs(v("frame")["alpha"] - v("metal")[a.metal]["alpha"]) * DT
    def soft(s, a, u):
        """a hold close behind a bend stands in the way of the run before it: extra cost"""
        o = 0.; Q = [0.] + [c[0] for c in a.cor] + [a.len]
        for i, (w, x, y) in enumerate(a.cor):
            before, after = w - Q[i], Q[i + 2] - w
            if u > w and u < Q[i + 2]: n = s.need(a, .6 * before * s.grow(a)); o += max(0, 1 - (u - w) / n) * 4 if n > .03 else 0
            if u < w and u > Q[i]: n = s.need(a, .6 * after * s.grow(a)); o += max(0, 1 - (w - u) / n) * 4 if n > .03 else 0
        for e, p0, t in ((0, a.P[0], u), (1, a.P[-1], a.len - u)):   # a stiff joint moves with the network
            if not a.drain and a.ends[e] not in (None, "machine") and a.fix is not None:
                d = p0 - a.fix; dr = a.dirn(.02 if e == 0 else a.len - .02); d = np.linalg.norm(d - (d @ dr) * dr); n = s.need(a, d * s.grow(a)); o += max(0, 1 - t / n) * 6 if n > .03 and t < 1.5 * n else 0
        return o
    def dp(s, n, others):
        a = s.A[n]
        if s.free(a): return []
        C = s.C[n]; ok = [i for i in range(len(C)) if s.hit((n, i), others) is None]
        if not ok: return []
        e0, e1 = s.lims(a); over = lambda x, l: 0 if x <= l + 1e-6 else 60 * (x - l) + 20; f = {}; bk = {}
        for m, i in enumerate(ok):
            c = C[i][1] + s.soft(a, C[i][0]); f[i] = c + over(C[i][0], e0 * (RED if any(q[0] < C[i][0] for q in a.cor) else 1)); bk[i] = None
            for j in ok[:m]:
                gap = C[i][0] - C[j][0]
                if gap < .06 or gap < .5 and s.hit((n, i), [(n, j)]): continue
                w = f[j] + c + over(gap, s.lim(a, C[j][0], C[i][0]))
                if w < f[i] - 1e-9: f[i], bk[i] = w, j
        i = min(ok, key=lambda i: f[i] + over(a.len - C[i][0], e1 * (RED if any(q[0] > C[i][0] for q in a.cor) else 1))); o = []
        while i is not None: o.append(i); i = bk[i]
        return o[::-1]
    def lack(s, n, sel):
        a = s.A[n]
        if not sel: return 0. if s.free(a) else a.len
        us = sorted(s.C[n][i][0] for i in sel); e0, e1 = s.lims(a); g = [us[0] - e0 * (RED if any(q[0] < us[0] for q in a.cor) else 1), a.len - us[-1] - e1 * (RED if any(q[0] > us[-1] for q in a.cor) else 1)] + [y - x - s.lim(a, x, y) for x, y in zip(us, us[1:])]; return max(0., max(g) - .0095)
    def model(s):
        """frame lines once; only the clamps change afterwards"""
        s.fl = {}
        for n, a in s.A.items():
            if a.kind in ("air", "feeder"): continue
            x = FR.line(a, dict(holds=[], ends=a.ends), step=.35); W = [min(max(float(x.near(a.at(c[0]))[1]), .012), float(x.S[-1]) - .012) for c in s.C[n]]; s.fl[n] = FR.pieces(x)
            for y in s.fl[n]: hi = y.w0 + y.S[-1]; y.map = [w - y.w0 if y.w0 + .011 < w < hi - .011 else None for w in W]
        s.grip = {}; L = [y for q in s.fl.values() for y in q]; s.J = FR.joints(L); s.G = FR.P0.groups(L, s.J)
        for g, j in s.G:
            fx = [x.src.P[e] for x in g for e in (0, -1) if x.ends[e] is False]; big = max(g, key=lambda x: x.src.od * x.src.len ** .2)
            for x in g: x.src.fix = np.mean(fx, 0) if fx else big.src.at(big.src.len / 2)
    def score(s, g, j):
        for x in g: x.clamps = sorted({x.map[i] for i in s.sel.get(x.src.name, []) if x.map[i] is not None})
        lack = sum(s.lack(n, s.sel.get(n, [])) for n in {x.src.name for x in g})
        if not any(x.clamps for x in g) and not any(x.ends[e] is False for x in g for e in (0, -1)): return 99 + lack, {}, {}, {}
        k = id(g[0]); w = FR.grips(g); gr = s.grip.get(k); gr = gr if gr and gr[1] in gr[0].clamps else (w[0] if w else None); s.grip[k] = gr; ST, SG, PU, _ = FR.sums(g, j, False, gr); t = 10 * sum(max(0, q[0] / (.93 * SA) - 1) for q in ST.values()) + sum(max(0, q[0] / 470 - 1) for q in PU.values()) + 10 * sum(max(0, q / 4.7 - 1) for q in SG.values()) + 30 * lack; return t, ST, SG, PU
    def run(s, out, cap):
        t0 = time.time(); s.model(); air = [n for n, a in s.A.items() if a.kind in ("air", "feeder")]
        for n in air: s.A[n].fix = None
        for n in sorted(s.D, key=lambda n: (-s.A[n].od, n)): s.sel[n] = s.dp(n, [(m, i) for m, q in s.sel.items() for i in q])
        for n in s.D:   # where a line lacks, let the others give way
            if s.lack(n, s.sel[n]) > .001:
                o = s.dp(n, []); hit = {q[0] for i in o for q in [s.hit((n, i), [(m, k) for m, w in s.sel.items() if m != n for k in w])] if q}; s.sel[n] = o
                for m in hit: s.sel[m] = s.dp(m, [(q, i) for q, w in s.sel.items() if q != m for i in w])
        print(s.g, "first choice", sum(map(len, s.sel.values())), "lack", [(n, round(s.lack(n, s.sel[n]), 2)) for n in s.D if s.lack(n, s.sel[n]) > .001], round(time.time() - t0), flush=True)
        for g, j in sorted(s.G, key=lambda q: len(q[0])):
            b, ST, SG, PU = s.score(g, j); t1 = time.time(); b0 = b; names = sorted({x.src.name for x in g}); n = 0; big = len(g) > 20
            def regrip(b, ST, SG, PU):
                for w in FR.grips(g)[:14]:
                    o = s.grip[id(g[0])]
                    if b <= 0: break
                    s.grip[id(g[0])] = w; r = s.score(g, j)
                    if r[0] < b - 1e-9: b, ST, SG, PU = r
                    else: s.grip[id(g[0])] = o
                return b, ST, SG, PU
            b, ST, SG, PU = regrip(b, ST, SG, PU)
            while b > 0 and time.time() - t1 < (cap * 4 if big else cap):
                n += 1; w = [x for x in names if any(ST.get(y.id, (0,))[0] > .93 * SA or SG.get(y.id, 0) > 4.7 or any(k[0] == y.id and q[0] > 470 for k, q in PU.items()) or not y.clamps and not s.free(s.A[x]) and y.S[-1] > .5 for y in s.fl[x]) or s.lack(x, s.sel[x]) > 0]
                if not w: break
                x = s.rnd.choice(w); near = [x, x] + [q.src.name for z in j for q in (z[0], z[2]) if any(y is z[0] or y is z[2] for y in s.fl[x]) and q.src.name != x]; x = s.rnd.choice(near)
                if not s.C[x]: continue
                if n % 60 == 0: b, ST, SG, PU = regrip(b, ST, SG, PU)
                if b <= 0: break
                old = list(s.sel[x]); oth = [(m, i) for m, q in s.sel.items() if m != x for i in q]; new = list(old); r = s.rnd.random(); k = s.rnd.randrange(len(s.C[x]))
                if r < .25 and len(new) > 1: new.remove(s.rnd.choice(new))
                elif r < .5: new.append(k)
                elif new:
                    q = s.rnd.choice(new); new.remove(q); z = sorted(range(len(s.C[x])), key=lambda i: abs(s.C[x][i][0] - s.C[x][q][0]))[1:14]; new.append(s.rnd.choice(z) if z and r < .85 else k)
                new = sorted(set(new), key=lambda i: s.C[x][i][0])
                if new == old or s.lack(x, new) > s.lack(x, old) + .02 or any(s.hit((x, i), oth + [(x, q) for q in new if q != i]) for i in new if i not in old) or any(s.C[x][b_][0] - s.C[x][a_][0] < .06 for a_, b_ in zip(new, new[1:])): continue
                s.sel[x] = new; r = s.score(g, j)
                if r[0] < b - 1e-9: b, ST, SG, PU = r
                else: s.sel[x] = old
            if b <= 0:   # leave out what is not needed
                for x in names:
                    for i in list(s.sel[x]):
                        if len(s.sel[x]) < 2: break
                        old = list(s.sel[x]); new = [q for q in old if q != i]
                        if s.lack(x, new) > 0: continue
                        s.sel[x] = new; r = s.score(g, j)
                        if r[0] > 0: s.sel[x] = old
                        else: b, ST, SG, PU = r
                b, ST, SG, PU = s.score(g, j)
            gr = s.grip.get(id(g[0]))
            if gr: a = gr[0].src; s.gripu = getattr(s, 'gripu', {}); p = gr[0].at(gr[1]); s.gripu[a.name] = min((s.C[a.name][i][0] for i in s.sel[a.name]), key=lambda u: np.linalg.norm(a.at(u) - p))
            if b > 0:
                print("      over:", [(k, round(q[0]), q[1]) for k, q in sorted(ST.items(), key=lambda z: -z[1][0]) if q[0] > .93 * SA][:14], [(k, q) for k, q in PU.items() if q[0] > 470][:6], [(k, round(q, 1)) for k, q in SG.items() if q > 4.7][:6], [(n_, round(s.lack(n_, s.sel[n_]), 3), [round(s.C[n_][i][0], 2) for i in s.sel[n_]]) for n_ in names if s.lack(n_, s.sel[n_]) > 0][:4])
            if b0 > 0: print("   ", names[0], f"and {len(names) - 1} more", "score", round(b0, 2), "->", round(b, 2), "tries", n, "stress", round(max([q[0] for q in ST.values()] + [0])), "push", round(max([q[0] for q in PU.values()] + [0])), "sag", round(max(list(SG.values()) + [0]), 1), round(time.time() - t0), flush=True)
        res = []
        for n, a in s.A.items():
            H = [s.C[n][i] for i in s.sel[n]]; res.append(dict(line=n, od=a.od, r=a.true_r, len=round(a.len, 3), span=a.sp, ends=a.ends, grip=s.gripu.get(n), holds=[dict(u=c[0], how=c[5], arm=round(c[4], 4), on="shell" if c[3] == -1 else s.F[c[3]][0], box=None if c[3] == -1 else [s.F[c[3]][1].round(4).tolist(), s.F[c[3]][2].round(4).tolist()], solids=[{k: (q.round(5).tolist() if isinstance(q, np.ndarray) else q) for k, q in x.items()} for x in c[2]]) for c in H]))
        json.dump(dict(room=s.g, rails=[{k: (q.tolist() if isinstance(q, np.ndarray) else q) for k, q in x.items()} for x in s.rails], lines=res), open(out, "w")); print(s.g, "holds", sum(len(r["holds"]) for r in res), "seconds", round(time.time() - t0))
if __name__ == "__main__":
    ref = json.load(open(sys.argv[3])).get(sys.argv[1], {}) if len(sys.argv) > 3 and sys.argv[3] != "-" else {}; Pick(sys.argv[1], ref, int(sys.argv[4]) if len(sys.argv) > 4 else 562).run(sys.argv[2], 25)
