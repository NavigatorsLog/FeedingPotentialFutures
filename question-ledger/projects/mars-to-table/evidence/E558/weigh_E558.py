"""E-558: weight of all clamps, racks, hoops, lugs and bellows, and how stiff the long feet are. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, numpy as np, frame as F
from collections import Counter, defaultdict
Y = json.load(open("layout_D32.json")); J = json.load(open("judged_D32.json"))["report"]; L = {a.id: a for a in F.load("services_RevGR.json")}; AL = 2700; W = defaultdict(float); n = Counter(); ck = sorted((float(k), v) for k, v in F.v("clamp_kg").items())
pick = lambda od, t: next((m for d, m in t if od <= d + .05), t[-1][1])
for s in Y["solids"]:
    r, o = s["role"], s.get("own")
    if r == "clamp":
        if o in L: W["pipe clamps"] += pick(L[o].OD, ck); n["pipe clamps"] += 1
        elif o and o.startswith("E-"): W["cable clips"] += .09; n["cable clips"] += 1
        else: k = 2 * math.pi * s["r0"] * .03 * .002 * AL + .05; W["duct hoops"] += k; n["duct hoops"] += 1   # a 30 x 2 mm band, 50 g of screws
    elif r in ("foot", "plate", "strap", "lug"):
        h = 2 * np.array(s["h"]); v = np.prod(h); v = (4 * .025 * .002 * max(h)) if r == "foot" and max(h) > .05 else v   # a foot longer than 5 cm is a 30 x 20 tube with 2 mm wall
        W["feet, plates, straps and lugs"] += v * AL; n["feet, plates, straps and lugs"] += 1
    elif r in ("bar", "post", "arm", "upright"):
        h = sorted(2 * np.array(s["h"])); A = (h[0] * h[1] if h[0] < .012 else h[0] * h[1] - (h[0] - .004) * (h[1] - .004)); W["racks"] += A * h[2] * AL; n["racks"] += 1
B = sorted((float(k), v) for k, v in F.v("bellows_kg").items()); cross = []
for k in J["slide at the walls mm"]: i, x = k.split(" at "); od = L[i].OD; m = pick(od, B) if od < 90 else B[-1][1]; W["bellows"] += m; n["bellows"] += 1; cross.append((i, float(x), od, J["slide at the walls mm"][k]))
tot = sum(W.values()); foot = []
for k, v in Y["clamps"].items():
    a = L[k]; o, t = a.OD / 1e3, a.t / 1e3; w = 9.81 * (math.pi * (o - t) * t * a.m["rho"] + math.pi / 4 * (o - 2 * t) ** 2 * 1000) * F.span(a.OD)
    for u, g, kind, out in v:
        if g > .1 and kind not in ("rack",): side = math.sqrt(max(0, 1 - out[1] ** 2)); I = (30 * 20 ** 3 - 26 * 16 ** 3) / 12 * 1e-12; foot.append((round(w * side * g ** 3 / (3 * 70e9 * I) * 1000, 2), k, round(g, 3), kind))
foot.sort(reverse=True); r = dict(_about="E-558 weights, kg", kg={k: round(v, 1) for k, v in W.items()}, number=n, total_kg=round(tot, 1), bellows=cross, longest_stroke_mm=max(c[3] for c in cross), worst_bending_of_a_foot_mm=foot[:3], clamps=len(Y["who"]))
json.dump(r, open("weights_E558.json", "w"), indent=1); print({k: v for k, v in r.items() if k != "bellows"})
