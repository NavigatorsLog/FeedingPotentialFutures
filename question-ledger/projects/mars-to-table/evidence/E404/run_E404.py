"""E-404 bounding checks. Usage: python3 run_E404.py out.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys
I = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs_E404.json")))
R = {}
a = I["A1_crew_at_once"]; e = I["A1_eden_iss"]
ours = a["plant_h_week"] / a["lit_m2"]; eden = [h * 7 / e["area_m2"] for h in e["h_per_day"]]
R["A1"] = dict(ours_h_m2_week=round(ours, 3), eden_h_m2_week=[round(x, 2) for x in eden], ratio=[round(x / ours) for x in eden],
               eden_rate_on_P10_h_week=[round(x * a["lit_m2"]) for x in eden], grade="REPLACE WITH A RULE (at-once count); crew time OPEN")
L = I["A2_lighting"]; B = I["A2_led_band"]
p0 = L["floor_m2"] * L["lux"] / (L["lm_per_W"] * L["utilisation"]) / 1000
pw = L["floor_m2"] * L["lux"] / (B["lm_per_W"][0] * B["utilisation"][0]) / 1000
R["A2"] = dict(kW=round(p0, 3), worst_kW=round(pw, 3), added_kW=round(pw - p0, 3), grade="CONFIRMED" if B["lm_per_W"][0] <= L["lm_per_W"] <= B["lm_per_W"][1] else "BOUNDED")
V = I["A3_vent"]; VB = I["A3_band"]; F = I["A3_feeder"]
q = V["volume_m3"] * V["ach"] / 3600
f0 = q * V["dp_Pa"] / V["eta"] / 1000
fw = q * VB["dp_Pa"][1] / VB["eta"][0] / 1000
fw_dp500 = q * V["dp_Pa"] / VB["eta"][0] / 1000
amps = lambda kW: F["A_at_essential"] * kW / F["essential_kW"]
ess_w = fw + F["ctl_kW"]; lim = F["breaker_A"] * F["continuous_frac"]
dp_max = lim / F["A_at_essential"] * F["essential_kW"] - F["ctl_kW"]; dp_max = dp_max * 1000 * VB["eta"][0] / q
R["A3"] = dict(kW=round(f0, 3), worst_kW=round(fw, 3), worst_eta_only_kW=round(fw_dp500, 3), essential_worst_kW=round(ess_w, 2),
               essential_worst_A=round(amps(ess_w), 1), continuous_limit_A=lim, flips=amps(ess_w) > lim,
               dp_limit_Pa_at_eta_045=round(dp_max), grade="OPEN" if amps(ess_w) > lim else "BOUNDED")
M = I["A4_amr"]; avg = [M["battery_kWh"] * 1000 / h for h in M["runtime_h"][::-1]]
R["A4"] = dict(avg_W=[round(x) for x in avg], grade="CONFIRMED" if avg[0] <= M["W_active"] * 1.02 and M["W_active"] <= avg[1] * 1.02 else "BOUNDED")
E = I["A5_elevator"]; worst = E["duty_pct"][1] * E["slowdown"]
R["A5"] = dict(worst_duty_pct=round(worst, 2), limit_pct=E["limit_pct"], grade="BOUNDED" if worst < E["limit_pct"] else "OPEN")
R["control"] = dict(lighting_kW=round(p0, 3), fan_kW=round(f0, 3), PASS=abs(p0 - 0.61) / 0.61 < 0.01 and abs(f0 - 0.92) / 0.92 < 0.01)
json.dump(R, open(sys.argv[1], "w"), indent=1); print(json.dumps(R, indent=1))
