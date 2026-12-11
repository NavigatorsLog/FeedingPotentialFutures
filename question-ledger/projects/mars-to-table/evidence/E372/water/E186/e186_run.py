"""E-186: nutrient dosing recipe and stock use (HOLD 30); residue split and bins (HOLD 32). Frozen instrument."""
import json, math
I = json.load(open("inputs_frozen.json")); MW = I["mw"]; G = ["G1", "G2", "G3", "G4"]
OUT = {"experiment": "E-186", "date": "2026-11-28"}

# C2: half-strength Hoagland N
h = I["hoagland_half_mM"]; N_mgL = (h["KNO3"] + 2 * h["Ca(NO3)2.4H2O"]) * MW["N"]
OUT["C2"] = {"N_mg_L": N_mgL, "pass": abs(N_mgL - 105) / 105 < 0.01}

# replenishment recipe per kg dry biomass, from tissue ratios
def recipe(f=1.0):
    e = {k: v * f for k, v in I["tissue_g_per_kg_dry"].items()}
    n = {k: e[k] / MW[k] for k in e}
    nCa = n["Ca"]; nS = n["S"]; nMg2 = n["Mg"] - nS; nP = n["P"]; nKNO3 = n["K"] - nP
    Nsalt = 2 * nCa + 2 * nMg2 + nKNO3; Nrem = n["N"] - Nsalt
    nNH4NO3 = I["acid_nh4_frac_N"] * Nrem / 2; nHNO3 = (1 - I["acid_nh4_frac_N"]) * Nrem
    A = {"Ca(NO3)2.4H2O": nCa * MW["Ca(NO3)2.4H2O"], "Mg(NO3)2.6H2O": nMg2 * MW["Mg(NO3)2.6H2O"]}
    B = {"KH2PO4": nP * MW["KH2PO4"], "MgSO4.7H2O": nS * MW["MgSO4.7H2O"], "KNO3": nKNO3 * MW["KNO3"]}
    C = {"HNO3_mol": nHNO3, "NH4NO3_g": nNH4NO3 * MW["NH4NO3"]}
    ok = nMg2 >= 0 and nKNO3 >= 0 and Nrem >= 0
    tot = sum(A.values()) + sum(B.values()) + nHNO3 * MW["HNO3"] + C["NH4NO3_g"]
    return {"A_g": A, "B_g": B, "C": C, "salt_g_per_kg_dry": tot, "feasible": ok, "mol": {"Ca": nCa, "S": nS, "P": nP, "Mg2": nMg2, "KNO3": nKNO3}}

R1, R2 = recipe(1.0), recipe(I["tissue_high_factor"])
OUT["recipe_per_kg_dry"] = {"low": R1, "high": R2}

# stock composition (g/L) at the frozen concentration, same ratio at both cases
sA = sum(R1["A_g"].values()); sB = sum(R1["B_g"].values())
cA = {k: v / sA * I["stock_g_per_L"] for k, v in R1["A_g"].items()}; cB = {k: v / sB * I["stock_g_per_L"] for k, v in R1["B_g"].items()}
nh4_per_L_C = R1["C"]["NH4NO3_g"] / R1["C"]["HNO3_mol"] * I["acid_mol_per_L"]
OUT["stocks_g_per_L"] = {"A": cA, "B": cB, "C": {"HNO3_mol_per_L": I["acid_mol_per_L"], "NH4NO3_g_per_L": nh4_per_L_C}}

# K3 precipitation
def molar(conc, salt): return conc.get(salt, 0) / MW[salt]
CaA = molar(cA, "Ca(NO3)2.4H2O"); SO4B = molar(cB, "MgSO4.7H2O"); PB = molar(cB, "KH2PO4")
k3 = {"A_CaSO4": CaA * molar(cA, "MgSO4.7H2O"), "A_CaHPO4": CaA * molar(cA, "KH2PO4"), "B_CaSO4": molar(cB, "Ca(NO3)2.4H2O") * SO4B, "B_CaHPO4": molar(cB, "Ca(NO3)2.4H2O") * PB}
OUT["K3"] = {"ion_products": k3, "pass": all(v <= I["ksp"]["CaSO4"] for v in (k3["A_CaSO4"], k3["B_CaSO4"])) and all(v <= I["ksp"]["CaHPO4"] for v in (k3["A_CaHPO4"], k3["B_CaHPO4"]))}
# D1 decoy: single-part stock, all salts together at the same 200 g/L total
sAll = sA + sB; f1 = I["stock_g_per_L"] / sAll
Ca1 = R1["A_g"]["Ca(NO3)2.4H2O"] * f1 / MW["Ca(NO3)2.4H2O"]; S1 = R1["B_g"]["MgSO4.7H2O"] * f1 / MW["MgSO4.7H2O"]; P1 = R1["B_g"]["KH2PO4"] * f1 / MW["KH2PO4"]
OUT["D1"] = {"CaSO4": Ca1 * S1, "CaHPO4": Ca1 * P1, "decoy_passes": Ca1 * S1 <= I["ksp"]["CaSO4"] and Ca1 * P1 <= I["ksp"]["CaHPO4"]}

