"""E-553: corridor coolers of the maker's size, their pipes, drains and air openings. Proposes; the judge decides. python3 layout_SP.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, math, numpy as np
from scipy.spatial import cKDTree as KT
FL = .195; OUT = sys.argv[1]; D = json.load(open("/home/claude/e553w/coolers_A3.json"))["coolers"]; RES = json.load(open("/home/claude/e553w/result_A3.json")); C = json.load(open("/home/claude/e553w/inputs_E553.json"))["coolers"]["v"]; Wz = lambda h, r=1.585: math.sqrt(r * r - (h - 1.08) ** 2)
kgm = {}; [kgm.update(j["kg_min"]) for w in ("Moon 0.8", "Mars 0.8") for j in RES[w]["G2"].values()]; kgs = {i: max(RES[w]["G2"][f"{D[i]['loop']}{D[i]['piece']}"]["kg_min"][i] for w in RES if "." in w) / 60 for i in D}
P = np.load("/home/claude/e550w/occ.npy"); rl = (P[:, 1] > 1.045) & (P[:, 1] < 1.135) & (abs(P[:, 2]) > 1.52); K0 = P; T, LV, M = [], [], []; bad = []
RAIL = [[-1, 16.55, 17.30], [1, 21.85, 22.25]]   # as in E-550: the rail ends before the pipes
P = P[~(rl & np.any([(np.sign(P[:, 2]) == s) & (P[:, 0] > a) & (P[:, 0] < b) for s, a, b in RAIL], 0))]
def box(c, s, n=.02): g = [np.linspace(-h / 2, h / 2, max(2, int(h / n) + 1)) for h in s]; q = np.stack(np.meshgrid(*g, indexing="ij"), -1).reshape(-1, 3); return q[(abs(abs(q) - np.array(s) / 2) < 1e-6).any(1)] + c
size = lambda e: [C[e["type"]][5], .22, .43] if e["hung"] == "lying" else [C[e["type"]][5], .43, .22]
for i, e in D.items(): c = [e["x"], e["y"], e["side"] * e["z"]]; T.append(dict(id=f"FC-SP-{i}", shape="box", c=c, s=size(e), joins=[], joins_old=["FC-SP"], space="SP", loop=e["loop"], piece=e["piece"], group=e["group"], hung=e["hung"], type=e["type"])); M.append((f"FC-SP-{i}", box(np.array(c), size(e))))
K = KT(P)
def line(p, c=.01): p = np.array(p, float); return np.concatenate([a + np.linspace(0, 1, max(2, int(np.linalg.norm(b - a) / c) + 1))[:, None] * (b - a) for a, b in zip(p, p[1:])])
RF, RD = .01635, .00635
def free(p, R, skip=(), head=.10, tail=0.):
    q = line(p); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); q = q[(L > head) & (L < L[-1] - tail + 1e-9)]; d = K.query(q)[0].min() - R
    for id, m in M:
        if id not in skip: d = min(d, KT(m).query(q)[0].min() - R - (0 if id.startswith("FC") else RD if id.startswith("CD") else RF))
    return min(d, 1.62 - np.hypot(q[:, 1] - 1.275, q[:, 2]).max() - R)
def put(id, p, R, **k): T.append(dict(id=id, shape="round", pts=[[round(float(c), 4) for c in q] for q in p], d=.0127, foam=(.01 if R == RF else 0), kind="pipe", liquid=True, joins=[], joins_old=[], space="SP", **k)); M.append((id, line(p)))
MAIN = {"H": ((-.205, .4), (-.205, -.4)), "E": ((-.19, .56), (-.19, -.56))}; CD = (-.25, -.28); SK = {"H": "CW-SP", "E": "CW-EM"}
XA, XB = 1.90, 22.2
put("CD-SP-01", [[XB, *CD], [2.15, *CD], [2.05, -.07, -.28], [1.95, -.07, -.72], [1.90, -.005, -.78], [1.90, -.005, -.818]], RD, liquid_kind="drain", through_plate=True); G = {}; [G.setdefault(e["group"], []).append(i) for i, e in D.items()]
for g, ids in sorted(G.items()):
    e0 = D[ids[0]]; l, s = e0["loop"], e0["side"]; stand = e0["hung"] == "standing"; hh = (1.62, 1.55, 1.46) if stand else (1.80, 1.73, 1.64); n = f"{g:02d}"; kg = sum(kgs[i] for i in ids); lim = (0.3, 22.7) if l == "H" else (5.1, 25.9); x0 = min(D[i]["x"] - size(D[i])[0] / 2 for i in ids); x1 = max(D[i]["x"] + size(D[i])[0] / 2 for i in ids)
    def riser(k, x):
        y, z = MAIN[l][k] if k < 2 else CD; yo = -.07 if l == "H" else -.075; zt = 1.17 if k < 2 else 1.215
        return [[x, y, z], [x, yo, z], [x, yo, s * .78], [x, .015, s * .86], [x, .175, s * 1.085], [x, .235, s * 1.165]] + [[x, FL + h, s * Wz(h)] for h in (.3, .6, .9, 1.2, 1.42)] + ([[x, FL + 1.5, s * Wz(1.5)]] if hh[k] > 1.52 else []) + [[x, FL + hh[k], s * Wz(hh[k])], [x, FL + hh[k], s * zt]]
    skip = [f"FC-SP-{i}" for i in ids]; X = np.arange(max(lim[0], x0 - 1.7), min(lim[1], x1 + 1.7), .02); F = {}
    door = lambda x: any(sg == s and abs(x - u + .87) < .235 for u, sg in ((4.35, 1), (4.35, -1), (13.05, 1), (13.05, -1), (21.75, -1)))
    for k in (0, 1, 2):
        for x in X: F[k, round(float(x), 2)] = -1 if door(x) else free(riser(k, float(x)), RF if k < 2 else RD, skip if False else (), head=.10 if k < 2 else .06)
    best = None
    for (k, a), d in F.items():
        if k or d < .010: continue
        for b in np.arange(a - .5, a + .501, .02):
            d2 = F.get((1, round(float(b), 2)), -1)
            if abs(b - a) < .06 or d2 < .010: continue
            w = max(0, x0 - min(a, b)) + max(0, max(a, b) - x1); c = w * 2 + abs(b - a) * .3 + (.5 if min(d, d2) < .015 else 0)
            if best is None or c < best[0]: best = (c, float(a), round(float(b), 2), d, d2)
    if best is None: bad.append((g, "S or R", max(d for (k, _), d in F.items() if k == 0), max(d for (k, _), d in F.items() if k == 1))); continue
    _, a, b, da, db = best; dr = [(abs(x - (a + b) / 2) + (.5 if d < .015 else 0), x, d) for (k, x), d in F.items() if k == 2 and d >= .010 and min(abs(x - a), abs(x - b)) > .055 and XA + .3 < x < XB]
    if not dr: print("group", g, "S", a, b, "drain gaps", [(x, round(float(d), 3)) for (k, x), d in F.items() if k == 2 and d > .002][:40]); bad.append((g, "drain", max(d for (k, _), d in F.items() if k == 2))); continue
    _, c, dc = min(dr); K3 = {}
    end = {}
    for i in ids: q = D[i]; L = size(q)[0]; end[i] = (q["x"] - L / 2 + .06, q["x"] + L / 2 - .06, q["x"] - L / 2 + .16)
    for k, (nm, x) in enumerate((("S", a), ("R", b), ("D", c))):
        R = RF if k < 2 else RD; zt = 1.17 if k < 2 else 1.215; y = FL + hh[k]; xs = [end[i][k] for i in ids]; base = f"{SK[l]}-{n}{nm}" if k < 2 else f"CD-SP-{g + 10}"; kw = dict(group=g, loop=l, kg_s=round(kg, 4)) if k < 2 else dict(group=g, loop="D")
        put(base, riser(k, x), R, main=k, **kw); put(base + "h", [[min([x] + xs), y, s * zt], [max([x] + xs), y, s * zt]], R, **kw)
        for i in ids:
            q = D[i]; xc = end[i][k]; zb = s * (q["z"] + size(q)[2] / 2); yb = q["y"] - size(q)[1] / 2; kk = dict(kw); kk.update(cooler=i); 
            if k < 2: kk["kg_s"] = round(kgs[i], 4)
            if stand: p = [[xc, y, s * zt], [xc, yb - .002, s * zt]] if abs(zt - abs(zb)) < .02 and False else [[xc, y, s * zt], [xc, yb - .045, s * zt], [xc, yb - .045, s * (q["z"] + .06)], [xc, yb, s * (q["z"] + .06)]]
            else: p = [[xc, y, s * zt], [xc, q["y"] - (.02 if k < 2 else .08), s * zt], [xc, q["y"] - (.02 if k < 2 else .08), zb]]
            if k == 1: p = [p[0], [xc, y, s * (zt - .06)], [p[1][0], p[1][1], s * (zt - .06)]] + [q_ for q_ in p[2:]]   # amendment A5: sideways first, past the cold pipe above it
            put(f"FC-SP-{i}{nm}", p, R, **kk)
        if k < 2: zz = s * (Wz(1.3) - .012); T.append(dict(id=f"HV-{n}{nm}", shape="box", c=[x, FL + 1.30, zz], s=[.045, .06, .045], joins=[], joins_old=[], space="SP", kind="valve", group=g)); LV.append(dict(id=f"HV-{n}{nm}", p=[x, FL + 1.30, s * (Wz(1.3) - .06)], stand=[x, s * .95], floor=FL))
    print("group", g, l, ids, "there", round(a, 2), "back", b, "drain", c, "gaps", *[round(float(q), 3) for q in (da, db, dc)], "kg/min", round(kg * 60, 2))
# air openings under the two ducts: one of each in every piece, 0.25 x 0.10 m, free of lamps and nozzles
for pc, (a, b) in {1: (.6, 8.1), 2: (9.3, 16.8), 3: (18.0, 25.5)}.items():
    for nm, z in (("AO", -.165), ("AI", .165)):
        best = None
        for x in np.arange(a, b, .05):
            c = np.array([x, 2.555 if pc == 1 else 2.574, z]); q = box(c, (.25, .03, .10)); q = q[q[:, 1] < c[1] + .001]; d = K.query(q)[0].min(); d = min([d] + [KT(m).query(q)[0].min() for _, m in M]); want = a + 1.2 if nm == "AO" else b - 1.2; w = abs(x - want) + (0 if d > .03 else 9)
            if best is None or w < best[0]: best = (w, x, d)
        T.append(dict(id=f"{nm}-SP-{pc}", shape="box", c=[round(float(best[1]), 2), 2.555 if pc == 1 else 2.574, z], s=[.25, .03, .10], joins=[], joins_old=["A-SP"], space="SP", kind="grille", piece=pc)); print(nm, pc, round(float(best[1]), 2), round(float(best[2]), 3))
fam = lambda t: t.get("group")
for t in T:
    if fam(t): t["joins"] = [q["id"] for q in T if q is not t and fam(q) == fam(t)]
    if t["id"].startswith("CD-SP") and t["id"] != "CD-SP-01": t["joins"] = t["joins"] + ["CD-SP-01"]
next(t for t in T if t["id"] == "CD-SP-01")["joins"] = [t["id"] for t in T if t["id"].startswith("CD-SP-") and t["id"] != "CD-SP-01"]; next(t for t in T if t["id"] == "CD-SP-01")["joins_old"] = ["WW-SP", "WW-SP-01", "SV-WW", "SV-W"]
cd_ = next(t for t in T if t["id"] == "CD-SP-01"); cd_["pts"][0][0] = max(t["pts"][0][0] for t in T if t["id"].startswith("CD-SP-") and t["id"] != "CD-SP-01" and not t["id"].endswith("h"))   # amendment A5: no dead end
json.dump(dict(things=T, levers=LV, rail_gaps=RAIL), open(OUT, "w"), indent=1); L = lambda f: round(sum(math.dist(a, b) for t in T if t["shape"] == "round" and f(t) for a, b in zip(t["pts"], t["pts"][1:])), 1); print(len(T), "things; no place for", bad, "| cooler pipe m", L(lambda t: t["foam"] > 0), "drain m", L(lambda t: t["foam"] == 0))
