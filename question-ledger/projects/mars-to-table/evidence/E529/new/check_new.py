"""E-529 A2: E-527's rules again on the new tube sizes. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
from routes_E527 import *
import clash_E527, pump_E527
FILM, LEAST, LEV0 = dict(G1=182, G2=181, G3=208, G4=193), dict(G1=134, G2=121, G3=228, G4=256), dict(G1=265, G2=225, G3=228, G4=265); o = dict(rooms={}, tubes={})
for r in ("G1", "G2", "G3", "G4"):
    P, P1, D1 = judge(r); bad, n = clash_E527.check(r); fr, H = pump_E527.head(r); f, d = pump_E527.back(r); fz = FILM[r] + d + f; fast = max(P1, key=lambda a: a[1])
    o["rooms"][r] = dict(fastest=fast, P1=fast[1] <= 1.2, fullest=max(D1, key=lambda a: a[1]), D1=max(v for _, v in D1) <= 1, joined=not clash_E527.joined(r), clashes=len(bad), tray_air_mm=round(1000 * clash_E527.lifted(r)), friction_kPa=round(fr, 1), pump_kW={k: v[1] for k, v in H.items()}, P2=max(v[1] for v in H.values()) <= 2.14, feed_L=f, drain_L=d, stop_L=FILM[r] + d + 40, freeze_L=fz, level_L=min(LEV0[r], 736 - fz), full_L=min(LEV0[r], 736 - fz) + fz, V1=LEAST[r] + fz <= 736)
    for p in P:
        if p["kind"] in ("gutter", "drip"): continue
        o["tubes"][p["od"]] = o["tubes"].get(p["od"], 0) + sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:]))
o["tubes"] = [[k, round(v, 1)] for k, v in sorted(o["tubes"].items())]
o["table"] = [dict(what=k[0], line=k[1], tube=k[2], od=T[k[2]][0], bore=T[k[2]][1], n=v[0], m=round(v[1], 1)) for k, v in (lambda D: [D.setdefault((p["what"], p["line"], p["tube"]), [0, 0]).__setitem__(slice(None), [D[(p["what"], p["line"], p["tube"])][0] + 1, D[(p["what"], p["line"], p["tube"])][1] + sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:]))]) for p in routes("G2")] and D)({}).items()]
o["worst"] = {t["what"]: round(max(max((q["q"] for q in routes(r) if q["what"] == t["what"]), default=0) for r in ("G1", "G2", "G3", "G4")), 2) for t in o["table"]}
o["all"] = all(all(x[k] for k in ("P1", "D1", "joined", "P2", "V1")) and x["clashes"] == 0 for x in o["rooms"].values()); print(json.dumps(o))
