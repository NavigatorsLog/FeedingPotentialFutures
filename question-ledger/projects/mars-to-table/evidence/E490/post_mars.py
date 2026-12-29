"""E-490 post hoc: Mars hold at the nutrient tank's normal level (E-486's formula)."""
import json
src = open("../E486/run_E486.py", encoding="utf-8").read(); ns = {"__file__": "../E486/run_E486.py"}; exec(src[:src.index("def lit_by_room")], ns)
I = json.load(open("inputs_E490.json")); R = json.load(open("results_E490.json"))["tanks"]["rooms"]
r = {g: {"moon_h": [round(ns["moon"](I["added_L"][g] + I["tray_low_L"][g] + v), 1) for v in (256, 278)], "moon_2x_h": [round(ns["moon"](I["added_L"][g] + I["tray_low_L"][g] + v, 2.0), 1) for v in (256, 278)], "mars_h": [round(ns["mars"](I["added_L"][g] + I["tray_low_L"][g] + v), 2) for v in (256, 278)]} for g in R}
r["common_normal_level_L"] = [max(v["normal_level_L"][0] for v in R.values()), min(v["normal_level_L"][1] for v in R.values())]
json.dump(r, open("results_post_mars.json", "w"), indent=1); print(json.dumps(r))
