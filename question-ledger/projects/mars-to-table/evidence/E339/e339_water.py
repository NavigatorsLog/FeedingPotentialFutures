"""E-339 amendment 2: E-094 R2 water code unchanged, control C5, then P10."""
import json
I = json.load(open("/home/claude/m2t_research/E094/inputs_frozen.json")); W = json.load(open("/home/claude/m2t_research/E094/E094_results.json"))["R2"]
water = lambda kw: kw * 86400 / (I["hfg_MJ_kg"] * 1e6)
R = json.load(open("results_E339.json"))
c5 = dict(evap_water_t_d_design=round(water(I["q_design_kW"]), 1), evap_water_t_d_target=round(water(I["q_target_kW"]), 1))
R["C5"] = dict(got=c5, want={k: W[k] for k in c5}, pass_=all(c5[k] == W[k] for k in c5)); assert R["C5"]["pass_"], R["C5"]
g = R["P10"]["growth"]; R["P10_water"] = dict(design_kW=round(g["design_kW"], 1), evap_water_t_d_design=round(water(round(g["design_kW"], 1)), 1), evap_water_t_d_target=round(water(round(g["target_kW"], 1)), 1))
json.dump(R, open("results_E339.json", "w"), indent=1); print(R["C5"]["pass_"], R["P10_water"])
