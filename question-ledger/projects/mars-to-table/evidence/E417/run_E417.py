import json
I = {k: v["v"] for k, v in json.load(open("inputs_E417.json")).items()}
h50, h75 = I["holds_50_75_coldest"]; m = I["margin_h"]
out = {"C1": {"h50": h50, "h75": h75, "PASS": (round(h50, 1), round(h75, 1)) == (6.7, 10.1)}}
outside = ["diagnose_h", "muster_h", "prebreathe_h", "egress_overhead_h", "suit_checkout_h", "translate_h"]
cases = {
 "H1_pilot_igniter": {"heater_out": True, "power_down": True, "steps": outside + ["fix_part_h", "check_h"]},
 "H2_gas_line_part": {"heater_out": True, "power_down": True, "steps": outside + ["fix_part_h", "check_h"]},
 "H3_gas_tank": {"heater_out": True, "power_down": True, "steps": outside + ["fix_tank_or_loop_h", "check_h"]},
 "H4_heat_loop_inside": {"heater_out": True, "power_down": True, "steps": ["diagnose_h", "muster_h", "cold_room_don_h", "fix_tank_or_loop_h", "check_h"]},
 "H5_flue_blocked": {"heater_out": True, "power_down": True, "steps": outside + ["fix_flue_h", "check_h"]},
 "H6_planned_service": {"heater_out": True, "power_down": True, "excluded_by_rule": "no heater service while room power is down (proposed)", "steps": []},
 "D1_decoy_power_lost_heater_working": {"heater_out": False, "power_down": True, "steps": ["diagnose_h"]}}
res = {}
for k, c in cases.items():
    counted = c["heater_out"] and c["power_down"] and not c.get("excluded_by_rule")
    t = [round(sum(I[s][i] for s in c["steps"]), 2) for i in range(3)] if c["steps"] else None
    res[k] = {"counted": counted, "low_central_high_h": t, "excluded_by_rule": c.get("excluded_by_rule")}
out["cases"] = res
out["D1_PASS"] = res["D1_decoy_power_lost_heater_working"]["counted"] is False
cnt = {k: v for k, v in res.items() if v["counted"]}
T = max(v["low_central_high_h"][1] for v in cnt.values()); Tk = [k for k, v in cnt.items() if v["low_central_high_h"][1] == T]
Th = max(v["low_central_high_h"][2] for v in cnt.values())
def verdict(t): return "100 mm" if t + m > h75 else ("75 mm" if t + m > h50 else "keep 50 mm")
out["T_central_h"] = T; out["driver"] = Tk; out["T_plus_margin"] = round(T + m, 2); out["VERDICT"] = verdict(T)
out["T_high_h"] = Th; out["verdict_on_high"] = verdict(Th)
out["central_without_driver"] = {k: v["low_central_high_h"][1] for k, v in cnt.items()}
json.dump(out, open("results_E417.json", "w"), indent=1); print(json.dumps({k: out[k] for k in ("C1", "D1_PASS", "T_central_h", "driver", "T_plus_margin", "VERDICT", "T_high_h", "verdict_on_high", "central_without_driver")}, indent=1))
