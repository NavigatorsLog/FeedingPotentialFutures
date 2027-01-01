"""E-562 rule 9: what all holds of the four rooms weigh. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, numpy as np
from collections import defaultdict, Counter
import lines562 as LN
v = LN.v; AL = 2700; ck = sorted((float(k), w) for k, w in v("clamp_kg").items()); pick = lambda od: next((w for d, w in ck if od <= d + .6), ck[-1][1]); out = {}; W = defaultdict(float); N = Counter()
for p in sys.argv[2:]:
    Y = json.load(open(p)); w = defaultdict(float); n = Counter(); A = {a.name: a for a in LN.room(Y["room"])}
    for r in Y["lines"]:
        a = A[r["line"]]
        for h in r["holds"]:
            k = pick(a.od) if a.kind != "air" else 2 * math.pi * a.true_r * .03 * .002 * AL + .05; w["clamps with PTFE bush"] += k; n["clamps"] += 1; n["on " + h["on"]] += 1; n[h["how"]] += 1
            for x in h["solids"]:
                if x["kind"] != "box": continue
                s = sorted(2 * np.array(x["h"])); V = s[0] * s[1] * s[2] if s[0] < .012 else (s[0] * s[1] - (s[0] - .004) * (s[1] - .004)) * s[2]; w["arms, strips and plates"] += V * AL + (.02 if x["role"] == "arm" else 0)   # 20 g of screws at each end piece
    for x in Y["rails"]: s = sorted(2 * np.array(x["h"])); w["rails of their own"] += (s[0] * s[1] - (s[0] - .004) * (s[1] - .004)) * s[2] * AL
    g = len([1 for nm, r, role, rooms, mm in LN.ROUTES if role == "gutter" and Y["room"][1] in rooms]); w["gutter hooks"] += 2 * g * .05; n["gutter hooks"] = 2 * g
    h = sum(LN.hose(a, e) for a in A.values() for e in (0, -1)); w["hoses"] += sum(.4 + .012 * a.od for a in A.values() for e in (0, -1) if LN.hose(a, e)); n["hoses"] = h   # [CL] a braided hose of 0.15 to 0.25 m with two clamp ends
    d = sum(1 for a in A.values() if a.drain); w["slip sleeves"] += .08 * d; n["slip sleeves"] = d; out[Y["room"]] = dict(kg={k: round(q, 1) for k, q in w.items()}, total_kg=round(sum(w.values()), 1), count=dict(n)); [W.__setitem__(k, W[k] + q) for k, q in w.items()]; N.update(n)
out["four rooms"] = dict(kg={k: round(q, 1) for k, q in W.items()}, total_kg=round(sum(W.values()), 1), count=dict(N)); json.dump(out, open(sys.argv[1], "w"), indent=1, default=float); print(json.dumps(out["four rooms"], default=float)); [print(g, out[g]["total_kg"], out[g]["count"]["clamps"]) for g in out if g[0] == "G"]
