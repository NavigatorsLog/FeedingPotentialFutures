"""E-265: instrumented BioSim water balance (B0, days 0-120), K1 counters-change-nothing replicates, D2 decoy."""
import sys, json, hashlib, collections, statistics
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E265.txt"))
for f in FR: assert H(f) == FR[f], f
assert H("pkg/m2t_biosim/config.py").startswith("99148a19"), "config must be E-264's frozen v0.4.0"
P = json.load(open("pkg/params.json")); S = {s["name"]: s for s in scenarios.build(200)}
MODS = ["Crew_Group", "Greenhouse_BiomassPS", "Galley_Food_Processor", "WaterRS", "OGS_Backup", "Greenhouse_Dehumidifier", "Habitat_Dehumidifier"]
STORES = ["Potable_Water_Store", "Grey_Water_Store", "Dirty_Water_Store", "Biomass_Store", "Grown_Food_Store", "Earth_Food_Store"]
L = 0.018015
SH = ["waterLevel", "m2tGreyGathered", "m2tPotableGathered", "m2tWaterTaken", "m2tTranspiredL", "m2tVaporAddedMoles", "m2tHarvestWaterL", "m2tHarvestMassKg"]
CR = ["caloriesConsumed", "foodMassConsumed", "potableWaterConsumed", "greyWaterProduced", "dirtyWaterProduced", "vaporProduced"]
def flows(m):
    out = []
    for side in ("consumers", "producers"):
        for d in m.get(side, []):
            if "ater" in d["type"]: out.append((side[:-1], d["type"], ",".join(d.get("connections", [])), sum(d["rates"]["actualFlowRates"])))
    return out
def xml(lights_off=False):
    return config.build(P, S["B0_nominal"])
def balance(c, label, lights_off, days):
    sim = c.start(xml())
    if lights_off: c.set_consumer(sim, "Greenhouse_BiomassPS", "power", [0.0], ["Main_Power_Store"])
    acc = collections.defaultdict(float); crew = collections.defaultdict(float); out = []
    def snap():
        s = {k: c.module(sim, k)["properties"]["currentLevel"] for k in STORES}
        for e in ("Habitat_Environment", "Greenhouse_Environment"): s[e + "_vapour_L"] = c.module(sim, e)["properties"]["vaporMoles"] * L
        sh = c.module(sim, "Greenhouse_BiomassPS")["properties"]["shelves"]
        s["shelf"] = {k: sum(x[k] for x in sh) for k in SH}
        s["by_crop"] = {}
        for x in sh:
            d = s["by_crop"].setdefault(x["plantType"], collections.defaultdict(float))
            for k in ("waterLevel", "m2tWaterTaken", "m2tTranspiredL", "m2tHarvestWaterL"): d[k] += x[k]
        s["k2_max_resid_L"] = max(abs(x["m2tGreyGathered"] + x["m2tPotableGathered"] - x["m2tWaterTaken"] - x["waterLevel"]) for x in sh)
        return s
    s0 = snap()
    for t in range(days * 24):
        c.tick(sim)
        for m in MODS:
            for side, typ, conn, v in flows(c.module(sim, m)): acc["|".join([m, side, typ, conn])] += v
        for p in c.module(sim, "Crew_Group")["properties"]["crewPeople"]:
            for k in CR: crew[k] += p.get(k, 0.0)
        if (t + 1) % 24 == 0:
            out.append(dict(day=(t + 1) // 24, stores=snap(), flows={k: round(v, 3) for k, v in acc.items()}, crew=dict(crew)))
    json.dump(dict(label=label, start=s0, days=out), open(f"trace_E265_{label}.json", "w"))
    return s0, out
def full_run(c, label):
    sim = c.start(xml()); pot = {}; thirst = None
    for t in range(int(513.75 * 24)):
        c.tick(sim)
        if (t + 1) % 24 == 0:
            d = (t + 1) // 24
            if d in (30, 60, 90): pot[d] = c.module(sim, "Potable_Water_Store")["properties"]["currentLevel"]
            if thirst is None:
                ppl = c.module(sim, "Crew_Group")["properties"]["crewPeople"]
                if any(p["currentActivity"]["name"] == "dead" for p in ppl): thirst = d  # first crew death day
            if thirst is not None and d >= 30 and len(pot) == 3: break
    return dict(label=label, potable=pot, thirst_day=thirst)
res = {}
# K1 replicates
for jar, tag in (("biosim_unmodified.jar", "unmod"), ("biosim_instrumented.jar", "instr")):
    srv = server.start(jar=jar, log=f"server_{tag}.log")
    try:
        c = client.BioSimClient("http://127.0.0.1:8009")
        res["K1_" + tag] = [full_run(c, f"{tag}{i}") for i in range(3)]
    finally: srv.terminate(); srv.wait()
srv = server.start(jar="biosim_instrumented.jar", log="server_balance.log")
try:
    c = client.BioSimClient("http://127.0.0.1:8009")
    s0, B = balance(c, "B0", False, 120)
    _, D = balance(c, "D2_lights_off", True, 120)
finally: srv.terminate()
u, i = res["K1_unmod"], res["K1_instr"]
mean = lambda xs: statistics.mean(xs)
k1 = {"thirst_unmod": [r["thirst_day"] for r in u], "thirst_instr": [r["thirst_day"] for r in i]}
k1["thirst_ok"] = all(x is not None for x in k1["thirst_unmod"] + k1["thirst_instr"]) and abs(mean(k1["thirst_unmod"]) - mean(k1["thirst_instr"])) <= 2
for d in (30, 60, 90):
    a = [r["potable"][d] for r in u]; b = [r["potable"][d] for r in i]
    tol = max(0.02 * mean(a), max(a) - min(a)); k1[f"pot{d}"] = dict(unmod=a, instr=b, diff=mean(b) - mean(a), tol=tol, ok=abs(mean(b) - mean(a)) <= tol)
k1["pass"] = k1["thirst_ok"] and all(k1[f"pot{d}"]["ok"] for d in (30, 60, 90))
e = B[-1]; d30 = B[29]
k2 = dict(max_resid_L=e["stores"]["k2_max_resid_L"], calories_0_30=d30["crew"]["caloriesConsumed"])
k2["pass"] = k2["max_resid_L"] <= 1.0 and k2["calories_0_30"] > 0
de = D[-1]
d2 = dict(harvest_water=de["stores"]["shelf"]["m2tHarvestWaterL"], harvest_mass=de["stores"]["shelf"]["m2tHarvestMassKg"], transpired=de["stores"]["shelf"]["m2tTranspiredL"], b0_transpired=e["stores"]["shelf"]["m2tTranspiredL"])
d2["pass"] = d2["harvest_water"] == 0 and d2["harvest_mass"] == 0 and d2["transpired"] < 0.05 * max(d2["b0_transpired"], 1e-9)
json.dump(dict(K1=k1, K2=k2, D2=d2, K1_runs=res, script_sha256=H(__file__)), open("results_E265.json", "w"), indent=1)
print(json.dumps(dict(K1=k1["pass"], K2=k2, D2=d2), indent=1))
