"""E-550: the same count on the released page (Rev GO) and on the new one. python3 control_E550.py DUMP OUT.json     AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, os; sys.path.insert(0, "/home/claude/e544w"); os.chdir("/home/claude/e544w")
import numpy as np
from lib544 import load
D = sys.argv[1]; J = json.load(open(f"{D}/SP.json"))["lines"]; C = json.load(open(f"{D}/C1.json"))["lines"]; t = load(D, "SP")["FC-SP"]; 
P = t.reshape(-1, 3); xs = []; 
for q in t[(np.ptp(t[..., 0], axis=1) > .6)]: xs.append((round(float(q[:, 0].mean() * 0 + (q[:, 0].min() + q[:, 0].max()) / 2), 2), 1 if q[:, 2].mean() > 0 else -1))
box = sorted(set(xs)); n = [sum(1 for x, s in box if 8.7 * i < x < 8.7 * (i + 1)) for i in range(3)]
E = [np.array(l["pts"])[[0, -1]] for l in J if l["pipe"] and l["part"].startswith("SV-")]; near = lambda x, s: sum(1 for e in E for p in e if abs(p[0] - x) < .36 and abs(p[1] - 2.245) < .17 and 0 < s * p[2] and abs(abs(p[2]) - 1.0) < .16)
R = dict(coolers_by_piece=n, coolers=len(box), pipe_ends_at_each=[near(*b) for b in box])
X = {"SAN-C1": [.36, .96, -.4, .6], "DW-C1": [.36, .97, .65, 1.25], "HWS-C1": [.36, .97, 1.3, 1.8], "CO-C1": [2.82, 3.44, 2.22, 2.88], "HW-C1": [2.93, 3.44, 1.87, 2.08], "PL-C1": [2.8, 3.44, .35, .79]}
G = {m: {"water": 0, "drain": 0} for m in X}
for l in C:
    if not l["pipe"] or l["part"] not in ("SV-W", "WW-C1"): continue
    for p in np.array(l["pts"])[[0, -1]]:
        for m, (a, b, c, d) in X.items():
            if a - .01 <= p[0] <= b + .01 and c - .01 <= p[2] <= d + .01 and p[1] > -.02: G[m]["drain" if l["part"] == "WW-C1" else "water"] += 1
R["galley"] = G; json.dump(R, open(sys.argv[2], "w"), indent=1); print(R)
