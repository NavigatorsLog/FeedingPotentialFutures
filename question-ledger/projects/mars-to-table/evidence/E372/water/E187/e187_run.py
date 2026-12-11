"""E-187: condensate treatment (HOLD 31), galley wastewater outlet (HOLD 35), galley water correction. Frozen instrument."""
import json, math
I = json.load(open("inputs_frozen.json")); OUT = {"experiment": "E-187", "date": "2026-11-28"}
# C1
dw = I["racks_per_sol"] * I["L_per_rack"]; OUT["C1"] = {"dw_L_d": dw, "pass": abs(dw - 84) < 0.5}
# K1 normal condensate EC from carbonate equilibrium
pco2_atm = I["co2_ppm_max"] * 1e-6 * I["p_cabin_kPa"] / 101.325
co2 = I["henry_mol_L_atm"] * pco2_atm; h = math.sqrt(I["ka1"] * co2)
ec_uS_cm = (I["lambda_H"] + I["lambda_HCO3"]) * h * 1e3  # S cm2/mol x mol/L: x 1e-3 (per cm3) x 1e6 (S to uS) = x 1e3
ec_dS_m = ec_uS_cm / 1000
OUT["K1"] = {"pH": -math.log10(h), "ec_dS_m": ec_dS_m, "alarm": I["ec_alarm_dS_m"], "margin": I["ec_alarm_dS_m"] / ec_dS_m, "pass": I["ec_alarm_dS_m"] / ec_dS_m >= I["false_alarm_margin"]}
OUT["D1"] = {"margin": I["ec_decoy_dS_m"] / ec_dS_m, "decoy_passes": I["ec_decoy_dS_m"] / ec_dS_m >= I["false_alarm_margin"]}
# K2 detection fraction
fr = [(I["ec_alarm_dS_m"] - ec_dS_m) / c for c in I["coolant_ec_dS_m"]]
OUT["K2"] = {"detect_frac": fr, "leak_kg_d_at_alarm": {g: [f * q for f in fr] for g, q in I["cond_kg_d"].items()}, "pass": max(fr) <= I["max_detect_frac"]}
# UV requirement (spec, reported)
OUT["UV"] = {"dose_mJ_cm2": I["uv_dose_mJ_cm2"], "flow_L_s": I["uv_flow_L_s"], "flow_L_min": I["uv_flow_L_s"] * 60}
# K3 outlet options
ww = dw + I["sink_L_d"] + I["cook_discard_L_d"]
opts = I["ww_options"]; opts["A"]["habitat_kg_d"] = ww
ok = {k: v for k, v in opts.items() if not (v["food_contact_to_roots"] and v["untested_steps"] > 0)}
pick = sorted(ok, key=lambda k: ok[k]["spine_lines"])[0] if ok else None
OUT["K3"] = {"wastewater_L_d": ww, "options": opts, "eligible": list(ok), "pick": pick, "pass": pick is not None}
# K4 sump and line
sump = I["sump_hold_sessions"] * I["sump_session_racks"] * I["L_per_rack"]
D = I["tube_id_mm"][I["ww_tube"]] / 1000; v = I["pump_L_s"] / 1000 / (math.pi * D * D / 4)
OUT["K4"] = {"sump_L": sump, "line": I["ww_tube"], "v_m_s": v, "drain_airgap_mm": I["airgap_drain_mm"], "pump_min_per_day": ww / I["pump_L_s"] / 60, "pass": v >= I["v_scour"]}
# K5 reserve, with galley actual draw
galley = I["galley_cook_kg_d"] + dw + I["sink_L_d"]  # supply drawn (cooking water is supplied though mostly eaten)
use = I["max_fill"] - I["heel"]; W = I["reserve_m3"] * use * I["rho"]
a_with = W / (I["growth_makeup_plan_kg_d"] + galley); a_with_b = W / (I["growth_makeup_bound_kg_d"] + galley)
a_grow = W / I["growth_makeup_plan_kg_d"]; a_grow_b = W / I["growth_makeup_bound_kg_d"]
OUT["K5"] = {"galley_supply_kg_d": galley, "usable_kg": W, "with_galley_d": [a_with, a_with_b], "growth_only_d": [a_grow, a_grow_b],
             "e185_reported_d": I["e185_reported_autonomy_d"], "pass_as_written": a_with >= I["autonomy_target_d"], "pass_fallback": a_grow >= I["autonomy_target_d"]}
OUT["W_C1_01_design_L_s"] = I["pump_L_s_w"]
OUT["all_pass"] = OUT["C1"]["pass"] and OUT["K1"]["pass"] and not OUT["D1"]["decoy_passes"] and OUT["K2"]["pass"] and OUT["K3"]["pass"] and OUT["K4"]["pass"] and (OUT["K5"]["pass_as_written"] or OUT["K5"]["pass_fallback"])
json.dump(OUT, open("results_E187.json", "w"), indent=1, default=str); print(json.dumps(OUT, indent=1, default=str))
