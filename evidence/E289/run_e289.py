"""E-289: E-288 rerun on fix10 (BioSim BiomassStore partial take now reduces the leftover's water with its mass); adds water and residue ledgers against harvest logs; control E-287 (stand-in) and E-288 (residue route, bug). Previously E-288: design residue route replaces the after-arrival CO2 stand-in (fix9: processor dry waste = inedible dry matter; oxidizer burns received residue, 0.42 kg C/kg, 1 mol O2 per mol C; v0.6.5 caps 40 mol/h); Mars-air CO2 stand-in back to precursor only; design intake; D1 and D2 vs E-287. Previously E-287: BioSim crop light and carbon aligned to the design (fix8: sweet potato PPF 432.1 to 648.15 = design DLI 28 at 12 h; dry bean PPF 555.55 to 370.37 = design DLI 24 at 18 h; peanut BCF 0.60 to 0.50 = BVAD); design intake; D1 (A1) and D2 (A2), 3 runs each; control E-285 D1, D2. Previously E-286: intake margin test for planting on arrival (A1): arm H BioSim intake (scale 1.0, 3,617 kcal), arm M 3,300 kcal (scale 0.9123); prediction from E-285 D1 margin: break-even ~3,362. Built on E-285: fix7 jar = XFRT (E-284) + BioSim serving fix (each food store asked only for calories still needed) + food-scale switch. Arms: F (serving fix, BioSim intake, A2), D2 (design intake 0.8665, A2), D1 (design intake, A1); 3 runs each; CO2 allowance on; control for F = E-284 X: P10 planted on arrival (A1, lead 0) vs 132 d pre-planting (A2), 3 runs each; grown share by calories (primary) and by mass (habitat O2 feed and backup O2 generator off, Mars-air CO2 supply on, before crew arrival only); P10 with 132 d pre-planting, 3 runs;
control = E-274 P10 A1 runs. Controller v2, CO2 supply 46.9 mol/h, all three BioSim fixes plus the crew-arrival extension."""
import sys, json, hashlib, statistics, subprocess
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E289.txt") if not l.startswith("#") and l.split()[1] not in ("run_e289.py",))
for f in FR: assert H(f) == FR[f], f
S = {s["name"]: s for s in scenarios.build(200)}
MISSION_D = 513.75
O2_SET_KPA = 19.0; O2_CAP = 32.8
FOOD_SCALE = 0.8665  # 3134.2857 / 3617.2
EARTH_KCAL_PER_BIOSIM_KG = 3300.0  # WHEAT, BioSim Wheat.getCaloriesPerKilogram
def kpa(env, k): return env[k] / env["totalMoles"] * env["totalPressure"]
def run(c, label, P, lead_d, earth_kg=None, cap=46.9):
    sim = c.start(config.build(P, S["B0_nominal"], earth_food_kg=earth_kg))
    acc_cap_h = 0; acc_h = 0; gh_o2_max = 0.0; delivered = [0.0]; o2prev = [None, 0.0]; crew_o2 = [0.0, 0]; kcal = [0.0]; isru_mis = [0.0]; low400 = [0, 0]; o2led = dict(crop=0.0, crew=0.0, ox=0.0, res_kg=0.0, res_burn_kg=0.0, proc_water=0.0, hours=0); feed = [0.0, 0]; o2pct = []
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
        if t == arr and arr > 0: c.set_consumer(sim, "Mars_CO2_ISRU", "CO2", [0.0], ["Mars_CO2_ISRU_Store"])
        if t < arr:  # E-288: stand-in before arrival only
            st = c.module(sim, "CO2_Store")["properties"]["currentLevel"]; ir = min(46.9, max(0.0, 5000.0 - st))
            c.set_consumer(sim, "Mars_CO2_ISRU", "CO2", [ir], ["Mars_CO2_ISRU_Store"]); isru_total += ir
            if t >= arr: isru_mis[0] += ir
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
        if t >= arr: low400[0] += ppm < 400; low400[1] += 1
        c.tick(sim)
        for p_ in c.module(sim, "Crew_Group")["properties"]["crewPeople"]:
            eaten += p_.get("foodMassConsumed", 0.0)
            if t >= arr: crew_o2[0] += p_.get("O2Consumed", 0.0); kcal[0] += p_.get("caloriesConsumed", 0.0)
        if t >= arr: crew_o2[1] += 1
        if t >= arr:
            fr = lambda mod, kind, typ: sum(sum(d["rates"]["actualFlowRates"]) for d in c.module(sim, mod).get(kind, []) if d["type"] == typ and isinstance(d["rates"]["actualFlowRates"], list))
            o2led["crop"] += fr("O2_From_Growth_Rooms", "consumers", "O2"); o2led["ox"] += fr("Residue_Oxidizer", "consumers", "O2")
            o2led["res_kg"] += fr("Galley_Food_Processor", "producers", "DryWaste"); o2led["res_burn_kg"] += fr("Residue_Oxidizer", "consumers", "DryWaste"); o2led["proc_water"] += fr("Galley_Food_Processor", "producers", "Water"); o2led["hours"] += 1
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
    json.dump(dict(label=label, lead_d=lead_d, daily=daily, isru_mol_set=isru_total), open(f"trace_E289_{label}.json", "w"))
    out = summarize(daily, lead_d, o2a, co2a, pre_band, mis_band, first_death); out["isru_mol_set"] = isru_total; out["biomass_delivered_kg"] = delivered[0]; out["harvest_kg_total"] = daily[-1]["harvest_kg"]; out["delivered_share"] = delivered[0] / max(daily[-1]["harvest_kg"], 1e-9); out["crew_o2_mol_h"] = crew_o2[0] / max(crew_o2[1], 1); out["o2_feed_mol_h"] = feed[0] / max(feed[1], 1); out["o2_pct_max"] = max(o2pct) if o2pct else None; out["o2_store_end"] = c.module(sim, "O2_Store")["properties"]["currentLevel"]; out["gh_o2_pct_max"] = max(d["gh_o2_pct"] for d in daily); out.update(cal_share(daily)); out["isru_mis_mol"] = isru_mis[0]; out["o2_ledger"] = dict(o2led, crew=crew_o2[0]); out["isru_mis_kg_d"] = isru_mis[0] * 0.04401 / MISSION_D; out["gh_below400_share"] = low400[0] / max(low400[1], 1); out["o2_store_full_md"] = next((d["md"] for d in daily if d["o2_store"] >= 99990), None)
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
def worker(label, pfile, lead_d, port, variant="new", scale=1.0):
    P = json.load(open(pfile))
    srv = server.start(port=port, log=f"server_{label}.log", arrival_tick=int(lead_d * 24), food_scale=scale)
    try: r = run(client.BioSimClient(f"http://127.0.0.1:{port}"), label, P, lead_d, earth_kg=(P["earth_food_kg_nominal"] * P["earth_kcal_per_g"] * 1000.0 / EARTH_KCAL_PER_BIOSIM_KG if variant == "WE" else None))
    finally: srv.terminate(); srv.wait()
    json.dump(r, open(f"run_{label}.json", "w"), default=str)
