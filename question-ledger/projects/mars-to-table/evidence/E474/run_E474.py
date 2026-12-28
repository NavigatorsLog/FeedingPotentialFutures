"""E-474 seed cassette physics. Usage: python3 run_E474.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, numpy as np
I = json.load(open("inputs_E474.json")); N = I["draws"]["v"]; g = np.random.default_rng(I["seed"]["v"])
def U(k): return g.uniform(I[k]["lo"], I[k]["hi"], N)
b = I["box_mm"]; X, Y, HB, HC, t = [b[k] / 1000 for k in ("tray_x", "tray_y", "base_h", "clear_h", "foam_t")]
A_foam = (X + t) * (Y + t) + 2 * ((X + t) + (Y + t)) * HB          # mid-wall area: floor and lower walls
A_clear = X * Y + 2 * (X + Y) * HC; VOL = X * Y * (HB + HC)
k, Uc, br, fan, Ta = U("foam_k_W_mK"), U("clear_U_W_m2K"), U("bridges_W_K"), U("inner_fan_W"), U("room_C")
UA = k * A_foam / t + Uc * A_clear + br
m = I["module"]; Th0 = m["Th_C"] + 273.15; S0 = m["Vmax_V"] / Th0; R = m["Vmax_V"] * (Th0 - m["dTmax_K"]) / (m["Imax_A"] * Th0); K = m["Vmax_V"] * m["Imax_A"] * (Th0 - m["dTmax_K"]) / (2 * Th0 * m["dTmax_K"])
dr, Rh, Rc = U("module_derate"), U("sink_hot_K_W"), U("sink_cold_K_W")
def cool(UAx, T_in):
    """heat the module must lift, best spare capacity over current, and power at the lowest current that holds T_in"""
    load = UAx * (Ta - T_in) + fan; best = np.full(N, -1e9); pw = np.full(N, np.nan)
    for i in np.arange(0.2, I["module_current_max_A"]["v"] + 1e-9, 0.1):
        Tc = T_in + 273.15 - load * Rc; Th = Ta + 273.15 + 10.0
        for _ in range(12):
            P = S0 * i * (Th - Tc) + i * i * R; Th = Ta + 273.15 + (load + P) * Rh
        Qc = dr * (S0 * i * Tc - 0.5 * i * i * R) - K * (Th - Tc)
        spare = Qc - load; ok = (spare >= 0) & np.isnan(pw); pw[ok] = P[ok]; best = np.maximum(best, spare)
    return load, best, pw
load, spare, Pc = cool(UA, I["chill_C"]["v"])
UAb = g.uniform(I["bare_box_h_W_m2K"]["lo"], I["bare_box_h_W_m2K"]["hi"], N) * (X * Y * 2 + 2 * (X + Y) * (HB + HC)) + br
_, spare_b, _ = cool(UAb, I["chill_C"]["v"])
Td = U("dry_C"); Kback = 1 / (1 / K + Rh + Rc)                                       # heat leaking back through the idle cooler
need_heat = (UA + Kback) * (Td - Ta) - fan
gw = I["seeds"]["v"] * U("grain_wet_mg") / 1000; w = U("grain_water"); cw = U("chaff_wet_g"); cwf = U("chaff_water"); e = U("dry_end_water")
water = gw * (1 - (1 - w) / (1 - e)) + cw * (1 - (1 - cwf) / (1 - e))                  # g to remove
rho = lambda T: 216.7 * 6.112 * np.exp(17.62 * T / (243.12 + T)) / (273.15 + T)      # g/m3 saturated vapour (Magnus)
holds = VOL * rho(Td)
rh = U("room_RH"); L = I["vent_L_min"]["v"]; carry = np.maximum(0, 0.65 * rho(Td) - rh * rho(Ta)) * L / 1000 * 1440 * U("dry_days")   # exhaust at 65% humidity [CL]
vent_heat = L / 1000 / 60 * 1200 * (Td - Ta)
stuck = lambda W: Ta + (W + 0 * fan) / (UA + Kback)
P95 = lambda x: float(np.mean(x)); q = lambda x: [round(float(v), 2) for v in np.nanpercentile(x, [2.5, 50, 97.5])]
W1, W2 = I["heater_listed_W"]["v"], I["heater_small_W"]["v"]; smax = I["seed_max_C"]["v"]
jobs = {"J1_chill": P95(spare >= 0), "J2_warm_50W": P95(need_heat + vent_heat <= W1), "J2_warm_10W": P95(need_heat + vent_heat <= W2), "J3_dry_sealed": P95(holds >= water), "J4_dry_vented": P95(carry >= water),
        "J5_stuck_50W": P95(stuck(W1) <= smax), "J5_stuck_10W": P95(stuck(W2) <= smax), "J6_power_50W": P95(np.maximum(np.nan_to_num(Pc, nan=200), W1) + fan + 10 <= 0.8 * I["supply_W"]["v"]), "J6_power_10W": P95(np.maximum(np.nan_to_num(Pc, nan=200), W2) + fan + 10 <= 0.8 * I["supply_W"]["v"]),
        "J7_headroom": P95(U("seedling_mm") <= b["clear_h"])}
word = lambda p: "works" if p >= .95 else ("marginal" if p >= .5 else "does not work")
kwh = (np.maximum(need_heat + vent_heat, 0) + fan) * 4 * 24 / 1000 + (Pc + fan) * 4 * 24 / 1000
out = {"jobs": {k: [round(v, 4), word(v)] for k, v in jobs.items()}, "ranges_2.5_50_97.5": {"leak_W_per_K": q(UA), "chill_load_W": q(load), "chill_spare_W": q(spare), "cooler_power_W": q(Pc), "heat_needed_W": q(need_heat + vent_heat), "water_to_remove_g": q(water), "sealed_air_holds_g": q(holds), "vent_can_carry_g": q(carry), "stuck_50W_C": q(stuck(W1)), "stuck_10W_C": q(stuck(W2)), "energy_kWh_per_cycle": q(kwh)},
       "heater_max_for_45C_W": q((smax - Ta) * (UA + Kback)), "model_R_ohm": round(R, 3), "control_pass": abs(R / m["R_printed_ohm"] - 1) <= .15, "decoy_bare_box_J1": P95(spare_b >= 0), "decoy_pass": jobs["J1_chill"] - P95(spare_b >= 0) >= .20, "volume_L": round(VOL * 1000, 2), "idle_cooler_leak_W_per_K": q(Kback)}
drv = {n: round(float(np.corrcoef(v, spare)[0, 1]), 2) for n, v in dict(foam=k, clear_wall=Uc, bridges=br, fan=fan, room=Ta, module=dr, hot_sink=Rh, cold_sink=Rc).items()}; out["what_moves_chill_spare"] = drv
json.dump(out, open("results_E474.json", "w"), indent=1); print(json.dumps(out, indent=1))
