"""E-272: CO2 controller v2 (shortfall + last hour uptake) vs v1, 3 replicates each, two runs at a time on separate local servers."""
import sys, json, hashlib, statistics, re
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E272.txt"))
for f in FR: assert H(f) == FR[f], f
assert H("pkg/m2t_biosim/config.py").startswith("655d5abe")
P = json.load(open("pkg/params.json")); S = {s["name"]: s for s in scenarios.build(200)}
NH = int(513.75 * 24); L = 0.018015
def kpa(env, k): return env[k] / env["totalMoles"] * env["totalPressure"]
def run(c, label, lights_off=False, days=None, full_log=True, cfg=None, co2_ctl=False, ctl_v=1):
    sim = c.start((cfg or config).build(P, S["B0_nominal"]))
    if lights_off: c.set_consumer(sim, "Greenhouse_BiomassPS", "power", [0.0], ["Main_Power_Store"])
    hours = NH if days is None else days * 24
    o2_alive, co2_alive, o2_all = [], [], []; dehum = 0.0; hdehum_acc = [0.0]; cond_ret = [0.0]; gh_co2_hourly = []; food_eaten = [0.0]; proc_water = [0.0]; ctl_prev = [None, 0.0]; ptot = []; first_death = None; daily = []; pot30 = {}
    for t in range(hours):
        g0 = c.module(sim, "Greenhouse_Environment")["properties"]
        if co2_ctl:
            short = 1200e-6 * g0["totalMoles"] - g0["co2Moles"]
            uptake = (ctl_prev[0] + ctl_prev[1] - g0["co2Moles"]) if (ctl_v == 2 and ctl_prev[0] is not None) else 0.0
            rate = min(19.2, max(0.0, short + max(0.0, uptake)))
            c.set_consumer(sim, "CO2_To_Growth_Rooms", "CO2", [rate], ["CO2_Store"])
            ctl_prev[0] = g0["co2Moles"]; ctl_prev[1] = rate
        if t < 120 * 24: gh_co2_hourly.append(g0["co2Moles"] / g0["totalMoles"] * 1e6)
        c.tick(sim)
        for p_ in c.module(sim, "Crew_Group")["properties"]["crewPeople"]: food_eaten[0] += p_.get("foodMassConsumed", 0.0)
        fp_ = c.module(sim, "Galley_Food_Processor"); proc_water[0] += sum(sum(d["rates"]["actualFlowRates"]) for d in fp_.get("producers", []) if d["type"] == "Water" and d.get("connections"))
        hab = c.module(sim, "Habitat_Environment")["properties"]
        dh = c.module(sim, "Greenhouse_Dehumidifier")
        dehum += sum(sum(d["rates"]["actualFlowRates"]) for d in dh.get("producers", []) if "ater" in d["type"])
        if cfg is None:
            ct = c.module(sim, "GH_Condensate_Treatment"); cond_ret[0] += sum(sum(d["rates"]["actualFlowRates"]) for d in ct.get("producers", []) if d["type"] == "PotableWater")
        hdh = c.module(sim, "Habitat_Dehumidifier"); hdehum_acc[0] += sum(sum(d["rates"]["actualFlowRates"]) for d in hdh.get("producers", []) if "ater" in d["type"])
        o2 = kpa(hab, "o2Moles"); co2 = kpa(hab, "co2Moles"); o2_all.append(o2); ptot.append(hab["totalPressure"])
        if (t + 1) % 24 == 0 or t == 0:
            day = (t + 1) / 24
            crew = c.module(sim, "Crew_Group")["properties"]["crewPeople"]
            alive = sum(1 for x in crew if x["currentActivity"]["name"] != "dead")
            if alive < len(crew) and first_death is None: first_death = day
            if full_log:
                sh = c.module(sim, "Greenhouse_BiomassPS")["properties"]["shelves"]; gh = c.module(sim, "Greenhouse_Environment")["properties"]
                lv = lambda m: c.module(sim, m)["properties"]["currentLevel"]
                by = {}
                for x in sh:
                    b = by.setdefault(x["plantType"], dict(transp=0, taken=0, waterIn=0, wetkg=0, harvW=0, harvKg=0))
                    b["transp"] += x["m2tTranspiredL"]; b["taken"] += x["m2tWaterTaken"]; b["waterIn"] += x["m2tWaterInsideBiomassL"]; b["wetkg"] += x["m2tWetBiomassKg"]; b["harvW"] += x["m2tHarvestWaterL"]; b["harvKg"] += x["m2tHarvestMassKg"]
                act = [x for x in sh if x["m2tAgeH"] > 0]
                daily.append(dict(day=day, alive=alive, potable=lv("Potable_Water_Store"), grey=lv("Grey_Water_Store"), dirty=lv("Dirty_Water_Store"),
                    grown_food=lv("Grown_Food_Store"), earth_food=lv("Earth_Food_Store"), biomass=lv("Biomass_Store"), shelf_water=sum(x["waterLevel"] for x in sh),
                    transpired=sum(x["m2tTranspiredL"] for x in sh), food_eaten=food_eaten[0], proc_water_L=proc_water[0], dehum_L=dehum, cond_return_L=cond_ret[0], hab_dehum_L=hdehum_acc[0], gh_ptot=gh["totalPressure"], hab_ptot=hab["totalPressure"], by_crop=by,
                    gh_co2_umol=(statistics.mean(x["m2tAvgCO2"] for x in act) if act else 0), gh_vap_kPa=kpa(gh, "vaporMoles"), gh_rh=gh["relativeHumidity"],
                    sat_vp=(act[0]["m2tSatVP"] if act else 0), hab_rh=hab["relativeHumidity"], hab_O2=o2, hab_CO2=co2))
            else:
                p = c.module(sim, "Potable_Water_Store")["properties"]["currentLevel"]
                if int(day) in (30, 60, 90): pot30[int(day)] = p
                if first_death is not None and day >= 90: break
        alive_now = daily[-1]["alive"] if (full_log and daily) else 1
        if alive_now > 0: o2_alive.append(o2); co2_alive.append(co2)
    if not full_log: return dict(first_death=first_death, potable=pot30)
    json.dump(dict(label=label, daily=daily), open(f"trace_E272_{label}.json", "w"))
    g = [d["grown_food"] for d in daily]
    return dict(first_death=first_death, alive_end=daily[-1]["alive"], crew_total=15,
                grown_rose=any(g[i] > g[i-1] + 1e-6 for i in range(1, len(g))), grown_fell=any(g[i] < g[i-1] - 1e-6 and max(g[:i]) > 0 for i in range(1, len(g))),
                o2_alive=(min(o2_alive), max(o2_alive)) if o2_alive else None, o2_all=(min(o2_all), max(o2_all)), co2_alive_max=max(co2_alive) if co2_alive else None,
                potable_min=min(d["potable"] for d in daily), transp_0_120=next((d["transpired"] for d in daily if d["day"] >= 120), daily[-1]["transpired"]),
                dehum_0_120=next((d["dehum_L"] for d in daily if d["day"] >= 120), daily[-1]["dehum_L"]), max_grown=max(g), earth_eaten=daily[0]["earth_food"] - daily[-1]["earth_food"], hab_ptot=(min(ptot), max(ptot)), grown_eaten_est=sum(max(0, g[i-1] - g[i]) for i in range(1, len(g))), cond_0_120=next((d["cond_return_L"] for d in daily if d["day"] >= 120), daily[-1]["cond_return_L"]), dirty_d100=next((d["dirty"] for d in daily if d["day"] >= 100), None), gh_co2_in_band_0_120=sum(1 for x in gh_co2_hourly if 1000 <= x <= 1400) / max(len(gh_co2_hourly), 1), gh_co2_range_0_120=(min(gh_co2_hourly), max(gh_co2_hourly)), potato_wet_peak=max(d["by_crop"].get("White Potato", {}).get("wetkg", 0) for d in daily), potato_wet_d120=next((d["by_crop"].get("White Potato", {}).get("wetkg", 0) for d in daily if d["day"] >= 120), None), harvest_kg={k: v["harvKg"] for k, v in daily[-1]["by_crop"].items()}, grown_eaten_0_165=next((d["food_eaten"] - (daily[0]["earth_food"] - d["earth_food"]) for d in daily if d["day"] >= 165), None), total_eaten=daily[-1]["food_eaten"], earth_left=daily[-1]["earth_food"], proc_water_0_165=next((d["proc_water_L"] for d in daily if d["day"] >= 165), daily[-1]["proc_water_L"]), proc_water_total=daily[-1]["proc_water_L"])
