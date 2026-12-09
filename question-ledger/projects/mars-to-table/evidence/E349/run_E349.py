import json
R = "/home/claude/m2t_research"; J = lambda p: json.load(open(p))
k = J(f"{R}/E179/inputs_frozen.json")["conv_kg_per_kW"]; base_kW, base_kg = 337.1, 612.8
rowsP10 = J(f"{R}/E344/dr69_rebuild_E344.json")["rows_P10"]; rowsOld = J(f"{R}/E180/results_DR69.json")["rows"]
tot = lambda Rw: sum(r["normal_kW"] + r["A_kW"] + r["B_kW"] for r in Rw.values())
conv_added = (tot(rowsP10) - base_kW) * k
reg = J(f"{R}/E348/registry_added_E348.json"); hw_EP = [x for x in reg if x["what"].startswith("derived D-205 Moon electrical hardware")][0]["v"]
hw_new = hw_EP - 302 + conv_added; X = J(f"{R}/E182/results_impl_E182.json"); hw_EL = 15115
tot_t = lambda hw, t0: t0 + (hw - hw_EL) / 1000
out = dict(conv_kg_per_kW=k, P10_converter_kW=round(tot(rowsP10), 2), old_converter_kW=round(tot(rowsOld), 2),
           converters_added_kg_P10=round(conv_added, 1), panel_converters_kg_P10=round(base_kg + conv_added, 1), panel_converters_kg_DR69=J(f"{R}/E180/results_DR69.json")["panel_converters_kg_new"],
           hw_EP_kg=hw_EP, hw_new_kg=round(hw_new, 1), hw_new_t=round(hw_new / 1000, 6), delta_since_E182_kg=round(hw_new - hw_EL, 1),
           moon_total_t=round(tot_t(hw_new, X["moon_total_t"]), 3), mars_total_t=round(tot_t(hw_new, X["mars_total_t"]), 3),
           control_EL_moon=round(tot_t(hw_EL, X["moon_total_t"]), 3), control_EL_mars=round(tot_t(hw_EL, X["mars_total_t"]), 3))
out["control_pass"] = out["control_EL_moon"] == X["moon_total_t"] and out["control_EL_mars"] == X["mars_total_t"]
out["parts_since_E182_kg"] = {"E-340 aluminium on the bigger plan": 51.0, "DR-106 tenth strings (2 x 173.1)": round(2 * (1731.2 - 1558), 1), "panel converters on the bigger plan": round(conv_added - 302, 1)}
out["parts_sum_check"] = round(sum(out["parts_since_E182_kg"].values()), 1) == out["delta_since_E182_kg"]
json.dump(out, open("results_E349.json", "w"), indent=1); print(json.dumps(out, indent=1))
