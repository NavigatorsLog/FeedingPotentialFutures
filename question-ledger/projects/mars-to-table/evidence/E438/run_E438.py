"""E-438 run. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E438.json")); v = lambda k: I[k]["v"]
R, Y = v("run_days"), v("year_days"); d0, d1 = v("drying_days"); ch = v("chill_days"); h0, h1 = v("mature_seed_handling_days")
looks = {
 "L1_production": (v("wheat_growth_days_BVAD")[0] + h0, v("wheat_growth_days_BVAD")[1] + h1),
 "L2_speed_breeding": (v("sb_anthesis_days")[0] + v("early_harvest_days_after_anthesis") + d0 + ch, v("sb_anthesis_days")[1] + v("early_harvest_days_after_anthesis") + d1 + ch),
 "L3_Apogee_2wk": (v("apogee_anthesis_days") + v("early_harvest_days_after_anthesis") + d0 + ch, v("apogee_anthesis_days") + v("early_harvest_days_after_anthesis") + d1 + ch),
 "L3b_Apogee_4wk": (v("apogee_anthesis_days") + v("late_harvest_days_after_anthesis") + d0 + ch, v("apogee_anthesis_days") + v("late_harvest_days_after_anthesis") + d1 + ch)}
out = {}
for k, (fast, slow) in looks.items():
    out[k] = {"gen_days": [fast, slow], "per_run": [R // slow, R // fast], "per_year": [round(Y / slow, 1), round(Y / fast, 1)],
              "R2_multigen_in_run": R // slow >= 2}
ctl = Y / looks["L2_speed_breeding"][0]
res = {"looks": out, "lettuce": {"harvests_per_run": R // v("lettuce_days"), "per_year": Y // v("lettuce_days")},
       "R3": (not out["L1_production"]["R2_multigen_in_run"]) and (out["L2_speed_breeding"]["R2_multigen_in_run"] or out["L3_Apogee_2wk"]["R2_multigen_in_run"]),
       "control": {"L2_fastest_per_year": round(ctl, 2), "pass": 5 <= ctl <= 7}}
json.dump(res, open("results_E438.json", "w"), indent=1); print(json.dumps(res, indent=1))