def worker(label, ctl_v, port):
    srv = server.start(port=port, jar="biosim_fix3.jar", log=f"server_{label}.log")
    try:
        c = client.BioSimClient(f"http://127.0.0.1:{port}"); r = run(c, label, co2_ctl=True, ctl_v=ctl_v)
    finally: srv.terminate(); srv.wait()
    json.dump(r, open(f"run_{label}.json", "w"), default=str)
if len(sys.argv) > 1 and sys.argv[1] == "worker":
    worker(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])); sys.exit(0)
import subprocess
jobs = [(f"A_v1_r{i}", 1) for i in range(1, 4)] + [(f"B_v2_r{i}", 2) for i in range(1, 4)]
order = [jobs[0], jobs[3], jobs[1], jobs[4], jobs[2], jobs[5]]
for k in range(0, 6, 2):
    ps = [subprocess.Popen([sys.executable, __file__, "worker", lab, str(v), str(8011 + j)]) for j, (lab, v) in enumerate(order[k:k + 2])]
    for p in ps: assert p.wait() == 0
res = {lab: json.load(open(f"run_{lab}.json")) for lab, v in jobs}
A = [res[l] for l, v in jobs if v == 1]; B = [res[l] for l, v in jobs if v == 2]
rules_ok = lambda b: dict(R1=b["alive_end"] == 15, R2=b["grown_rose"] and b["grown_fell"], R3p=b["o2_alive"] is not None and 16 <= b["o2_alive"][0] and b["o2_alive"][1] <= 23, R4=b["potable_min"] > 0, R5=b["co2_alive_max"] is not None and b["co2_alive_max"] <= 1.0)
rules = {l: rules_ok(res[l]) for l, v in jobs if v == 2}
T6 = dict(B_in_band=[b["gh_co2_in_band_0_120"] for b in B], A_in_band=[a["gh_co2_in_band_0_120"] for a in A])
T6["confirmed"] = all(x >= 0.90 for x in T6["B_in_band"]); controls = dict(A_below_50=all(x < 0.50 for x in T6["A_in_band"]))
fd = lambda R: [r["first_death"] for r in R]; share = lambda R: [round((r["total_eaten"] - r["earth_eaten"]) / r["total_eaten"], 3) if r["total_eaten"] else None for r in R]
surv = dict(A_first_death=fd(A), B_first_death=fd(B), A_grown_share=share(A), B_grown_share=share(B))
fa = [x if x is not None else 514 for x in fd(A)]; fb = [x if x is not None else 514 for x in fd(B)]
surv["ranges_overlap"] = not (min(fb) > max(fa) or min(fa) > max(fb))
out = dict(rules=rules, verdict="PASS" if all(all(v.values()) for v in rules.values()) else "FAIL", T6=T6, controls=controls, survival=surv, runs=res, script_sha256=H(__file__))
json.dump(out, open("results_E272.json", "w"), indent=1, default=str)
print(json.dumps(dict(rules=rules, verdict=out["verdict"], T6=T6, controls=controls, survival=surv), indent=1, default=str))
