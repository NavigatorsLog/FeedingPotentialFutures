"""E-260 run: start the BioSim server (127.0.0.1, computation only), run the five E-051 run-3 scenarios and the D1 decoy."""
import json, sys, time, subprocess, urllib.request, hashlib
sys.path.insert(0, "pkg")
from m2t_biosim import client, scenarios, biosim_runner
from metrics_e260 import metrics
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E260.txt"))
for f in ("prereg_E260.md", "m2t_biosim_v0.1.2.zip"): assert H(f) == FR[f], f
srv = subprocess.Popen(["java", "-jar", "/home/claude/biosim/target/biosim-2.0.0-jar-with-dependencies.jar", "--host", "127.0.0.1", "--port", "8009"], stdout=open("server.log", "w"), stderr=subprocess.STDOUT)
try:
    for i in range(90):
        try: urllib.request.urlopen("http://127.0.0.1:8009/api/simulation", timeout=2).read(); break
        except Exception: time.sleep(2)
    P = json.load(open("pkg/params.json")); c = client.BioSimClient("http://127.0.0.1:8009")
    S = {s["name"]: s for s in scenarios.build(200)}
    E = json.load(open("/home/claude/m2t_research/E051/E051_results.json"))["run3"]
    out = {}
    runs = [(n, n, P["earth_food_kg_nominal"]) for n in ("B0_nominal", "B1_lights_off_14d", "B2_no_water_30d", "B3_plus3_100d", "B4_eva_doubled")] + [("D1_B0_food_doubled", "B0_nominal", 2 * P["earth_food_kg_nominal"])]
    for label, name, ef in runs:
        t0 = time.time(); r = biosim_runner.run(c, P, S[name], ef)
        r["end_Crew_Group"] = c.module(r["simId"], "Crew_Group")
        m = metrics(r, ef); m["wall_s"] = round(time.time() - t0, 1); out[label] = m
        json.dump(r, open(f"run_{label}.json", "w"), default=str)
        print(label, m, flush=True)
    K = {}
    for n in ("B0_nominal", "B1_lights_off_14d", "B2_no_water_30d", "B3_plus3_100d", "B4_eva_doubled"):
        m, e = out[n], E[n]
        K[n] = dict(biomass=m["max_biomass_kg"] == 0 and e["max_biomass_kg"] == 0, stop=abs(m["crew_eating_stops_day"] - e["crew_eating_stops_day"]) <= 1,
                    dead=m["crew_dead"] == e["crew_dead"] == m["crew_total"], potable=abs(m["potable_zero_day"] - e["potable_zero_day"]) <= 2,
                    eaten=abs(m["earth_food_eaten_kg"] / e["earth_food_eaten_kg"] - 1) <= 0.03)
    D1 = out["D1_B0_food_doubled"]["crew_eating_stops_day"] - out["B0_nominal"]["crew_eating_stops_day"]
    res = dict(runs=out, K1=K, K1_pass=all(all(v.values()) for v in K.values()), D1_shift_days=D1, D1_pass=D1 >= 5,
               biosim_jar_sha256=H("/home/claude/biosim/target/biosim-2.0.0-jar-with-dependencies.jar"), script_sha256=H(__file__))
    res["verdict"] = "PASS" if res["K1_pass"] and res["D1_pass"] else "FAIL"
    json.dump(res, open("results_E260.json", "w"), indent=1); print(json.dumps({k: v for k, v in res.items() if k != "runs"}, indent=1))
finally:
    srv.terminate()
