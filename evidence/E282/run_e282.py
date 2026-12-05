"""E-282: Earth food corrected to BioSim calories (v0.6.4: 4,757.6 kg WHEAT-typed = 15.70 million kcal, was 15,700 kg = 51.8 million kcal); then the second look: P10 planted on arrival (A1, lead 0) vs 132 d pre-planting (A2), 3 runs each; grown share by calories (primary) and by mass (habitat O2 feed and backup O2 generator off, Mars-air CO2 supply on, before crew arrival only); P10 with 132 d pre-planting, 3 runs;
control = E-274 P10 A1 runs. Controller v2, CO2 supply 46.9 mol/h, all three BioSim fixes plus the crew-arrival extension."""
import sys, json, hashlib, statistics, subprocess
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E282.txt"))
for f in FR: assert H(f) == FR[f], f
S = {s["name"]: s for s in scenarios.build(200)}
MISSION_D = 513.75
O2_SET_KPA = 19.0; O2_CAP = 32.8
EARTH_KCAL_PER_BIOSIM_KG = 3300.0  # WHEAT, BioSim Wheat.getCaloriesPerKilogram
def kpa(env, k): return env[k] / env["totalMoles"] * env["totalPressure"]
def run(c, label, P, lead_d, earth_kg=None, cap=46.9):
    sim = c.start(config.build(P, S["B0_nominal"], earth_food_kg=earth_kg))
    acc_cap_h = 0; acc_h = 0; gh_o2_max = 0.0; delivered = [0.0]; o2prev = [None, 0.0]; crew_o2 = [0.0, 0]; kcal = [0.0]; feed = [0.0, 0]; o2pct = []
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
        if t >= arr:
            h0 = c.module(sim, "Habitat_Environment")["properties"]
            tgt = O2_SET_KPA / h0["totalPressure"] * h0["totalMoles"]; o2n = h0["o2Moles"]
            use = (o2prev[0] + o2prev[1] - o2n) if o2prev[0] is not None else 16.4
            orate = min(O2_CAP, max(0.0, (tgt - o2n) + max(0.0, use)))
            c.set_consumer(sim, "O2_To_Habitat", "O2", [orate], ["O2_Store"]); o2prev = [o2n, orate]; feed[0] += orate; feed[1] += 1
        g0 = c.module(sim, "Greenhouse_Environment")["properties"]
        short = 1200e-6 * g0["totalMoles"] - g0["co2Moles"]
        up = (prev[0] + prev[1] - g0["co2Moles"]) if prev[0] is not None else 0.0
        rate = min(46.9, max(0.0, short + max(0.0, up)))
        c.set_consumer(sim, "CO2_To_Growth_Rooms", "CO2", [rate], ["CO2_Store"]); prev = [g0["co2Moles"], rate]
        ppm = g0["co2Moles"] / g0["totalMoles"] * 1e6
        (pre_band if t < arr else mis_band).append(1000 <= ppm <= 1400)
        c.tick(sim)
        for p_ in c.module(sim, "Crew_Group")["properties"]["crewPeople"]:
            eaten += p_.get("foodMassConsumed", 0.0)
            if t >= arr: crew_o2[0] += p_.get("O2Consumed", 0.0); kcal[0] += p_.get("caloriesConsumed", 0.0)
        if t >= arr: crew_o2[1] += 1
        hab = c.module(sim, "Habitat_Environment")["properties"]
        bpm = c.module(sim, "Greenhouse_BiomassPS"); delivered[0] += sum(sum(d["rates"]["actualFlowRates"]) for d in bpm.get("producers", []) if d["type"] == "Biomass")

        if t >= arr and alive > 0: o2a.append(kpa(hab, "o2Moles")); co2a.append(kpa(hab, "co2Moles")); o2pct.append(100.0 * hab["o2Moles"] / hab["totalMoles"])
        if (t + 1) % 24 == 0:
            md = (t + 1) / 24 - lead_d
            crew = c.module(sim, "Crew_Group")["properties"]["crewPeople"]
            alive = sum(1 for x in crew if x["currentActivity"]["name"] != "dead")
            if alive < len(crew) and first_death is None: first_death = md
            lv = lambda m: c.module(sim, m)["properties"]["currentLevel"]
            sh = c.module(sim, "Greenhouse_BiomassPS")["properties"]["shelves"]
            daily.append(dict(md=md, alive=alive, potable=lv("Potable_Water_Store"), grey=lv("Grey_Water_Store"), grown_food=lv("Grown_Food_Store"), earth_food=lv("Earth_Food_Store"),
                              co2_store=lv("CO2_Store"), o2_store=lv("O2_Store"), kcal_eaten=kcal[0], gh_o2_pct=100.0 * g0["o2Moles"] / g0["totalMoles"], gh_o2_kpa=kpa(g0, "o2Moles"), food_eaten=eaten, harvest_kg=sum(x["m2tHarvestMassKg"] for x in sh), ppm=ppm, hab_O2=kpa(hab, "o2Moles"), hab_CO2=kpa(hab, "co2Moles")))
    json.dump(dict(label=label, lead_d=lead_d, daily=daily, isru_mol_set=isru_total), open(f"trace_E282_{label}.json", "w"))
    out = summarize(daily, lead_d, o2a, co2a, pre_band, mis_band, first_death); out["isru_mol_set"] = isru_total; out["biomass_delivered_kg"] = delivered[0]; out["harvest_kg_total"] = daily[-1]["harvest_kg"]; out["delivered_share"] = delivered[0] / max(daily[-1]["harvest_kg"], 1e-9); out["crew_o2_mol_h"] = crew_o2[0] / max(crew_o2[1], 1); out["o2_feed_mol_h"] = feed[0] / max(feed[1], 1); out["o2_pct_max"] = max(o2pct) if o2pct else None; out["o2_store_end"] = c.module(sim, "O2_Store")["properties"]["currentLevel"]; out["gh_o2_pct_max"] = max(d["gh_o2_pct"] for d in daily); out.update(cal_share(daily)); out["o2_store_full_md"] = next((d["md"] for d in daily if d["o2_store"] >= 99990), None)
    a = next((d for d in daily if d["md"] >= 0), None); out["water_at_arrival"] = (a["potable"], a["grey"]) if a else None; out["hab_O2_at_arrival"] = a["hab_O2"] if a else None
    fd = first_death if first_death else MISSION_D
    out["grown_share_safe"] = share_safe(daily, min(200.0, fd)) if fd >= 60 else None
    return out
