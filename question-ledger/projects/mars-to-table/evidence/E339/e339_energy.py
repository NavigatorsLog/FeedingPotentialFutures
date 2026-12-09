"""E-339 amendment 1: E-094 R3 code unchanged, control C4, then P10."""
import json
I = json.load(open("/home/claude/m2t_research/E094/inputs_frozen.json")); W = json.load(open("/home/claude/m2t_research/E094/E094_results.json"))["R3"]
e = lambda kw: kw * 8760 / 1000
def r3(qd, qt): return dict(MWh_yr_design=round(e(qd), 0), MWh_yr_target=round(e(qt), 0),
                            pv_kWp_design=[round(e(qd) * 1000 / I["pv_yield_hi"], 0), round(e(qd) * 1000 / I["pv_yield_lo"], 0)],
                            pv_kWp_target=[round(e(qt) * 1000 / I["pv_yield_hi"], 0), round(e(qt) * 1000 / I["pv_yield_lo"], 0)])
c4 = r3(I["q_design_kW"], I["q_target_kW"]); R = json.load(open("results_E339.json"))
R["C4"] = dict(got=c4, want=W, pass_=c4 == W)
assert R["C4"]["pass_"], R["C4"]
g = R["P10"]["growth"]; R["P10_energy"] = r3(round(g["design_kW"], 1), round(g["target_kW"], 1))
json.dump(R, open("results_E339.json", "w"), indent=1); print(R["C4"]["pass_"], R["P10_energy"])
