# POST HOC (E-386): same model, time step 6 s instead of 60 s, to test whether C3's overdraw changes any result
"""E-386: bottom-up survival load from the record's device list (E-188 on P10) and ride-through hours for the published order (O0) and the DR-124
battery mode (O1, room heat from 12 degC), Mars and Moon; room model as E-383 (E-068 constants). Usage: python3 run_E386.py -> results_E386.json"""
import json, subprocess, os
I = json.load(open("inputs_E386.json")); R = {}
# C1: E-188 knock-on (P10) rerun unchanged reproduces the device list used here
os.makedirs("/tmp/e386c1", exist_ok=True)
subprocess.run(["python3", "knockon_e178_with_e188_fans.py", "/tmp/e386c1/k.json"], cwd="../../E374/p10/E188", check=True, capture_output=True)
R["C1_e188_reproduced"] = json.load(open("/tmp/e386c1/k.json"))["equipment"] == json.load(open("../e188_knockon_P10.json"))["equipment"]
M = I["module"]; A = M["A_shell_m2"]; CAP = {g: c * 1e6 for g, c in M["cap_MJ_K"].items()}; G = list(CAP)
E_use = I["battery"]["units"] * I["battery"]["kWh_nameplate_per_unit"] * I["battery"]["usable_frac"]
def loss_W(site, bk, T):
    if site == "mars": s = I["mars"]; return A * s["aerogel_k"][bk] * (T - s["sink_degC"]) / s["thick_m"]
    s = I["moon"]; return A * s["flux_W_m2_at_20C"][bk] * (T - s["sink_degC"]) / (20 - s["sink_degC"])
def devices(g, order, bk, e383=False):
    d = I["per_room_kW"][g]
    if e383:   # E-383's assumptions (control C2)
        return (I["E383_assumptions"]["nutrient_pumps_total_kW"][bk] / 4 + I["E383_assumptions"]["ctl_kW_each"]) * 1e3
    base = d["P_NS_duty"] + d["CTL"] + d["P_CD"] + d["HTT"]
    if order == "O0": base += 2 * d["fan_each"] * I["fan_low_speed_frac"][bk] ** 3 + d["P_CW_duty"]
    return base * 1e3
def outside_W(site, bk, e383=False):
    bay = I["battery"]["units"] * I[site]["bay_heater_kW_per_unit"]
    if e383: return (I["outside_kW"]["commons_essential"] + bay) * 1e3
    o = I["outside_kW"]; x = o["commons_essential"] + o["spine_fan_coils_TCS_HAB"] + o["TCS_EM_pumps_standby"] + o["system_boards_unrecorded"][bk] + bay
    if site == "moon": x += o["moon_TCS_EM_spine_coils_standby_heat"]
    return x * 1e3
def run(site, bk, order, e383=False, ceiling=None):
    dt = I["dt_s"]; H = I["horizon_h"][site] * 3600; T = {g: 20.0 for g in G}
    E = (E_use - I["preshed"]["kW"] * I["preshed"]["s"][bk] / 3600) * 3.6e6; E0 = E; used = 0.0
    t = 0; t_flow = None; t_frz = None; Tmax = 20.0; hot = 0.0; P0 = None; restored = {g: False for g in G}
    while t < H:
        on = E > 0; Pel = outside_W(site, bk, e383) if on else 0.0
        for g in G:
            q = loss_W(site, bk, T[g]); htr = I["HTR_rating_kW"] * 1e3
            if not on: gain = 0.0
            elif order == "O0" or restored[g]:
                dv = devices(g, "O0", bk, e383); need = min(htr, max(0.0, q - dv)); gain = q if dv + need >= q else dv + need   # cooling removes any excess: room held at 20
                if order != "O0" and T[g] > 20: gain = min(dv + need, q - 1.0)   # restored room cools back toward 20 on its coolant loop
                Pel += dv + need
            else:
                dv = devices(g, "O1", bk, e383); need = min(htr, max(0.0, q - dv)) if T[g] <= I["floor_degC"] else 0.0
                gain = dv + need; Pel += dv + need
            T[g] += (gain - q) * dt / CAP[g]
            if ceiling and order != "O0" and on:
                if T[g] >= ceiling[0]: restored[g] = True
                elif T[g] <= ceiling[1]: restored[g] = False
        if P0 is None: P0 = Pel / 1e3
        if on: E -= Pel * dt; used += Pel * dt
        if E <= 0 and t_flow is None: t_flow = t
        Tm = max(T.values()); Tmax = max(Tmax, Tm); hot += dt if Tm > I["room_limit_degC"] else 0
        if min(T.values()) <= M["freeze_degC"] and t_frz is None: t_frz = t; break
        t += dt
    h = lambda x: None if x is None else round(x / 3600, 2)
    tf = t_flow if t_flow is not None else t
    return dict(load_kW_at_start=round(P0, 1), pumps_run_h=h(tf), freeze_h=h(t_frz), no_flow_before_freeze_h=(None if t_frz is None else round(max(0, t_frz - tf) / 3600, 2)),
                Tmax_degC=round(Tmax, 1), hours_over_room_limit=round(hot / 3600, 2), energy_check=round(used / E0, 4) if E <= 0 else None)
res = {}
for site in ("mars", "moon"):
    for bk in ("worst", "low"):
        res[f"{site}_{bk}"] = {"O0": run(site, bk, "O0"), "O1_12": run(site, bk, "O1"), "O1_12_ceiling_28_24": run(site, bk, "O1", ceiling=(28.0, 24.0))}
R["cases"] = res
# C2: E-383 assumptions reproduce E-383's Mars worst battery-mode pump hours (6.60 h) within 2%
c2 = run("mars", "worst", "O1", e383=True); R["C2_E383_pumps_h"] = c2["pumps_run_h"]; R["C2_ok"] = abs(c2["pumps_run_h"] - 6.60) / 6.60 < 0.02
# C3: energy balance where the batteries emptied
R["C3_energy_balance_ok"] = all(abs(v["energy_check"] - 1) < 0.005 for c in res.values() for v in c.values() if v["energy_check"] is not None)
R["controls_ok"] = R["C1_e188_reproduced"] and R["C2_ok"] and R["C3_energy_balance_ok"]
# rules
lo, hi = I["C253_kW"]; o0 = [res[k]["O0"]["load_kW_at_start"] for k in res]
R["R1_O0_bottom_up_kW"] = {k: res[k]["O0"]["load_kW_at_start"] for k in res}
R["R1_consistent_with_C253"] = all(lo <= x <= hi for x in o0)
R["R2_O0_hours_ge_duty"] = all(res[f"{s}_worst"]["O0"]["pumps_run_h"] >= I["duty_h"] for s in ("mars", "moon"))
R["R3"] = {}
for s in ("mars", "moon"):
    o, b = res[f"{s}_worst"]["O0"], res[f"{s}_worst"]["O1_12"]
    R["R3"][s] = dict(a_pumps_not_shorter=b["pumps_run_h"] >= o["pumps_run_h"], b_room_within_limit=b["Tmax_degC"] <= I["room_limit_degC"])
R["R3_DR124_sound"] = all(all(v.values()) for v in R["R3"].values())
json.dump(R, open("results_E386.json", "w"), indent=1)
print(json.dumps({k: v for k, v in R.items() if k != "cases"}, indent=0)); print(json.dumps(res, indent=0))