def cal_share(daily):
    mis = [d for d in daily if d["md"] >= 0]; e0 = mis[0]["earth_food"]; k0 = mis[0]["kcal_eaten"]
    def at(day):
        d = next((x for x in mis if x["md"] >= day), mis[-1]); tot = d["kcal_eaten"] - k0
        return round(1.0 - (e0 - d["earth_food"]) * EARTH_KCAL_PER_BIOSIM_KG / tot, 4) if tot > 0 else None
    return dict(cal_share_md200=at(200), cal_share_whole=at(MISSION_D), kcal_per_person_day=(mis[-1]["kcal_eaten"] - k0) / 15.0 / max(mis[-1]["md"] - mis[0]["md"], 1))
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
    try: r = run(client.BioSimClient(f"http://127.0.0.1:{port}"), label, P, lead_d, earth_kg=(P["earth_food_kg_nominal"] * P["earth_kcal_per_g"] * 1000.0 / EARTH_KCAL_PER_BIOSIM_KG if variant == "WE" else None))
    finally: srv.terminate(); srv.wait()
    json.dump(r, open(f"run_{label}.json", "w"), default=str)
if len(sys.argv) > 1 and sys.argv[1] == "worker":
    worker(sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]); sys.exit(0)
jobs = [(f"A1_r{i}", "pkg/params_p10.json", 0.0, "WE") for i in (1, 2, 3)] + [(f"A2_r{i}", "pkg/params_p10.json", 132.0, "WE") for i in (1, 2, 3)]
for k in range(0, 6, 2):
    ps = [subprocess.Popen([sys.executable, __file__, "worker", lab, pf, str(ld), str(8181 + j), v]) for j, (lab, pf, ld, v) in enumerate(jobs[k:k + 2])]
    for p in ps: assert p.wait() == 0
res = {lab: json.load(open(f"run_{lab}.json")) for lab, pf, ld, v in jobs}
fdv = lambda R: [r["first_death"] if r["first_death"] is not None else 514 for r in R]
A1 = [res[f"A1_r{i}"] for i in (1, 2, 3)]; A2 = [res[f"A2_r{i}"] for i in (1, 2, 3)]
rules_ok = lambda b: dict(R1=b["alive_end"] == 15, R2=b["grown_rose"] and b["grown_fell"], R3p=b["o2_alive"] is not None and 16 <= b["o2_alive"][0] and b["o2_alive"][1] <= 23, R4=b["potable_min"] > 0, R5=b["co2_alive_max"] is not None and b["co2_alive_max"] <= 1.0, R6=b["o2_pct_max"] is not None and b["o2_pct_max"] <= 35.0)
rules = {l: rules_ok(res[l]) for l, _, _, _ in jobs}
cw = lambda R: [r["cal_share_whole"] for r in R]
H1 = dict(A2_above_A1=min(cw(A2)) > max(cw(A1)))
H2 = dict(A1_within_5pt_of_42_35=all(abs(x - 0.4235) <= 0.05 for x in cw(A1)), A2_within_5pt_of_52_50=all(abs(x - 0.5250) <= 0.05 for x in cw(A2)))
H3 = dict(A2_above_50pct=all(x > 0.50 for x in cw(A2)), A1_above_50pct=all(x > 0.50 for x in cw(A1)))
H4 = dict(A2_first_death_later=min(fdv([res[f"A2_r{i}"] for i in (1, 2, 3)])) > max(fdv([res[f"A1_r{i}"] for i in (1, 2, 3)])))
tab = {l: dict(first_death=res[l]["first_death"], cal_whole=res[l]["cal_share_whole"], cal_md200=res[l]["cal_share_md200"], mass_md200=res[l]["grown_share_md200"], kcal_pp_d=res[l]["kcal_per_person_day"], alive_end=res[l]["alive_end"], o2=res[l]["o2_alive"], potable_min=res[l]["potable_min"], earth_gone_md=res[l]["earth_gone_md"]) for l, _, _, _ in jobs}
out = dict(rules=rules, verdict="PASS" if all(all(v.values()) for v in rules.values()) else "FAIL", H1=H1, H2=H2, H3=H3, H4=H4, table=tab, runs=res, script_sha256=hashlib.sha256(open(__file__, "rb").read()).hexdigest())
json.dump(out, open("results_E282.json", "w"), indent=1, default=str)
print(json.dumps(dict(rules=rules, verdict=out["verdict"], H1=H1, H2=H2, H3=H3, H4=H4, table=tab), indent=1, default=str))
