"""E-380: both essential-bus sources (MDP-01 and BKP-HAB) lost together; do the two ride-through batteries keep every growth module's
survival functions running, and for how long? Uses E-065's topology functions unchanged (exec of its definitions only).
Usage: python3 run_E380.py  (from E380/) -> results_E380.json"""
import json, subprocess, hashlib, re
I = json.load(open("inputs_E380.json")); R = {}
# C2: E-065 script, unchanged, reproduces its published single-failure output
subprocess.run(["python3", "e065_power.py", "rerun_e065.json"], cwd="sb", check=True, capture_output=True)
a, b = json.load(open("sb/rerun_e065.json")), json.load(open("sb/e065_out.json"))
R["C2_e065_reproduced"] = a == b
# load E-065's definitions only (everything before the run block)
src = open("sb/e065_power.py").read(); defs = src.split("\nres = {}")[0]
ns = {"__name__": "e065defs"}; import os; cwd = os.getcwd(); os.chdir("sb"); exec(compile(defs, "e065_power.py", "exec"), ns); os.chdir(cwd)
orig_bus_live = ns["bus_live"]
def make_bus_live(batt_live):
    """batt_live: set of buses whose ride-through battery still has energy. A bus is live if its normal supply is live (E-065 rule)
    or its own ride-through battery is live and the bus itself has not failed. BKP direct feeds have no ride-through."""
    def bl(bus, failed):
        if orig_bus_live(bus, failed): return True
        return bus in batt_live and bus not in failed
    return bl
DUAL = {"MDP-01", "BKP-HAB"}
def state(batt_live, topo="T-P"):
    ns["bus_live"] = make_bus_live(batt_live); out = ns["evaluate"](topo, set(DUAL)); ns["bus_live"] = orig_bus_live
    return {g: m["ok"] for g, m in out.items()}, out
R["C1_no_batteries"], _ = state(set())                       # must: every module fails
R["A_both_batteries"], R["A_detail"] = state({"ESB-01", "ESB-02"})
R["B_only_RT01"], _ = state({"ESB-01"}); R["B_only_RT02"], _ = state({"ESB-02"})
# energy timeline (even split is the conservative bound: if one unit empties first, that bus's paired loads stop and the total load drops)
E_unit = I["kWh_nameplate_per_unit"] * I["usable_frac"]
T = {}
for site in ("mars", "moon"):
    for bk in ("worst", "low"):
        P = I["P_survival_kW"][bk] + I["units"] * I["heater_kW_per_unit"][site]
        pre = I["P_preshed_kW"] * I["t_preshed_s"][bk] / 3600
        both = (I["units"] * E_unit - pre) / P; one = (E_unit - pre) / P
        hold = I["unpowered_hold_h"][site]
        T[f"{site}_{bk}"] = dict(load_kW=round(P, 3), both_units_h=round(both, 2), one_unit_h=round(one, 2),
                                 to_freeze_h=[round(both + h, 1) for h in hold])
R["timeline"] = T
# C3 independent hand formula, worst Mars: (2 x 105.6 x 0.608 - 156.4/60) / (43 + 0.562)
hand = (2 * 105.6 * 0.608 - 156.4 / 60) / 43.562
R["C3_hand_h"] = round(hand, 3); R["C3_agree"] = abs(hand - T["mars_worst"]["both_units_h"]) / hand < 0.005
# C4 decoy: a single-string unit (E-153) must fail
d = I["one_string_decoy"]; I_str = I["P_preshed_kW"] * 1e3 / d["eta"] / (d["series"] * d["V_cell_load"])
E1 = 105.6 / 10 * I["usable_frac"]
R["C4_decoy"] = dict(I_string_A=round(I_str, 1), current_ok=I_str <= 0.9 * d["I_cell_max_A"], usable_kWh=round(E1, 2),
                     hours=round((E1 - I["P_preshed_kW"] / 60) / (43.562), 2))
R["C4_decoy_fails"] = (not R["C4_decoy"]["current_ok"]) or R["C4_decoy"]["hours"] < I["duty_h_required"]
# rules
R["R1a_both_batteries_all_modules"] = all(R["A_both_batteries"].values())
R["R1b_either_battery_alone_all_modules"] = all(R["B_only_RT01"].values()) and all(R["B_only_RT02"].values())
R["R1c_worst_hours_ge_duty"] = min(T["mars_worst"]["both_units_h"], T["moon_worst"]["both_units_h"]) >= I["duty_h_required"]
R["R1_PASS"] = R["R1a_both_batteries_all_modules"] and R["R1b_either_battery_alone_all_modules"] and R["R1c_worst_hours_ge_duty"]
R["controls_ok"] = R["C2_e065_reproduced"] and not any(R["C1_no_batteries"].values()) and R["C3_agree"] and R["C4_decoy_fails"]
R["R4_restore_time"] = "UNKNOWN: no record gives the time to restore MDP-01 or BKP-HAB after a common fault"
json.dump(R, open("results_E380.json", "w"), indent=1)
print(json.dumps({k: R[k] for k in ("controls_ok", "R1_PASS", "R1a_both_batteries_all_modules", "R1b_either_battery_alone_all_modules", "R1c_worst_hours_ge_duty", "C1_no_batteries", "C3_hand_h", "C4_decoy")}))
print(json.dumps(T))
