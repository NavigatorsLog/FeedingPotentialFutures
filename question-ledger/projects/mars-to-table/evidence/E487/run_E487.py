"""E-487 commons services: residue water, reserve, CO2 store and line limits. Usage: python3 run_E487.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); J = lambda p: json.load(open(os.path.join(H, p))); I = J("inputs_E487.json"); V = lambda k: I[k]["value"]
W = J(V("makeup_file")); L = J(V("liquor_file")); T = J(V("thermal_file")); O = {}
# 1 water
dry = V("residue_dry_kg_d"); wf = V("residue_water_fraction"); rw = dry * wf / (1 - wf); mk = W["C1"]["makeup"]; mb = sum(W["split"]["bound"]["makeup"].values()); food = sum(W["split"]["food_kg_d"].values())
liq = L["digestate"]["liquor_kg_d"]; res = V("reserve_usable_L"); tgt = V("reserve_target_d")
O["water"] = dict(residue_water_kg_d=round(rw, 1), makeup_printed=round(mk, 1), makeup_true=round(mk + rw, 1), makeup_with_return=round(mk + rw - liq, 1),
    makeup_true_90pct=round(mb + rw, 1), reserve_days_printed=round(res / mk, 1), reserve_days_true=round(res / (mk + rw), 1), reserve_days_true_90pct=round(res / (mb + rw), 1),
    habitat_line_kg_d=dict(printed=V("ir13_printed_kg_d"), no_return=round(mk + rw + V("galley_L_d")), with_return=round(mk + rw - liq + V("galley_L_d")), bound=round(mb + rw + V("galley_L_d"))))
O["R1"] = dict(PASS=res / (mk + rw) >= tgt)
# amendment 1: basis B, E-186's harvest moisture by crop
E6, E6i = J("../E485/tables/E186.json"), J("../E485/tables/E186_in.json"); rmB = E6i["residue_moisture"]; byc = {}
for g in E6["residue"].values():
    for c, k in g["by_crop"].items(): byc[c] = byc.get(c, 0) + k
rB = sum(k * rmB.get(c, rmB["default"]) / (1 - rmB.get(c, rmB["default"])) for c, k in byc.items()); ev = L["digestate"]["evap_kg_d"]
O["basis_B"] = dict(moisture={"wheat": rmB["wheat"], "other": rmB["default"]}, dry_total_kg_d=round(sum(byc.values()), 2), wheat_dry_kg_d=round(byc["wheat"], 2), residue_water_kg_d=round(rB, 1), makeup_kg_d=round(mk + rB, 1),
    reserve_days=round(res / (mk + rB), 1), R1_would_pass=res / (mk + rB) >= tgt, habitat_line_no_return=round(mk + rB + V("galley_L_d")), makeup_90pct=round(mb + rB, 1),
    reserve_days_90pct=round(res / (mb + rB), 1), water_to_add_for_10pct_solids_kg_d=round(rw - rB, 1), fresh_residue_kg_d=dict(A=round(dry + rw, 1), B=round(dry + rB, 1)), wheat_fresh_kg_d=dict(A=round(byc["wheat"] / (1 - wf), 1), B=round(byc["wheat"] / (1 - rmB["wheat"]), 1)))
O["both_bases_with_full_return_kg_d"] = round(mk + ev, 1)
need = tgt * (mk + rw) - res
lit = {g: v["lit_m2"] for g, v in T["rooms"].items()}; tm = {g: (50 - V("thermal_floor_L_m2")) * a for g, a in lit.items()}
opts = {"A bigger tank": dict(days=tgt, mass_kg=round(need * (1 + V("tank_kg_per_L"))), parts=0, held=None),
        "B rely on the return line": dict(days=round(res / (mk + rw - liq), 1), mass_kg=0, parts=0, held="HOLD 146 (nutrient return proven by test)"),
        "C borrow thermal-mass water": dict(days=round((res + sum(tm.values())) / (mk + rw), 1), mass_kg=0, parts=4, held=None, note="four valves and lines; tank placement is itself open (HOLD 167)"),
        "D pause harvest on reserve": dict(days=round(res / (mk - food), 1), mass_kg=0, parts=0, held=None, note="no harvest: no residue water and no food water leave")}
for o in opts.values(): o["qualifies"] = o["days"] >= tgt and o["held"] is None
opts["A bigger tank"]["note"] = "sized on basis A, so it also covers B"; opts["C borrow thermal-mass water"]["days_B"] = round((res + sum(tm.values())) / (mk + rB), 1); opts["D pause harvest on reserve"]["days_B"] = opts["D pause harvest on reserve"]["days"]
q = sorted((k for k in opts if opts[k]["qualifies"]), key=lambda k: (opts[k]["mass_kg"], opts[k]["parts"]))
O["R2"] = dict(options=opts, chosen=q[0] if q else None, decoy_B_rejected=not opts["B rely on the return line"]["qualifies"])
# 2 CO2
C = I["cabin"]; rho = C["kPa"] * 1e3 * 0.04401 / (8.314 * C["K"]); A = I["air"]; lim = V("limit_ppm")
mush = A["mushroom_kg_d"] / 24 / rho; crew1 = (A["meal_source_m3_h"] - mush) / A["crew_meal"]; src = mush + A["crew_between"] * crew1
flow = lambda Q, s: (lim - A["habitat_ppm"]) * Q / 1e6 - s                    # m3/h of CO2 that takes the room to the limit
f300 = flow(A["normal_m3_h"], src); vol = I["mill"]["box_m3"] * I["mill"]["fill_volumes"]
fneed = vol / (V("fill_limit_min") / 60); Qneed = (fneed + src) * 1e6 / (lim - A["habitat_ppm"])
O["lines"] = dict(rho_kg_m3=round(rho, 4), between_meals_ppm=round(A["habitat_ppm"] + src / A["normal_m3_h"] * 1e6), max_stuck_open_m3_h=round(f300, 2), at_meal_air_during_meal=round(flow(A["meal_m3_h"], A["meal_source_m3_h"]), 2),
    during_meal_at_normal_air=round(flow(A["normal_m3_h"], A["meal_source_m3_h"]), 2),
    mill_fill_min=round(vol / f300 * 60, 1), flow_for_limit_min=round(fneed, 2), air_needed_for_that_m3_h=round(Qneed), duct_ok=Qneed + I["spine"]["growth_trunk_m3_h"] <= I["spine"]["duct_m3_h"])
O["R4"] = dict(PASS_mill=vol / f300 * 60 <= V("fill_limit_min"))
S = I["store"]; crop = S["crop_uptake_kg_d"] * S["days"]; mill = I["mill"]["co2_kg_d_busiest"] * S["days"]; stuck = f300 * rho * 24 * V("blanket_stuck_days"); tot = crop + mill + stuck
O["store"] = dict(crops_kg=round(crop, 1), mill_kg=round(mill, 1), stuck_blanket_kg=round(stuck, 1), total_kg=round(tot, 1), requirement_kg=math.ceil(tot / 10) * 10, printed_kg=S["printed_kg"],
    delivery_kg_h=round(S["delivery_printed_kg_h"] + fneed * rho, 1))
O["R3"] = dict(PASS=tot <= S["printed_kg"])
P = I["printed"]; D = L["digestate"]
O["controls"] = dict(C1=abs(mk - P["makeup"]) < 0.05 and abs(res / mk - P["days"]) < 0.05,
    C2=[round(D["liquor_kg_d"] + D["cake_kg_d"] + D["destroyed_kg_d"], 2), round(dry / (1 - wf), 2)], C2_ok=abs((D["liquor_kg_d"] + D["cake_kg_d"] + D["destroyed_kg_d"]) / (dry / (1 - wf)) - 1) < 0.03,
    C3=abs(A["habitat_ppm"] + A["meal_source_m3_h"] / A["normal_m3_h"] * 1e6 - P["endless_meal_ppm"]) < 1, C4="E486" in V("thermal_file") and T["controls"]["all_pass"], C5=abs(sum(byc.values()) - dry) < 0.05)
O["controls"]["all_pass"] = all(O["controls"][k] for k in ("C1", "C2_ok", "C3", "C4", "C5"))
json.dump(O, open(sys.argv[1], "w"), indent=1); print(json.dumps(O, indent=1))
