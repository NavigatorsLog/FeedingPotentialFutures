"""E-508: does the Moon still need its soil deck? Usage: python3 run_E508.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, math
import model_E507 as M
from model_E507 import *
s = open("post_E507.py", encoding="utf-8").read(); exec(s[s.index("def slip("):s.index("def day14(")])
ROOMS = ("G1", "G2", "G3", "G4"); PAINT = (.85, .85, .85); K = dict(loop=2.); U0 = Q["U0"]; mli = Q["U_mli"]
def parts(kind, r, soil=True):
    b = J["bare"]["pess"]; f = 1 - b; L = J["soil_m"]["pess"]; k, rc = J["moon"]["soil_k"]["pess"], J["moon"]["soil_rc"]["pess"]; S, P = Q["zones"](Q["W"][r]); bed = math.degrees(math.asin(3. / R0)); lo = (TH - bed) / (90 - bed); up, dn = [(b * (1 - BELOW), U0, 0, 0, 0)], [(b * BELOW, U0, 0, 0, 0)]
    for x in S:
        top, isbed = x in Q["TOP"], x == "bed"
        U = (U0 + Q["post"](2 * P[x], 5, .15, .66) if kind == "P" else mli(P[x], .5) if soil else U0) if top else (mli(P[x], .5) if kind == "A0" else U0 + Q["post"](P[x], 5, .15, .66)) if isbed else U0
        z = (k, rc, L) if soil else (0, 0, 0)
        for q, w in ((up, 1. if top else 0. if isbed else 1 - lo), (dn, 0. if top else 1. if isbed else lo)):
            if w: q.append((f * S[x] * w, U) + z)
    return up, dn
def h(p, r, cold=False, **kw):
    keep = M.Soil; M.Soil = Cold if cold else keep
    try: return min(float(hold("moon", *p, r, PAINT, **dict(kw, Rl=x))["h5"]) for x in ((0., .5) if "strong" not in kw else (0.,)))   # E-507 A1: the shorter of an ordinary and an insulating liner
    finally: M.Soil = keep
out = {"options": {}}
for n, kind, w in (("A0 bags on the blanket", "A0", None), ("A bags on the blanket, posts under the room", "A", None), ("P deck", "P", None), ("A0 with full panels", "A0", 4047.), ("A with full panels", "A", 4047.)):
    R = {}
    for r in ROOMS:
        kw = dict(K, **({"water": w} if w else {})); p, p0 = parts(kind, r), parts(kind, r, False); heat = A * 180 * sum(q[0] * q[1] for q in p0[0] + p0[1]) / 1000
        R[r] = dict(settled=h(p, r, **kw), day14=h(p, r, True, **kw), slipped=h(slip(p, .1), r, **kw), start_heat_kW=round(heat, 2), before_soil=h(p0, r, **kw))
    m = min(min(v["settled"], v["day14"]) for v in R.values()); rest = all(v["slipped"] >= 6.12 and v["start_heat_kW"] <= 25.9 and v["before_soil"] >= 6.12 for v in R.values()); out["options"][n] = dict(rooms=R, least_h=m, passes_100=bool(m >= 100 and rest), replaces_deck=bool(m >= 110 and rest)); print(n, m, out["options"][n]["passes_100"], out["options"][n]["replaces_deck"], R["G2"])
c = h(parts("A0", "G1"), "G1", strong=1000., metal=False); e = json.load(open(EV + "/E500/results_E500.json"))["options"]["A0 bags on the blanket, no pads"]["rooms"]["G1"]["settled_h"]; p = out["options"]["P deck"]["rooms"]["G2"]
out["controls"] = dict(A0_old_way=[round(c, 1), e], ok=bool(abs(c / e - 1) <= .01), P_repeats=[p["settled"], p["day14"]], P_ok=bool(abs(p["settled"] - 155.4) <= .1 and abs(p["day14"] - 150.0) <= .1)); out["controls"]["all_pass"] = out["controls"]["ok"] and out["controls"]["P_ok"]; print(out["controls"]); json.dump(out, open(sys.argv[1], "w"), indent=1)
