"""E-485 post hoc (written after B5 failed): where do E-482's running loads and this run's part ways? AI safety gate not yet passed; human review required (DR-25)."""
import json
from build_leg import J
T = lambda k: json.load(open(f"tables/{k}.json")); G = ("G1", "G2", "G3", "G4"); new, old = T("E188k"), J("E374/p10/E188/knockon_results.json"); e3 = J("E482/results_E482_A3.json")["rooms"]; out = {}
for g in G:
    a, b = old["equipment"][g], new["equipment"][g]; fan = b["motors_kW"][f"FN-{g}-A"] - a["motors_kW"][f"FN-{g}-A"]; oth = (b["running_kW"] - a["running_kW"]) - fan; run0 = {"G1": 16.5, "G2": 16.5, "G3": 26.5, "G4": 26.5}[g]; fan0 = {"G1": 2.5, "G2": 2.9, "G3": 6.2, "G4": 6.4}[g]
    out[g] = dict(before=a["running_kW"], this_run=b["running_kW"], E482=e3[g]["running_kW"], fan_change_this_run=round(fan, 2), heater_pump_control_change_this_run=round(oth, 2), fan_change_E482_one_fan=round(e3[g]["fan_kW"] - fan0, 2), E482_counted_it_twice=round(2 * (e3[g]["fan_kW"] - fan0), 2), allowance=new["K1"][g]["allowance_kW"], share_this_run=new["K1"][g]["share"], share_E482=round(e3[g]["running_kW"] / new["K1"][g]["allowance_kW"], 3))
json.dump(out, open("results_posthoc_B5.json", "w"), indent=1); [print(g, v) for g, v in out.items()]
