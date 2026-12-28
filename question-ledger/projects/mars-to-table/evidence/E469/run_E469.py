"""E-469 stranded-crew options. Usage: python3 run_E469.py. AI safety gate not yet passed; human review required (DR-25)."""
import json
R = "/home/claude/m2t_research/E469"
IN = json.load(open(f"{R}/inputs_E469.json")); v = lambda k: IN[k]["v"]
E, cs, W = v("earth_food_kg_d"), v("crop_share"), v("wait_after_landing_d")
full = [E / (1 - c) for c in cs]                         # full diet in Earth food, kg/d for 15
food = [x * W / 1000 for x in full]
r = {"stranded_food_t": [round(x, 2) for x in food]}
r["C1_pass"] = all(abs(a - b) <= 0.01 for a, b in zip(r["stranded_food_t"], v("stranded_food_t")))
win, dep, land, call = v("next_window_stay_day"), v("stay_d"), v("next_ship_lands_stay_day"), v("kit_call_by_stay_day")
r["C2_pass"] = win < dep
r["timeline"] = {"next_window_opens_stay_day": win, "planned_departure_stay_day": dep, "days_window_opens_before_departure": dep - win,
                 "next_ship_lands_stay_day": land, "kit_call_by_stay_day": call, "ship_after_next_lands_stay_day": land + v("synodic_d")}
def covers(opt, known_day):
    if opt == "S1_standing_food_module_on_every_ship": return True
    if opt == "S2_food_called_on_need": return known_day <= call
    return False
known = {"by_day_445": call, "day_500": 500, "departure_day_514": dep}
r["coverage"] = {o: {k: covers(o, d) for k, d in known.items()} for o in v("options")}
r["covers_OI562"] = {o: covers(o, dep) for o in v("options")}
# farm surge saving: extra crop output for the stranded crew offsets Earth food one for one in calories
r["surge_saving_t"] = {str(s): [round(s * c * f * W / 1000, 2) for c, f in zip(cs, full)] for s in v("farm_surge_fraction")}
r["S1_module_t"] = r["stranded_food_t"]; r["S1_note"] = "one-time standing stock: an unused module is eaten by the next crew in place of the same mass of its own Earth food, and the following ship carries a fresh module"
r["D1_pass"] = covers("S2_food_called_on_need", dep) is False
r["P1_right"] = r["covers_OI562"]["S1_standing_food_module_on_every_ship"] and not any(v_ for o, v_ in r["covers_OI562"].items() if o != "S1_standing_food_module_on_every_ship") and r["coverage"]["S2_food_called_on_need"]["by_day_445"]
r["P2_right"] = max(r["surge_saving_t"]["0.5"]) < 3
json.dump(r, open(f"{R}/results_E469.json", "w"), indent=1); print(json.dumps(r, indent=1))
