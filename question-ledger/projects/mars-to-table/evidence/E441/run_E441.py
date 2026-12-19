"""E-441 run. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E441.json")); L = I["line"]
m = lambda a: a * L["bps_kg_per_m2"] * (a / L["bps_m2"]) ** L["exponent"]
p = I["partition"]; panel = [a * p["thickness_mm"] / 1000 * p["density_g_cm3"] * 1000 for a in p["area_m2"]]
kit = I["bps"]["kg"] / I["bps"]["chambers"]
A = (panel[0], panel[1] + 2 * kit)
B = sum(m(a) for a in I["zones_m2"]["v"]) - m(1.0)
lim = 0.10 * I["t0_mass_low_kg"]["v"]
ctl = 4 * m(I["bps"]["m2_each"]) / I["bps"]["kg"]
res = {"lookA_added_kg": [round(x, 1) for x in A], "lookB_added_kg": round(B, 1), "limit_kg": lim,
       "R1": "ADOPT" if max(A[1], B) <= lim else "REPORT", "control_ratio": round(ctl, 2), "control_pass": 0.8 <= ctl <= 1.5,
       "t0_with_separation_kg": [round(436 + A[0]), round(524 + max(A[1], B))]}
json.dump(res, open("results_E441.json", "w"), indent=1); print(json.dumps(res))