if len(sys.argv) > 1 and sys.argv[1] == "worker":
    worker(sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), sys.argv[6], float(sys.argv[7])); sys.exit(0)
import re
def log_stats(label, arr_tick, d0=200, d1=300):
    K = {"Wheat": 3300, "White Potato": 760, "Sweet Potato": 1140, "Dry Bean": 3490, "Peanut": 5680, "Lettuce": 180, "Tomato": 220}
    deaths0 = 0; mature = 0; ed_kcal = 0.0
    for line in open(f"server_{label}.log"):
        if "crops have died from low CO2 at 0.0 days" in line: deaths0 += 1
        m = re.search(r"Harvested ([0-9.]+)kg of ([A-Za-z ]+?) \(([0-9.]+)% inedible\) after ([0-9.]+) days of growth on tick (\d+)", line)
        if m and float(m.group(4)) >= 1:
            mature += 1; tk = int(m.group(5))
            if arr_tick + d0 * 24 <= tk < arr_tick + d1 * 24: ed_kcal += float(m.group(1)) * (1 - float(m.group(3)) / 100) * K[m.group(2)]
    return dict(low_co2_deaths_age0=deaths0, mature_harvests=mature, harvest_edible_kcal_d_200_300=ed_kcal / (d1 - d0))
def grown_kcal_d(label, prefix, d0=200, d1=300):
    d = [x for x in json.load(open(f"{prefix}_{label}.json"))["daily"] if x["md"] >= 0]
    x = next(t for t in d if t["md"] >= d0); y = next((t for t in d if t["md"] >= d1), d[-1])
    return ((y["kcal_eaten"] - x["kcal_eaten"]) - (x["earth_food"] - y["earth_food"]) * EARTH_KCAL_PER_BIOSIM_KG) / (y["md"] - x["md"])
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "dev":
    P = json.load(open("pkg/params_p10.json")); MISSION_D = 60.0; sc = float(sys.argv[2]); pt = int(sys.argv[3])
    srv = server.start(port=pt, log=f"dev_server_{sc}.log", arrival_tick=132 * 24, food_scale=sc)
    try:
        r = run(client.BioSimClient(f"http://127.0.0.1:{pt}"), f"dev{sc}", P, 132.0, earth_kg=P["earth_food_kg_nominal"] * P["earth_kcal_per_g"] * 1000.0 / EARTH_KCAL_PER_BIOSIM_KG)
        print(sc, {k: r[k] for k in ("kcal_per_person_day", "cal_share_whole", "alive_end", "o2_alive")})
    finally: srv.terminate(); srv.wait()
    sys.exit(0)
