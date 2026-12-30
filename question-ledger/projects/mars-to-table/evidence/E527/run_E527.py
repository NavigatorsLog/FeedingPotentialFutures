"""E-527: everything into one result file. AI safety gate not yet passed; human review required (DR-25)."""
import json, subprocess
from routes_E527 import *; import clash_E527, pump_E527
R = dict(rooms={})
FILM = dict(G1=182, G2=181, G3=208, G4=193)                             # litres in the trays that drain back (E-490: 431 to 458 less its 250 of pipe)
for r in BASE:
    P, P1, D1 = judge(r); bad, n = clash_E527.check(r); fr, H = pump_E527.head(r); f, d = pump_E527.back(r); LOW = dict(G1=134, G2=121, G3=228, G4=256)[r]
    ord_ = FILM[r] + d + 40; fz = FILM[r] + d + f; top = 736
    R["rooms"][r] = dict(flow_L_s=Q490[r], fastest=max(P1, key=lambda a: a[1]), P1=max(v for _, v in P1) <= 1.2, fullest=max(D1, key=lambda a: a[1]), joined=not clash_E527.joined(r), D1=max(v for _, v in D1) <= 1 and not clash_E527.joined(r), clashes=len(bad), tray_air_mm=round(1000 * clash_E527.lifted(r)), D2=not bad, friction_kPa=round(fr, 1), pump=H, P2=max(v[1] for v in H.values()) <= 2.14, feed_L=f, drain_L=d, runs_back_L=ord_, runs_back_in_a_freeze_L=fz, highest_level_L=top - ord_, highest_level_for_a_freeze_L=top - fz, lowest_level_L=LOW)
# decoy: drains sized for Earth
def earth(p): return bis(lambda x: half(x, .02, 9.80665) >= p["q"], .002, 1.)
R["decoy_earth_drains"] = {r: round(max(p["q"] / half(earth(p), .02, 1.62) for p in routes(r) if p["kind"] == "collector"), 2) for r in BASE}
R["rails"] = json.loads(subprocess.run(["python3", "rails_E527.py"], capture_output=True, text=True).stdout); R["rails_control"] = json.loads(subprocess.run(["python3", "rails_E527.py", "src_control"], capture_output=True, text=True).stdout)
P = routes("G2"); ln = lambda p: sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:])); T_ = {}
for p in P: k = (p["what"], p["line"], p["tube"], p["od"], p["bore"]); v = T_.setdefault(k, [0, 0, 0]); v[0] += 1; v[1] += ln(p); v[2] = max(v[2], max(max(q["q"] for q in routes(r) if q["what"] == p["what"] and q["tube"] == p["tube"]) for r in BASE) if v[0] == 1 else 0)
R["table"] = [dict(what=k[0], line=k[1], tube=k[2], od=k[3], bore=k[4], n=v[0], m=round(v[1], 1), worst_L_s=round(v[2], 2)) for k, v in T_.items()]
kg = sum((ln(p) * math.pi / 4 * (p["od"] ** 2 - p["bore"] ** 2) * 1e-6 * 2700) if p["kind"] != "gutter" else ln(p) * .15 * .001 * 2700 for p in P); R["metal_kg_a_room"] = round(kg)
json.dump(R, open("results_E527.json", "w"), indent=1); print(json.dumps({k: v for k, v in R.items() if k != "table"})[:2600]); [print(t) for t in R["table"]]
