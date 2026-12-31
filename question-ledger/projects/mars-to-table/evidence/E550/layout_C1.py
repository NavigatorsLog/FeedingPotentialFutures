"""E-550: galley supply and drains, in the commons' own frame. python3 layout_C1.py OUT.json     AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, math, numpy as np
from scipy.spatial import cKDTree as KT
Z = np.load("/home/claude/e550w/occ_c1.npz"); P, N = Z["P"], Z["N"]; S = .066; D = .0254; Rw = .00635; T = {}
def sl(p, y):   # give a way along the floor its fall, S metres a metre, starting at height y
    o = [[p[0][0], y, p[0][1]]]
    for a, b in zip(p, p[1:]): y -= S * math.dist(a, b); o.append([b[0], round(y, 4), b[1]])
    return o
Y0, YB = -.10, -.225   # under the deck, and under the floor beams
def down(p, x, z): return p + [[x, YB, z]]
b1 = sl([(.60, 1.62), (1.16, 1.62)], Y0); b1b = sl([(1.16, 1.62), (1.16, 1.0)], YB); b2 = sl([(.90, .10), (1.16, .10)], Y0); b2b = sl([(1.16, .10), (1.16, 1.0), (1.50, 1.0)], YB)
T["WW-C1-02"] = [[.90, .06, .10]] + b2 + b2b + [[1.50, -.575, 1.0]]      # produce sink, and the way to the funnel for this side
T["WW-C1-04"] = [[.60, .06, 1.62]] + b1 + b1b + [[1.16, b2b[1][1], 1.0]]            # hand-wash sink
T["WW-C1-03"] = [[.90, .06, .95]] + sl([(.90, .95), (1.16, .95)], Y0) + [[1.16, round(YB - S * .85, 4), .95]]   # dishwasher
a1 = sl([(3.27, 2.72), (1.75, 2.72)], Y0); a1b = sl([(1.75, 2.72), (1.75, .93), (1.62, .93)], YB); T["WW-C1-05"] = [[3.27, .90, 2.72]] + a1 + a1b + [[1.62, -.575, .93]]                 # oven, and the way to the funnel for that side
a2 = sl([(3.27, .66), (1.75, .66), (1.75, .93)], Y0); T["WW-C1-06"] = [[3.27, .88, .66]] + a2 + [[1.75, a1b[1][1], .93]]   # peeler
W = {"W-C1-02": [[.42, -.25, -.20], [.42, -.25, 2.10], [.42, -.19, 2.10], [3.30, -.19, 2.10], [3.30, .82, 2.10], [3.41, .82, 2.10]], "W-C1-03": [[.42, -.25, .90], [.42, .06, .90]], "W-C1-04": [[.42, -.25, 1.62], [.42, .06, 1.62]], "W-C1-05": [[3.41, .82, .57], [3.41, .82, 2.60]], "W-C1-06": [[3.41, .82, 2.60], [3.41, .92, 2.60]], "W-C1-07": [[3.41, .82, 1.97], [3.41, .92, 1.97]], "W-C1-08": [[3.41, .82, .57], [3.41, .92, .57]]}
if __name__ == "__main__":
    line = lambda p: np.concatenate([np.array(a) + np.linspace(0, 1, max(2, int(math.dist(a, b) / .01) + 1))[:, None] * (np.array(b) - np.array(a)) for a, b in zip(p, p[1:])]); K = KT(P)
    for k, p, R in [(k, p, D) for k, p in T.items()] + [(k, p, Rw) for k, p in W.items()]:
        q = line(p); d, i = K.query(q); s = d - R; bad = {}
        for j in np.where(s < .010)[0]: bad.setdefault(N[i[j]], []).append((round(float(s[j]), 3), q[j].round(2).tolist()))
        print(k, "falls" if all(b[1] <= a[1] + 1e-9 for a, b in zip(p, p[1:])) or k.startswith("W-") else "RISES", round(sum(math.dist(a, b) for a, b in zip(p, p[1:])), 2), "m", {n: (min(v)[0], v[0][1], v[-1][1], len(v)) for n, v in bad.items()})
    json.dump(dict(drains=T, supply=W, slope=S), open(sys.argv[1], "w"), indent=1)