import re
DES = {"Wheat": 21.4, "White Potato": 102.6, "Sweet Potato": 82.1, "Dry Bean": 10.8, "Peanut": 6.0}
AREA = {"Wheat": (13, 160.2), "White Potato": (19, 73.4), "Sweet Potato": (13, 54.8), "Dry Bean": (13, 23.8), "Peanut": (15, 29.9)}
def crop_yield(path):
    ed = {}; n = {}
    for line in open(path):
        m = re.search(r"Harvested ([0-9.]+)kg of ([A-Za-z ]+?) \(([0-9.]+)% inedible\) after ([0-9.]+) days", line)
        if m and float(m.group(4)) >= 1 and m.group(2) in DES:
            c = m.group(2); ed[c] = ed.get(c, 0) + float(m.group(1)) * (1 - float(m.group(3)) / 100); n.setdefault(c, [0, 0]); n[c][0] += 1; n[c][1] += float(m.group(4))
    return {c: ed[c] / n[c][0] / (AREA[c][1] / AREA[c][0]) / (n[c][1] / n[c][0]) * 1000 for c in DES if c in n}
jobs = [(f"D1_r{i}", "pkg/params_p10.json", 0.0, "WE", FOOD_SCALE) for i in (1, 2, 3)] + [(f"D2_r{i}", "pkg/params_p10.json", 132.0, "WE", FOOD_SCALE) for i in (1, 2, 3)]
for k in range(0, 6, 2):
    ps = [subprocess.Popen([sys.executable, __file__, "worker", lab, pf, str(ld), str(8281 + j), v, str(sc)]) for j, (lab, pf, ld, v, sc) in enumerate(jobs[k:k + 2])]
    for p in ps: assert p.wait() == 0
jobs = [(l, pf, ld, v) for l, pf, ld, v, sc in jobs]
res = {lab: json.load(open(f"run_{lab}.json")) for lab, pf, ld, v in jobs}
rules_ok = lambda b: dict(R1=b["alive_end"] == 15, R2=b["grown_rose"] and b["grown_fell"], R3p=b["o2_alive"] is not None and 16 <= b["o2_alive"][0] and b["o2_alive"][1] <= 23, R4=b["potable_min"] > 0, R5=b["co2_alive_max"] is not None and b["co2_alive_max"] <= 1.0, R6=b["o2_pct_max"] is not None and b["o2_pct_max"] <= 35.0)
rules = {l: rules_ok(res[l]) for l, _, _, _ in jobs}
earth_end = lambda path: json.load(open(path))["daily"][-1]["earth_food"]
Y = {l: crop_yield(f"server_{l}.log") for l in res}
Yc = {f"{a}_r{i}": crop_yield(f"../E287/server_{a}_r{i}.log") for a in ("D1", "D2") for i in (1, 2, 3)}
avg = lambda D, c: sum(d[c] for d in D.values()) / len(D)
def bal(r):
    L = r["o2_ledger"]; d = max(L["hours"], 1) / 24.0; k = 0.032
    return dict(crop_kg_d=L["crop"] * k / d, crew_kg_d=L["crew"] * k / d, ox_kg_d=L["ox"] * k / d, balance_kg_d=(L["crop"] - L["crew"] - L["ox"]) * k / d, residue_dry_kg_d=L["res_kg"] / d, residue_burned_kg_d=L["res_burn_kg"] / d)
