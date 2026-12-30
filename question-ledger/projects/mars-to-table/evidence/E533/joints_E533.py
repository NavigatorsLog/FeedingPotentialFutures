"""E-533: where each clamp sits on the plant food pipes, for the 3D model. One at each pipe's branch and one for each 2.5 m, moved to the nearest place with room for a hand (G7). AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, numpy as np
sys.path.insert(0, '/home/claude/e533w'); import room_E533 as RM
from routes_E527 import routes
D = {}; n_all = 0; moved = []; none = 0
for r in ("G1", "G2", "G3", "G4"):
    RM.BX[r] = RM.boxes(r); L = [dict(p) for p in routes(r) if p["kind"] != "drip"]
    for i, p in enumerate(L):
        if p["kind"] == "gutter": continue
        pts = [np.array(q, float) for q in p["pts"]]; seg = [np.linalg.norm(b - a) for a, b in zip(pts, pts[1:])]; tot = sum(seg); k = math.ceil(tot / 2.5); want = [min(.12, tot / 2)] + [tot * j / k for j in range(1, k)]
        G = RM.spots(r, i, L); ok = []; at = 0; g = iter(G); q = list(G); c = 0
        for (a, b), s in zip(zip(pts, pts[1:]), seg):          # spots() walks the same pieces in the same order
            if s < .10: at += s; continue
            m = len(np.arange(.05, s - .04, .05)); ok += [(at + x[0], a + (b - a) / s * x[0], (b - a) / s) for x in q[c:c + m] if x[2]]; c += m; at += s
        used = []
        for w in want:
            if not ok: none += 1; continue
            free = [o for o in ok if all(abs(o[0] - u) > .15 for u in used)] or ok; o = min(free, key=lambda o: abs(o[0] - w)); used.append(o[0]); moved.append(abs(o[0] - w)); key = (p["line"], round(p["od"] / 2, 1), tuple(int(round(1000 * v)) for v in o[1]), tuple(round(float(v), 3) for v in o[2]), int(p["what"] in ("suction", "last stretch to the tank"))); D.setdefault(key, set()).add(r[1]); n_all += 1
J = [[k[0], k[1], list(k[2]), list(k[3]), k[4], "".join(sorted(v))] for k, v in sorted(D.items())]
json.dump(J, open(sys.argv[1], "w"), separators=(",", ":")); print("joints", n_all, "different places", len(J), "no room", none, "moved most, m", round(max(moved), 2), "mean", round(sum(moved) / len(moved), 2), {r: sum(r in j[5] for j in J) for r in "1234"})
