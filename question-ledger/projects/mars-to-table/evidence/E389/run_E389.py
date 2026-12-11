"""E-389: Earth twin survival load, bottom-up (OI-523). Steady state at 20 degC room, lights off, published order (O0: both fans low speed, pumps on).
Usage: python3 run_E389.py -> results_E389.json"""
import json, itertools
I = json.load(open("inputs_E389.json")); D = json.load(open("../E386/inputs_E386.json"))
PR = D["per_room_kW"]; FL = D["fan_low_speed_frac"]; HTR = D["HTR_rating_kW"]; A = I["A_shell_m2"]; TR = I["room_T_C"]; CH = I["chiller"]
def dev_kW(g, bk):  # room devices, published order O0 (same function as E-386 devices(..., "O0"))
    d = PR[g]; return d["P_NS_duty"] + d["CTL"] + d["P_CD"] + d["HTT"] + 2 * d["fan_each"] * FL[bk] ** 3 + d["P_CW_duty"]
def UA_kW_K(env, bk):
    e = I["envelope"][env]
    return A * (e["k_W_mK"][bk] / e["thick_m"] if env == "insulated" else e["U_W_m2K"][bk]) / 1e3
def cop(Ta): return CH["EER_AHRI"] / 3.412 * (1 - CH["derate_per_K"] * max(0.0, Ta - CH["AHRI_air_C"]))
def case(env, amb, bk):
    Ta = I["ambient_C"][amb]; rooms = {}; Q = 0.0; heat = 0.0; dsum = 0.0; gsum = 0.0
    for g in PR:
        dv = dev_kW(g, bk); gain = UA_kW_K(env, bk) * (Ta - TR); net = dv + gain
        h = min(HTR, max(0.0, -net)); q = max(0.0, net + h)   # heater makes up a loss (capped); excess goes to the coolant loop
        rooms[g] = dict(devices_kW=round(dv, 2), envelope_gain_kW=round(gain, 2), heater_kW=round(h, 2), to_coolant_kW=round(q, 2), below_20C=(net + h < -1e-9))
        Q += q; heat += h; dsum += dv; gsum += gain
    free = Ta <= CH["coolant_supply_C"] - CH["drycooler_approach_K"]
    chiller = 0.0 if free else Q / cop(Ta); fans = CH["fan_frac"] * (Q + chiller)
    o = I["outside_earth"]; out = o["commons_essential"] + o["spine_fan_coils_TCS_HAB"] + o["system_boards_unrecorded"][bk]
    pumps = I["plant_pumps_kW"][bk] if Q > 0 else 0.0
    total = dsum + heat + chiller + fans + pumps + out
    E = I["battery"]["units"] * I["battery"]["kWh_nameplate_per_unit"] * I["battery"]["usable_frac"] - I["preshed"]["kW"] * I["preshed"]["s"][bk] / 3600
    bal = abs((Q - heat) - (dsum + gsum)) < 1e-9 or any(r["below_20C"] for r in rooms.values())
    return dict(total_kW=round(total, 1), room_devices_kW=round(dsum, 2), heaters_kW=round(heat, 2), heat_to_reject_kW=round(Q, 2), free_cooling=free,
                chiller_kW=round(chiller, 2), chiller_COP=round(cop(Ta), 3), dry_cooler_fans_kW=round(fans, 2), plant_pumps_kW=pumps, outside_kW=round(out, 3),
                battery_h=round(E / total, 2), heat_balance_ok=bal, rooms=rooms)
R = {"cases": {f"{e}_{a}_{b}": case(e, a, b) for e, a, b in itertools.product(("insulated", "bare"), ("hot", "cold"), ("worst", "low"))}}
C = R["cases"]
# C1: this script's room-device function reproduces E-386's Mars worst O0 load (47.7 kW) with E-386's Mars terms added
mars_heat = sum(min(HTR, max(0.0, A * 0.01 * (TR + 100) / 0.05 / 1e3 - dev_kW(g, "worst"))) for g in PR)
o = D["outside_kW"]; mars = sum(dev_kW(g, "worst") for g in PR) + mars_heat + o["commons_essential"] + o["spine_fan_coils_TCS_HAB"] + o["TCS_EM_pumps_standby"] + o["system_boards_unrecorded"]["worst"] + 2 * D["mars"]["bay_heater_kW_per_unit"]
R["C1_mars_worst_kW"] = round(mars, 1); R["C1_ok"] = abs(mars - I["mars_worst_E386_kW"]) <= 0.05
# C2: heat balance in every case (rejected minus heater = devices plus envelope gain, unless a room sits below 20 degC at full heater)
R["C2_ok"] = all(c["heat_balance_ok"] for c in C.values())
# C3: zero-envelope sanity: at room temperature surroundings the coolant takes exactly the device heat and no heater runs
s = dict(I["ambient_C"]); I["ambient_C"]["zero"] = TR; z = case("bare", "zero", "worst"); I["ambient_C"] = s
R["C3_ok"] = abs(z["heat_to_reject_kW"] - z["room_devices_kW"]) < 0.02 and z["heaters_kW"] == 0
R["controls_ok"] = R["C1_ok"] and R["C2_ok"] and R["C3_ok"]
tot = [c["total_kW"] for c in C.values()]; lo, hi = I["C253_kW"]
R["R1_range_kW"] = [min(tot), max(tot)]
R["R1_insulated_range_kW"] = [min(c["total_kW"] for k, c in C.items() if k.startswith("insulated")), max(c["total_kW"] for k, c in C.items() if k.startswith("insulated"))]
R["R2_within_C253"] = all(lo <= x <= hi for x in tot)
R["R3_battery_h_min"] = min(c["battery_h"] for c in C.values()); R["R3_pass"] = R["R3_battery_h_min"] >= I["duty_h"]
R["R4_within_mars_worst"] = max(tot) <= I["mars_worst_E386_kW"]
R["R5_chiller_on_generator"] = any(c["chiller_kW"] > 0 for c in C.values())
json.dump(R, open("results_E389.json", "w"), indent=1)
print(json.dumps({k: v for k, v in R.items() if k != "cases"}))
for k, c in C.items(): print(k, {x: c[x] for x in ("total_kW", "room_devices_kW", "heaters_kW", "heat_to_reject_kW", "chiller_kW", "dry_cooler_fans_kW", "battery_h")})
