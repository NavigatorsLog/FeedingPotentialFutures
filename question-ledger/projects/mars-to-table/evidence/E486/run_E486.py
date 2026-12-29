"""E-486 freeze-protection water per room on the refitted plan (OI-592). Usage: python3 run_E486.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); J = lambda p: json.load(open(os.path.join(H, p)))
I = J("inputs_E486.json"); T = I["thermal"]
Z = J(I["room_file"]["value"])["growth"]; ROOMS = J(I["rooms_file"]["value"])["rules"]["R2"]["modules"]
TR = J(I["tray_file"]["value"])["crops"]; CL = {k: v["area_m2"] for k, v in J(I["crop_lit_file"]["value"])["crops"].items()}
R, L, c = Z["R"], Z["cyl_len"], Z["head_depth"]; e = math.sqrt(1 - (c / R) ** 2)
A = 2 * math.pi * R * L + 2 * math.pi * R ** 2 * (1 + (1 - e ** 2) / e * math.atanh(e))
M = 0.34 * 32 + 0.66 * 28; rho = T["kPa"] * 1e3 * M * 1e-3 / (8.314 * (T["T0"] + 273.15)); C_air = rho * Z["vol"] * T["air_cp"] * 1e3
CP = T["cp_kJ_kgK"] * 1e3; TGT = I["target_L_m2"]["value"]; TANK = I["tank_L"]["value"]
def hold(litres, q, Ts): return (litres * CP + C_air) * (T["T0"] - Ts) / (A * q) * math.log((T["T0"] - Ts) / (T["Tend"] - Ts)) / 3600
moon = lambda w, f=T["moon_factor"]: hold(w, T["moon_lab_W_m2"] * f, T["moon_sink"])
mars = lambda w: hold(w, T["k_high"] * (T["T0"] - T["mars_sink"]) / (T["mars_mm"] / 1000), T["mars_sink"])
def lit_by_room(rooms):
    tot = {}
    for m in rooms:
        for k, v in m["crops"].items(): tot[k] = tot.get(k, 0) + v
    return {m["name"]: {k: v * CL[k] / tot[k] for k, v in m["crops"].items()} for m in rooms}
def tray(cr, case): return sum(a * TR[k]["tray_water_L_m2_" + case] for k, a in cr.items())
def c3(litc):
    return all(abs(sum(litc[m["name"]].values()) - m["lit_area_m2"]) < 0.01 for m in ROOMS) and \
        all(abs(sum(tray(litc[g], s) for g in litc) - sum(CL[k] * TR[k]["tray_water_L_m2_" + s] for k in CL)) < 1e-6 for s in ("low", "high"))
LC = lit_by_room(ROOMS); LIT = {m["name"]: m["lit_area_m2"] for m in ROOMS}
REC = {k: v for k, v in I["recorded_added_L"].items() if k != "src"}
out = {"A_shell_m2": round(A, 1), "rooms": {}}
for g in LIT:
    lo, hi = tray(LC[g], "low"), tray(LC[g], "high"); add = max(0, TGT * LIT[g] - lo - TANK)
    out["rooms"][g] = dict(lit_m2=round(LIT[g], 2), tray_low_L=round(lo), tray_high_L=round(hi), tray_low_L_m2=round(lo / LIT[g], 2),
        recorded_added_L=REC[g], recorded_total_L_m2=round((REC[g] + lo + TANK) / LIT[g], 2), recorded_moon_h=round(moon(REC[g] + lo + TANK), 1),
        recorded_moon_h_tank_empty=round(moon(REC[g] + lo), 1),
        added_L=round(add), added_L_m2=round(add / LIT[g], 2), moon_h=round(moon(add + lo + TANK), 1), moon_f2_h=round(moon(add + lo + TANK, T["moon_factor_better"]), 1),
        mars_h=round(mars(add + lo + TANK), 2), moon_h_tank_empty=round(moon(add + lo + I["tank_low_L"]["value"]), 1),
        min_total_L_for_100h=round((I["hold_floor_h"]["value"] / moon(0) * C_air - C_air) / CP), underfloor_share=round(add / 1000 / I["underfloor_m3"]["value"], 4))
o = out["rooms"]; w = sum(v["added_L"] for v in o.values()) / 1000; tk = I["tank_kg_per_L"]["band"]
out["total"] = dict(added_t=round(w, 2), recorded_t=round(sum(REC.values()) / 1000, 2), with_tanks_t=[round(w * (1 + x), 2) for x in tk],
    recorded_with_tanks_t=[round(sum(REC.values()) / 1000 * (1 + x), 2) for x in tk], largest_added=max(o, key=lambda g: o[g]["added_L"]))
# what the first plan's rooms really held: same crops per room as the first plan is not recorded per crop here except G4 (wheat only)
FP = I["first_plan_lit_m2"]; wl = TR["wheat"]["tray_water_L_m2_low"]
out["first_plan_G4_own_trays"] = dict(total_L_m2=round((REC["G4"] + wl * FP["G4"] + TANK) / FP["G4"], 2), moon_h=round(moon(REC["G4"] + wl * FP["G4"] + TANK), 1),
    note="G4 is wheat only on both plans")
out["R1"] = dict(PASS=all(v["recorded_moon_h"] >= I["hold_floor_h"]["value"] for v in o.values()), rooms_below=[g for g in o if o[g]["recorded_moon_h"] < 100])
out["R2"] = dict(PASS=all(v["moon_h"] >= I["hold_floor_h"]["value"] for v in o.values()))
out["R3"] = dict(PASS=all(v["underfloor_share"] <= 0.10 for v in o.values()))
E4 = J("../E401/results_E401.json")["holds_h_at_50"]; ta = sum(CL.values()); E400 = J(I["tray_file"]["value"])["R6"]["tray_L_m2"]
C1d = {g: [round(moon(TGT * FP[g]) - E4[g]["moon_f3"], 3), round(mars(TGT * FP[g]) - E4[g]["mars_50mm"], 3)] for g in E4}
C1 = all(abs(x) <= 0.05 + 1e-9 for v in C1d.values() for x in v)
C2 = all(abs(sum(CL[k] * TR[k]["tray_water_L_m2_" + s] for k in CL) / ta - E400[i]) < 0.001 for i, s in enumerate(("low", "high")))
D = json.loads(json.dumps(LC)); D["G4"]["white_potato"] = D["G1"].pop("white_potato")
out["controls"] = dict(C1_reproduces_E401=C1, C1_differences_h=C1d, C2_reproduces_E400=C2, C3_rooms_match=c3(LC), decoy_rejected=not c3(D))
out["controls"]["all_pass"] = C1 and C2 and c3(LC) and not c3(D)
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
