"""E-538 A1. python3 run_E538_A1.py inputs_E538.json OUT.json [E533 inputs]   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, math
I = json.load(open(sys.argv[1])); I["cover"]["gap_mm"] = 1.0; O = {"amended": "A1"}; c, R = I["cover"], I["cover_rules"]
def cover(kg, g, held=True):
    a = math.radians(c["open_deg"]); arm = c["l"] / 2; tq = kg * g * arm * math.cos(a) + c["spring_Nm"]; J = kg * c["l"] ** 2 / 3; T = 6.; w = 1.5 * a / T   # damped: 6 s, fastest at 1.5 times the mean
    lift = (kg * g * arm + c["spring_Nm"]) / c["handle_from_hinge_m"]
    return dict(shuts=bool(held and tq > 2 * c["friction_Nm"]), torque_Nm=tq, close_s=T if held else None, lift_N=lift, edge_J=.5 * J * w * w, start_N=lift * 1.25, opens_at_kPa=(kg * g * arm + c["spring_Nm"]) / (c["w"] * c["l"] * arm) / 1000, magnet_ok=I["magnet"]["hold_N"] * I["magnet"]["at_m"] > 1.5 * tq)
kg = c["w"] * c["l"] * c["panel_kg_m2"] + c["frame_kg"]; gap = 2 * 2 * (c["w"] + c["l"]) * c["gap_mm"] / 1000 * (1 + c["gap_corner_share"])
ok = lambda q, g: q["shuts"] and R["close_s"][0] <= q["close_s"] <= R["close_s"][1] and (g != "Earth" or q["lift_N"] <= R["swing_N"] and q["start_N"] <= R["start_N"]) and q["edge_J"] <= R["edge_J"] and q["opens_at_kPa"] <= R["lift_kPa_max"] and q["magnet_ok"]
O["cover"] = dict(kg=kg, gap_both_m2=gap, hole_open_m2=.66 * .94, at={g: cover(kg, v) for g, v in I["g"].items()}); O["cover"]["passes"] = {g: ok(q, g) for g, q in O["cover"]["at"].items()}; O["cover"]["gap_ok"] = gap <= R["gap_m2_max"]
O["cover"]["decoys_fail"] = {"as drawn, no catch": not ok(cover(kg, 9.81, False), "Earth"), "old 14 kg cover": not ok(cover(c["old_kg"], 9.81), "Earth")}
f = I["feeder"]; br = lambda kW: next(a for a in f["standard_A"] if a >= kW * 1000 / f["volt"] * f["factor"] / f["thin_air"]); L = {k: v for k, v in I["loads"].items() if k != "src"}; fz = I["freezers"]
new = sum(v["peak"] for v in L.values()); base = f["kW"] - f["cap_galley_kW"]
waits = {k: ("shed with the crop lights" if v["wait_h"] >= 336 else "stays on") for k, v in L.items()}; on = sum(v["avg"] for k, v in L.items() if waits[k] == "stays on"); P = I["tier"]["points_per_kW"]
always = L["cellar fan, lights, detectors, cover magnet"]["peak"]
O["power"] = dict(control={"17.6 kW": br(17.6), "28.0 kW": br(28.0)}, a=dict(kW=f["kW"] + new, breaker_A=br(f["kW"] + new)), b=dict(kW=f["kW"] + always, breaker_A=br(f["kW"] + always), left_beside_the_worst_burst_kW=f["cap_galley_kW"] - f["burst_kW"], left_beside_average_cooking_kW=f["cap_galley_kW"] - f["galley_avg_kW"], new_managed_kW=new - always), tiers=waits, freezers=dict(tier="shed with the crop lights" if fz["wait_h"] >= 336 else "stays on", breaker_A=br(fz["kW"]), peak_A=fz["kW"] * 1000 / f["volt"]),
    light_points={"Moon": on * P["Moon"], "Mars": on * P["Mars"], "Mars, freezers kept on too": (on + fz["kW"]) * P["Mars"]}, stays_on_kW=on, average_new_kW=sum(v["avg"] for v in L.values()))
O["power"]["a"]["passes"] = O["power"]["a"]["breaker_A"] <= f["breaker_A"]; O["power"]["b"]["passes"] = O["power"]["b"]["breaker_A"] <= f["breaker_A"]
d = I["dust"]; lean = d["stoich_g_m3"] * d["lean_phi"] * d["cabin_share"] / d["o2_margin"]; lim = lean * d["limit_share"]; thr = d["grain_kg_d"] * (1 + d["straw_ratio"]) / (1 - d["water_share"]); worst = d["rate_kg_h"][1] * 1000 * d["dust_share"][1]
need = worst / lim; flow = next((q for q in d["flows"] if q and worst / q <= lim), None)
O["dust"] = dict(lean_limit_g_m3=lean, limit_g_m3=lim, threshed_kg_d=thr, minutes_a_day=[60 * thr / r for r in d["rate_kg_h"][::-1]], worst_dust_g_h=worst, least_flow_m3_h=need, flow_m3_h=flow, at_flow_g_m3=worst / flow if flow else None, low_dust_g_m3=d["rate_kg_h"][0] * 1000 * d["dust_share"][0] / flow if flow else None, A_co2_kg_d=d["mill_co2_kg_d"] * d["box_m3"] / d["mill_box_m3"], A_max_kg_d=d["crew_co2_kg_d"] * d["co2_share_max"])
O["dust"]["A_passes"] = O["dust"]["A_co2_kg_d"] <= O["dust"]["A_max_kg_d"]; O["dust"]["C_fails"] = True if 0 in d["flows"] else None
h = I["chips"]; V = h["bottle_L"] / 1000 * h["bottle_MPa"] * 1000 / 56.5; purge = h["box_m3"] * math.log(h["o2_from"] / h["o2_to"]); dp = lambda v, room: 19.2 * (1 - math.exp(-v / room))
O["chips"] = dict(bottle_m3_at_cabin=V, drop_commons_kPa=dp(V, h["free_commons_m3"]), drop_room_kPa=dp(V, h["room_m3"]), purge_m3_a_job=purge, purge_kg_a_job=purge * 56.5e3 * .028 / 8.314 / 295, drop_room_one_job_kPa=dp(purge, h["room_m3"]), largest_bottle_L_for_room=-math.log(1 - h["o2_drop_max_kPa"] / 19.2) * h["room_m3"] * 56.5 / (h["bottle_MPa"] * 1000) * 1000)
O["chips"]["gate"] = {"commons": O["chips"]["drop_commons_kPa"] <= 2, "repair room": O["chips"]["drop_room_kPa"] <= 2}
if len(sys.argv) > 3:
    p = json.load(open(sys.argv[3]))["small_parts"]; al = [q for q in p if q["now"].startswith(("6061", "5052", "5083"))]; O["chips"]["aluminium_parts_kg_a_year_if_all_made"] = sum(q["n"] * q["p"] * q["kg"] for q in al); O["chips"]["chips_kg_a_year"] = O["chips"]["aluminium_parts_kg_a_year_if_all_made"] * h["buy_to_fly"]
m = I["mist"]; O["mist"] = {}
for r in m["L_m2_min"]:
    q = {}
    for k, (n, a) in m["spaces"].items(): nz = 4 if k == "cellar" else math.ceil(a / m["m2_per_nozzle"]); cov = a / nz; op = min(m["nozzles_open"], nz); q[k] = dict(n=n, nozzles=nz, L_min=cov * op * r, L=cov * op * r * m["min"])
    wst = max(x["L"] for x in q.values()); A = sum(x["n"] * x["L"] for x in q.values()); B = 2 * wst; t = 1 + m["bottle_kg_L"]; pipe = 2 * (26 + 4 * 9) * 1.2
    O["mist"][str(r)] = dict(spaces=q, A=dict(L=A, t=A * t / 1000), B=dict(L=B, t=(B * t + pipe) / 1000, pipes_t=pipe / 1000, one_set_L=wst, one_set_across_m_if_1_5_tall=2 * math.sqrt(wst / 1000 / 1.5 / math.pi)), C=dict(L=A * .2, t=A * .2 * t / 1000, works_without_power=False), worst_L=wst, reserve_covers_worst=wst <= m["reserve_L"], least_is_cooking_line=min(q, key=lambda k: q[k]["L"]) == "cooking line")
O["mist"]["pick"] = "B two shared sets" if all(O["mist"][str(r)]["B"]["t"] < O["mist"][str(r)]["A"]["t"] for r in m["L_m2_min"]) else "A a bottle in every space"
json.dump(O, open(sys.argv[2], "w"), indent=1); print(json.dumps(O, indent=0)[:6000])
