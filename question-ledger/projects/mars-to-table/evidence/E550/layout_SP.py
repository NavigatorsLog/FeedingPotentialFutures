"""E-550: corridor coolers and their pipes. Proposes; the judge decides. python3 layout_SP.py OUT.json     AI safety gate not yet passed; human review required (DR-25)."""
import sys, os, json, math; sys.path.insert(0, "/home/claude/e544w"); os.chdir("/home/claude/e544w")
import numpy as np
from scipy.spatial import cKDTree as KT
from lib544 import load, door, pts, vox, FL
R = .01635; Wz = lambda h, r=1.585: math.sqrt(r * r - (h - 1.08) ** 2); T = []; LV = []; OUT = sys.argv[1]
if not os.path.exists("/home/claude/e550w/occ.npy"):
    O = []
    for k, t in load("/tmp/dl_e549", "SP").items():
        if k.endswith("*") or k.startswith("HT") or k == "FC-SP": continue
        t = t[(t.max(1)[:, 0] > 0) & (t.min(1)[:, 0] < 26.1)]; q = vox(t, .012, .008); q = q[(q[:, 0] > 0) & (q[:, 0] < 26.1) & (np.hypot(q[:, 1] - 1.275, q[:, 2]) < 1.63)]
        if k.startswith("SHL-SP"): q = q[~((q[:, 1] > .125) & (q[:, 1] < .235) & (abs(q[:, 2]) > .98))]   # the deck's edge may be cut for a sleeve, as for the fire pipes
        O.append(q)
    for n in sorted(os.listdir("/home/claude/e549w/doors")):
        if n.endswith(".json"):
            for kk, t in door("/home/claude/e549w/doors", n[:-5]).items():
                t = t[(t.max(1)[:, 0] > 0) & (t.min(1)[:, 0] < 26.1) & (abs(t).min(1)[:, 2] < 1.65)]
                if not len(t): continue
                q = vox(t, .02, .015); q = q[(q[:, 0] > 0) & (q[:, 0] < 26.1) & (abs(q[:, 2]) < 1.65)]; O.append(q)
    np.save("/home/claude/e550w/occ.npy", np.concatenate(O))
P = np.load("/home/claude/e550w/occ.npy"); rl = (P[:, 1] > 1.045) & (P[:, 1] < 1.135) & (abs(P[:, 2]) > 1.52)   # the handrail ends before the pipes: a hand on the rail must not meet a pipe [CL]
P = P[~(rl & ((P[:, 2] < 0) & (P[:, 0] > 16.55) & (P[:, 0] < 17.3) | (P[:, 2] > 0) & (P[:, 0] > 21.85) & (P[:, 0] < 22.25)))]; K = KT(P); M = []   # M: what this layout has already placed
def line(p, c=.01): p = np.array(p, float); return np.concatenate([a + np.linspace(0, 1, max(2, int(np.linalg.norm(b - a) / c) + 1))[:, None] * (b - a) for a, b in zip(p, p[1:])])
def free(p, skip=()):   # least distance of the pipe's skin to everything; its ends may touch what they serve
    q = line(p); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); q = q[(L > .10)]; d = K.query(q)[0].min() - R
    for id, m in M:
        if id not in skip: d = min(d, KT(m).query(q)[0].min() - 2 * R)
    e = np.hypot(q[:, 1] - 1.275, q[:, 2]).max(); return min(d, 1.62 - e - R)
