import json, math
I = {k: v["v"] for k, v in json.load(open("inputs_E416.json")).items()}
eV = 1.602176634e-19; NA = 6.02214076e23
dose = I["lunar_dose_uGy_h"]*1e-6*24*I["stay_days"]            # Gy = J/kg, surface, unshielded, as silicon
def mol_per_kg(G): return dose/eV*G/100/NA
gH, gH2 = I["G_H2O2_H2"]
h2o2_ugL = mol_per_kg(gH)*34.0147*1e6
h2o2_hi = mol_per_kg(I["G_high_bound"])*34.0147*1e6
h2_umol = mol_per_kg(gH2)*1e6*I["water_m3_room"][1]*1000
h2_mL = h2_umol*1e-6*22414
d, L = I["vessel"]; side = math.pi*d*L
thick = [round(v/side*1000, 1) for v in I["water_m3_room"]]
o = {"stay_dose_Gy": round(dose, 3), "H2O2_ug_per_L": round(h2o2_ugL, 2), "H2O2_ug_per_L_high_G": round(h2o2_hi, 2),
     "H2O2_ug_per_L_high_G_x10": round(h2o2_hi*I["spe_margin"], 1), "H2_mL_STP_per_room": round(h2_mL, 2),
     "wall_side_area_m2": round(side, 1), "jacket_thickness_mm": thick, "jacket_g_cm2": [round(t/10, 2) for t in thick]}
json.dump(o, open("calc_E416.json", "w"), indent=1); print(json.dumps(o))
