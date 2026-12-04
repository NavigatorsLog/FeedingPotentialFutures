"""E-279: hourly water ledger, mission days 0 to 70 after a 132-day precursor; E-278 setup (v0.6.1, Earth food in calorie units, make-up water); 3 runs."""
import sys, json, hashlib, statistics, subprocess
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E279.txt"))
for f in FR: assert H(f) == FR[f], f
S = {s["name"]: s for s in scenarios.build(200)}
MISSION_D = 513.75
def kpa(env, k): return env[k] / env["totalMoles"] * env["totalPressure"]
LEDGER_MODS = ["Crew_Group", "Greenhouse_BiomassPS", "Galley_Food_Processor", "WaterRS", "OGS_Backup", "Greenhouse_Dehumidifier", "Habitat_Dehumidifier", "GH_Condensate_Treatment", "Mars_Water_Makeup"]
STORES = ["Potable_Water_Store", "Grey_Water_Store", "Dirty_Water_Store", "GH_Condensate_Store"]
CREWK = ["potableWaterConsumed", "greyWaterProduced", "dirtyWaterProduced", "vaporProduced", "foodMassConsumed"]
SHK = ["waterLevel", "m2tGreyGathered", "m2tPotableGathered", "m2tWaterTaken", "m2tTranspiredL", "m2tHarvestWaterL", "m2tWaterInsideBiomassL"]
def snap(c, sim):
    s = {k: c.module(sim, k)["properties"]["currentLevel"] for k in STORES}
    sh = c.module(sim, "Greenhouse_BiomassPS")["properties"]["shelves"]
    s.update({"shelf_" + k: sum(x[k] for x in sh) for k in SHK})
    for e in ("Habitat_Environment", "Greenhouse_Environment"): s[e + "_vapL"] = c.module(sim, e)["properties"]["vaporMoles"] * 0.018015
    return s
def run(c, label, P, lead_d, earth_kg=None):
    sim = c.start(config.build(P, S["B0_nominal"], earth_food_kg=earth_kg))
    arr = int(lead_d * 24); end = arr + 70 * 24
    c.set_consumer(sim, "O2_To_Habitat", "O2", [0.0], ["O2_Store"]); c.set_consumer(sim, "OGS_Backup", "PotableWater", [0.0], ["Potable_Water_Store"])
    prev = [None, 0.0]; flows = {}; crew = {k: 0.0 for k in CREWK}; daily = []; s0 = None; alive = 15; first_death = None
    for t in range(end):
        if t == arr:
            c.set_consumer(sim, "O2_To_Habitat", "O2", [16.4], ["O2_Store"]); c.set_consumer(sim, "OGS_Backup", "PotableWater", [1.0], ["Potable_Water_Store"]); c.set_consumer(sim, "Mars_CO2_ISRU", "CO2", [0.0], ["Mars_CO2_ISRU_Store"])
            s0 = snap(c, sim)
        if t < arr:
            st = c.module(sim, "CO2_Store")["properties"]["currentLevel"]; c.set_consumer(sim, "Mars_CO2_ISRU", "CO2", [min(46.9, max(0.0, 5000.0 - st))], ["Mars_CO2_ISRU_Store"])
        g0 = c.module(sim, "Greenhouse_Environment")["properties"]
        short = 1200e-6 * g0["totalMoles"] - g0["co2Moles"]; up = (prev[0] + prev[1] - g0["co2Moles"]) if prev[0] is not None else 0.0
        rate = min(46.9, max(0.0, short + max(0.0, up))); c.set_consumer(sim, "CO2_To_Growth_Rooms", "CO2", [rate], ["CO2_Store"]); prev = [g0["co2Moles"], rate]
        c.tick(sim)
        if t >= arr:
            for m in LEDGER_MODS:
                mod = c.module(sim, m)
                for side in ("consumers", "producers"):
                    for d in mod.get(side, []):
                        if "ater" in d["type"]:
                            for conn, v in zip(d.get("connections", []) or ["(none)"], d["rates"]["actualFlowRates"]):
                                k = "|".join([m, side[:-1], d["type"], conn]); flows[k] = flows.get(k, 0.0) + v
            for p_ in c.module(sim, "Crew_Group")["properties"]["crewPeople"]:
                for k in CREWK: crew[k] += p_.get(k, 0.0)
            if (t + 1 - arr) % 24 == 0:
                md = (t + 1 - arr) // 24
                ppl = c.module(sim, "Crew_Group")["properties"]["crewPeople"]; alive = sum(1 for x in ppl if x["currentActivity"]["name"] != "dead")
                if alive < 15 and first_death is None: first_death = md
                daily.append(dict(md=md, alive=alive, snap=snap(c, sim), flows=dict(flows), crew=dict(crew)))
    json.dump(dict(label=label, s0=s0, daily=daily), open(f"trace_E279_{label}.json", "w"))
    return analyse(s0, daily, first_death)
