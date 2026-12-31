"""E-548, amendment A4: how long the surface lock needs to clean its air. Well-mixed room, as in E-137. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
lim = .3; t = lambda g, V, q: V / q * math.log(g * 1000 / V / lim); L = json.load(open("results_E547.json"))["E-548 lock"]["volume_m3"]
o = {"control_E137_min": round(t(15.9, 6.08, 5.44), 1), "control_ok": abs(t(15.9, 6.08, 5.44) - 10.2) < .15, "volume_m3": L}
o["fan of D-406 (5.44 m3/min)"] = {f"{n} people, min": round(t(15.9 * n, L, 5.44), 1) for n in (1, 2)}
o["two such fans (10.9 m3/min)"] = {f"{n} people, min": round(t(15.9 * n, L, 10.88), 1) for n in (1, 2)}
o["needed_m3_min_for_30_min"] = round(L * math.log(31.8e3 / L / lim) / 30, 2); o["PASS"] = o["control_ok"] and o["fan of D-406 (5.44 m3/min)"]["2 people, min"] <= 30; json.dump(o, open("results_dust.json", "w"), indent=1); print(json.dumps(o, indent=0))
