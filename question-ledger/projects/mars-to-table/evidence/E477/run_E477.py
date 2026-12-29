"""E-477 seed cassette fixes: price, gate, and the E-474 model with published numbers. Usage: python3 run_E477.py PATH_TO_E474. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, shutil, subprocess, sys, tempfile, re
E = os.path.abspath(sys.argv[1]); I = json.load(open("inputs_E477.json")); p, g, n = I["parts"], I["gate"], I["cassettes"]["v"]
def model(heater=10, ceil=45, Rh=None, Rc=None, fan=None, base=None):
    """run the unchanged E-474 script on version 1 inputs with some of them replaced"""
    J = json.load(open(f"{E}/inputs_E474_v1.json")); J["heater_small_W"]["v"] = heater; J["seed_max_C"]["v"] = ceil
    for k, v in (("sink_hot_K_W", Rh), ("sink_cold_K_W", Rc), ("inner_fan_W", fan)):
        if v: J[k]["lo"], J[k]["hi"] = v
    if base: J["box_mm"]["base_h"] = base
    d = tempfile.mkdtemp(); json.dump(J, open(f"{d}/inputs_E474.json", "w")); shutil.copy(f"{E}/run_E474.py", d)
    subprocess.run([sys.executable, "run_E474.py"], cwd=d, stdout=subprocess.DEVNULL, check=True); r = json.load(open(f"{d}/results_E474.json")); shutil.rmtree(d); return r
fits = lambda s, room: all(a <= b for a, b in zip(sorted(s, reverse=True), sorted(room, reverse=True)))
def heater_ok(x): return g["heater_W"][0] <= x["watts"] <= g["heater_W"][1] and fits(x["size_mm"], g["heater_fit_mm"])
def hot_ok(k): return k is not None and max(k) <= g["hot_max"]
c = p["S3_inside_cooler"]
gate = {"S1": heater_ok(p["S1_heater_pad"]), "S2_tested_old_models": hot_ok(p["S2_outside_cooler"]["K_W"]), "S2_models_on_sale": hot_ok(p["S2_on_sale_now"]["K_W"]),
        "S3_resistance": c["K_W"] <= g["cold_max"], "S3_fan_power": max(c["fan_W_at_that_point"]) <= g["cold_fan_max_W"], "S3_fits": fits(c["size_mm"], g["cold_fit_mm"]), "S4": True}
gate["S3"] = gate["S3_resistance"] and gate["S3_fan_power"] and gate["S3_fits"]
decoy = {"old_pad_rejected": not heater_ok(I["decoys"]["old_pad"]), "kit_fins_rejected": not hot_ok(I["decoys"]["kit_fins"]["K_W"])}
control = {k: abs(v["now"] / v["then"] - 1) <= I["control"]["limit"]["v"] for k, v in I["control"].items() if "now" in v}
add = {"heater": p["S1_heater_pad"]["usd"], "outside": p["S2_outside_cooler"]["usd"], "inside": c["usd"], "tube": [x / n for x in p["S4_vent_tube"]["usd_lot"]], "second_sensor_cutout": p["S6_second_sensor_and_relay"]["usd"]}
old = I["removed"]["heater_pad_12V_50W"]["usd"]; new = [sum(v[i] for v in add.values()) for i in (0, 1)]
net = [round(new[i] - old[i], 2) for i in (0, 1)]; worst = round(new[1] - old[0], 2)
E447 = json.load(open(f"{E}/../E447/results_E447.json"))
b = I["base_h_mm_needed"]["v"]; Rc = [c["K_W"]] * 2; fan = c["fan_W_at_that_point"]
runs = {"v1_as_published_E474": model(), "best_printed": model(Rh=p["S2_outside_cooler"]["K_W"], Rc=Rc, fan=fan, base=b), "on_sale_now": model(Rh=p["S2_on_sale_now"]["K_W"], Rc=Rc, fan=fan, base=b)}
sweep = {f"{r/100:.2f}": model(Rh=[r / 100] * 2, Rc=Rc, fan=fan, base=b)["jobs"]["J1_chill"][0] for r in range(10, 46, 5)}
lim = max([float(k) for k, v in sweep.items() if v >= .95], default=None)
heat = {k: {W: model(heater=W, ceil=v["v"], Rh=p["S2_outside_cooler"]["K_W"], Rc=Rc, fan=fan, base=b) for W in (5, 8, 10)} for k, v in I["ceilings_C"].items()}
out = {"gate": gate, "decoy": decoy, "control_pass": control, "added_usd_per_cassette": {k: [round(x, 2) for x in v] for k, v in add.items()}, "new_parts_usd": [round(x, 2) for x in new], "old_pad_usd": old,
       "net_usd_per_cassette_low_high": net, "net_usd_worst_high_minus_old_low": worst, "R1_cheap_by_rule": net[1] <= I["R1_limit_usd"]["v"], "R1_cheap_worst_reading": worst <= I["R1_limit_usd"]["v"],
       "old_total_usd": E447["total_usd"], "new_total_usd": [round(E447["total_usd"][i] + n * net[i], 2) for i in (0, 1)],
       "J1_chill": {k: r["jobs"]["J1_chill"] for k, r in runs.items()}, "J6_power": {k: r["jobs"]["J6_power_10W"] for k, r in runs.items()}, "J1_by_outside_resistance": sweep, "largest_outside_resistance_that_works": lim,
       "stuck_and_warm": {k: {f"{W} W": {"stuck_ok": r["jobs"]["J5_stuck_10W"][0], "warm_ok": r["jobs"]["J2_warm_10W"][0], "stuck_C": r["ranges_2.5_50_97.5"]["stuck_10W_C"]} for W, r in v.items()} for k, v in heat.items()},
       "heater_max_for_ceiling_W": {k: v[10]["heater_max_for_45C_W"] for k, v in heat.items()}, "heat_needed_W": heat["assumed_before"][10]["ranges_2.5_50_97.5"]["heat_needed_W"]}
json.dump(out, open("results_E477.json", "w"), indent=1); print(json.dumps(out, indent=1))
