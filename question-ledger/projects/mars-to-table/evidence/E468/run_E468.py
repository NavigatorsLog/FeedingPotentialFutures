"""E-468 schedules and credit arithmetic for TP-39 and TP-40. Usage: python3 run_E468.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, random, csv
R = "/home/claude/m2t_research/E468"
IN = json.load(open(f"{R}/inputs_E468.json")); v = lambda k: IN[k]["v"]
g, b1 = v("gap_h"), v("L1_base_h_week")
r = {"f_needed_L1_alone": [round(g[0] / b1[1], 2), round(g[1] / b1[0], 2)],
     "L1_max_if_all_removed_h": b1}
rng = random.Random(v("seed"))
meals = []
for m in range(1, v("menus") + 1):
    first = rng.choice(["plated", "family"]); second = "family" if first == "plated" else "plated"
    meals += [(m, first), (m, second)]
r["tp39_order"] = [f"menu {m}: {s}" for m, s in meals]
days = ["H"] * (v("pilot_days") // 2) + ["A"] * (v("pilot_days") // 2); rng.shuffle(days)
r["tp40_days"] = days
with open(f"{R}/TP-39_log.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["meal_no", "menu", "method", "date", "diners", "plating_and_serving_min", "serving_ware_cleanup_min", "food_prep_min (placebo check)", "notes"])
    for i, (m, s) in enumerate(meals, 1): w.writerow([i, m, s, "", "", "", "", "", ""])
with open(f"{R}/TP-40_log.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["day_no", "arm", "date", "photos", "review_start", "review_end", "minutes", "flags_raised", "planted_problems_found (filled by helper after)", "planted_problems_present (helper)", "notes"])
    for i, a in enumerate(days, 1): w.writerow([i, a, "", "", "", "", "", "", "", "", ""])
json.dump(r, open(f"{R}/results_E468.json", "w"), indent=1); print(json.dumps(r, indent=1))
