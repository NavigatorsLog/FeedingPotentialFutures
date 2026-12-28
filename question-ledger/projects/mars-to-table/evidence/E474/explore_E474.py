"""E-474 follow-up look (NOT preregistered): which single change makes the chill job work? Usage: python3 explore_E474.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, re, subprocess, sys, os, copy, tempfile
B = json.load(open("inputs_E474.json")); src = open("run_E474.py").read(); out = {}
OPT = {"as priced": {}, "better hot sink with fan, 0.15 to 0.25 K/W": {"sink_hot_K_W": (.15, .25)}, "room kept at 20 to 24 C": {"room_C": (20, 24)}, "clear top 110 mm instead of 160": {"clear_h": 110}, "better cold fins, 0.2 to 0.4 K/W": {"sink_cold_K_W": (.2, .4)}, "foam cover over the clear top while chilling": {"clear_U_W_m2K": (.9, 1.3)},
       "better hot sink + better cold fins": {"sink_hot_K_W": (.15, .25), "sink_cold_K_W": (.2, .4)}, "better hot sink + room 20 to 24 C": {"sink_hot_K_W": (.15, .25), "room_C": (20, 24)}, "better hot sink + clear top 220 mm": {"sink_hot_K_W": (.15, .25), "clear_h": 220}, "both sinks + clear top 220 mm": {"sink_hot_K_W": (.15, .25), "sink_cold_K_W": (.2, .4), "clear_h": 220}}
for n, ch in OPT.items():
    J = copy.deepcopy(B)
    for k, v in ch.items():
        if k == "clear_h": J["box_mm"]["clear_h"] = v
        else: J[k]["lo"], J[k]["hi"] = v
    d = tempfile.mkdtemp(); json.dump(J, open(f"{d}/inputs_E474.json", "w")); open(f"{d}/run_E474.py", "w").write(src); subprocess.run([sys.executable, "run_E474.py"], cwd=d, stdout=subprocess.DEVNULL, check=True)
    r = json.load(open(f"{d}/results_E474.json")); out[n] = dict(J1_chill=r["jobs"]["J1_chill"][0], J6_power_10W=r["jobs"]["J6_power_10W"][0], J7_headroom=r["jobs"]["J7_headroom"][0], cooler_power_W=r["ranges_2.5_50_97.5"]["cooler_power_W"], stuck_10W_C=r["ranges_2.5_50_97.5"]["stuck_10W_C"], energy_kWh=r["ranges_2.5_50_97.5"]["energy_kWh_per_cycle"])
    print(n, out[n])
json.dump(out, open("explore_E474.json", "w"), indent=1)
