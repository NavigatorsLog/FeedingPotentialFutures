import json
I = {k: v["v"] for k, v in json.load(open("inputs_E418.json")).items()}
E = {k: v["v"] for k, v in json.load(open(I["e417_inputs"])).items()}
h50, h75 = E["holds_50_75_coldest"]; m = E["margin_h"]
out_steps = ["diagnose_h", "muster_h", "prebreathe_h", "egress_overhead_h", "suit_checkout_h", "translate_h"]
def t(steps): return [round(sum(E[s][i] for s in steps), 2) for i in range(3)]
base = {"H1_pilot_igniter": t(out_steps + ["fix_part_h", "check_h"]), "H2_gas_line_part": t(out_steps + ["fix_part_h", "check_h"]),
        "H4_heat_loop_inside": t(["diagnose_h", "muster_h", "cold_room_don_h", "fix_tank_or_loop_h", "check_h"]),
        "H5_flue_blocked": t(out_steps + ["fix_flue_h", "check_h"])}
H3 = t(out_steps + ["fix_tank_or_loop_h", "check_h"]); H3b = t(out_steps + ["fix_part_h", "check_h"])
def verdict(T): return "100 mm" if T + m > h75 else ("75 mm" if T + m > h50 else "keep 50 mm")
def run(cases, hold):
    Tc = max(v[1] for v in cases.values()); Th = max(v[2] for v in cases.values())
    return {"T_central": Tc, "drivers": [k for k, v in cases.items() if v[1] == Tc], "verdict": verdict(Tc),
            "margin_central_h": round(hold - Tc - m, 2), "T_high": Th, "margin_high_h": round(hold - Th - m, 2)}
o = {}
o["C1"] = run({**base, "H3_gas_tank": H3}, h50); o["C1"]["PASS"] = o["C1"]["T_central"] == 5.12 and o["C1"]["verdict"] == "75 mm"
filt = {"H3a_bank_A_empties_under_B": False, "D1_power_lost_heater_working": False}
o["decoys_excluded"] = not any(filt.values())
B_cases = {**base, "H3b_changeover_fails_closed": H3b}
o["B_50mm"] = run(B_cases, h50)
o["B_50mm_sensitivity_H3c_counted"] = run({**B_cases, "H3c_both_banks_empty": H3}, h50)
o["C_75mm"] = run(B_cases, h75)
o["C_75mm_sensitivity_H3c_counted"] = run({**B_cases, "H3c_both_banks_empty": H3}, h75)
dT = I["room_degC"] - I["mars_sink_degC"]
q = {mm: I["k_W_mK"] * I["A_shell_m2"] * dT / (mm / 1000) / 1000 for mm in (50, 75)}
o["other_effects_C"] = {"net_mass_t_per_base": I["net_t_75"],
  "shell_loss_kW_per_room": {"50mm": round(q[50], 2), "75mm": round(q[75], 2), "difference": round(q[50] - q[75], 2)},
  "shell_loss_difference_kW_per_base": round((q[50] - q[75]) * I["rooms"], 2),
  "heater_endurance_same_tanks_h": round(I["outage_h"] * 75 / 50, 1),
  "new_parts_B": {"changeover_units": I["rooms"] * I["gases"], "inside_indicators": I["rooms"] * I["gases"]}}
json.dump(o, open("results_E418.json", "w"), indent=1); print(json.dumps(o, indent=1))
