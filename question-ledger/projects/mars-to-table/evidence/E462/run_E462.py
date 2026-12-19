"""E-462 Mars late or missed flight with a crop loss. Usage: python3 run_E462.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os
R = "/home/claude/m2t_research"
IN = json.load(open(f"{R}/E462/inputs_E462.json")); v = lambda k: IN[k]["v"]
src = open(f"{R}/E453/run_E453.py").read().split("r = {\"G_kcal\"")[0]   # E-453 model setup and shortfall(), unchanged
g = {"__name__": "e453"}; exec(compile(src, "run_E453_model", "exec"), g)
shortfall, T = g["shortfall"], g["T"]["mars"]; os.chdir(f"{R}/E462")
STAY, E = v("stay_d"), v("earth_food_kg_d"); H = STAY + 1500
def series(f, d, lost=True, crop="wheat_whole"):
    if f == 1.0:
        base = [0.0] * H
        lw = shortfall(1.0, lost=(crop,) if lost else (), horizon=H)
    else:
        base = shortfall(f, horizon=H)
        lw = shortfall(f, lag=False, lost=(crop,) if lost else (), horizon=H)   # [CL] no-lag floor after the loss
    return [base[t] if t < d else lw[t - d] for t in range(H)]
def days_after(s, budget):
    used = sum(s[:STAY]); left = budget - used
    if left <= 0: return 0
    acc = 0
    for t in range(STAY, H):
        acc += E + s[t]
        if acc > left: return t - STAY
    return H - STAY
B = v("budgets_kg"); r = {"R1": {}}
for tier in v("tiers"):
    fl = {"full": 1.0, "one_out": T[tier][1]["light"]}
    for st in v("states"):
        for d in v("loss_days"):
            s = series(fl[st], d)
            row = {}
            for k, b in B.items():
                bb = b if not isinstance(b, list) else (b[0] if tier == "paused" else b[1])
                n = days_after(s, bb); row[k] = {"days": n, "reaches_275": n >= v("next_flight_d")}
            r["R1"][f"{tier}_{st}_loss{d}"] = row
# controls
s0 = series(1.0, 0, lost=False)
r["C1"] = [days_after(s0, 2000), days_after(s0, 2500)]; r["C1_pass"] = r["C1"] == [162, 203]
sw = series(1.0, 0); r["C2_kg"] = round(sum(sw[:STAY])); r["C2_pass"] = abs(r["C2_kg"] - 430) <= 5
r["D1_pass"] = days_after(series(1.0, 0, crop="not_grown"), 2000) == 162
worst = {}
for k in B:
    for tier in v("tiers"):
        for st in v("states"):
            ds = {d: r["R1"][f"{tier}_{st}_loss{d}"][k]["days"] for d in v("loss_days")}
            worst[f"{k}_{tier}_{st}"] = min(ds, key=ds.get)
r["worst_loss_day"] = worst
r["P1_right"] = all(x == 424 for x in worst.values())
r["P2_right"] = all(r["R1"][f"{t}_full_loss{d}"]["M2_collapse"]["reaches_275"] for t in v("tiers") for d in v("loss_days")) and not any(r["R1"][f"{t}_full_loss{d}"]["M4"]["reaches_275"] for t in v("tiers") for d in v("loss_days"))
json.dump(r, open(f"{R}/E462/results_E462.json", "w"), indent=1)
for k, row in r["R1"].items(): print(k, {b: x["days"] for b, x in row.items()})
print({k: r[k] for k in ("C1", "C1_pass", "C2_kg", "C2_pass", "D1_pass", "P1_right", "P2_right")}); print(worst)
