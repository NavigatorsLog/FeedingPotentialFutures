"""E-261 verdict run: frozen v0.2.0, nominal B0 and decoy D2 (crop power off all stay), full 513.75 days."""
import sys, json, hashlib, time
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E261.txt"))
for f in FR: assert H(f) == FR[f], f
P = json.load(open("pkg/params.json")); S = {s["name"]: s for s in scenarios.build(200)}
D_h = int(round(P["mission_days"] * 24)); R = 8.314
def run(c, label, lights_off):
    sim = c.start(config.build(P, S["B0_nominal"]))
    if lights_off: c.set_consumer(sim, "Greenhouse_BiomassPS", "power", [0.0], ["Main_Power_Store"])
    tr = []
    for t in range(D_h):
        c.tick(sim)
        if t % 24 == 0:
            hab = c.module(sim, "Habitat_Environment")["properties"]; gh = c.module(sim, "Greenhouse_Environment")["properties"]
            row = dict(day=t / 24, hab_O2_kPa=hab["o2Moles"] * R * hab["temperatureInKelvin"] / hab["currentVolume"], hab_CO2_kPa=hab["co2Moles"] * R * hab["temperatureInKelvin"] / hab["currentVolume"],
                       gh_CO2_kPa=gh["co2Moles"] * R * gh["temperatureInKelvin"] / gh["currentVolume"])
            for m in ("Earth_Food_Store", "Grown_Food_Store", "Biomass_Store", "Potable_Water_Store", "CO2_Store", "O2_Store"):
                row[m] = c.module(sim, m)["properties"]["currentLevel"]
            tr.append(row)
    crew = c.module(sim, "Crew_Group")["properties"]["crewPeople"]
    alive = sum(1 for x in crew if x["currentActivity"]["name"] != "dead")
    g = [r["Grown_Food_Store"] for r in tr]
    out = dict(crew_alive=alive, crew_total=len(crew), max_biomass_kg=max(r["Biomass_Store"] for r in tr), grown_food_rose=any(g[i] > g[i-1] + 1e-6 for i in range(1, len(g))),
               max_grown_food_kg=max(g), hab_O2_kPa_min=min(r["hab_O2_kPa"] for r in tr), hab_O2_kPa_max=max(r["hab_O2_kPa"] for r in tr),
               hab_CO2_kPa_max=max(r["hab_CO2_kPa"] for r in tr), gh_CO2_kPa_min=min(r["gh_CO2_kPa"] for r in tr), gh_CO2_kPa_max=max(r["gh_CO2_kPa"] for r in tr),
               potable_min_L=min(r["Potable_Water_Store"] for r in tr), earth_food_eaten_kg=tr[0]["Earth_Food_Store"] - tr[-1]["Earth_Food_Store"])
    json.dump(tr, open(f"trace_{label}.json", "w"))
    return out
srv = server.start()
try:
    c = client.BioSimClient("http://127.0.0.1:8009"); res = {}
    for label, off in (("B0_nominal", False), ("D2_lights_off", True)):
        t0 = time.time(); res[label] = run(c, label, off); res[label]["wall_s"] = round(time.time() - t0); print(label, res[label], flush=True)
    b = res["B0_nominal"]; d = res["D2_lights_off"]
    rules = dict(R1_crew_alive=b["crew_alive"] == b["crew_total"], R2_crops_grow=b["max_biomass_kg"] > 0 and b["grown_food_rose"],
                 R3_O2_band=16 <= b["hab_O2_kPa_min"] and b["hab_O2_kPa_max"] <= 23, R4_potable=b["potable_min_L"] > 0)
    decoy = dict(D2_crops_fail=not d["grown_food_rose"] and d["max_grown_food_kg"] == 0)
    verdict = "PASS" if all(rules.values()) and all(decoy.values()) else "FAIL"
    json.dump(dict(runs=res, rules=rules, decoy=decoy, verdict=verdict, script_sha256=H(__file__)), open("results_E261.json", "w"), indent=1)
    print(json.dumps(dict(rules=rules, decoy=decoy, verdict=verdict), indent=1))
finally:
    srv.terminate()
