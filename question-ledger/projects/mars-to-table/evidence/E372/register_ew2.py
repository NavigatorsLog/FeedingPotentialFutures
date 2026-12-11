"""E-372: register the D-301 and D-302 derived totals from the result files (same formulas as the sheet sections). Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF)); new = []
R = json.load(open("water/E185/results_E185.json")); A = R["options"]["A"]; I = json.load(open("water/E185/inputs_frozen.json")); R7 = json.load(open("water/E187/results_E187.json")); GAL = R7["K5"]["galley_supply_kg_d"]
new.append({"v": A["reserve_draw_kg_d"] - I["galley_kg_d"] + GAL, "src": "E-372", "what": "E185P10 reserve draw, galley replaced by E-187 galley supply (D-301 total, plan)"})
new.append({"v": A["reserve_draw_bound_kg_d"] - I["galley_kg_d"] + GAL, "src": "E-372", "what": "E185P10 reserve draw bound, galley replaced by E-187 galley supply (D-301 total, bound)"})
R6 = json.load(open("water/E186/results_E186.json"))["rooms"]; G = ["G1", "G2", "G3", "G4"]
for g in G: new.append({"v": R6[g]["high"]["A_L_d"] + R6[g]["high"]["B_L_d"], "src": "E-372", "what": f"E186P10 {g} stock A + B high (D-302)"})
new.append({"v": sum(R6[g]["high"]["A_L_d"] + R6[g]["high"]["B_L_d"] for g in G), "src": "E-372", "what": "E186P10 total stock A + B high (D-302)"})
new.append({"v": sum(R6[g]["high"]["C_L_d"] for g in G), "src": "E-372", "what": "E186P10 total stock C high (D-302)"})
new.append({"v": sum(R6[g]["dry_biomass_kg_d"] for g in G), "src": "E-372", "what": "E186P10 total dry biomass (D-302)"})
reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E372b.json", "w"), indent=1); print(len(new))
