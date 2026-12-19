"""E-464 Mars resupply and rescue timing, and a Mars food margin option. Usage: python3 run_E464.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os
R = "/home/claude/m2t_research"
IN = json.load(open(f"{R}/E464/inputs_E464.json")); v = lambda k: IN[k]["v"]
S, DEP = v("synodic_d"), v("mars_departure_from_E0_d")
r = {"A": {}}
for T in v("transit_d"):
    nxt = S + T   # days from E0 to the next flight landing
    r["A"][str(T)] = {"stay_d": DEP - T, "next_window_stay_day": S - T, "next_flight_stay_day": nxt - T,
        "after_departure_on_time": nxt - DEP, "after_departure_if_missed": nxt + S - DEP,
        "help_before_departure": nxt < DEP,
        "call_by_stay_day": {str(L): S - T - L for L in v("extra_cargo_lead_d")}}
# Part B: E-462 model unchanged
g = {"__name__": "e462"}
src = open(f"{R}/E462/run_E462.py").read().split("B = v(\"budgets_kg\")")[0]
src = src.replace('IN = json.load(open(f"{R}/E462/inputs_E462.json"))', 'IN = json.load(open(f"{R}/E462/inputs_E462.json"))')
exec(compile(src, "run_E462_model", "exec"), g)
series, days_after, T462, STAY, E, H = g["series"], g["days_after"], g["T"], g["STAY"], g["E"], g["H"]
os.chdir(f"{R}/E464")
def need(s, budget, n):
    if n <= 0: return 0.0
    tot = sum(s[:STAY]) + sum(E + s[t] for t in range(STAY, min(H, STAY + n + 1)))
    return max(0.0, tot - budget)
B = v("budgets_kg"); r["B"] = {}; LOSS = [0, 257, 424, 514]
for tier in v("tiers"):
    fl = {"full": 1.0, "one_out": T462[tier][1]["light"]}
    for st in v("states"):
        for cc in v("crop_cases"):
            ss = [series(fl[st], 0, lost=False)] if cc == "no_loss" else [series(fl[st], d) for d in LOSS]
            row = {}
            for k, b in B.items():
                bb = b if not isinstance(b, list) else (b[0] if tier == "paused" else b[1])
                row[k] = {"days_no_margin": min(days_after(s, bb) for s in ss),
                          "margin_kg": {str(n): round(max(need(s, bb, n) for s in ss)) for n in v("gap_targets_d")}}
                row[k]["margin_days_earth_food"] = {n: round(x / E) for n, x in row[k]["margin_kg"].items()}
                row[k]["label"] = {n: ("none" if x == 0 else "Moon-margin scale" if x <= v("moon_margin_kg") else "heavy" if x > v("heavy_kg") else "moderate") for n, x in row[k]["margin_kg"].items()}
            r["B"][f"{tier}_{st}_{cc}"] = row
pf = r["B"]["paused_full_wheat_lost_worst_day"]
r["C1"] = [pf["M4"]["days_no_margin"], pf["M2_collapse"]["days_no_margin"]]; r["C1_pass"] = r["C1"] == [127, 291]
pn = r["B"]["paused_full_no_loss"]
r["C2"] = [pn["M4"]["days_no_margin"], pn["M4_collapse"]["days_no_margin"]]; r["C2_pass"] = r["C2"] == [162, 203]
r["D1_pass"] = all(need(series(1.0, d), 2000, 0) == 0 for d in LOSS)
r["P1_right"] = not any(x["help_before_departure"] for x in r["A"].values())
m = pf["M4"]["margin_kg"]["266"]; r["P2_value_kg"] = m; r["P2_right"] = 1600 <= m <= 1800
p3 = [r["B"][f"{t}_one_out_wheat_lost_worst_day"]["M2_collapse"]["margin_kg"]["266"] for t in v("tiers")]
r["P3_values_kg"] = p3; r["P3_right"] = all(x > 1000 for x in p3)
json.dump(r, open(f"{R}/E464/results_E464.json", "w"), indent=1)
print(json.dumps(r["A"], indent=0))
for k, row in r["B"].items(): print(k, {b: (x["days_no_margin"], x["margin_kg"]) for b, x in row.items()})
print({k: r[k] for k in r if k[0] in "CDP"})
