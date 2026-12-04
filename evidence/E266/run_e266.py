"""E-266: BioSim exp fix, full-stay B0 verdict; C1 (no fix), D2 (crop power off, fix), K1 counters-neutral replicates."""
import sys, json, hashlib, statistics, re
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E266.txt"))
for f in FR: assert H(f) == FR[f], f
assert H("pkg/m2t_biosim/config.py").startswith("99148a19")
P = json.load(open("pkg/params.json")); S = {s["name"]: s for s in scenarios.build(200)}
NH = int(513.75 * 24); L = 0.018015
def kpa(env, k): return env[k] / env["totalMoles"] * env["totalPressure"]
def run(c, label, lights_off=False, days=None, full_log=True):
    sim = c.start(config.build(P, S["B0_nominal"]))
    if lights_off: c.set_consumer(sim, "Greenhouse_BiomassPS", "power", [0.0], ["Main_Power_Store"])
    hours = NH if days is None else days * 24
    o2_alive, co2_alive, o2_all = [], [], []; dehum = 0.0; first_death = None; daily = []; pot30 = {}
    for t in range(hours):
        c.tick(sim)
        hab = c.module(sim, "Habitat_Environment")["properties"]
        dh = c.module(sim, "Greenhouse_Dehumidifier")
        dehum += sum(sum(d["rates"]["actualFlowRates"]) for d in dh.get("producers", []) if "ater" in d["type"])
        o2 = kpa(hab, "o2Moles"); co2 = kpa(hab, "co2Moles"); o2_all.append(o2)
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
                    transpired=sum(x["m2tTranspiredL"] for x in sh), dehum_L=dehum, by_crop=by,
                    gh_co2_umol=(statistics.mean(x["m2tAvgCO2"] for x in act) if act else 0), gh_vap_kPa=kpa(gh, "vaporMoles"), gh_rh=gh["relativeHumidity"],
                    sat_vp=(act[0]["m2tSatVP"] if act else 0), hab_rh=hab["relativeHumidity"], hab_O2=o2, hab_CO2=co2))
            else:
                p = c.module(sim, "Potable_Water_Store")["properties"]["currentLevel"]
                if int(day) in (30, 60, 90): pot30[int(day)] = p
                if first_death is not None and day >= 90: break
        alive_now = daily[-1]["alive"] if (full_log and daily) else 1
        if alive_now > 0: o2_alive.append(o2); co2_alive.append(co2)
    if not full_log: return dict(first_death=first_death, potable=pot30)
    json.dump(dict(label=label, daily=daily), open(f"trace_E266_{label}.json", "w"))
    g = [d["grown_food"] for d in daily]
    return dict(first_death=first_death, alive_end=daily[-1]["alive"], crew_total=15,
                grown_rose=any(g[i] > g[i-1] + 1e-6 for i in range(1, len(g))), grown_fell=any(g[i] < g[i-1] - 1e-6 and max(g[:i]) > 0 for i in range(1, len(g))),
                o2_alive=(min(o2_alive), max(o2_alive)) if o2_alive else None, o2_all=(min(o2_all), max(o2_all)), co2_alive_max=max(co2_alive) if co2_alive else None,
                potable_min=min(d["potable"] for d in daily), transp_0_120=next((d["transpired"] for d in daily if d["day"] >= 120), daily[-1]["transpired"]),
                dehum_0_120=next((d["dehum_L"] for d in daily if d["day"] >= 120), daily[-1]["dehum_L"]), max_grown=max(g), earth_eaten=daily[0]["earth_food"] - daily[-1]["earth_food"])
res = {}
srv = server.start(jar="biosim_unmodified.jar", log="server_unmod.log")
try: c = client.BioSimClient("http://127.0.0.1:8009"); res["K1_unmod"] = [run(c, f"u{i}", full_log=False) for i in range(3)]
finally: srv.terminate(); srv.wait()
srv = server.start(jar="biosim_instrumented2.jar", log="server_instr.log")
try:
    c = client.BioSimClient("http://127.0.0.1:8009"); res["K1_instr"] = [run(c, f"i{i}", full_log=False) for i in range(3)]
    res["C1_no_fix"] = run(c, "C1_no_fix")
finally: srv.terminate(); srv.wait()
srv = server.start(jar="biosim_expfix.jar", log="server_fix.log")
try:
    c = client.BioSimClient("http://127.0.0.1:8009")
    res["B0_fix"] = run(c, "B0_fix")
    res["D2_fix_lights_off"] = run(c, "D2_fix_lights_off", lights_off=True, days=120)
finally: srv.terminate()
b, cc, d = res["B0_fix"], res["C1_no_fix"], res["D2_fix_lights_off"]
rules = dict(R1=b["alive_end"] == 15, R2=b["grown_rose"] and b["grown_fell"], R3p=b["o2_alive"] is not None and 16 <= b["o2_alive"][0] and b["o2_alive"][1] <= 23,
             R4=b["potable_min"] > 0, R5=b["co2_alive_max"] is not None and b["co2_alive_max"] <= 1.0)
T1 = dict(transp=b["transp_0_120"], dehum=b["dehum_0_120"]); T1["confirmed"] = T1["transp"] >= 440 and T1["dehum"] >= 0.5 * T1["transp"]
u, i = res["K1_unmod"], res["K1_instr"]; m = statistics.mean
k1 = dict(fd_u=[r["first_death"] for r in u], fd_i=[r["first_death"] for r in i])
k1["fd_ok"] = None not in k1["fd_u"] + k1["fd_i"] and abs(m(k1["fd_u"]) - m(k1["fd_i"])) <= 2
for dd in (30, 60, 90):
    a = [r["potable"][dd] for r in u]; bb = [r["potable"][dd] for r in i]; tol = max(0.02 * m(a), max(a) - min(a))
    k1[f"pot{dd}"] = dict(diff=m(bb) - m(a), tol=tol, ok=abs(m(bb) - m(a)) <= tol)
k1["pass"] = k1["fd_ok"] and all(k1[f"pot{dd}"]["ok"] for dd in (30, 60, 90))
controls = dict(C1=cc["first_death"] is not None and cc["first_death"] < 200, D2=d["transp_0_120"] < 0.05 * max(b["transp_0_120"], 1e-9), K1=k1["pass"])
out = dict(rules=rules, verdict="PASS" if all(rules.values()) else "FAIL", T1=T1, controls=controls, K1=k1, runs={k: v for k, v in res.items() if not k.startswith("K1")}, script_sha256=H(__file__))
json.dump(out, open("results_E266.json", "w"), indent=1, default=str)
print(json.dumps(dict(rules=rules, verdict=out["verdict"], T1=T1, controls=controls, B0={k: b[k] for k in ("first_death", "alive_end", "potable_min", "max_grown", "earth_eaten", "o2_alive", "co2_alive_max")}, C1_first_death=cc["first_death"]), indent=1, default=str))
