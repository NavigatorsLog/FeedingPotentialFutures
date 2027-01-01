"""E-558: the judged layout as a short list for the 3D model (mm; directions in thousandths). AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np
Y = json.load(open(sys.argv[1])); M = json.load(open(sys.argv[2])); R = []; B = []; r = lambda v, k=1e3: [int(round(float(x) * k)) for x in v]; t = lambda v: [round(float(x) * 1e3, 1) for x in v]
ROLE = {"foot": 0, "plate": 1, "strap": 0, "lug": 0, "bar": 2, "post": 2, "arm": 2, "upright": 2, "damper": 3, "cock": 4, "lever": 5}
for s in Y["solids"] + M:
    if s["kind"] == "ring": R.append([t(s["c"]), r(s["d"]), round(1e3 * s["r1"], 1), round(1e3 * s["w"]), 1 if s["role"] == "bellows" else 0])
    else: a = np.array(s["ax"], float); B.append([t(s["c"]), t(s["h"]), 0 if np.allclose(np.abs(a), np.eye(3)) else r(a.ravel()), ROLE[s["role"]]])
json.dump(dict(rings=R, boxes=B), open(sys.argv[3], "w"), separators=(",", ":")); print(len(R), len(B))
