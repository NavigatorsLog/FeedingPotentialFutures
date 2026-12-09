"""E-049: dimensioned layout of the P9 food system (REQ-014) with mill and mushroom module sizing (OI-80). Implements E049_preregistration.md."""
import json, hashlib, math
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
I = json.load(open("inputs_frozen.json"))
A = json.load(open("../E046/E046_partA_results.json")); P = A["rules"]["R2"]["P9"]; area = A["rules"]["R2"]["area_by_crop_P9"]; x = A["P9_final"]["x"]
E5 = json.load(open("../E032/e005_inputs_frozen.json")); C = dict(E5["from_E004"]["from_E003"]["from_E002"]["crops"]); C.update(E5["new_crops"])
LT = E5["from_E004"]["from_E003"]["from_E002"]["lighting"]; FLOW = E5["bvad_table_4_91_flows"]
K = json.load(open("../E034/e032_inputs_frozen.json")); SF = K["site_factors"]["moon_fission"]; VOLF = K["growth"]["unshielded_vol_kg_m3"]
E35 = json.load(open("../E035/inputs_frozen.json")); EM = E35["evac_model"]; RQ = E35["req026"]
E15 = json.load(open("../E015/E015_results.json"))["cases"]["nominal"]
E48 = json.load(open("../E048/E048_results.json"))
VR = I["volume_rule"]; MD = I["modules"]; CM = I["commons"]; CREW = I["crew"]
half = lambda v, s=0.5: math.ceil(v / s - 1e-9) * s

# R1 crop floor
floor_c = {c: area[c] / VR["levels"][c] / (1 - VR["aisle_frac"]) for c in area}
growth_floor = sum(floor_c.values()); total_floor = growth_floor * (1 + VR["service_frac"])
vol_check = total_floor * VR["room_height_m"] / P["volume"] - 1
W = MD["width_m"]; n = MD["growth_modules"]; Lg = half(total_floor / n / W)
cap_growth = W * Lg / (1 + VR["service_frac"])
R1 = dict(floor_by_crop_m2=floor_c, growth_floor_m2=growth_floor, total_floor_m2=total_floor, volume_check_vs_P9=vol_check,
          growth_module_m=[W, Lg], growth_module_floor_m2=W * Lg, growth_capacity_per_module_m2=cap_growth, spare_floor_frac=n * W * Lg / total_floor - 1)
assert abs(vol_check) < 1e-9, vol_check

# R2 allocation and per-module infrastructure
dli = {c: (28 if c == "kale" else C[c]["dli_mol_m2_d"]) for c in area}
kw_m2 = {c: dli[c] / (LT["led_efficacy_umol_per_J"] * 1e-6 * LT["delivery_fraction"]) / 3.6e6 / 24 for c in area}
tr_m2 = {c: (1.77 if c == "kale" else FLOW["transpiration_kg_m2_d"][c]) for c in area}
o2_m2 = {c: (7.19 if c == "kale" else FLOW["o2_g_m2_d"][c]) for c in area}
nl_d = E48["nonlighting_kW_per_m2"]["design"]; nl_t = E48["nonlighting_kW_per_m2"]["target"]
mods = [dict(name=f"G{i+1}", crops={}) for i in range(n)]; i = 0; room = cap_growth
for c in MD["crop_fill_order"]:
    rem = floor_c[c]
    while rem > 1e-9:
        take = min(rem, room); mods[i]["crops"][c] = mods[i]["crops"].get(c, 0) + take; rem -= take; room -= take
        if room <= 1e-9 and i < n - 1: i += 1; room = cap_growth
        elif room <= 1e-9 and rem > 1e-9: raise SystemExit("crops do not fit")
for m in mods:
    a = {c: f / floor_c[c] * area[c] for c, f in m["crops"].items()}   # crop (lit) area in module
    m.update(lit_area_m2=sum(a.values()), growth_floor_m2=sum(m["crops"].values()), service_floor_m2=W * Lg - sum(m["crops"].values()),
             lighting_kW=sum(a[c] * kw_m2[c] for c in a), transp_kg_d=sum(a[c] * tr_m2[c] for c in a), o2_kg_d=sum(a[c] * o2_m2[c] for c in a) / 1000)
    m["design_kW"] = m["lighting_kW"] + nl_d * m["lit_area_m2"]; m["target_kW"] = m["lighting_kW"] + nl_t * m["lit_area_m2"]
    m["heat_rejection_kW_design"] = m["design_kW"]
