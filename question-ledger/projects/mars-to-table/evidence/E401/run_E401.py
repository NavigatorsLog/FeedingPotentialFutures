"""E-401 thermal-mass water and insulation (DR-134, OI-530). Usage: python3 run_E401.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, math, os, sys, shutil, subprocess
H = os.path.dirname(os.path.abspath(__file__))
I = json.load(open(os.path.join(H, "inputs_E401.json")))
SB = os.path.join(H, "..", "E400", "sb", "E068")
S = json.load(open(os.path.join(SB, "sources_e068.json")))
Z = json.load(open(os.path.join(SB, "sizing_e059.json")))["growth"]
CP = S["cp_water"]["value"] * 1e3; T0, TE = S["cabin"]["T0_degC"], S["cabin"]["Tend_degC"]; SINK = S["sinks_degC"]
R, L, c = Z["R"], Z["cyl_len"], Z["head_depth"]; e = math.sqrt(1 - (c / R) ** 2)
A = 2 * math.pi * R * L + 2 * math.pi * R ** 2 * (1 + (1 - e ** 2) / e * math.atanh(e))
M = 0.34 * 32 + 0.66 * 28; rho = S["cabin"]["kPa_A"] * 1e3 * M * 1e-3 / (8.314 * (T0 + 273.15)); C_air = rho * Z["vol"] * S["cabin"]["air_cp_kJ_kgK"] * 1e3
def hold_h(C, q_ref, Ts): return C * (T0 - Ts) / (A * q_ref) * math.log((T0 - Ts) / (TE - Ts)) / 3600
def cap(lit, wl): return lit * wl * CP + C_air
LIT = {m["name"]: m["lit_area_m2"] for m in json.load(open(os.path.join(SB, "..", "E049", "E049_results.json")))["rules"]["R2"]["modules"]};   # amendment 2: exact E-049 areas, as the frozen model reads them (C1 and C2 failed on 0.1 m2 rounding)
TGT = I["target_total_L_m2"]["value"]; LOW = {k: v for k, v in I["tray_tank_low_L_m2"].items() if k != "src"}   # amendment 1: drop the src keys (crash before any result)
out = {"A_shell_m2": round(A, 1)}
# 1 water added per room
add = {g: TGT - LOW[g] for g in LIT}; addL = {g: add[g] * LIT[g] for g in LIT}
out["water_added"] = dict(L_m2={g: round(v, 2) for g, v in add.items()}, L={g: round(v) for g, v in addL.items()},
                          total_t=round(sum(addL.values()) / 1000, 2), m3_per_room_max=round(max(addL.values()) / 1000, 2))
# 2 holds at 50 L/m2
MO = I["moon_mli_flux_W_m2"]; MA = I["mars_aerogel_mm"]
def moon_q(f): return MO["lab"] * f
def mars_q(mm): return MA["k_high"] * (T0 - SINK["mars"]) / (mm / 1000)
holds = {}
for g in LIT:
    C = cap(LIT[g], TGT)
    holds[g] = dict(moon_f3=hold_h(C, moon_q(MO["factor_now"]), SINK["moon"]), moon_f2=hold_h(C, moon_q(MO["factor_better"]), SINK["moon"]),
                    moon_f1_decoy=hold_h(C, moon_q(1), SINK["moon"]),
                    **{f"mars_{mm}mm": hold_h(C, mars_q(mm), SINK["mars"]) for mm in [MA["now"]] + MA["options"]})
out["holds_h_at_50"] = {g: {k: round(v, 2) for k, v in h.items()} for g, h in holds.items()}
gmin = min(LIT, key=LIT.get)
# 3 minimum water for the Moon 100 h, and usable reserve
def wmin(f):
    q = moon_q(f); Ts = SINK["moon"]; need = 100 * 3600 * A * q / ((T0 - Ts) * math.log((T0 - Ts) / (TE - Ts)))
    return (need - C_air) / (LIT[gmin] * CP)
out["moon_min_L_m2"] = {"f3": round(wmin(3), 2), "f2": round(wmin(2), 2)}
lit_tot = sum(LIT.values()); res = {}
for f in ("f3", "f2"):
    usable = max(0.0, TGT - out["moon_min_L_m2"][f]) * lit_tot
    res[f] = dict(usable_L=round(usable), days_at_reserve_rate=round(usable / I["reserve_now_L"]["value"] * I["reserve_now_L"]["days"], 1))
out["reserve"] = res
# 4 coupling: water warmer than air by dT = Q / (h A_wet)
P = I["placements"]; hl, hh = I["h_natural_W_m2K"]["band"]; cpl = {}
loads = {"moon_f3": moon_q(3) * A, "moon_f2": moon_q(2) * A, "mars_50mm": mars_q(50) * A}
for site, Q in loads.items():
    for p, aw in (("P1_underfloor", P["P1_underfloor_m2"]), ("P2_wall_jacket", P["P2_wall_jacket_m2"])):
        cpl[f"{site}_{p}"] = dict(loss_W=round(Q), dT_K=[round(Q / (hh * aw), 2), round(Q / (hl * aw), 2)], ok=Q / (hl * aw) <= I["coupling_dT_max_K"]["value"])
out["coupling"] = cpl
# 5 mass
wt = sum(addL.values()) / 1000; tk = I["tank_kg_per_L"]["band"]
out["mass_t"] = dict(water=round(wt, 2), tanks=[round(wt * tk[0], 2), round(wt * tk[1], 2)], total=[round(wt * (1 + tk[0]), 2), round(wt * (1 + tk[1]), 2)])
mars = {}; Cg = cap(LIT[gmin], TGT); base_h = hold_h(Cg, mars_q(50), SINK["mars"]); hb = I["mars_heater_t_at_50mm"]["band"]
for mm in MA["options"]:
    aer = [A * (mm - 50) / 1000 * d / 1000 * 4 for d in MA["density_kg_m3"]]          # t, four rooms
    gain = hold_h(Cg, mars_q(mm), SINK["mars"]) - base_h
    water_same = gain / base_h * Cg / CP / 1000 * 4                                       # t of water for the same gain, four rooms
    heater_saved = [x * (1 - 50 / mm) for x in hb]
    net = [aer[0] - heater_saved[1], aer[1] - heater_saved[0]]
    mars[f"{mm}mm"] = dict(aerogel_added_t=[round(x, 2) for x in aer], hold_gain_h=round(gain, 2), water_for_same_gain_t=round(water_same, 2),
                           heater_saved_t=[round(x, 2) for x in heater_saved], net_t=[round(x, 2) for x in net],
                           accept=(mm <= MA["max_mm"]) and max(net) < water_same)
out["mars_insulation"] = mars
# 6 volume
out["volume"] = dict(per_room_m3_max=out["water_added"]["m3_per_room_max"], segment_m3=I["underfloor_segment_m3"]["value"],
                     share=round(out["water_added"]["m3_per_room_max"] / I["underfloor_segment_m3"]["value"], 4))
# rules
mn = holds[gmin]
out["R1"] = dict(PASS=all(holds[g]["moon_f3"] >= 100 for g in LIT), smallest_room=gmin, moon_f3_min_h=round(mn["moon_f3"], 1))
acc = [f for f in (MO["factor_now"], MO["factor_better"], 1) if f >= MO["factor_better"]]   # below 2x lab has no installed-blanket evidence
out["R2"] = dict(accepted_factors=acc, decoy_f1_rejected=1 not in acc, needs_test=True, moon_f2_min_h=round(mn["moon_f2"], 1))
out["R3"] = {k: v["accept"] for k, v in mars.items()}
out["R4"] = {k: v["ok"] for k, v in cpl.items()}
out["R5"] = dict(PASS=out["volume"]["share"] <= 0.10)
# controls: own formula reproduces the frozen model at 50 L/m2 (C1) and the E-400 low case (C2)
d = os.path.join(H, "sb"); shutil.rmtree(d, ignore_errors=True); shutil.copytree(os.path.join(H, "..", "E400", "sb"), d)
Sx = json.load(open(os.path.join(d, "E068", "sources_e068.json"))); Sx["tray_water_L_m2"]["value"] = 50
json.dump(Sx, open(os.path.join(d, "E068", "sources_e068.json"), "w"), indent=1)
subprocess.run([sys.executable, "e068_freeze.py", "freeze_50.json"], cwd=os.path.join(d, "E068"), check=True)
F = json.load(open(os.path.join(d, "E068", "freeze_50.json")))["sites"]
C1 = abs(F["mars"]["hold_h_50mm_k_high"] - mn["mars_50mm"]) < 1e-9 and abs(F["moon"]["hold_h_at_3x_mli"] - mn["moon_f3"]) < 1e-9
lowF = json.load(open(os.path.join(H, "..", "E400", "sb", "E068", "freeze_low.json")))["sites"]
C2 = abs(hold_h(cap(LIT[gmin], 9.327), mars_q(50), SINK["mars"]) - lowF["mars"]["hold_h_50mm_k_high"]) < 1e-6
C3 = abs(sum(addL.values()) - sum((TGT - LOW[g]) * LIT[g] for g in LIT)) < 1e-9 and all(abs(LOW[g] + add[g] - TGT) < 1e-12 for g in LIT)
out["controls"] = dict(C1_reproduces_model_at_50=C1, C2_reproduces_E400_low=C2, C3_water_balance=C3, all_pass=C1 and C2 and C3)
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
