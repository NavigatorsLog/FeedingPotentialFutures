"""E-459 galley time savings. Usage: python3 run_E459.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, collections
R = "/home/claude/m2t_research"
IN = json.load(open(f"{R}/E459/inputs_E459.json"))
m = json.load(open(f"{R}/E144/food_process_model.json")); res = json.load(open(f"{R}/E144/results_E144.json"))
recs = {r["id"]: r for r in m["recipes"]}; plan = m["plan"]; n = len(plan)
use = collections.Counter()
for p in plan:
    for k, v in p.items():
        if k != "sol":
            for i in (v if isinstance(v, list) else [v]): use[i] += 1
op = collections.Counter()
for rid, c in use.items():
    for s in recs[rid]["steps"]:
        op[s["op"]] += (s.get("crew_min") or 0) * c
h_sol = lambda ops: sum(op[o] for o in ops) / 60 / n
total_sol = sum(res["recipes"][i]["crew_min"] * c for i, c in use.items()) / 60 / n
dw = IN["days_per_week"]["v"]
r = {"E144_h_per_sol": round(total_sol, 3), "E144_h_week": [round(total_sol * d, 2) for d in dw]}
clean = [IN["racks_per_day"]["v"] * IN["rack_handling_min"]["v"][0] + IN["sanitize_min_day"]["v"][0],
         IN["racks_per_day"]["v"] * IN["rack_handling_min"]["v"][1] + IN["sanitize_min_day"]["v"][1]]
r["cleanup_h_week"] = [round(clean[0] / 60 * dw[0], 2), round(clean[1] / 60 * dw[1], 2)]
look2 = [r["E144_h_week"][0] + r["cleanup_h_week"][0], r["E144_h_week"][1] + r["cleanup_h_week"][1]]
B = IN["budget_cook_h"]["v"]
r["C1_look2_h_week"] = [round(x, 2) for x in look2]; r["C1_budget"] = B
r["C1_overlap"] = look2[0] <= B <= look2[1]
r["C1_reaccounting_saving_h"] = [round(B - look2[1], 2), round(B - look2[0], 2)]
def lever(ops, frac):
    base = h_sol(ops)
    return {"base_h_week": [round(base * d, 2) for d in dw], "saving_h_week": [round(base * frac[0] * dw[0], 2), round(base * frac[1] * dw[1], 2)]}
r["L1_family_style"] = lever(IN["service_ops"]["v"], IN["lever_service_frac"]["v"])
r["L2_pasta_extruder"] = lever(IN["pasta_ops"]["v"], IN["lever_pasta_frac"]["v"])
r["L3_flatbread_press"] = lever(IN["flatbread_ops"]["v"], IN["lever_flatbread_frac"]["v"]); r["L3_flatbread_press"]["mass_kg"] = IN["sheeter_kg"]["v"]
g = IN["gap_h"]["v"]
L = {k: r[k]["saving_h_week"] for k in ("L1_family_style", "L2_pasta_extruder", "L3_flatbread_press")}
r["closes"] = {}
for k, v in L.items(): r["closes"][k] = {"vs_1.24": v[0] >= g[1], "vs_0.83": v[0] >= g[0]}
for a, b in (("L1_family_style", "L2_pasta_extruder"), ("L1_family_style", "L3_flatbread_press"), ("L2_pasta_extruder", "L3_flatbread_press")):
    lo = L[a][0] + L[b][0]; hi = L[a][1] + L[b][1]
    r["closes"][a + "+" + b] = {"saving": [round(lo, 2), round(hi, 2)], "vs_1.24": lo >= g[1], "vs_0.83": lo >= g[0]}
r["control_ops_found"] = all(op[o] > 0 for o in IN["service_ops"]["v"] + IN["pasta_ops"]["v"] + IN["flatbread_ops"]["v"])
r["control_total_matches_E144"] = abs(total_sol - res["T1"]["crew_h_per_sol"]) < 0.01
r["decoy_unknown_op_zero"] = h_sol(["fly to the moon"]) == 0
r["P1_right"] = not any(v["vs_1.24"] for k, v in r["closes"].items() if "+" not in k)
r["P2_right"] = r["closes"]["L1_family_style+L2_pasta_extruder"]["vs_1.24"]
json.dump(r, open(f"{R}/E459/results_E459.json", "w"), indent=1); print(json.dumps(r, indent=1))
