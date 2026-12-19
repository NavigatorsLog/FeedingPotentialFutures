"""E-465 orbital contingency depot. Usage: python3 run_E465.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
R = "/home/claude/m2t_research"
IN = json.load(open(f"{R}/E465/inputs_E465.json")); v = lambda k: IN[k]["v"]
a, b = v("f_big_powered"); FB = a / b
p, e1, e2 = v("f_small_powered"); FS = (p / e2, p / e1)
r1, pl, ent = v("f_airbag"); FA = (r1 / ent, pl / ent)
OH = v("depot_overhead"); HER = v("airbag_heritage_kg") / 1000
def mass(m, pay):   # (low, high) tonnes in Mars orbit
    lo, hi = pay
    if m in ("S_surface_cache", "G_margin_at_base"): return (lo / FB, hi / FB)
    f = FS if m == "D1_depot_powered" else FA
    return (lo / f[1] * OH[0], hi / f[0] * OH[1])
r = {"fractions": {"big": round(FB, 3), "small": [round(x, 3) for x in FS], "airbag": [round(x, 3) for x in FA]}, "R1": {}}
for k, pay in v("payloads_t").items():
    r["R1"][k] = {m: [round(x, 2) for x in mass(m, pay)] for m in v("methods")}
    r["R1"][k]["airbag_capsules"] = [math.ceil(pay[0] / HER - 1e-9), math.ceil(pay[1] / HER - 1e-9)]
FC = v("failure_classes")
r["R2"] = {m: {"covers": [c for c, ms in FC.items() if m in ms], "help_time_sol": v("help_time_sol")[m]} for m in v("methods")}
def unique_vs_cache(m): return [c for c, ms in FC.items() if m in ms and "S_surface_cache" not in ms]
r["R3"] = {}
for m in ("D1_depot_powered", "D2_depot_airbag"):
    f = FS if m == "D1_depot_powered" else FA
    be = (OH[0] * FB / f[1], OH[1] * FB / f[0])   # N where depot mass = N x margin mass, per tonne
    r["R3"][m] = {"break_even_bases": [round(x, 2) for x in be],
                  "wins_by_N": {str(n): {"best_case": n > be[0], "worst_case": n > be[1]} for n in v("bases_n")}}
def win(m, n):   # win rule; 'best_case' style: depot cheapest case
    if m == "S_surface_cache": return False if not unique_vs_cache(m) else None
    u = unique_vs_cache(m)
    if not u: return False
    return r["R3"][m]["wins_by_N"][str(n)]["best_case"]
r["win_N1"] = {m: win(m, 1) for m in ("D1_depot_powered", "D2_depot_airbag")}
r["C1_pass"] = round(FB, 3) == 0.373 and [round(x, 3) for x in FS] == [0.2, 0.222] and [round(x, 3) for x in FA] == [0.222, 0.533]
r["C2_pass"] = all(mass(m, (0, 0)) == (0, 0) for m in v("methods"))
r["D1_pass"] = win("S_surface_cache", 1) is False
r1m = r["R1"]
r["P1_right"] = all(r1m[k][d][0] > r1m[k]["S_surface_cache"][0] for k in r1m for d in ("D1_depot_powered", "D2_depot_airbag")) and not any(r["win_N1"].values())
r["P2_right"] = 1.5 <= r["R3"]["D1_depot_powered"]["break_even_bases"][0] and r["R3"]["D1_depot_powered"]["break_even_bases"][1] <= 3
r["P3_right"] = all(r1m[k]["airbag_capsules"][0] >= 4 for k in ("food_gap_M2_collapse", "food_gap_M4")) and r1m["seed_culture_kit"]["airbag_capsules"] == [1, 1] and r1m["spare_power_chain"]["airbag_capsules"][0] == 1
json.dump(r, open(f"{R}/E465/results_E465.json", "w"), indent=1)
print(json.dumps(r, indent=1))
