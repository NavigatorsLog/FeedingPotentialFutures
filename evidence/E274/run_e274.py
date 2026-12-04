"""E-274: BioSim plan step 3. P10 crops with pre-planting lead 132 d (DR-93 A2) vs P10 planted on arrival (A1); 3 runs each;
P9 A1 reference = E-273 runs. Controller v2, CO2 supply 46.9 mol/h, all three BioSim fixes plus the crew-arrival extension."""
import sys, json, hashlib, statistics, subprocess
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E274.txt"))
for f in FR: assert H(f) == FR[f], f
S = {s["name"]: s for s in scenarios.build(200)}
MISSION_D = 513.75
def kpa(env, k): return env[k] / env["totalMoles"] * env["totalPressure"]
def run(c, label, P, lead_d):
    sim = c.start(config.build(P, S["B0_nominal"]))
    hours = int(round((lead_d + MISSION_D) * 24)); arr = int(lead_d * 24)
    prev = [None, 0.0]; eaten = 0.0; o2a, co2a = [], []; pre_band = []; mis_band = []; daily = []; first_death = None; alive = 15
    for t in range(hours):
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
    json.dump(dict(label=label, lead_d=lead_d, daily=daily), open(f"trace_E274_{label}.json", "w"))
    return summarize(daily, lead_d, o2a, co2a, pre_band, mis_band, first_death)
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
def worker(label, pfile, lead_d, port):
    P = json.load(open(pfile))
    srv = server.start(port=port, log=f"server_{label}.log", arrival_tick=int(lead_d * 24))
    try: r = run(client.BioSimClient(f"http://127.0.0.1:{port}"), label, P, lead_d)
    finally: srv.terminate(); srv.wait()
    json.dump(r, open(f"run_{label}.json", "w"), default=str)
if len(sys.argv) > 1 and sys.argv[1] == "worker":
    worker(sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5])); sys.exit(0)
jobs = [(f"B_P10_A2_r{i}", "pkg/params_p10.json", 132.0) for i in (1, 2, 3)] + [(f"C_P10_A1_r{i}", "pkg/params_p10.json", 0.0) for i in (1, 2, 3)]
order = [jobs[0], jobs[3], jobs[1], jobs[4], jobs[2], jobs[5]]
for k in range(0, 6, 2):
    ps = [subprocess.Popen([sys.executable, __file__, "worker", lab, pf, str(ld), str(8031 + j)]) for j, (lab, pf, ld) in enumerate(order[k:k + 2])]
    for p in ps: assert p.wait() == 0
res = {lab: json.load(open(f"run_{lab}.json")) for lab, pf, ld in jobs}
ref = {}
for i in (1, 2, 3):
    t = json.load(open(f"../E273/trace_E273_B_cap469_r{i}.json"))["daily"]
    d0 = t[0]; fd = json.load(open("../E273/results_E273.json"))["runs"][f"B_cap469_r{i}"]["first_death"]
    def sh(day):
        d = next((x for x in t if x["day"] >= day), t[-1]); tot = d["food_eaten"]
        return round((tot - (d0["earth_food"] - d["earth_food"])) / tot, 4) if tot > 0 else None
    ref[f"A_P9_A1_r{i}"] = dict(first_death=fd, grown_share_md200=sh(200), grown_share_first_death=sh(fd))
B = [res[l] for l, _, _ in jobs if l.startswith("B")]; C = [res[l] for l, _, _ in jobs if l.startswith("C")]; A = list(ref.values())
rules_ok = lambda b: dict(R1=b["alive_end"] == 15, R2=b["grown_rose"] and b["grown_fell"], R3p=b["o2_alive"] is not None and 16 <= b["o2_alive"][0] and b["o2_alive"][1] <= 23, R4=b["potable_min"] > 0, R5=b["co2_alive_max"] is not None and b["co2_alive_max"] <= 1.0)
rules = {l: rules_ok(res[l]) for l, _, _ in jobs if l.startswith("B")}
rng = lambda R, k: (min(r[k] if r[k] is not None else 514 for r in R), max(r[k] if r[k] is not None else 514 for r in R))
cmp = dict(share200=dict(A=rng(A, "grown_share_md200"), B=rng(B, "grown_share_md200"), C=rng(C, "grown_share_md200")),
           first_death=dict(A=rng(A, "first_death"), B=rng(B, "first_death"), C=rng(C, "first_death")))
above = lambda x, y: x[0] > y[1]
H1 = dict(prerolling_helps_share=above(cmp["share200"]["B"], cmp["share200"]["C"]), prerolling_helps_survival=above(cmp["first_death"]["B"], cmp["first_death"]["C"]),
          p10_vs_p9_share=("higher" if above(cmp["share200"]["C"], cmp["share200"]["A"]) else "lower" if above(cmp["share200"]["A"], cmp["share200"]["C"]) else "overlap"))
out = dict(rules=rules, verdict="PASS" if all(all(v.values()) for v in rules.values()) else "FAIL", comparison=cmp, H1=H1, runs=res, reference_A=ref, script_sha256=H(__file__))
json.dump(out, open("results_E274.json", "w"), indent=1, default=str)
print(json.dumps(dict(rules=rules, verdict=out["verdict"], comparison=cmp, H1=H1), indent=1, default=str))
