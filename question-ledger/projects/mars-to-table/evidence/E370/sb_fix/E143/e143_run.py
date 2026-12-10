import json, math
I = json.load(open("inputs_frozen.json")); R = {}
ax = lambda d, L: d["basic_kg"] + d["per_10mm_kg"] * L * 100
c = I["control_ELGD_TB_120_1000"]; pred = c["basic_g"] + c["per_10mm_g"] * c["stroke_mm"] / 10
R["M0"] = dict(predicted_g=pred, catalog_g=c["product_g"], pass_=abs(pred / c["product_g"] - 1) <= 0.01)
G = I["gantry_geometry"]; F = I["factors_CL"]; T = I["festo_ELGT_BS"]; Z = I["festo_ELGD_BS"]
def gantry(i):
    rails = 2 * ax(T[F["rail_size"][i]], G["rail_len_m"]); bridge = ax(T["160"], G["bridge_len_m"]) * F["bridge_stiffening"][i]
    z = ax(Z[F["z_size"][i]], G["z_stroke_m"]); mot = F["motors"] * F["motor_kg_each"][i]; car = F["carrier_kg_per_m"][i] * F["carrier_len_m"]; br = F["brackets"] * F["bracket_kg"][i]
    return dict(rails=round(rails, 1), bridge=round(bridge, 1), z=round(z, 1), motors=mot, carriers=round(car, 1), brackets=br, total=round(rails + bridge + z + mot + car + br, 1))
R["M1"] = dict(low=gantry(0), high=gantry(1), e132_kg=I["e132_L"]["gantry_kg"], vention_cross_check_per_m=round(I["vention_38m_rp_axis_kg"] / 3.8, 1))
E = I["elevator"]; el = [round(ax(Z[E["size"]], E["lift_m"]) + E["motor_kg"] + E["fork_kg"][i] + E["frame_kg"][i], 1) for i in (0, 1)]
R["M2"] = dict(each_kg=el, eight_kg=[round(8 * x, 1) for x in el], e132_eight_kg=I["e132_L"]["elevators_kg"])
L = I["e132_L"]; room = [R["M1"]["low"]["total"] + R["M2"]["eight_kg"][0] + L["other_kg"][0], R["M1"]["high"]["total"] + R["M2"]["eight_kg"][1] + L["other_kg"][1]]
tot = [round(L["rooms"] * r) for r in room]; old = [L["rooms"] * (L["gantry_kg"][i] + L["elevators_kg"][i] + L["other_kg"][i]) for i in (0, 1)]
kgm2 = [round(t / L["crop_m2"], 2) for t in tot]
R["M3"] = dict(room_kg=[round(r) for r in room], four_rooms_kg=tot, e132_four_rooms_kg=old, within_budget=[t <= L["budget_kg"] for t in tot], kg_per_m2=kgm2,
               moon_pays=[k <= L["breakeven_kg_m2"]["moon"] for k in kgm2], mars_pays=[k <= L["breakeven_kg_m2"]["mars"] for k in kgm2])
mx = R["M1"]["high"]["bridge"] + R["M1"]["high"]["z"] + I["moving_mass_kg"]["z_payload_tool"]; zm = I["moving_mass_kg"]["z_payload_tool"] + I["moving_mass_kg"]["z_axis_moving"][1]
P = {}
for k, g in I["g"].items():
    px = mx * I["accel_m_s2"] * I["speeds_m_s"]["xy"]; pz = zm * (g + I["accel_m_s2"]) * I["speeds_m_s"]["z"]
    P[k] = dict(x_W=round(px), z_W=round(pz), peak_kW=round((px + pz) / I["drive_eff"] / 1000, 2), pass_=(px + pz) / I["drive_eff"] / 1000 <= 1.5)
R["P1"] = dict(x_moving_kg=round(mx, 1), z_moving_kg=zm, cases=P)
E132 = json.load(open("../E132/results_E132.json"))["rooms"]; C = I["cell_reliability"]; rel = {}
for n, r in E132.items():
    ops = r["nominal"]["harvests_per_day"] * I["ops_per_tray"]
    stops = [ops / (C["mttf_min"] * 60 / cs) for cs in C["factory_cycle_s"]]
    mins = [s * I["stop_min"] for s in stops]
    rel[n] = dict(ops_per_day=round(ops, 1), stops_per_day=[round(s, 3) for s in sorted(stops)], crew_min_per_day=[round(m, 1) for m in sorted(mins)],
                  days_between_stops=[round(1 / s, 1) for s in sorted(stops, reverse=True)], pass_=max(mins) / 60 <= I["maint_allow_h"][1])
R["R1"] = rel
g = I["rail"]
def clear(xc, top, w):
    xo = xc + w / 2
    if xo >= g["Rr"]: return -9.0
    return round(g["Rr"] * 0 + math.sqrt(g["Rr"] ** 2 - xo ** 2) + g["FB"] - top, 3)
R["G1"] = dict(control_centreline_m=clear(g["x_c"], g["top_m"], 0), outer_edge_m=clear(g["x_c"], g["top_m"], g["w_m"]), decoy_3p60_m=clear(3.60, g["top_m"], g["w_m"]))
R["G1"]["control_pass"] = abs(R["G1"]["control_centreline_m"] - 0.06) <= 0.01
R["G1"]["decoy_fails"] = R["G1"]["decoy_3p60_m"] < g["clear_m"]
R["G1"]["pass"] = R["G1"]["outer_edge_m"] >= g["clear_m"]
xo = math.sqrt(g["Rr"] ** 2 - (g["top_m"] - g["FB"] + g["clear_m"]) ** 2); xcA = xo - g["w_m"] / 2
topB = math.sqrt(g["Rr"] ** 2 - (g["x_c"] + g["w_m"] / 2) ** 2) + g["FB"] - g["clear_m"]; underB = topB - 0.12 - g["bridge_depth_m"] + 0.12
R["G1"]["option_A"] = dict(rail_centre_m=round(xcA, 3), moved_in_m=round(g["x_c"] - xcA, 3), travel_x_m=round(6.6 - 2 * (g["x_c"] - xcA), 2))
R["G1"]["option_B"] = dict(rail_top_m=round(topB, 3), lowered_m=round(g["top_m"] - topB, 3), under_bridge_m=round(2.32 - (g["top_m"] - topB), 3), ok=2.32 - (g["top_m"] - topB) >= g["min_under_bridge_m"])
def cl(o):
    if isinstance(o, dict): return {k.rstrip("_"): cl(v) for k, v in o.items()}
    if isinstance(o, list): return [cl(x) for x in o]
    return o
json.dump(cl(R), open("results_E143.json", "w"), indent=1); print(json.dumps(cl(R), indent=1))
