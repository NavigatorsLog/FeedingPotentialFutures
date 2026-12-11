"""E-383: battery shedding order after a dual-source power loss. Compares the published order (O0: all survival loads, room held at
20 degC until the batteries are empty, then unpowered drift, E-380) with a minimum-survival order (O1-f: only nutrient pumps, module
controllers, commons essentials and battery-bay heaters; growth-room heaters off until the room drifts to a floor f, then held at f;
fans and coolant pumps off, coolant loop isolated). Lumped module model and constants from E-068 as rerun in E-376.
Usage: python3 run_E383.py (from E383/) -> results_E383.json"""
import json, math, subprocess
I = json.load(open("inputs_E383.json")); M = I["module"]; R = {}
# C1: E-068 freeze script, unchanged, reproduces its published output (E-376 G)
subprocess.run(["python3", "e068_freeze.py", "rerun.json"], cwd="G", check=True, capture_output=True)
R["C1_e068_reproduced"] = json.load(open("G/rerun.json")) == json.load(open("G/e068_freeze_out.json"))
A = M["A_shell_m2"]; CAP = {g: c * 1e6 for g, c in M["cap_MJ_K"].items()}; T0, TF = M["T0_degC"], M["freeze_degC"]
E_use = I["battery"]["units"] * I["battery"]["kWh_nameplate_per_unit"] * I["battery"]["usable_frac"]
def loss_W(site, bk, T):
    if site == "mars":
        s = I["mars"]; return A * s["aerogel_k"][bk] * (T - s["sink_degC"]) / s["thick_m"]
    s = I["moon"]; return A * s["flux_W_m2_at_20C"][bk] * (T - s["sink_degC"]) / (20 - s["sink_degC"])
def run(site, bk, order, floor=None):
    dt = I["dt_s"]; H = I["horizon_h"][site] * 3600; T = {g: float(T0) for g in CAP}
    E = (E_use - I["preshed"]["kW"] * I["preshed"]["s"][bk] / 3600) * 3.6e6     # J left after load shed
    bay = I["battery"]["units"] * I[site]["bay_heater_kW_per_unit"] * 1e3
    pumps = I["nutrient_pumps_total_kW"][bk] * 1e3 / len(CAP); ctl = I["module_controllers_kW_each"] * 1e3
    t, t_flow, t_freeze, below_chill, below_chill_flow, Tmax = 0, None, None, 0.0, 0.0, T0
    while t < H:
        on = E > 0; Pel = 0.0
        for g in CAP:
            q = loss_W(site, bk, T[g])
            if order == "O0":
                gain = q if on else 0.0                                   # heaters hold 20 degC while powered
            else:
                inner = (pumps + ctl) if on else 0.0
                need = max(0.0, q - inner) if (on and T[g] <= floor) else 0.0   # heater only at or below the floor
                gain = inner + need; Pel += inner + need
            T[g] += (gain - q) * dt / CAP[g]; Tmax = max(Tmax, T[g])
        if order == "O0" and on: Pel = I["O0_load_kW"][bk] * 1e3 + bay   # published constant survival load
        elif on: Pel += I["commons_essential_kW"] * 1e3 + bay
        if on: E -= Pel * dt
        if E <= 0 and t_flow is None: t_flow = t
        Tmin = min(T.values())
        if Tmin < I["chill_degC"]: below_chill += dt; below_chill_flow += dt if E > 0 else 0
        if Tmin <= TF and t_freeze is None: t_freeze = t; break
        t += dt
    h = lambda x: None if x is None else round(x / 3600, 2)
    return dict(pumps_run_h=h(t_flow if t_flow is not None else t), freeze_h=h(t_freeze), no_flow_before_freeze_h=(None if t_freeze is None else round(max(0, (t_freeze - (t_flow if t_flow is not None else t_freeze))) / 3600, 2)),
                hours_below_chill=round(below_chill / 3600, 2), Tmax_degC=round(Tmax, 1), battery_left_kWh=round(max(E, 0) / 3.6e6, 1), horizon_reached=t_freeze is None)
res = {}
for site in ("mars", "moon"):
    for bk in ("worst", "low"):
        res[f"{site}_{bk}"] = {"O0": run(site, bk, "O0"), **{f"O1_{f}": run(site, bk, "O1", f) for f in I["floors_degC"]}}
R["cases"] = res
# C2: O0 battery time reproduces E-380 (2.89 h Mars worst, 3.94 h low use slightly different heater; check Mars worst within 2%)
R["C2_O0_mars_worst_h"] = res["mars_worst"]["O0"]["pumps_run_h"]; R["C2_agree_E380"] = abs(R["C2_O0_mars_worst_h"] - 2.89) / 2.89 < 0.02
# C3: bottom-up heat loss of the four rooms at 20 degC versus the published 32 to 43 kW
R["C3_mars_heat_loss_kW_at_20C"] = {bk: round(4 * loss_W("mars", bk, 20) / 1e3, 1) for bk in ("worst", "low")}
R["C3_moon_heat_loss_kW_at_20C"] = {bk: round(4 * loss_W("moon", bk, 20) / 1e3, 2) for bk in ("worst", "low")}
# C4 decoy: heaters never on (floor -1000), Mars worst: must freeze within 10% of the unpowered hold of the smallest room
dec = run("mars", "worst", "O1", -1000.0)
def hold_h(C, site, bk):
    Ts = I[site]["sink_degC"]; q20 = loss_W(site, bk, 20) / A; return C * (T0 - Ts) / (A * q20) * math.log((T0 - Ts) / (TF - Ts)) / 3600
R["C4_decoy_freeze_h"] = dec["freeze_h"]; R["C4_hold_ref_h"] = round(hold_h(CAP["G4"], "mars", "worst"), 2)
R["C4_ok"] = abs(dec["freeze_h"] - R["C4_hold_ref_h"]) / R["C4_hold_ref_h"] < 0.10
R["C4_hold_matches_E068"] = abs(R["C4_hold_ref_h"] - json.load(open("G/e068_freeze_out.json"))["sites"]["mars"]["hold_h_50mm_k_high"]) < 0.01
R["controls_ok"] = R["C1_e068_reproduced"] and R["C2_agree_E380"] and R["C4_ok"] and R["C4_hold_matches_E068"]
# rules (prereg)
mw = res["mars_worst"]; o0 = mw["O0"]; o12 = mw["O1_12"]
R["R1_mars_flow_gap_cut"] = o12["no_flow_before_freeze_h"] <= 0.5 * o0["no_flow_before_freeze_h"]
R["R2_mars_freeze_not_shorter_10pct"] = o12["freeze_h"] >= 0.9 * o0["freeze_h"]
mo = res["moon_worst"]["O1_12"]; R["R3_moon_pumps_24h"] = mo["pumps_run_h"] >= 24
R["WORTH_PROPOSING"] = R["R1_mars_flow_gap_cut"] and R["R2_mars_freeze_not_shorter_10pct"] and R["R3_moon_pumps_24h"]
json.dump(R, open("results_E383.json", "w"), indent=1)
print(json.dumps({k: v for k, v in R.items() if k != "cases"}, indent=0)); print(json.dumps(res, indent=0))