B = {l: bal(res[l]) for l in res}
T17 = dict(burned_share={l: B[l]["residue_burned_kg_d"] / max(B[l]["residue_dry_kg_d"], 1e-9) for l in B}); T17["confirmed"] = all(v >= 0.90 for v in T17["burned_share"].values())
Ctl = {l: json.load(open(f"../E287/run_{l}.json")) for l in res}
gk = {l: grown_kcal_d(l, "trace_E289") for l in res}; gkc = {l: grown_kcal_d(l, "../E287/trace_E287") for l in res}
H1 = dict(below400={l: res[l]["gh_below400_share"] for l in res}, crop_kcal_d=gk, control=gkc)
H1["confirmed"] = all(res[l]["gh_below400_share"] <= 0.01 and gk[l] >= 0.90 * gkc[l] for l in res)
H2 = dict(o2_balance_kg_d={l: B[l]["balance_kg_d"] for l in B}, design_E193=-5.19); H2["negative_all"] = all(B[l]["balance_kg_d"] < 0 for l in B)
el = {l: earth_end(f"trace_E289_{l}.json") for l in res}
def harvest_inedible(label, arr_tick):
    w = 0.0; d = 0.0
    for line in open(f"server_{label}.log"):
        m = re.search(r"Harvested ([0-9.]+)kg of ([A-Za-z ]+?) \(([0-9.]+)% inedible\) after ([0-9.]+) days of growth on tick (\d+)", line)
        if m and int(m.group(5)) >= arr_tick: x = float(m.group(1)) * float(m.group(3)) / 100; w += 0.9 * x; d += 0.1 * x
    return w, d
lead = {l: ld for l, _, ld, _ in jobs}
T18 = {}
for l in res:
    w, d = harvest_inedible(l, int(lead[l] * 24)); L = res[l]["o2_ledger"]
    T18[l] = dict(proc_water_L=L["proc_water"], harvest_inedible_water_L=w, water_ratio=L["proc_water"] / max(w, 1e-9), residue_kg=L["res_kg"], harvest_inedible_dry_kg=d, residue_ratio=L["res_kg"] / max(d, 1e-9))
T18c = all(0.90 <= T18[l]["water_ratio"] <= 1.10 and 0.90 <= T18[l]["residue_ratio"] <= 1.10 for l in T18)
C288 = {l: json.load(open(f"../E288/run_{l}.json")) for l in res}
REP = dict(T18=T18, T18_confirmed=T18c, potable_min_E288={l: C288[l]["potable_min"] for l in res}, o2_ledger=B, earth_left=el, cal_share_whole={l: res[l]["cal_share_whole"] for l in res}, isru_after_arrival_mol={l: res[l]["isru_mis_mol"] for l in res}, potable_min={l: res[l]["potable_min"] for l in res})
verdict = {arm: ("PASS" if all(all(rules[f"{arm}_r{i}"].values()) for i in (1, 2, 3)) else "FAIL") for arm in ("D1", "D2")}
out = dict(rules=rules, verdict=verdict, T17=T17, T18=T18c, H1=H1, H2=H2, reported=REP, runs=res, script_sha256=hashlib.sha256(open(__file__, "rb").read()).hexdigest())
json.dump(out, open("results_E289.json", "w"), indent=1, default=str)
print(json.dumps(dict(rules=rules, verdict=verdict, T17=T17, T18=T18c, H1=H1, H2=H2, reported=REP), indent=1, default=str))
