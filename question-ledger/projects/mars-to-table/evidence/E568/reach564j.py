"""E-568 (reach564.py with the rule of joinrule.py): E-564 rule 9: can a hand reach the valves at the foot of each riser and the end block of every lamp? The reach program of E-563 (A10) on the model as points, with the new pipes added. python3 reach564.py CLOUD_DIR OUT.json [ADD] G1 ...   AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, os, numpy as np
cd, out, add = sys.argv[1:4]; rooms = sys.argv[4:]; os.environ["CLOUDS"] = cd; A = sys.argv[:]; H = os.getcwd(); os.chdir("/home/claude/e563w"); sys.argv = ["x", "inputs_E563_A8.json", "o"]; exec(open("reach563_A10.py").read().split("def main")[0]); os.chdir(H); exec(open("/home/claude/e568w/joinrule.py").read()); CD = cd; res = {}; STD = dict(ST); HI = {"high step": V("high_step")}   # the top shelf: the high step, lifts down (DR-242)
def line(P, st=.02):
    o = []
    for a, b in zip(np.array(P[:-1], float), np.array(P[1:], float)): n = max(1, int(np.linalg.norm(b - a) / st)); o.append(a + np.outer(np.arange(n + 1) / n, b - a))
    return np.concatenate(o)
def kneel(T, t):
    """the same person on the knees (A5)"""
    R = {}; t = np.array(t, float); s = np.array([(u, y, w) for u in np.arange(.05, .46, .06) for y in (.06, .15, .25) for w in (-.12, 0, .12)])
    for k, b in B.items():
        low = .26 * b["stat"]; c = dict(b, stat=b["stat"] - low, sho=b["sho"] - low); r = b["arm"]; R[k] = None
        X = np.array([(x, z) for x in np.arange(t[0] - r, t[0] + r + .01, .05) for z in np.arange(t[2] - r, t[2] + r + .01, .05)]); X = X[np.sqrt((X[:, 0] - t[0]) ** 2 + (X[:, 1] - t[2]) ** 2 + (c["sho"] - t[1]) ** 2) <= r]
        if not len(X): continue
        X = X[body(T, X, 0., c)]
        for x in sorted(X.tolist(), key=lambda x: (x[0] - t[0]) ** 2 + (x[1] - t[2]) ** 2):
            if not arm(T, np.array([x[0], c["sho"], x[1]]), t): continue
            q = [np.c_[x[0] + s[:, 0] * dx + s[:, 2] * dz, s[:, 1], x[1] + s[:, 0] * dz - s[:, 2] * dx] for dx, dz in DIRS]; d = [i for i, p in enumerate(q) if (T.query(p, distance_upper_bound=.2)[0] >= CL).all()]
            if d: R[k] = dict(way="kneeling", h=0., at=[round(v, 2) for v in x], legs=list(DIRS[d[0]])); break
    return R
for g in rooms:
    P, N = cloud(g); JOIN(g); N2 = N; Y = json.load(open(f"lay_{g}.json")); res[g] = {}
    if add == "add": P = np.concatenate([P] + [line(t["P"]) for t in Y["tubes"] if max(p[1] for p in t["P"]) > -.05]); N2 = np.concatenate([N, np.full(len(P) - len(N), "new")]); N2 = N2[P[:, 1] > -.05]; P = P[P[:, 1] > -.05]
    for it in ([dict(id="PLANTED valve 0.9 m behind the last free spot",at=[2.95,.70,8.46])]+[i for i in Y["parts"]+Y["joints"] if "B riser right far rack feed valve" in i["id"]] if os.environ.get("PLANTV") else Y["parts"] + Y["joints"]):
        nm = it["id"]
        if "a" in it: t = (np.array(it["a"]) + it["b"]) / 2
        elif "c" in it: t = np.array(it["c"])
        else: t = np.array(it.get("at") or it["p"])
        if t[1] < -.05 or "lever" in nm or "vent" in nm: continue
        k = np.linalg.norm(P - t, axis=1) > .07; up = t[1] > 3; k &= ~((N2 == "TEL-Gn") & (P[:, 1] > 2.5) & (abs(abs(P[:, 0]) - 1.105) > .05)) if up else True; TT = cKDTree(P[k]); ST.clear(); ST.update(HI if up else STD); R = best(TT, t); Q = kneel(TT, t) if t[1] < 1. else {}; R = {b: R[b] or Q.get(b) for b in B}; res[g][nm] = dict(at=t.round(3).tolist(), **R)
    r = res[g]; print(g, len(r), "not reached by both:", [(n, v["at"], [b for b in B if not v[b]]) for n, v in r.items() if not all(v[b] for b in B)][:12], "ways", sorted({(v[b]["way"], v[b]["h"]) for v in r.values() for b in B if v[b]}), flush=True)
json.dump(res, open(out, "w"), indent=1)