tot = {k: sum(m[k] for m in mods) for k in ["lit_area_m2", "lighting_kW", "design_kW", "target_kW", "transp_kg_d", "o2_kg_d"]}
ref = dict(lit_area_m2=P["area"], lighting_kW=P["lighting"], design_kW=P["design_kW"], target_kW=P["target_kW"], transp_kg_d=P["transp_bvad"] * 1000, o2_kg_d=P["o2_bvad"])
cons = {k: tot[k] / ref[k] - 1 for k in tot}
R2 = dict(modules=mods, totals=tot, reference=ref, conservation=cons, conservation_ok=all(abs(v) <= 0.001 for v in cons.values()))

# R3 commons zones
dining_m3 = CM["dining"]["m3_per_4_crew"] / 4 * CREW; dining_low_m3 = CM["dining"]["low_m3_per_crew"] * CREW
z = {}
z["dining"] = dict(m3=dining_m3, floor=dining_m3 / VR["room_height_m"])
g = CM["galley"]; gfp = E15["volume_m3"]["galley_equipment"] / g["counter_height_m"]; z["galley_and_processing"] = dict(m3=E15["volume_m3"]["galley_equipment"], floor=gfp * (1 + g["aisle_per_counter_depth"]))
s = CM["stores"]; bridge_m3 = s["bridge_t"] * 1000 * s["iss_pack_m3_per_kg"] * s["stowage_factor"]; st_m3 = E15["volume_m3"]["storage"] + bridge_m3
z["stores"] = dict(m3=st_m3, bridge_m3=bridge_m3, floor=st_m3 / s["rack_height_m"] / (1 - VR["aisle_frac"]))
r = CM["residue_loop"]; ined_g = P["inedible"] * 1000; bio_m3 = ined_g / r["bioreactor_loading_g_L_d"] / 1000
ox_load = r["oxidized_frac"] * P["inedible"]; ox_kw = r["oxidizer_kwe"] * ox_load / r["oxidizer_rated_kg_d"]
res_m3 = bio_m3 + r["oxidizer_m3"] + r["oga_units"] * r["oga_m3"]
z["residue_loop"] = dict(m3=res_m3, bioreactor_m3=bio_m3, kW=bio_m3 * r["bioreactor_kw_per_m3"] + ox_kw, floor=res_m3 / 2.0 / (1 - VR["aisle_frac"]))
mu = CM["mushroom"]; fresh_kg = mu["fresh_g_pp_d"] * CREW / 1000
def mush(be):
    dry = fresh_kg / be; blocks = math.ceil(dry * mu["cycle_days"] / (mu["block_wet_kg"] * (1 - mu["moisture"])))
    fl = blocks * mu["block_footprint_m2"] / mu["tiers"] / (1 - VR["aisle_frac"]) + mu["equipment_floor_m2"]
    wet = dry / (1 - mu["moisture"]); heat_kW = wet * mu["cp_kJ_kgK"] * mu["pasteurize_dT_K"] / mu["heater_eff"] / 86400
    return dict(dry_substrate_kg_d=dry, blocks=blocks, floor=fl, m3=fl * VR["room_height_m"], kW=heat_kW + mu["fans_humidifier_kW"])
mN = mush(mu["be_nominal"]); mL = mush(mu["be_low"])
straw = area["wheat"] * mu["straw_dry_g_m2_d_wheat"] / 1000 + x["wheat_milled"] * CREW * mu["bran_per_g_milled"] / 1000
z["mushroom_room"] = dict(m3=mN["m3"], floor=mN["floor"], kW=mN["kW"])
zone_floor = sum(v["floor"] for v in z.values()); need = zone_floor * (1 + CM["circulation_allowance"])
Lc = half(need / W)
R3 = dict(zones=z, zone_floor_m2=zone_floor, need_with_circulation_m2=need, commons_module_m=[W, Lc], commons_floor_m2=W * Lc,
          dining_low_m3=dining_low_m3, galley_kW=E15["power_kw"]["total"], commons_kW=E15["power_kw"]["total"] + z["residue_loop"]["kW"] + mN["kW"])

# R4 REQ-026 (E-035 model)
def t_evac(path, hatches, site, case):
    v = EM["walk_speed_m_s"][site][case]; sh = EM["hatches"]["s_per_hatch_" + case]
    return EM["alert_latency_min"][case] + EM["safing_min"][case] + path / (v * 60) + hatches * sh / 60
