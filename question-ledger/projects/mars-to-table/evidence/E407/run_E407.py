"""E-407 bottom-up plant-care crew time. Usage: python3 run_E407.py out.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(os.path.join(H, "inputs_E407.json")))
def ms(s, misread=False):
    a, b = s.split(":"); return (int(a) * 60 + int(b)) if misread else (int(a) + int(b) / 60)
def hms(s):
    h, m, x = s.split(":"); return int(h) + int(m) / 60 + int(x) / 3600
def pick(v, k, misread):
    if isinstance(v, list): return ms(v[k], misread)
    return ms(v, misread)
T = I["eden_task_minsec"]; P = I["plan"]; M = I["proxy_map"]
def tasks(case, misread=False):
    lines = {}
    for crop, mp in M.items():
        if crop in ("src",): continue
        ev_week = P[crop]["trays"] * 7 / P[crop]["cycle_d"]
        for task in ("sow", "transfer", "prune", "harvest", "inedible"):
            if task not in mp: continue
            src = T[mp[task]]
            if task not in src: continue
            n = mp.get("events", {}).get(task, [1, 1, 1])[case]
            lines[f"{crop}:{task}"] = ev_week * n * pick(src[task], case, misread) / 60
    return lines
EM = I["eden_maintenance_hms"]; S = I["maint_scaling"]
ratio_area = S["lit_m2"] / EM["area_m2"]; rooms = S["rooms"]
fac = {"zero": 0, "rooms": rooms, "area": ratio_area, "geomean": math.sqrt(rooms * ratio_area)}
def maint(case):
    out = {}
    for k in ("daily_check", "illumination", "atmosphere", "nutrient_delivery", "water", "cleaning"):
        out[f"maint:{k}"] = hms(EM[k]) / (EM["season_d"] / 7) * fac[S[k][case]]
    return out
R = {}
c1 = sum(hms(EM[k]) for k in ("daily_check", "illumination", "atmosphere", "nutrient_delivery", "water", "cleaning"))
R["C1"] = dict(sum_h=round(c1, 4), printed_h=round(hms(EM["total"]), 4), PASS=abs(c1 - hms(EM["total"])) < 0.01)
B = I["budget"]; kg_wk = sum(P[c]["area_m2"] * P[c]["g_m2_d"] for c in P if c != "src") * 7 / 1000
R["C2"] = dict(e016_s2_plant_h=round(B["kg_week_p5"] * I["factory"]["h_per_kg"], 2), PASS=abs(B["kg_week_p5"] * I["factory"]["h_per_kg"] - 29.62) < 0.01)
proc = B["processing_h_p5"] * kg_wk / B["kg_week_p5"]
allow = dict(nominal=B["nominal_h"] - B["cook_nominal_h"] - proc, conservative=B["conservative_h"] - B["cook_conservative_h"] - proc)
L1 = {}
for i, name in enumerate(("low", "central", "high")):
    t = tasks(i); m = maint(i); allv = {**t, **m}
    L1[name] = dict(task_h=round(sum(t.values()), 1), maint_h=round(sum(m.values()), 1), total_h=round(sum(allv.values()), 1),
                    top3=sorted(((k, round(v, 1)) for k, v in allv.items()), key=lambda x: -x[1])[:3])
L2 = {k: round(v * S["lit_m2"] * 7 / 60, 1) for k, v in I["analogs_min_day_m2"].items() if k != "src"}
L3 = [round(I["factory"]["h_per_kg"] * f * kg_wk, 1) for f in I["factory"]["staple"]]
cen = L1["central"]["total_h"]
D = {}
D["D1"] = dict(allowance_h=round(allow["nominal"], 1), central_h=cen, PASS=cen <= allow["nominal"])
D["D2"] = dict(allowance_h=round(allow["conservative"], 1), central_h=cen, PASS=cen <= allow["conservative"])
D["D3"] = dict(cut_share_nominal=round(max(0, 1 - allow["nominal"] / cen), 3), cut_share_conservative=round(max(0, 1 - allow["conservative"] / cen), 3), top3_central=L1["central"]["top3"],
               low_fits_nominal=L1["low"]["total_h"] <= allow["nominal"], high_h=L1["high"]["total_h"])
lo, hi = min(L3), max(L2.values())
D["D4"] = dict(band=[lo, hi], central_h=cen, PASS=lo <= cen <= hi)
dec = round(sum(tasks(1, misread=True).values()) + L1["central"]["maint_h"], 1)
D["D5"] = dict(decoy_h=dec, flagged=not (lo <= dec <= hi), PASS=not (lo <= dec <= hi))
R.update(kg_week=round(kg_wk, 1), processing_h=round(proc, 2), L1=L1, L2=L2, L3=L3, rules=D)
json.dump(R, open(sys.argv[1], "w"), indent=1); print(json.dumps(R, indent=1))
