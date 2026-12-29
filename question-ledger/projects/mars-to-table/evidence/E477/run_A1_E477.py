"""E-477 amendment A1: does the box that really fits the inside cooler still chill, and is it needed? Usage: python3 run_A1_E477.py PATH_TO_E474. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, shutil, subprocess, sys, tempfile
E = os.path.abspath(sys.argv[1]); I = json.load(open("inputs_E477.json")); p, n = I["parts"], I["cassettes"]["v"]
def model(Rh, Rc, fan, box, heater=10, ceil=32.2):
    J = json.load(open(f"{E}/inputs_E474_v1.json")); J["heater_small_W"]["v"] = heater; J["seed_max_C"]["v"] = ceil; J["box_mm"].update(dict(zip(("tray_x", "tray_y", "base_h"), box)))
    for k, v in (("sink_hot_K_W", Rh), ("sink_cold_K_W", Rc), ("inner_fan_W", fan)): J[k]["lo"], J[k]["hi"] = v
    d = tempfile.mkdtemp(); json.dump(J, open(f"{d}/inputs_E474.json", "w")); shutil.copy(f"{E}/run_E474.py", d)
    subprocess.run([sys.executable, "-W", "ignore", "run_E474.py"], cwd=d, stdout=subprocess.DEVNULL, check=True); r = json.load(open(f"{d}/results_E474.json")); shutil.rmtree(d); return r
j = lambda r: r["jobs"]["J1_chill"]
big = {str(h): j(model([h, h], [.297, .297], [1.2, 1.5], (215, 95, 95))) for h in (.12, .20, .25)}
v2r = {"published 0.106 to 0.139": [.106, .139], "0.15": [.15, .15], "0.20": [.2, .2], "0.25": [.25, .25]}
v2 = {k: model(h, [.3, 1.0], [.3, 1.0], (160, 90, 60)) for k, h in v2r.items()}
grid = {f"out {h}": {f"in {c}": j(model([h, h], [c, c], [.3, 1.0], (160, 90, 60)))[0] for c in (.3, .5, .7, .9, 1.2)} for h in (.12, .15, .20, .25)}
need = [sum(x) for x in zip(p["S1_heater_pad"]["usd"], p["S2_outside_cooler"]["usd"], [v / n for v in p["S4_vent_tube"]["usd_lot"]], p["S6_second_sensor_and_relay"]["usd"])]
old = I["removed"]["heater_pad_12V_50W"]["usd"]; net = [round(need[i] - old[i], 2) for i in (0, 1)]; worst = round(need[1] - old[0], 2); T = json.load(open(f"{E}/../E447/results_E447.json"))["total_usd"]
b = v2["published 0.106 to 0.139"]
out = {"V_big_box_215x95x95_with_K666": big, "V2_kit_inside_fins": {k: {kk: r["jobs"][kk] for kk in ("J1_chill", "J2_warm_10W", "J4_dry_vented", "J5_stuck_10W", "J6_power_10W")} for k, r in v2.items()}, "V2_J1_grid": grid, "V2_stuck_10W_C": b["ranges_2.5_50_97.5"]["stuck_10W_C"],
       "V2_new_parts_usd": [round(x, 2) for x in need], "V2_net_usd_low_high": net, "V2_net_worst_high_minus_old_low": worst, "R1_V2_by_rule": net[1] <= 50, "R1_V2_worst_reading": worst <= 50, "V2_total_usd": [round(T[0] + n * need[0] - n * old[0], 2), round(T[1] + n * need[1] - n * old[1], 2)]}
json.dump(out, open("results_A1_E477.json", "w"), indent=1); print(json.dumps(out, indent=1))
