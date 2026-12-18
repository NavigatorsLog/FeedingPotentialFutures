"""E-426 run (OI-549). AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E426.json")); D = I["design"]
rooms = I["rooms"]["v"]; V_room = I["water_m3_per_base"]["v"]/rooms
def flow_Lmin(td): return V_room*1000/(td*1440)
Q = flow_Lmin(D["turnover_days"])
units = {}
for k, u in I["uv_units"].items():
    if k == "src": continue
    dose = None if u["dose40_at_Lmin"] is None else 40*u["dose40_at_Lmin"]/Q
    r1 = "NOT SHOWN" if dose is None else ("PASS" if dose >= I["dose_target_mJ_cm2"]["v"] else "FAIL")
    r2 = "FAIL" if u["mercury"] else "PASS"
    units[k] = {"dose_mJ_cm2": None if dose is None else round(dose,1), "R1": r1, "R2": r2, "W": u["W"]}
ok = [k for k,v in units.items() if v["R1"]=="PASS" and v["R2"]=="PASS"]
pick = min(ok, key=lambda k: I["uv_units"][k]["W"]); U = I["uv_units"][pick]
pump_W = Q/60000*D["dp_kPa"]*1000/D["pump_eff"]
room_W = pump_W + U["W"]; base_W = rooms*room_W
r4 = "PASS" if base_W <= D["energy_share_max"]*I["base_avg_kW"]["v"]*1000 else "FAIL"
per_room_panels = I["panels_per_base"]["v"]/rooms
kg_room = per_room_panels*D["jumper_m"]*D["jumper_kg_m"] + D["main_m_per_room"]*D["main_kg_m"] + D["pump_kg"] + D["filter_kg"] + D["control_kg"] + U["kg"]*(1+D["spare_uv"])
t_total = I["hdpe_shell_t"]["v"] + rooms*kg_room/1000
r3 = "PASS" if t_total <= I["tank_allowance_t"]["v"] else "FAIL"
stay_h = D["stay_days"]*24; swaps = math.ceil(stay_h/U["life_h"]) - 1
crew = rooms*(D["sample_min_per_room_month"]+D["filter_min_per_room_month"])/60*12/52 + rooms*swaps*D["uv_swap_h"]/(D["stay_days"]/7)
sens = {}
for td in D["turnover_sens"]:
    q = flow_Lmin(td); d = 40*U["dose40_at_Lmin"]/q
    sens[str(td)] = {"flow_Lmin": round(q,2), "dose_one_unit": round(d,1), "units_needed_per_room": math.ceil(I["dose_target_mJ_cm2"]["v"]/d) if d < 40 else 1,
                     "base_W": round(rooms*(q/60000*D["dp_kPa"]*1000/D["pump_eff"] + U["W"]*(math.ceil(40/d) if d<40 else 1)),1)}
out = {"flow_Lmin_per_room": round(Q,2), "units": units, "chosen": pick, "pump_W_per_room": round(pump_W,1),
  "room_W": round(room_W,1), "base_W": round(base_W,1), "base_kWh_per_day": round(base_W*24/1000,2), "R4": r4,
  "R4_limit_W": round(D["energy_share_max"]*I["base_avg_kW"]["v"]*1000),
  "loop_kg_per_room": round(kg_room,1), "panels_plus_loops_t": round(t_total,3), "R3": r3,
  "uv_swaps_per_room_per_stay": swaps, "crew_h_per_week": round(crew,2),
  "decoys": {"ULR4B_R1": units["ULR4B"]["R1"], "LP_mercury_R2": units["LP_mercury_lamp"]["R2"]},
  "sensitivity_turnover_days": sens, "heat_into_water_W_per_room": round(room_W,1)}
json.dump(out, open("results_E426.json","w"), indent=1); print(json.dumps(out, indent=1))
