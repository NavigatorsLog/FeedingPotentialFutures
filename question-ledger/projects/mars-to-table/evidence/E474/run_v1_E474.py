"""E-474 version 1 check (amendment A1). Usage: python3 run_v1_E474.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, os, shutil, subprocess, sys, tempfile
d = tempfile.mkdtemp(); shutil.copy("inputs_E474_v1.json", f"{d}/inputs_E474.json"); shutil.copy("run_E474.py", d); subprocess.run([sys.executable, "run_E474.py"], cwd=d, stdout=subprocess.DEVNULL, check=True)
r = json.load(open(f"{d}/results_E474.json")); J = json.load(open("inputs_E474_v1.json")); v = J["vent_tube_mm"]
rho = lambda T: 216.7 * 6.112 * math.exp(17.62 * T / (243.12 + T)) / (273.15 + T); A = math.pi * (v["bore"] / 2000) ** 2 * v["count"]
r["passive_vent_damp_in_g_over_4_d"] = J["vapour_diffusion_m2_s"]["v"] * A * (0.6 * rho(28) - rho(4) * 0.0) / (v["length"] / 1000) * 4 * 86400; r["passive_vent_pass"] = r["passive_vent_damp_in_g_over_4_d"] < 0.1
json.dump(r, open("results_E474_v1.json", "w"), indent=1); print(json.dumps({k: r[k] for k in ("jobs", "ranges_2.5_50_97.5", "heater_max_for_45C_W", "decoy_bare_box_J1", "passive_vent_damp_in_g_over_4_d", "passive_vent_pass")}, indent=0))
