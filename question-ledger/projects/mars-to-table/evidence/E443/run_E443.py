"""E-443: register v1.3 totals after DR-166, and the collapse reserve both ways. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E443.json")); v = lambda k: I[k]["v"]
b, u, a, al = v("plant_care_base_h"), v("ub06_h"), v("all_crop_h"), v("allowance_h")
force = [round(b - u[1], 2), b]   # UB-06 now base: if part sat inside E-421 it comes out; else unchanged
res = {"in_force_h": force, "in_force_over_h": [round(x - al, 2) for x in force], "all_crop_h": a, "all_crop_over_h": [round(x - al, 2) for x in a],
       "reserve": {str(n): {"without_t": 0.0, "with_t": round(n * v("reserve_kg_per_person") / 1000, 3)} for n in v("crews")},
       "reserve_share_of_4crew_month": round(4 * v("reserve_kg_per_person") / 1000 / v("nasa_month_4crew_t"), 4),
       "control_old_in_force_reproduced": abs(b + u[0] - 48.90) < 0.005 and abs(b + u[1] - 49.05) < 0.005}
json.dump(res, open("results_E443.json", "w"), indent=1); print(json.dumps(res))
