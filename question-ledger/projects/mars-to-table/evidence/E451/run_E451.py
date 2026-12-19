"""E-451 / E-452 run. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E451.json")); v = lambda k: I[k]["v"]
ratio = v("earth_food_kcal_kg") / v("wheat_kcal_kg")
s1 = {t: {"wheat_kg": round(c * ratio), "bin_L": round(c * ratio / v("wheat_bulk_kg_L"))} for t, c in v("cover_kg").items()}
fresh = v("wheat_edible_g_m2_d") / (1 - v("grain_moisture"))
s2 = {t: {f"{a}_m2_days": round(s1[t]["wheat_kg"] * 1000 / (fresh * a)) for a in v("extra_wheat_m2")} for t in s1}
r1 = s2["Full"][f"{v('extra_wheat_m2')[1]}_m2_days"] > 514
theo = 2 * v("acetic_g_mol") / v("glucose_g_mol")
acid_g_L = v("vinegar_acidity") * 1000
starch_L = [round(acid_g_L / (theo * y) / v("starch_to_glucose"), 1) for y in v("practical_yield")[::-1]]
vin_L_wk = v("crew") * v("salads_per_person_week") * v("vinaigrette_ml_per_serving") / 1000
res = {"S1_cover_as_wheat": s1, "S2_days_to_build": s2, "R1_cannot_replace_reserve_within_stay": r1,
       "S3_salt_kg_per_100kg": [100 * x for x in v("salt_frac")],
       "V1_theoretical_g_acid_per_g_glucose": round(theo, 3), "V1_starch_g_per_L_5pct": starch_L,
       "V2_vinegar_L_per_week": round(vin_L_wk, 3), "V2_starch_g_per_week": [round(vin_L_wk * s) for s in starch_L],
       "control_C_full_495": v("cover_kg")["Full"] == 495, "control_theo": abs(theo - 0.6666) < 0.001}
json.dump(res, open("results_E451.json", "w"), indent=1); print(json.dumps(res, indent=1))
