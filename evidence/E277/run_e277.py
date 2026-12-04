"""E-277: make-up water 59.8 kg/d (v0.6.0), arm W; arm WE adds Earth food in BioSim calorie units (C-271); otherwise E-276 B (habitat O2 feed and backup O2 generator off, Mars-air CO2 supply on, before crew arrival only); P10 with 132 d pre-planting, 3 runs;
control = E-274 P10 A1 runs. Controller v2, CO2 supply 46.9 mol/h, all three BioSim fixes plus the crew-arrival extension."""
import sys, json, hashlib, statistics, subprocess
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E277.txt"))
for f in FR: assert H(f) == FR[f], f
S = {s["name"]: s for s in scenarios.build(200)}
MISSION_D = 513.75
def kpa(env, k): return env[k] / env["totalMoles"] * env["totalPressure"]
def run(c, label, P, lead_d, earth_kg=None, cap=46.9):
    sim = c.start(config.build(P, S["B0_nominal"], earth_food_kg=earth_kg))
    acc_cap_h = 0; acc_h = 0; gh_o2_max = 0.0
    hours = int(round((lead_d + MISSION_D) * 24)); arr = int(lead_d * 24)
    prev = [None, 0.0]; eaten = 0.0; o2a, co2a = [], []; pre_band = []; mis_band = []; daily = []; first_death = None; alive = 15
    isru_total = 0.0
    if arr > 0:
        c.set_consumer(sim, "O2_To_Habitat", "O2", [0.0], ["O2_Store"]); c.set_consumer(sim, "OGS_Backup", "PotableWater", [0.0], ["Potable_Water_Store"])
    else:
        c.set_consumer(sim, "Mars_CO2_ISRU", "CO2", [0.0], ["Mars_CO2_ISRU_Store"])
    for t in range(hours):
        if t == arr and arr > 0:
            c.set_consumer(sim, "O2_To_Habitat", "O2", [16.4], ["O2_Store"]); c.set_consumer(sim, "OGS_Backup", "PotableWater", [1.0], ["Potable_Water_Store"])
            c.set_consumer(sim, "Mars_CO2_ISRU", "CO2", [0.0], ["Mars_CO2_ISRU_Store"])
        if t < arr:
            st = c.module(sim, "CO2_Store")["properties"]["currentLevel"]; ir = min(46.9, max(0.0, 5000.0 - st))
            c.set_consumer(sim, "Mars_CO2_ISRU", "CO2", [ir], ["Mars_CO2_ISRU_Store"]); isru_total += ir
        g0 = c.module(sim, "Greenhouse_Environment")["properties"]
        short = 1200e-6 * g0["totalMoles"] - g0["co2Moles"]
        up = (prev[0] + prev[1] - g0["co2Moles"]) if prev[0] is not None else 0.0
        rate = min(46.9, max(0.0, short + max(0.0, up)))
        c.set_consumer(sim, "CO2_To_Growth_Rooms", "CO2", [rate], ["CO2_Store"]); prev = [g0["co2Moles"], rate]
        ppm = g0["co2Moles"] / g0["totalMoles"] * 1e6
        (pre_band if t < arr else mis_band).append(1000 <= ppm <= 1400)
        c.tick(sim)
        for p_ in c.module(sim, "Crew_Group")["properties"]["crewPeople"]: eaten += p_.get("foodMassConsumed", 0.0)
        hab = c.module(sim, "Habitat_Environment")["properties"]

        if t >= arr and alive > 0: o2a.append(kpa(hab, "o2Moles")); co2a.append(kpa(hab, "co2Moles"))
        if (t + 1) % 24 == 0:
            md = (t + 1) / 24 - lead_d
            crew = c.module(sim, "Crew_Group")["properties"]["crewPeople"]
            alive = sum(1 for x in crew if x["currentActivity"]["name"] != "dead")
            if alive < len(crew) and first_death is None: first_death = md
            lv = lambda m: c.module(sim, m)["properties"]["currentLevel"]
            sh = c.module(sim, "Greenhouse_BiomassPS")["properties"]["shelves"]
            daily.append(dict(md=md, alive=alive, potable=lv("Potable_Water_Store"), grey=lv("Grey_Water_Store"), grown_food=lv("Grown_Food_Store"), earth_food=lv("Earth_Food_Store"),
                              co2_store=lv("CO2_Store"), food_eaten=eaten, harvest_kg=sum(x["m2tHarvestMassKg"] for x in sh), ppm=ppm, hab_O2=kpa(hab, "o2Moles"), hab_CO2=kpa(hab, "co2Moles")))
    json.dump(dict(label=label, lead_d=lead_d, daily=daily, isru_mol_set=isru_total), open(f"trace_E277_{label}.json", "w"))
    out = summarize(daily, lead_d, o2a, co2a, pre_band, mis_band, first_death); out["isru_mol_set"] = isru_total; out["acc_cap_share"] = acc_cap_h / max(acc_h, 1); out["gh_o2_max_kPa"] = gh_o2_max
    a = next((d for d in daily if d["md"] >= 0), None); out["water_at_arrival"] = (a["potable"], a["grey"]) if a else None; out["hab_O2_at_arrival"] = a["hab_O2"] if a else None
    fd = first_death if first_death else MISSION_D
    out["grown_share_safe"] = share_safe(daily, min(200.0, fd)) if fd >= 60 else None
    return out
def share_safe(daily, day):
    mis = [d for d in daily if d["md"] >= 0]; e0 = mis[0]["earth_food"]; f0 = mis[0]["food_eaten"]
    d = next((x for x in mis if x["md"] >= day), mis[-1]); tot = d["food_eaten"] - f0
    return round((tot - (e0 - d["earth_food"])) / tot, 4) if tot > 0 else None
