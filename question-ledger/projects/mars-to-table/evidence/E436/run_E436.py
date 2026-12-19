"""E-436 run. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E436.json")); A = I["aph"]; L = I["lighting_kW_m2"]["v"]
a = I["t0_m2"]["v"]*I["full_ratio_kW_m2"]["v"]
over = A["max_W"]/1000 - L*A["area_m2"]
b = over + L*I["t0_m2"]["v"]
ctl = over + L*A["area_m2"]
meas = {"shoot and root biomass growth rate": "stereo cameras daily (shoot area and height) plus destructive harvest weights (shoot and root) at set days",
 "seed germination": "camera count of emerged seedlings against seeds sown, per tray",
 "CO2 uptake": "closed-chamber CO2 drawdown in the lit period (NDIR sensor), chamber sealed from the habitat",
 "O2 generation": "chamber O2 rise in the lit period (paramagnetic sensor, as D-612)",
 "respiration": "chamber CO2 rise in the dark period",
 "nutrient uptake rate": "solution volume, EC and ion samples before and after each top-up",
 "transpiration": "condensate collected from the chamber cooling coil, weighed (as TP-16)",
 "harvest index": "edible over total dry mass at harvest, returned or weighed in place",
 "secondary metabolites and phytonutrients": "frozen tissue samples returned to Earth (as TP-25 lab methods)",
 "water use and recycling": "make-up water logged against condensate returned",
 "resource generation from human and crop wastes": None}
cov = {k: (v if v else "NOT COVERED") for k, v in meas.items()}
out = {"R1": {"look_a_kW": round(a,2), "look_b_kW": round(b,2), "aph_overhead_kW": round(over,2), "node_kW": I["node_kW"]["v"],
        "verdict": "PASS" if max(a,b) <= I["node_kW"]["v"] else "FAIL", "control_aph_kW": round(ctl,3), "control_pass": abs(ctl-1.5) < 0.001,
        "looks_ratio": round(b/a,2)},
 "R2": {"covered": sum(1 for v in meas.values() if v), "of": len(meas), "measurements": cov},
 "R3": {"shadow_354h_kWh": I["survival_kWh_354h"]["v"]},
 "R4": {"converted_PARTIAL_to_DIRECT": ["TP-20 yield at base pressure", "TP-21 crop O2 output", "TP-16 condensate recovery", "TP-26 low-light survival and yield", "TP-29 nutrient pump stop tolerance"],
        "basis": "E-431 consensus map: these map PARTIAL to DN-056 or ULP-9 only because they run on Earth benches"}}
json.dump(out, open("results_E436.json","w"), indent=1); print(json.dumps(out, indent=1))