def put(id, p, **k): T.append(dict(id=id, shape="round", pts=[[round(float(c), 4) for c in q] for q in p], d=.0127, foam=.01, kind="pipe", liquid=True, joins=[], joins_old=[], space="SP", **k)); M.append((id, line(p)))
# coolers: x, side, loop, corridor piece. [CL]: the unit at 25.2 moves to 21.5, over the mains; five more on the emergency loop
CO = [(.78, 1, "H", 1), (1.61, 1, "H", 1), (2.44, 1, "H", 1), (6.45, -1, "H", 1), (7.4, -1, "H", 1), (9.8, -1, "H", 2), (11.0, -1, "H", 2), (15.2, -1, "H", 2), (18.45, -1, "H", 3), (19.65, -1, "H", 3), (21.5, 1, "H", 3), (8.0, 1, "E", 1), (8.21, -1, "E", 1), (10.0, 1, "E", 2), (18.3, 1, "E", 3), (19.1, 1, "E", 3)]
GR = {"H": [[0, 1, 2], [3, 4], [5, 6], [7], [8, 9], [10]], "E": [[11], [12], [13], [14, 15]]}; MAIN = {"H": ((-.205, .4), (-.205, -.4)), "E": ((-.19, .56), (-.19, -.56))}; kW = (.54, .37, .31)
for i, (x, s, l, c) in enumerate(CO): T.append(dict(id=f"FC-SP-{i + 1:02d}", shape="box", c=[x, FL + 2.05, s * (.99 if s > 0 else 1.0)], s=[.70, .30, .24], joins=[], joins_old=["FC-SP"], space="SP", loop=l, piece=c))
SKIN = {"H": ("CW-SP", "SV-CW"), "E": ("CW-EM", "SV-EM")}; bad = 0; g = 0
for l in "HE":
    for G in GR[l]:
        g += 1; s = CO[G[0]][1]; xs = [CO[i][0] for i in G]; x0, x1 = min(xs) - .30, max(xs) + .30; kg = sum(kW[CO[i][3] - 1] for i in G) * 1000 / (4180 if l == "H" else 3600) / 6
        lim = (0.3, 22.7) if l == "H" else (5.1, 25.9); best = None; hh = (1.80, 1.73)   # heights of the two lines along the wall under the coolers
        def riser(k, x, far):   # k 0 there, 1 back
            y, z = MAIN[l][k]; yo = -.07 if l == "H" else -.075; own = z * s > 0; a = [x, y, z]; up = [[x, yo, z]] if True else []
            p = [a] + up + [[x, yo, s * .78], [x, .175 - .16, s * .86], [x, .175, s * 1.085], [x, .235, s * 1.165]] + [[x, FL + h, s * Wz(h)] for h in (.3, .6, .9, 1.2, 1.5)] + [[x, FL + hh[k], s * Wz(hh[k])], [x, FL + hh[k], s * 1.17]]; return p
        X = [x for x in np.arange(max(lim[0], x0 - 1.7), min(lim[1], x1 + 1.7), .02)]; F = {}
        for k in (0, 1):
            for x in X: F[k, round(float(x), 2)] = -1 if any(sg == s and abs(x - u + .87) < .235 for u, sg in ((4.35, 1), (4.35, -1), (13.05, 1), (13.05, -1), (21.75, -1))) else free(riser(k, float(x), None))   # never in front of an air valve (E-518)
        for (k, a), d in F.items():
            if k or d < .010: continue
            for b in np.arange(a - .5, a + .501, .02):
                d2 = F.get((1, round(float(b), 2)), -1)
                if abs(b - a) < .06 or d2 < .010: continue
                w = max(0, x0 - min(a, b)) + max(0, max(a, b) - x1); c = w * 2 + abs(b - a) * .3 + (.5 if min(d, d2) < .015 else 0)
                if best is None or c < best[0]: best = (c, float(a), round(float(b), 2), round(d, 3), round(d2, 3))
        if best is None: print("group", g, l, G, "no place; best", [max((d for (k, a), d in F.items() if k == q), default=None) for q in (0, 1)]); bad += 1; continue
        _, a, b, da, db = best; n = f"{g:02d}"; ps = [riser(0, a, None), riser(1, b, None)]
        for k, (nm, x) in enumerate((("S", a), ("R", b))):
            put(f"CW-{'SP' if l == 'H' else 'EM'}-{n}{nm}", ps[k], group=g, loop=l, kg_s=round(kg, 4), main=k)
            e0, e1 = sorted((min([x] + [q - (.30 if k == 0 else -.24) for q in xs]), max([x] + [q - (.30 if k == 0 else -.24) for q in xs]))); put(f"CW-{'SP' if l == 'H' else 'EM'}-{n}{nm}h", [[e0, FL + hh[k], s * 1.17], [e1, FL + hh[k], s * 1.17]], group=g, loop=l, kg_s=round(kg, 4))
            for i in G: xc = CO[i][0] - (.30 if k == 0 else -.24); put(f"FC-SP-{i + 1:02d}{nm}", [[xc, FL + hh[k], s * 1.17], [xc, FL + 1.99, s * 1.17], [xc, FL + 1.99, s * 1.10]], group=g, loop=l, cooler=i + 1, kg_s=round(kW[CO[i][3] - 1] * 1000 / (4180 if l == "H" else 3600) / 6, 4))
            zz = s * (Wz(1.3) - .012); T.append(dict(id=f"HV-{n}{nm}", shape="box", c=[x, FL + 1.30, zz], s=[.045, .06, .045], joins=[], joins_old=[], space="SP", kind="valve", group=g)); LV.append(dict(id=f"HV-{n}{nm}", p=[x, FL + 1.30, s * (Wz(1.3) - .06)], stand=[x, s * .95], floor=FL))
        print("group", g, l, "coolers", [i + 1 for i in G], "there x", round(a, 2), "back x", b, "gaps", da, db, "kg/s", round(kg, 3)); 
        for q in T:
            if q.get("group") == g and q["shape"] == "round": d = free(q["pts"], skip=[t["id"] for t in T if t.get("group") == g]); 
            else: continue
            if d < .010 and not q["id"].startswith("FC-SP"): print("    tight", q["id"], round(float(d), 4))
ids = {t["id"]: t for t in T}
for t in T:   # what belongs together may touch
    if "group" in t: t["joins"] = [q["id"] for q in T if q is not t and (q.get("group") == t["group"])] + [f"FC-SP-{i + 1:02d}" for G in GR["H"] + GR["E"] for i in G if (GR["H"] + GR["E"]).index(G) + 1 == t["group"]]
json.dump(dict(things=T, levers=LV), open(OUT, "w"), indent=1); print(len(T), "things", "no place for", bad, "groups; pipe m", round(sum(math.dist(a, b) for t in T if t["shape"] == "round" for a, b in zip(t["pts"], t["pts"][1:])), 1))