def analyse(s0, daily, first_death):
    d = next((x for x in daily if x["md"] >= 60), daily[-1]); s = d["snap"]; f = d["flows"]; cr = d["crew"]
    def F(mod=None, side=None, typ=None, conn=None):
        return sum(v for k, v in f.items() if all(a is None or b == a for a, b in zip((mod, side, typ, conn), k.split("|"))))
    decline = (s0["Potable_Water_Store"] + s0["Grey_Water_Store"]) - (s["Potable_Water_Store"] + s["Grey_Water_Store"])
    makeup = F("Mars_Water_Makeup", "producer")
    crops_out = (s["shelf_m2tGreyGathered"] - s0["shelf_m2tGreyGathered"]) + (s["shelf_m2tPotableGathered"] - s0["shelf_m2tPotableGathered"])
    crops_back = F("GH_Condensate_Treatment", "producer") + F("Galley_Food_Processor", "producer")
    crew_drink = cr["potableWaterConsumed"]; crew_back_grey = F("Crew_Group", "producer", "GreyWater"); crew_dirty = F("Crew_Group", "producer", "DirtyWater")
    wrs_in = F("WaterRS", "consumer"); wrs_out = F("WaterRS", "producer")
    ogs = F("OGS_Backup", "consumer"); hab_dh = F("Habitat_Dehumidifier", "producer")
    paths = {
        "crops (shelf draw minus condensate and processor return)": crops_out - crops_back,
        "crew (drink minus grey, dirty and recovered vapour returned)": crew_drink - crew_back_grey - crew_dirty - hab_dh,
        "O2 maker (potable in, no return)": ogs,
        "water processor (in minus out)": wrs_in - wrs_out,
        "dirty-water store build-up": s["Dirty_Water_Store"] - s0["Dirty_Water_Store"] + (s["GH_Condensate_Store"] - s0["GH_Condensate_Store"]),
    }
    total = decline + makeup
    largest = max(paths, key=lambda k: paths[k])
    return dict(first_death=first_death, md=d["md"], decline_L=decline, makeup_L=makeup, total_to_explain_L=total, paths_L=paths,
                largest=largest, largest_share=(paths[largest] / total if total > 0 else None),
                terms=dict(crops_out=crops_out, crops_back=crops_back, crew_drink=crew_drink, crew_grey=crew_back_grey, crew_dirty=crew_dirty, crew_vapour_L=cr["vaporProduced"] * 0.018015,
                           wrs_in=wrs_in, wrs_out=wrs_out, ogs=ogs, hab_dh=hab_dh, shelf_level_rise=s["shelf_waterLevel"] - s0["shelf_waterLevel"],
                           plant_water_rise=s["shelf_m2tWaterInsideBiomassL"] - s0["shelf_m2tWaterInsideBiomassL"], dirty_rise=s["Dirty_Water_Store"] - s0["Dirty_Water_Store"],
                           vapour_rise=(s["Habitat_Environment_vapL"] + s["Greenhouse_Environment_vapL"]) - (s0["Habitat_Environment_vapL"] + s0["Greenhouse_Environment_vapL"])),
                potable_grey_at_arrival=s0["Potable_Water_Store"] + s0["Grey_Water_Store"])
def worker(label, port):
    P = json.load(open("pkg/params_p10.json"))
    srv = server.start(port=port, log=f"server_{label}.log", arrival_tick=132 * 24)
    try: r = run(client.BioSimClient(f"http://127.0.0.1:{port}"), label, P, 132.0, earth_kg=P["earth_food_kg_nominal"] * P["earth_kcal_per_g"])
    finally: srv.terminate(); srv.wait()
    json.dump(r, open(f"run_{label}.json", "w"), default=str)
if len(sys.argv) > 1 and sys.argv[1] == "worker":
    worker(sys.argv[2], int(sys.argv[3])); sys.exit(0)
labs = ["L_r1", "L_r2", "L_r3"]
for k in range(0, 3, 2):
    ps = [subprocess.Popen([sys.executable, __file__, "worker", lab, str(8111 + j)]) for j, lab in enumerate(labs[k:k + 2])]
    for p in ps: assert p.wait() == 0
res = {l: json.load(open(f"run_{l}.json")) for l in labs}
same = len(set(r["largest"] for r in res.values())) == 1
FOUND = same and all((r["largest_share"] or 0) >= 0.5 for r in res.values())
out = dict(verdict="DRAIN FOUND" if FOUND else "NOT FOUND", largest=[r["largest"] for r in res.values()], shares=[r["largest_share"] for r in res.values()], runs=res, script_sha256=H(__file__))
json.dump(out, open("results_E279.json", "w"), indent=1, default=str)
print(json.dumps({k: v for k, v in out.items() if k != "runs"}, indent=1, default=str))
