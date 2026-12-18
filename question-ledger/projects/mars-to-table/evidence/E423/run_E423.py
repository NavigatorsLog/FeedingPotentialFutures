"""E-423 run (OI-547). AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E423.json")); A = I["activation"]
v = lambda k: A[k]["v"]
NA = 6.022e23; O_per_kg = 1000/18.015*NA
lam_T = math.log(2)/(v("tritium_half_life_y")*365.25*86400); lam_B = math.log(2)/(v("Be7_half_life_d")*86400)
t = I["stay_days"]["v"]*86400
fT = 1-math.exp(-lam_T*t); fB = 1-math.exp(-lam_B*t)
# Route A: lunar soil saturation activity (Bq/kg) x composition factor
A_sat = v("lunar_soil_tritium_dpm_kg")/60*v("composition_factor")
# Route B: sigma x flux x O atoms
flux = v("gcr_p_gt70MeV_per_cm2_sr_s")*2*math.pi*v("multiplicity")
B_sat = v("sigma_T_max_measured_mb")*v("sigma_factor")*1e-27*flux*O_per_kg
Be_sat = v("sigma_Be7_mb")*1e-27*flux*O_per_kg
T_sat = max(A_sat, B_sat)
frac = lambda T, Be: T/v("GL_tritium_Bq_L") + Be/v("GL_Be7_Bq_L")
F_sat = frac(T_sat, Be_sat); F_stay = frac(T_sat*fT, Be_sat*fB)
verdict = lambda F: "PASS" if F <= 0.01 else ("MARGINAL" if F <= 0.1 else "FAIL")
dec_flux = v("decoy_flux_per_cm2_s")
D_T = v("sigma_T_max_measured_mb")*1e-27*dec_flux*O_per_kg; D_B = 10e-27*dec_flux*O_per_kg
ratio = max(A_sat, B_sat)/min(A_sat, B_sat)
partA = dict(routeA_T_sat_Bq_kg=round(A_sat,2), routeB_T_sat_Bq_kg=round(B_sat,2), Be7_sat_Bq_kg=round(Be_sat,2),
  stay_fraction_saturated_T=round(fT,4), stay_fraction_saturated_Be7=round(fB,4),
  T_stay_Bq_kg=round(T_sat*fT,2), Be7_stay_Bq_kg=round(Be_sat*fB,2),
  guidance_fraction_saturation=float(f"{F_sat:.3g}"), guidance_fraction_stay=float(f"{F_stay:.3g}"),
  verdict=verdict(F_sat), C1_route_ratio=round(ratio,2), C1="PASS" if ratio <= 10 else "ROUTES DISAGREE",
  D1_decoy_fraction=float(f"{frac(D_T, D_B):.3g}"), D1="caught (FAIL)" if verdict(frac(D_T, D_B))=="FAIL" else "NOT caught: rule broken")
# Part B
w, L = I["panel_plan_m"]["v"]; d = I["water_depth_m"]["v"]
vol = w*L*d; n = math.ceil(I["water_m3_per_base"]["v"]/vol)
area = 2*w*L + 2*(w+L)*(d+0.005)
diag = math.hypot(w, d+0.01)
lo, hi = I["tank_mass_allowance_t"]["v"]
dose_storm = I["stay_dose_Gy"]["v"]*I["storm_factor"]["v"]; margin = I["polymer_onset_Gy"]["v"]/dose_storm
partB = {"panel_water_L": round(vol*1000,1), "panels_per_base": n, "panel_cross_section_diagonal_m": round(diag,3),
  "hydrostatic_Pa": {"Moon": round(1.62*1000*d), "Mars": round(3.71*1000*d), "Earth": round(9.81*1000*d)},
  "radiation_margin": round(margin), "shells": {}}
for k, s in I["shells"].items():
    if k == "src": continue
    fit = s.get("fittings_kg", I["fittings_kg_per_panel"]["v"])
    m_panel = area*s["t_mm"]/1000*s["rho"] + fit; m = n*m_panel/1000
    bag = "bladder" in k
    g = {"G1": "FAIL" if s["fill"] else "PASS",
         "G2": "PASS" if margin >= I["radiation_margin_min"]["v"] else "FAIL",
         "G3_if_silver": ("PASS" if I["silver_loss"][k] <= I["silver_loss_limit"]["v"] else "FAIL") if k in I["silver_loss"] else "NOT KNOWN",
         "G4": "PASS" if (bag or diag <= I["hatch_m"]["v"]) else "FAIL",
         "G5": "PASS" if m <= hi else "FAIL"}
    partB["shells"][k] = {"kg_per_panel": round(m_panel,2), "t_per_base": round(m,2), "within_lower_allowance": m <= lo, "gates": g}
# Part C pairings
pair = {}
for k, r in partB["shells"].items():
    g = r["gates"]; base_ok = all(g[x] == "PASS" for x in ("G1","G2","G4","G5"))
    pair[f"T1+{k}"] = "PASS" if base_ok and g["G3_if_silver"] == "PASS" else ("NOT KNOWN (needs silver soak test)" if base_ok and g["G3_if_silver"] == "NOT KNOWN" else "FAIL")
    pair[f"T2+{k}"] = "PASS" if base_ok else "FAIL"
crew_h_wk = 4*I["sampling_min_per_room_month"]["v"]/60*12/52
partC = {"pairings": pair, "sampling_crew_h_per_week": round(crew_h_wk,2),
  "T1_note": "silver at 400 ug/L is 40 times the 10 ug/L plant limit, so every litre drawn for plants passes F-W-Gn"}
out = {"partA": partA, "partB": partB, "partC": partC}
json.dump(out, open("results_E423.json", "w"), indent=1); print(json.dumps(out, indent=1))
