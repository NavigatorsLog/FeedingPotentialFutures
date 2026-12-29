"""E-490: nutrient, condensate and recovered-nutrient tanks and pumps; commons condensate; safety feeders."""
import json, math
I = json.load(open("inputs_E490.json")); R = {}
src = open("../E486/run_E486.py", encoding="utf-8").read(); ns = {"__file__": "../E486/run_E486.py"}; exec(src[:src.index("def lit_by_room")], ns); moon = ns["moon"]
rooms = ("G1", "G2", "G3", "G4"); CR = json.load(open("../E400/results_E400.json"))["crops"]
# trays and channels per room: E-400's trays per crop, shared by the refitted rooms' growth floor per crop (E-485)
MOD = {m["name"]: m["crops"] for m in json.load(open("../E485/tables/E049.json"))["rules"]["R2"]["modules"]}; tot = {}
for m in MOD.values():
    for k, v in m.items(): tot[k] = tot.get(k, 0) + v
share = {g: {k: v / tot[k] for k, v in MOD[g].items()} for g in rooms}
film = {g: sum(share[g][k] * CR[k]["trays"] * CR[k]["film"]["moon"]["film_L_band"][1] * 1.0 for k in share[g]) for g in rooms}
chan = {g: sum(share[g][k] * CR[k]["trays"] * CR[k]["channels"] for k in share[g]) for g in rooms}
def need(g):
    use = I["transp_kg_d"][g] * I["peak_factor"] / 24 * I["keep_h"]; back = film[g] + I["pipe_drainback_L"][1]
    return use, back, (use + back) / (I["lip"] - I["cutoff"])
V = max(math.ceil(need(g)[2] / I["step_L"]) * I["step_L"] for g in rooms)
T = {g: dict(daytime_use_2h_L=round(need(g)[0]), drains_back_L=round(need(g)[1]), smallest_gross_L=round(need(g)[2]), normal_level_L=[round(I["cutoff"] * V + need(g)[0]), round(I["lip"] * V - need(g)[1])]) for g in rooms}
hold = {g: round(moon(I["added_L"][g] + I["tray_low_L"][g] + T[g]["normal_level_L"][0]), 1) for g in rooms}
C1 = all(abs(moon(I["added_L"][g] + I["tray_low_L"][g] + (I["credited_tank_L"] if s == "full" else 0)) - I["E486_moon_h"][s][g]) <= 0.1 for g in rooms for s in ("full", "empty"))
flow = {g: chan[g] * I["channel_L_min"] / 60 for g in rooms}; P = {g: [round(flow[g] * k / I["pump_eta"] / 1000, 2) for k in I["pump_kPa"]] for g in rooms}
cond = max(I["condensate_kg_d"][g] * I["peak_factor"] / 24 * I["cond_hold_h"] for g in rooms) / (I["fill"] - I["cutoff"]); rec = I["recovered_L_d"] * I["recovered_days"] / I["fill"]
up = lambda v, s: math.ceil(v / s) * s
R["tanks"] = dict(TK_NS_Gn_gross_L=V, rooms=T, moon_hold_h_at_normal_level=hold, holds_PASS=all(h >= 100 for h in hold.values()), TK_CD_Gn_gross_L=up(cond, 10), TK_RN_C1_gross_L=up(rec, 10), pump_L_s={g: round(v, 2) for g, v in flow.items()}, pump_kW=P, pump_PASS=max(p[1] for p in P.values()) <= I["pump_kW_allowed"])
g = I["galley"]; steam = [g["in_kg_d"] - g["ww_L_d"][1], g["in_kg_d"] - g["ww_L_d"][0]]; crew = g["crew"] * g["breath_kg_d"] / 24; worst = steam[1] / g["cook_h"] + crew
R["commons"] = dict(steam_kg_d=steam, crew_kg_h=round(crew, 2), condensate_worst_kg_h=round(worst, 1), condensate_kg_d_upper=round(steam[1] + crew * 24), crew_latent_kW=round(crew * g["latent_kJ_kg"] / 3600, 2), coil_kW=round(g["coil_kW"] + crew * g["latent_kJ_kg"] / 3600, 1),
    sump_after_dump_and_worst_hour_L=round(g["dish_dump_L"] + worst, 1), A_PASS=g["dish_dump_L"] + worst <= g["sump_L"] * 0.85, chosen="A to TK-WW-C1 through an air gap", B="rejected: grease and detergent, untested for roots (E-187 K3)")
def brk(kW, V0=I["low_V"]): a = kW * 1000 / V0; n = 1.25 * a / I["derate"]; return a, next(s for s in I["std_A"] if s >= n)
w = I["wire"]; F = {}
for k, kW in I["feeders"].items():
    if k == "src": continue
    a, b = brk(kW); F[k] = dict(kW=kW, A=round(a, 1), breaker=b, wire="4 AWG aluminium", drop_pct=round(100 * 2 * w["route_m"] / 1000 * w["ohm_per_km_75C"] * a / I["bus_V"], 2), ok=b <= w["AWG4_cabin_A"])
a, b = brk(I["battery_kW"]); F["CB-RT-01, CB-RT-02"] = dict(kW=I["battery_kW"], A=round(a), breaker=b, wire="bus bars in the bay", ok=b <= 1600)
R["feeders"] = F; R["feeders_PASS"] = all(v["ok"] and v.get("drop_pct", 0) < 3 for v in F.values())
C2 = brk(1.0)[1] == 15 and brk(156.3)[1] == 1600; R["controls"] = dict(C1_E486=C1, C2_E150=C2, all_pass=C1 and C2)
json.dump(R, open("results_E490.json", "w"), indent=1); print(json.dumps(R, indent=1))
