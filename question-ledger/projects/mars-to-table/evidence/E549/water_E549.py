"""E-549: does water get from each set of bottles to every nozzle, inside the base, and with what pressure? Reads the pipes of the finished 3D page.
python3 water_E549.py DUMP_DIR OUT.json [cut=ID] [branch_od=MM]     AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, heapq, numpy as np
sys.path.insert(0, "/home/claude/e544w"); from lib544 import VES
I = json.load(open("/home/claude/e549w/inputs_E549.json")); v = lambda k: I[k]["v"]; TOL = v("meet_mm") / 1000; AX = I["corridor"]["axis_y"]
def w(r, p):
    if r not in VES: return [list(map(float, q)) for q in p]
    X, Z = VES[r]; s = 1 if Z > 0 else -1; return [[X + s * q[0], q[1], Z + s * q[2]] for q in p]
PB = json.load(open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E541/places_built.json"))["new"]
F = .195
def nozzles():
    N = [(r, "low" if q[1] < 0 else "aisle" if q[1] < 3 else "upper", w(r, [q])[0]) for r in ("G1", "G2", "G3", "G4") for q in PB]
    C = [("commons", (x, 4.435, z)) for x in (-1.66, 1.66) for z in (-5.8, -1.93, 1.93, 5.8)] + [("repair", (-1.66, 2.255, -5.25)), ("mushroom", (-1.66, 2.315, 3.2)), ("lookout", (0, 2.170, 9.6))] + [("hood", (2.915, 1.95, z)) for z in HOOD] + [("cellar", (0, -.224, -6.205 + 3.1025 * (i + .5))) for i in range(4)]
    N += [("C1", k, w("C1", [q])[0]) for k, q in C]
    N += [("SP", "piece %d" % (i + 1), [x, F + 2.342 - .045, .10]) for i, l in enumerate(((1.45, 4.35, 7.55), (10.15, 13.05, 15.95), (18.85, 21.75, 24.95))) for x in l]
    return N
HOOD = json.load(open("/home/claude/e549w/hood.json"))
def runs(dump):
    o = []
    for r in ("SP", "G1", "G2", "G3", "G4", "C1"):
        for l in json.load(open(f"{dump}/{r}.json"))["lines"]:
            if not l["pipe"] or not (l["part"].startswith("WM") or l["part"] == "TK-WM" and l["mat"] == "red"): continue
            o.append(dict(space=r, part=l["part"], R=l["r"], p=np.array(w(r, l["pts"]), float), id=l.get("id")))
    return o
def on(p, a, b): ab = b - a; t = float(np.clip((p - a) @ ab / max(1e-12, ab @ ab), 0, 1)); return t, float(np.linalg.norm(p - a - t * ab))
def graph(L, N):
    """nodes: places along runs; edges: lengths of pipe of one size"""
    V = []; E = []; cuts = [[] for _ in L]
    for i, r in enumerate(L):
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(r["p"], axis=0), axis=1))]); r["s"] = s; cuts[i] += [(0., None), (float(s[-1]), None)]
    J = []
    for i, a in enumerate(L):
        for e in (0, -1):
            q = a["p"][e]
            for j, b in enumerate(L):
                if i == j: continue
                k = min(((on(q, b["p"][m], b["p"][m + 1]), m) for m in range(len(b["p"]) - 1)), key=lambda z: z[0][1])
                (t, d), m = k
                if d <= TOL: sb = float(b["s"][m] + t * (b["s"][m + 1] - b["s"][m])); J.append((i, float(a["s"][e]), j, sb)); cuts[j].append((sb, None))
    H = []
    for n, (r, k, q) in enumerate(N):
        q = np.array(q); best = min(((on(q, b["p"][m], b["p"][m + 1]), j, m) for j, b in enumerate(L) for m in range(len(b["p"]) - 1)), key=lambda z: z[0][1]); (t, d), j, m = best; b = L[j]; sb = float(b["s"][m] + t * (b["s"][m + 1] - b["s"][m])); H.append((j, sb, d)); cuts[j].append((sb, None))
    idx = {}
    def node(i, s):
        for (i2, s2), n in idx.items():
            if i2 == i and abs(s2 - s) < 1e-6: return n
        idx[(i, s)] = len(idx); return idx[(i, s)]
    for i, c in enumerate(cuts):
        c = sorted({round(s, 9) for s, _ in c}); g = [node(i, s) for s in c]
        for a, b, x, y in zip(g, g[1:], c, c[1:]): E.append([a, b, y - x, i])
    near = lambda i, s: min((n for (i2, s2), n in idx.items() if i2 == i), key=lambda n: abs(inv[n][1] - s))
    inv = {n: k for k, n in idx.items()}
    par = list(range(len(idx)))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for i, s, j, t in J: par[f(near(i, s))] = f(near(j, t))
    root = {}; ren = lambda n: root.setdefault(f(n), len(root)); E = [[ren(a), ren(b), l, i] for a, b, l, i in E]; Hn = [(ren(near(j, s)), d) for j, s, d in H]
    return len(root), E, Hn, {n: ren(n) for n in inv}, inv
def bore(R, over=None): k = "big" if R > .011 else "small"; od = I["pipes"][k]["od_mm"]; t = I["pipes"][k]["wall_mm"]; return (od - 2 * t) / 1000
def fric(Q, d): u = Q / 6e4 / (math.pi / 4 * d * d); Re = max(u * d / 1e-6, 1); f = 64 / Re if Re < 2300 else (-1.8 * math.log10((v("rough_mm") / 1e3 / d / 3.7) ** 1.11 + 6.9 / Re)) ** -2; return f / d * 500 * u * u / 1e5   # bar a metre, as E-541
def flow(n, E, D, src, open_, K, P0):
    """pressures in the net: Newton on the nodes; open_: {node: K}"""
    adj = [[] for _ in range(n)]
    for e, (a, b, l, i) in enumerate(E): adj[a].append(b); adj[b].append(a)
    seen = {src}; st = [src]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    ids = sorted(seen - {src}); ix = {q: k for k, q in enumerate(ids)}; p = np.full(n, P0 * .95); p[src] = P0; Es = [(a, b, l * v("fittings"), D[e]) for e, (a, b, l, i) in enumerate(E) if a in seen and a != b]
    QE = {}
    for it in range(400):   # linear theory: each pipe a conductance from its last flow
        A = np.zeros((len(ids), len(ids))); B = np.zeros(len(ids)); 
        for e, (a, b, l, d) in enumerate(Es):
            q = QE.get(e, 40.); g = q / max(fric(q, d) * max(l, 1e-6), 1e-9)
            for x, y in ((a, b), (b, a)):
                if x == src: continue
                A[ix[x], ix[x]] += g
                if y == src: B[ix[x]] += g * P0
                else: A[ix[x], ix[y]] -= g
        for q, ks in open_.items():
            if q in ix: g = ks / math.sqrt(max(p[q], 1.)); A[ix[q], ix[q]] += g
        s = np.linalg.solve(A + np.eye(len(ids)) * 1e-9, B); new = p.copy()
        for q, k in ix.items(): new[q] = s[k]
        dmax = np.abs(new - p).max(); p = new
        for e, (a, b, l, d) in enumerate(Es): q = QE.get(e, 40.); g = q / max(fric(q, d) * max(l, 1e-6), 1e-9); QE[e] = max(.02, .5 * q + .5 * abs(g * (p[a] - p[b])))
        if it > 20 and dmax < 1e-4: break
    return p, seen
def inside(P, r):
    y = P[:, 1] - AX; sp = (np.hypot(y, P[:, 2]) < I["corridor"]["liner_r"]) & (P[:, 0] > 0) & (P[:, 0] < 26.1); ok = sp.copy()
    for q, (x, s) in ((k, d) for k, d in I["doors"].items() if k != "src"):
        X, Z = VES[q]; zz = P[:, 2] * s; neck = (np.hypot(P[:, 0] - x, y) < I["corridor"]["plate_r"]) & (zz > .9) & (zz < 2.6); zl = (P[:, 2] - Z) * s; half = 6.8335 if q != "C1" else 6.335
        rr = np.where(abs(zl) < half, I["room"]["liner_r"], 3.66 * np.sqrt(np.maximum(0, 1 - ((abs(zl) - half) / 1.825) ** 2))); room = (np.hypot(P[:, 0] - X, y) < rr) & (zz > 1.9); ok |= neck | room
    lk = VES["C1"]; ok |= (np.hypot(P[:, 0] - lk[0], y) < 1.27) & (P[:, 2] < lk[1] - 6)   # the neck to the Lookout
    return ok
def fine(p, c=.02): return np.concatenate([a + np.linspace(0, 1, max(2, int(np.linalg.norm(b - a) / c) + 1))[:, None] * (b - a) for a, b in zip(p, p[1:])])
def shut(r, s):   # A1: by each door two check valves let water in from either header, never out into the other one. Water from the set in G1 (header 1, under the deck) cannot climb to header 2, and the other way round
    if r["space"] != "SP": return False
    e = r["p"][[0, -1]]; meet = min(math.hypot(q[1] - 1.295, abs(q[2]) - 1.572) for q in e) < .02; far = max(e, key=lambda q: abs(q[1] - 1.295))
    return bool(meet and (far[1] > 2 if s == "G1" else far[1] < .3))
def main(dump, cut=None, branch=None, sources=("G1", "G4")):
    one = {}
    for s in sources: one[s] = _main(dump, cut, branch, (s,))
    O, L = one[sources[0]]; O["sets"] = {s: one[s][0]["sets"][s] for s in sources}
    for k in ("rule 1 arrives", "rule 4 pressure"): O[k] = all(one[s][0][k] for s in sources)
    return O, L
def _main(dump, cut=None, branch=None, sources=("G1", "G4")):
    L = runs(dump); N = nozzles()
    if cut is not None: L.pop(cut)
    whole = [dict(r, s=[0, float(np.linalg.norm(np.diff(r["p"], axis=0), axis=1).sum())]) for r in L]; n_all = len(L); L = [r for r in L if not shut(r, sources[0])]
    n, E, H, ren, inv = graph(L, N); D = [bore(L[i]["R"]) for _, _, _, i in E]
    if branch: D = [((branch - 2 * .89) / 1000 if L[i]["space"] != "SP" and L[i]["part"] != "TK-WM" or L[i]["part"] == "WM-IN" else d) for (_, _, _, i), d in zip(E, D)]
    out = []; 
    for r in whole:
        q = fine(r["p"]); k = inside(q, r["space"])
        if not k.all(): out.append([r["space"], r["part"], int((~k).sum()) * 2, q[~k][0].round(2).tolist()])
    O = dict(runs=n_all, shut_by_check_valves=n_all - len(L), nozzles=len(N), drawn_far_from_pipe=[[N[i][0], N[i][1], round(d, 3)] for i, (_, d) in enumerate(H) if d > .07], outside_cm=out, sets={}); spaces = {}
    for i, (r, k, q) in enumerate(N): spaces.setdefault((r, k) if r in ("C1", "SP") else (r, "all"), []).append(i)
    for s in sources:
        m = [i for i, r in enumerate(L) if r["part"] == "TK-WM" and r["space"] == s]; src = ren[min((x for x, (i, t) in inv.items() if i == m[0]), key=lambda x: abs(inv[x][1]))] if m else None
        if src is None: O["sets"][s] = dict(reached=0, missed="no set"); continue
        p, seen = flow(n, E, D, src, {}, None, v("set_bar")); miss = [i for i in range(len(N)) if H[i][0] not in seen or H[i][1] > .07]; res = dict(reached=len(N) - len(miss), missed={}); [res["missed"].__setitem__(f"{N[i][0]} {N[i][1]}", res["missed"].get(f"{N[i][0]} {N[i][1]}", 0) + 1) for i in miss]
        if len(miss) < len(N):
            worst = {}
            for many in (v("open_few"), v("open_many")):
                for key, l in spaces.items():
                    l = [i for i in l if i not in miss]
                    if not l: continue
                    best = None
                    for a in l:   # the nozzles nearest to each nozzle, all of them for a small space
                        g = sorted(l, key=lambda b: np.linalg.norm(np.subtract(N[a][2], N[b][2])))[:many]; op = {}
                        for i in g: op[H[i][0]] = op.get(H[i][0], 0) + (v("K_cellar") if N[i][1] == "cellar" else v("K"))
                        p, _ = flow(n, E, D, src, op, None, v("set_bar")); q = min((float(p[H[i][0]]), i) for i in g); Q = sum(k * math.sqrt(max(p[x], 0)) for x, k in op.items())
                        if best is None or q[0] < best[0]: best = (q[0], N[q[1]][:2], round(Q, 1), len(g))
                    worst[f"{key[0]} {key[1]}, {best[3]} open"] = dict(bar=round(best[0], 2), at=list(best[1]), L_min=best[2])
            res["pressure"] = worst; res["least"] = min(worst.values(), key=lambda x: x["bar"])
        O["sets"][s] = res
    O["length_m"] = {k: round(sum(float(r["s"][-1]) for r in whole if (r["R"] > .011) == (k == "big")), 1) for k in ("big", "small")}
    O["rule 1 arrives"] = all(x["reached"] == len(N) for x in O["sets"].values()); O["rule 2 inside"] = not out; O["rule 4 pressure"] = O["rule 1 arrives"] and all(x.get("least", {"bar": 0})["bar"] >= v("nozzle_bar") for x in O["sets"].values()); return O, L
if __name__ == "__main__":
    a = dict(x.split("=") for x in sys.argv[3:]); O, L = main(sys.argv[1], int(a["cut"]) if "cut" in a else None, float(a["branch_od"]) if "branch_od" in a else None); json.dump(O, open(sys.argv[2], "w"), indent=1)
    print({k: O[k] for k in ("runs", "nozzles", "length_m", "rule 1 arrives", "rule 2 inside", "rule 4 pressure")}); print("outside", O["outside_cm"][:12]); [print(s, x["reached"], x["missed"], x.get("least")) for s, x in O["sets"].items()]
