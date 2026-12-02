"""E-228 post hoc sensitivity after blind review P075 (disclosed; not part of the frozen run).
1. One reactor out with harvest robots on (E-216 avg_high tier, DR-78) instead of paused.
2. None left with no harvest lag (E-216 static floor: crops die in darkness, E-220 limits)."""
import json, importlib.util, sys
sys.argv = ["x", "/tmp/_e228_unused.json"]
spec = importlib.util.spec_from_file_location("e228", "e228_sim.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
T = m.T["moon"]
hi = [t["light"] for t in T["avg_high"]]
out = {"one_out_robots_on_light": hi[1], "one_out_robots_on_max_delay": m.max_delay(hi[1]),
       "one_out_robots_on_runout_no_flight": m.run(hi[1], delay=10**6)[0]}
# static (no lag) reserve draw for none left: whole grown share lost from day 0
static_draw = m.CREW * m.G * m.KG_PER_KCAL
d = 0; res = m.RES
while res >= 0: res -= static_draw + (m.EARTH_HALF if d >= m.GAP else 0); d += 1
out["none_left_static_runout_day"] = d - 1
out["none_left_static_short_of_gap_by_days"] = round(m.GAP - (d - 1), 1)
json.dump(out, open("posthoc_review_E228.json", "w"), indent=1); print(json.dumps(out, indent=1))
