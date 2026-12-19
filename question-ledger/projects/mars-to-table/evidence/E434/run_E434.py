"""E-434 run. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E434.json")); F = I["full_design"]; N = I["nasa"]; T = I["tiers"]
m2_pp = F["lit_m2"]/F["crew"]; kw_m2 = F["peak_kW"]/F["lit_m2"]; surv_m2 = F["survival_kW"]/F["lit_m2"]
def cls(kw):
    return "NASA node (3 to 5 kW)" if kw <= N["node_kW"][1] else "NASA central site (over 10 kW)" if kw <= N["central_kW"] else "NASA 20 kW nuclear class" if kw <= N["nuclear_kW"] else "needs its own power"
tiers = {"T0": T["T0_research_payload_m2"], "T1": N["crew"]*m2_pp*T["T1_diet_share"], "T2": N["crew"]*m2_pp*T["T2_diet_share"], "T3": N["crew"]*m2_pp*T["T3_diet_share"]}
out = {"per_crew_m2": round(m2_pp,2), "peak_kW_per_m2": round(kw_m2,3), "survival_kW_per_m2": round(surv_m2,3), "tiers": {}}
for k, a in tiers.items():
    kw = a*kw_m2; s = a*surv_m2
    out["tiers"][k] = {"lit_m2": round(a,1), "peak_kW": round(kw,1), "class": cls(kw), "survival_kW": round(s,2),
        "shadow_kWh": {str(h): round(s*h) for h in N["shadow_h"]}}
c_area = F["crew"]*m2_pp; c_kw = c_area*kw_m2
out["control"] = {"area": round(c_area,1), "kW": round(c_kw,1), "pass": abs(c_area-F["lit_m2"])/F["lit_m2"] <= 0.01 and abs(c_kw-F["peak_kW"])/F["peak_kW"] <= 0.01}
json.dump(out, open("results_E434.json","w"), indent=1); print(json.dumps(out, indent=1))
