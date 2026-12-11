"""E-186 POST HOC (disclosed): K1 failed with 1 L/h heads. Select the smallest standard head (1, 2, 5 L/h) passing the same 10x rule.
Also report the averaged residue carrying time per room (for the K5 choice), and a two-bin trolley variant (option, not frozen)."""
import json, math
I = json.load(open("inputs_frozen.json")); R = json.load(open("results_E186.json"))
need = R["K1"]["max_head_L_d"] * I["head_margin"]
head = next(h for h in (1, 2, 5) if h * 24 >= need)
avg = {}; trolley = {}
for g, r in R["residue"].items():
    avg[g] = sum(e["min"] / I["plant_every_d"][g][c] for c, e in r["events"].items())
    trolley[g] = {c: {"trips": math.ceil(e["bins"] / 2), "min": math.ceil(e["bins"] / 2) * I["trip_min"]} for c, e in r["events"].items()}
out = {"posthoc": True, "head_L_h": head, "K1_margin": head * 24 / R["K1"]["max_head_L_d"], "avg_carry_min_d": avg, "avg_total_min_d": sum(avg.values()),
       "max_event": max((e["bins"], g, c) for g, r in R["residue"].items() for c, e in r["events"].items()), "two_bin_trolley": trolley}
json.dump(out, open("posthoc_E186.json", "w"), indent=1); print(json.dumps(out, indent=1))