C1 = dict(moon=t_evac(150, 4, "moon", "conservative"), mars=t_evac(150, 4, "mars", "conservative")); assert all(abs(v - 24.0) < 1e-9 for v in C1.values()), C1
k, cn = MD["routing_factor"], MD["connector_m"]
# bays along the spine (8 m pitch): bay 1 commons + G1, bay 2 G2 + G3, bay 3 G4 (one side open for growth or an A2 precursor dock) [CL]
bays = {"C": 1, "G1": 1, "G2": 2, "G3": 2, "G4": 3}; nb = max(bays.values()); spine_L = nb * MD["bay_pitch_m"]
lens = {"C": Lc, "G1": Lg, "G2": Lg, "G3": Lg, "G4": Lg}
R4 = {}
for mname, b in bays.items():
    path = (b * MD["bay_pitch_m"] + MD["spine_width_m"] / 2 + lens[mname]) * k + cn; hat = 3
    t = {f"{s_}|{c_}": t_evac(path, hat, s_, c_) for s_ in ("moon", "mars") for c_ in ("nominal", "conservative")}
    ok = path <= RQ["path_max_m"] and hat <= RQ["hatches_max"] and all(t[f"{s_}|nominal"] <= RQ["target_min"] and t[f"{s_}|conservative"] <= RQ["limit_min"] for s_ in ("moon", "mars"))
    R4[mname] = dict(path_m=path, hatches=hat, times_min=t, passes=ok)
N1_hatches = (n + 1 - 1) + 3; N1 = dict(L2_hatches=N1_hatches, fails=N1_hatches > RQ["hatches_max"])
# R5 OI-80 ESM (moon fission, unshielded, design)
pt = SF["power_kg_kwe"] + SF["thermal_kg_kwth"]; mill = I["mill"]
mill_h = x["wheat_milled"] * CREW / 1000 / mill["rate_kg_h"]; mill_avg_kW = mill["kw"] * mill_h / 24
esm_mill = (mill["kg"] + mill["m3"] * VOLF + mill_avg_kW * pt) / 1000
esm_mush = (I["mushroom_equipment_kg"]["value"] + mN["m3"] * VOLF + mN["kW"] * pt) / 1000
R5 = dict(mushroom_nominal=mN, mushroom_low_be=mL, straw_bran_dry_kg_d=straw, supply_ok_nominal=straw >= mN["dry_substrate_kg_d"], supply_ok_low=straw >= mL["dry_substrate_kg_d"],
          mushroom_g_pp_at_low_be_if_supply_bound=min(mu["fresh_g_pp_d"], straw * mu["be_low"] * 1000 / CREW),
          mill_h_day=mill_h, mill_avg_kW=mill_avg_kW, esm_t=dict(mill=esm_mill, mushroom=esm_mush, total=esm_mill + esm_mush, vs_P9_moon_fission_U_design_t=117.12, pct=(esm_mill + esm_mush) / 117.12))
# R6 layout volume vs ESM basis
h = VR["room_height_m"]; v_growth = n * W * Lg * h; v_comm = W * Lc * h; v_spine = spine_L * MD["spine_width_m"] * h
basis = P["volume"] + E15["volume_m3"]["total"]
extra = v_growth + v_comm + v_spine - basis
R6 = dict(growth_modules_m3=v_growth, commons_m3=v_comm, spine_m3=v_spine, layout_total_m3=v_growth + v_comm + v_spine, esm_basis_m3=basis, extra_m3=extra,
          extra_esm_t=extra * VOLF / 1000, extra_pct_of_117t=extra * VOLF / 1000 / 117.12, spine_m=[spine_L, MD["spine_width_m"]])
pred = dict(P1=all(max(R4[m]["times_min"]["moon|conservative"], R4[m]["times_min"]["mars|conservative"]) < 22 for m in R4), P2=Lc < Lg, P3=not R5["supply_ok_low"])
success = all(R4[m]["passes"] for m in R4) and R2["conservation_ok"] and need <= W * Lc
out = dict(input_hash=H("inputs_frozen.json"), prereg_hash=H("E049_preregistration.md"), script_hash=H(__file__), controls=dict(C1=C1, N1=N1),
           rules=dict(R1=R1, R2=R2, R3=R3, R4=R4, R5=R5, R6=R6), predictions=pred, success_before_check=success)
json.dump(out, open("E049_results.json", "w"), indent=1, default=float)
print("module", W, "x", Lg, "commons", W, "x", Lc, "spare", round(R1["spare_floor_frac"], 4), "cons", {k: round(v, 6) for k, v in cons.items()})
print({m: (round(R4[m]["path_m"], 1), round(R4[m]["times_min"]["moon|nominal"], 2), round(R4[m]["times_min"]["moon|conservative"], 2), R4[m]["passes"]) for m in R4})
print("zones", {k: round(v["floor"], 2) for k, v in z.items()}, "need", round(need, 1))
print("mush", {k: round(v, 3) if isinstance(v, float) else v for k, v in mN.items()}, "straw", round(straw, 3), "low", mL["dry_substrate_kg_d"])
print("R5 esm", R5["esm_t"], "R6", {k: round(v, 2) if isinstance(v, float) else v for k, v in R6.items()})
print("pred", pred, "N1", N1, "success", success)
