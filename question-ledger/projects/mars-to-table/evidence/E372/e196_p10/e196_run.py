"""E-196: power-free freeze protection for module half loops. Frozen before running."""
import json, math
I = json.load(open("inputs_frozen.json")); C = I["cooling"]; o = {"tau_h": {}, "t_2to0_min": {}}
for case, th in C["hold_h"].items():
    Ts = C["sink_C"]["moon" if case.startswith("moon") else "mars"]
    tau = th / math.log((C["T_start_C"] - Ts) / (C["T_hold_C"] - Ts))
    o["tau_h"][case] = round(tau, 1); o["t_2to0_min"][case] = round(60 * tau * math.log((I["T_valve_C"] - Ts) / (I["T_freeze_C"] - Ts)), 1)
A = math.pi * (I["orifice"]["bore_mm"] / 1000) ** 2 / 4; Ko = 1000 / (2 * I["orifice"]["Cd"] ** 2 * A ** 2)
def drain_min(g_site, push_Pa, Vl, qd):
    V = Vl / 1000; Qd = qd / 60000; dp_d = I["dp_comp_kPa"] * 1000
    dP = 1000 * g_site * I["h_m"] + push_Pa
    Kq = dp_d / Qd ** 2; Q_sq = math.sqrt(dP / (Kq + Ko))
    R = dp_d / Qd; Q_lin = dP / (R + math.sqrt(Ko * dP))  # linear loop resistance plus orifice at that flow
    Q = min(Q_sq, Q_lin)
    return round(I["falling_head_factor"] * V / Q / 60, 1), round(V / Q_sq / 60 * I["falling_head_factor"], 1), round(V / Q_lin / 60 * I["falling_head_factor"], 1)
res = {}
for opt, push in (("F1", 0.0), ("F4", I["gas"]["push_kPa"] * 1000)):
    res[opt] = {}
    for site, case in (("mars", "mars_50mm_k0.01"), ("moon", "moon_MLI_low")):
        lim = 0.5 * o["t_2to0_min"][case]; per = {}
        for gm in I["inventory_L"]:
            t, tsq, tlin = drain_min(I["g"][site], push, I["inventory_L"][gm], I["design_flow_L_min"][gm])
            per[gm] = {"drain_min": t, "square_law_min": tsq, "linear_min": tlin, "limit_min": round(lim, 1), "pass": t <= lim}
        res[opt][site] = per
o["drain"] = res
o["R"] = {"F1": {"R1": True, "R2": all(x["pass"] for s in res["F1"].values() for x in s.values()), "R3": True},
          "F2": {"R1": False, "R2": None, "R3": None},
          "F3": {"R1": True, "R2": None, "R3": False},
          "F4": {"R1": True, "R2": all(x["pass"] for s in res["F4"].values() for x in s.values()), "R3": True}}
for k, v in o["R"].items(): v["pass"] = all(x is True for x in (v["R1"], v["R2"] if v["R2"] is not None else True, v["R3"] if v["R3"] is not None else True)) and v["R1"] and v["R3"] is not False
o["chosen"] = "F1" if o["R"]["F1"]["pass"] else ("F4" if o["R"]["F4"]["pass"] else None)
G = I["gas"]; Vmax = max(I["inventory_L"].values()) / 1000
n = (G["cabin_kPa"] + G["push_kPa"]) * 1000 * Vmax / (8.314 * G["T_K"]) * G["margin"]
o["gas_per_half_loop"] = {"mol": round(n, 1), "kg": round(n * G["M"], 2), "bottle_L": round(n * 8.314 * G["T_K"] / (G["bottle_MPa"] * 1e6) * 1000, 1), "rise_ppm_in_550m3_room": None}
o["tank_L"] = {g: round(v * I["tank"]["factor"], 0) for g, v in I["inventory_L"].items()}
o["tank_fill_frac"] = round(1 / I["tank"]["factor"], 3); o["tank_ok"] = o["tank_fill_frac"] <= I["tank"]["max_fill"] + 1e-9
o["D1_heaters_fail_R1"] = not o["R"]["F2"]["R1"]
lim_b = 0.5 * o["t_2to0_min"]["mars_bare"]
o["S1_bare_mars"] = {"limit_min": round(lim_b, 1), "F1_G1": drain_min(I["g"]["mars"], 0, 106, 56)[0], "F4_G1": drain_min(I["g"]["mars"], G["push_kPa"] * 1000, 106, 56)[0]}
json.dump(o, open("results_E196.json", "w"), indent=1); print(json.dumps(o, indent=1))
