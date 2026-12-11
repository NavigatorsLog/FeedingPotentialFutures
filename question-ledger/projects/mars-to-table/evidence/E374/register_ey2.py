"""E-374: register D-311's duct area per room (air flow / duct velocity), computed from the result files as the sheet does. Append-only."""
import json
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF))
R = json.load(open("p10/E188/results_E188.json"))["options"]["B"]["rooms"]; I = json.load(open("p10/E188/inputs_frozen.json"))
new = [{"v": R[g]["day"]["V_m3_s"] / I["duct_v_m_s"], "src": "E-374", "what": f"E188P10 option B {g} day air flow / duct velocity (D-311 duct area)"} for g in R]
reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E374b.json", "w"), indent=1); print(len(new))