def summarize(daily, lead_d, o2a, co2a, pre_band, mis_band, first_death):
    mis = [d for d in daily if d["md"] >= 0]; e0 = mis[0]["earth_food"] if mis else None; f0 = mis[0]["food_eaten"] if mis else 0
    def share_to(day):
        d = next((x for x in mis if x["md"] >= day), mis[-1]); tot = d["food_eaten"] - f0
        return round((tot - (e0 - d["earth_food"])) / tot, 4) if tot > 0 else None
    g = [d["grown_food"] for d in daily]
    pre = [d for d in daily if d["md"] < 0]
    return dict(first_death=first_death, alive_end=mis[-1]["alive"], grown_share_md200=share_to(200), grown_share_first_death=share_to(first_death if first_death else MISSION_D),
                grown_rose=any(g[i] > g[i-1] + 1e-6 for i in range(1, len(g))), grown_fell=any(g[i] < g[i-1] - 1e-6 and max(g[:i]) > 0 for i in range(1, len(g))),
                o2_alive=(min(o2a), max(o2a)) if o2a else None, co2_alive_max=max(co2a) if co2a else None, potable_min=min(d["potable"] for d in mis),
                earth_gone_md=next((d["md"] for d in mis if d["earth_food"] <= 0.5), None), potable_zero_md=next((d["md"] for d in mis if d["potable"] <= 0.5), None),
                pre_band=(sum(pre_band) / len(pre_band)) if pre_band else None, mis_band=sum(mis_band) / max(len(mis_band), 1),
                pre_co2_store_min=min((d["co2_store"] for d in pre), default=None), grown_store_at_arrival=(mis[0]["grown_food"] if mis else None),
                harvest_kg_by_arrival=(pre[-1]["harvest_kg"] if pre else 0.0), harvest_kg_md200=next((d["harvest_kg"] for d in mis if d["md"] >= 200), None))
def worker(label, pfile, lead_d, port, variant="new"):
    P = json.load(open(pfile))
    srv = server.start(port=port, log=f"server_{label}.log", arrival_tick=int(lead_d * 24))
    try: r = run(client.BioSimClient(f"http://127.0.0.1:{port}"), label, P, lead_d, earth_kg=(P["earth_food_kg_nominal"] * P["earth_kcal_per_g"] if variant == "WE" else None))
    finally: srv.terminate(); srv.wait()
    json.dump(r, open(f"run_{label}.json", "w"), default=str)
if len(sys.argv) > 1 and sys.argv[1] == "worker":
    worker(sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]); sys.exit(0)
jobs = [(f"W_r{i}", "pkg/params_p10.json", 132.0, "W") for i in (1, 2, 3)] + [(f"WE_r{i}", "pkg/params_p10.json", 132.0, "WE") for i in (1, 2, 3)]
order = [jobs[0], jobs[3], jobs[1], jobs[4], jobs[2], jobs[5]]
for k in range(0, 6, 2):
    ps = [subprocess.Popen([sys.executable, __file__, "worker", lab, pf, str(ld), str(8081 + j), v]) for j, (lab, pf, ld, v) in enumerate(order[k:k + 2])]
    for p in ps: assert p.wait() == 0
res = {lab: json.load(open(f"run_{lab}.json")) for lab, pf, ld, v in jobs}
W = [res[l] for l, _, _, v in jobs if v == "W"]; WE = [res[l] for l, _, _, v in jobs if v == "WE"]
e276 = json.load(open("../E276/results_E276.json"))["runs"]; B = [e276[f"B_O2cap469_r{i}"] for i in (1, 2, 3)]
rules_ok = lambda b: dict(R1=b["alive_end"] == 15, R2=b["grown_rose"] and b["grown_fell"], R3p=b["o2_alive"] is not None and 16 <= b["o2_alive"][0] and b["o2_alive"][1] <= 23, R4=b["potable_min"] > 0, R5=b["co2_alive_max"] is not None and b["co2_alive_max"] <= 1.0)
rules = {l: rules_ok(res[l]) for l, _, _, v in jobs}
T10 = dict(W_potable_min=[w["potable_min"] for w in W], W_o2_low=[w["o2_alive"][0] if w["o2_alive"] else None for w in W])
T10["confirmed"] = all(x > 0 for x in T10["W_potable_min"]) and all(x is not None and x >= 16 for x in T10["W_o2_low"])
fdv = lambda L: [v if v is not None else 514 for v in L]
fd = lambda R: [r["first_death"] for r in R]
cmp = dict(first_death=dict(E276_B=fd(B), W=fd(W), WE=fd(WE)), grown_share_safe=dict(E276_B=[b["grown_share_safe"] for b in B], W=[w["grown_share_safe"] for w in W], WE=[w["grown_share_safe"] for w in WE]),
           alive_end=dict(W=[w["alive_end"] for w in W], WE=[w["alive_end"] for w in WE]))
H1 = dict(water_delays_first_death=min(fdv(fd(W))) > max(fdv(fd(B))), earth_units_delay_first_death=min(fdv(fd(WE))) > max(fdv(fd(W))))
out = dict(rules=rules, verdict_W="PASS" if all(all(rules[l].values()) for l, _, _, v in jobs if v == "W") else "FAIL",
           verdict_WE="PASS" if all(all(rules[l].values()) for l, _, _, v in jobs if v == "WE") else "FAIL", T10=T10, comparison=cmp, H1=H1, runs=res, script_sha256=H(__file__))
json.dump(out, open("results_E277.json", "w"), indent=1, default=str)
print(json.dumps(dict(rules=rules, verdict_W=out["verdict_W"], verdict_WE=out["verdict_WE"], T10=T10, comparison=cmp, H1=H1), indent=1, default=str))
