"""E-544, E-545: judge the layout, the control and the planted faults, and report pressures, flows, lengths and weights. python3 run_E544.py PLACES.json OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, copy, numpy as np
import check_E544 as C
V, I = C.V, C.I; P = json.load(open(sys.argv[1])); out = {}; T = {t["id"]: t for t in P["things"]}
r = C.run(P, "dl0", "doors0"); out["layout"] = r
# control: one duct, as the 3D model showed
one = [T[k] for k in ("A-SP-01/1", "A-SP-01/2", "A-SP-01/3", "XV-SP-11", "XV-SP-12", "XV-SP-13", "DMP-SP-01", "DMP-SP-02", "DMP-SP-03")]; ways = [c for c in P["chains"] if c["need"].endswith("supply")]
keep = {w for c in ways for w in c["way"]}; Q = dict(P, things=[t for t in P["things"] if t["id"] in keep or t["id"].startswith("deck")], chains=ways, needs=[n for n in P["needs"] if n.endswith(("supply", "return"))], levers=[l for l in P["levers"] if l["id"] in keep], crossings=[], holes=P["holes"]); c = C.run(Q, "dl0", "doors0"); out["control_one_duct"] = dict(fails_rule_1=not c["rules"]["1 there and back"], says=c["bad"]["1 there and back"][:5])
# planted faults
D = copy.deepcopy(P); X = C.DX["G3"]; D["things"] += [dict(id="PLANT-A", shape="round", pts=[[X - .2, C.FL + 1.0, 1.0], [X + .3, C.FL + 1.0, 1.2]], d=.10, joins=[]), dict(id="PLANT-B", shape="round", pts=[[1.2, C.FL + 2.29 + .005 + .0127, -.6], [3.0, C.FL + 2.29 + .005 + .0127, -.6]], d=.0254, joins=[])]; a = next(h for h in D["holes"] if h["door"] == "G1" and h["id"] == "W-G1-01"); D["holes"].append(dict(door="G1", id="PLANT-C", dx=a["dx"] - a["r"] - .010 - .015, h=a["h"], r=.015))
d = C.run(D, "dl0", "doors0"); f = lambda n, k: [b for b in d["bad"][k] if n in map(str, b)]
out["planted"] = {"duct in the swing of a door": bool(f("PLANT-A", "4 doors")), "pipe 5 mm over a cabinet": bool(f("PLANT-B", "2 nothing touches")), "hole 10 mm from another": bool(f("PLANT-C", "9 plate"))}
# air: pressure there and back for the longest way (G4), the main full, one room on night boost
rho, fr = V("air", "rho"), V("air", "f"); K = V("air", "K"); L = lambda t: sum(np.linalg.norm(np.subtract(b, a)) for a, b in zip(t["pts"], t["pts"][1:]))
def loss(way):
    p = 0; rows = []
    for k in way:
        t = T[k]
        if t["shape"] == "box": continue
        A = t["w"] * t["h"] if t["shape"] == "flat" else math.pi / 4 * t["d"] ** 2; Dh = t["d"] if "d" in t else 2 * t["w"] * t["h"] / (t["w"] + t["h"]); v = t["m3_h"] / 3600 / A; q = rho * v * v / 2; k_ = fr * L(t) / Dh
        if t["kind"] == "valve" if "kind" in t else False: k_ += K["valve open"]
        elif t.get("kind") == "damper": k_ += K["damper open"]
        elif k[-1] in "xt": k_ += .5
        elif len(t["pts"]) > 2: k_ += 3 * K["bend 90"]
        p += k_ * q; rows.append([k, round(v, 2), round(k_ * q, 1)])
    return p, rows, v
ps = {}
for r_ in ("C1", "G1", "G2", "G3", "G4"):
    tot = 0
    for w in ("supply", "return"): way = next(c for c in P["chains"] if c["need"] == f"{r_} {w}")["way"]; p, rows, v = loss(way); tot += p + (K["tee"] + K["grille"] + K["in or out"]) * rho * v * v / 2
    ps[r_] = round(tot)
out["pressure_Pa_there_and_back"] = ps
m = I["air_m3_h"]; out["flows"] = dict(meals=670 + 494, night_boost=300 + 450 + 3 * 180, main=m["main_most"][0], left_for_the_other_three_rooms_in_a_boost=m["main_most"][0] - 300 - 450)
# lengths and weights
kg = {}; m_ = {}
rows = []
for k, t in T.items():
    kd = t.get("kind")
    if kd == "duct" or k[-1] in "xt" and t["shape"] == "flat": per = 2 * (t["w"] + t["h"]) if t["shape"] == "flat" else math.pi * t["d"]; l = L(t); kg["ducts"] = kg.get("ducts", 0) + per * l * .64e-3 * 2680 * 1.2; m_["ducts"] = m_.get("ducts", 0) + l
    elif kd == "pipe": l = L(t); w = math.pi * t["d"] * V("pipes", "wall_mm") / 1000 * (8000 if k.startswith(("W-", "WW", "CO2")) else 4510); g = "headers" if t.get("header") else "pipes into the rooms"; kg[g] = kg.get(g, 0) + l * w; m_[g] = m_.get(g, 0) + l; wa = math.pi / 4 * (t["d"] - .00178) ** 2 * 1000 * l * (0 if k.startswith("CO2") else 1); kg["water in them"] = kg.get("water in them", 0) + wa; fo = t.get("foam", 0); kg["foam"] = kg.get("foam", 0) + math.pi * (t["d"] + fo) * fo * l * 30
    elif kd == "cable": m_["cable groups from tray to panel"] = m_.get("cable groups from tray to panel", 0) + L(t)
    elif kd in ("valve", "stop"): n = 5 if t["d"] > .2 else 1.5; kg["tight valves"] = kg.get("tight valves", 0) + n; m_["tight valves, number"] = m_.get("tight valves, number", 0) + 1
    elif kd == "damper": n = 2 if t["d"] > .2 else 1; kg["dampers"] = kg.get("dampers", 0) + n; m_["dampers, number"] = m_.get("dampers, number", 0) + 1
    if k.startswith("TR-"): kg["trays"] = kg.get("trays", 0) + t["s"][0] * 10.24 / 3 * 2700 / 7850 * 1.5 * 1.2; m_["trays"] = m_.get("trays", 0) + t["s"][0]
out["kg"] = {k: round(v, 1) for k, v in kg.items()}; out["m"] = {k: round(v, 1) for k, v in m_.items()}
hi = [t for t in T.values() if t.get("kind") in ("duct",) and t["id"].startswith("A-SP-0")]; under = {}
for k, t in T.items():
    if t.get("m3_h") and t.get("space", "SP") == "SP": q = C.shape(t).surf(.03); q = q[(abs(q[:, 2]) <= .5) & (q[:, 0] > 0)]; under[k] = float(q[:, 1].min() - C.FL) if len(q) else 9
out["lowest_duct_over_the_walkway"] = [round(min(under.values()), 3), min(under, key=under.get)]
json.dump(out, open(sys.argv[2], "w"), indent=1); print("PASS" if r["passes"] else "FAIL", {k: len(v) for k, v in r["bad"].items() if v}, json.dumps({k: v for k, v in out.items() if k != "layout"}, indent=0)[:3500]); print(r["report"]["speeds"] and {k: v for k, v in r["report"]["speeds"].items() if v > 4 or k.startswith("CW")})