# daily use per room
rooms = {}
for g in G:
    dry = I["modules"][g]["o2_kg_d"] * I["biomass_per_o2"]
    r = {"dry_biomass_kg_d": dry}
    for case, R in (("low", R1), ("high", R2)):
        A_L = sum(R["A_g"].values()) * dry / I["stock_g_per_L"]; B_L = sum(R["B_g"].values()) * dry / I["stock_g_per_L"]
        C_L = R["C"]["HNO3_mol"] * dry / I["acid_mol_per_L"]
        r[case] = {"A_L_d": A_L, "B_L_d": B_L, "C_L_d": C_L, "salt_kg_d": R["salt_g_per_kg_dry"] * dry / 1000}
    r["tank_L_30d"] = {k: r["high"][k + "_L_d"] * I["stock_days"] for k in "ABC"}
    rooms[g] = r
OUT["rooms"] = rooms
maxhead = max(r["high"][k + "_L_d"] for r in rooms.values() for k in "ABC")
OUT["K1"] = {"max_head_L_d": maxhead, "capacity_L_d": I["head_L_h"] * 24, "pass": maxhead * I["head_margin"] <= I["head_L_h"] * 24}
OUT["K2"] = {g: rooms[g]["tank_L_30d"] for g in G}
low = sum(r["low"]["salt_kg_d"] for r in rooms.values()); high = sum(r["high"]["salt_kg_d"] for r in rooms.values())
bv = [I["crew"] * x * I["grown_kcal"] / I["full_kcal"] / 365 for x in I["bvad_kg_pp_yr"]]
OUT["K4"] = {"tissue_kg_d": [low, high], "bvad_kg_d": bv, "pass": all(low / I["consistency_factor"] <= b <= high * I["consistency_factor"] for b in bv),
             "bvad_inside_tissue_range": all(low <= b <= high for b in bv)}
OUT["mission_salt_t_500d"] = [low * 500 / 1000, high * 500 / 1000]

# residue
res = {}; tot = 0
for g in G:
    m = I["modules"][g]; sc = m["lit_area_m2"] / m["floor_m2"]
    per = {c: a * sc * I["inedible_dry_g_m2_d"][c] / 1000 for c, a in m["crops_floor_m2"].items()}
    tot += sum(per.values())
    ev = {}
    for c, pe in I["plant_every_d"][g].items():
        dry_lump = per[c] * pe; mo = I["residue_moisture"].get(c, I["residue_moisture"]["default"]); fresh = dry_lump / (1 - mo)
        L, W, H = I["bin_m"]; cap = min(L * W * H * I["bin_density_kg_m3"], I["carry_kg"])
        bins = math.ceil(fresh / cap); ev[c] = {"dry_kg": dry_lump, "fresh_kg": fresh, "bins": bins, "min": bins * I["trip_min"],
                                                 "pass": bins <= I["max_bins_event"] and bins * I["trip_min"] <= I["max_min_event"]}
    cont = {c: v for c, v in per.items() if c not in I["plant_every_d"][g]}
    res[g] = {"dry_kg_d": sum(per.values()), "by_crop": per, "events": ev, "continuous_dry_kg_d": sum(cont.values())}
OUT["residue"] = res; OUT["bin_capacity_kg"] = min(math.prod(I["bin_m"]) * I["bin_density_kg_m3"], I["carry_kg"])
OUT["C1"] = {"total": tot, "c253": I["c253_inedible_kg_d"], "pass": abs(tot - I["c253_inedible_kg_d"]) / I["c253_inedible_kg_d"] < 0.02}
OUT["K5"] = {"pass": all(e["pass"] for g in G for e in res[g]["events"].values()), "fails": [(g, c) for g in G for c, e in res[g]["events"].items() if not e["pass"]]}
OUT["K6"] = {"pass": max(I["bin_m"][:2]) * 1000 < I["hatch_mm"]}
OUT["recipes_feasible"] = R1["feasible"] and R2["feasible"]
OUT["all_pass"] = all(OUT[k]["pass"] for k in ("C1", "C2", "K1", "K3", "K4", "K5", "K6")) and not OUT["D1"]["decoy_passes"] and OUT["recipes_feasible"]
json.dump(OUT, open("results_E186.json", "w"), indent=1)
print(json.dumps({k: OUT[k] for k in ("C1", "C2", "K1", "K3", "D1", "K4", "K5", "K6", "recipes_feasible", "all_pass", "mission_salt_t_500d", "stocks_g_per_L")}, indent=1))
for g in G: print(g, json.dumps(rooms[g]), json.dumps(res[g]["events"]), round(res[g]["dry_kg_d"], 3))
