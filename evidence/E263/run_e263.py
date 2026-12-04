"""E-263: hourly water balance of m2t_biosim v0.3.0 (E-262 frozen config) with a planted 10 L/h leak. First 60 days of B0."""
import sys, json, hashlib, collections
sys.path.insert(0, "pkg"); import server
from m2t_biosim import client, scenarios, config
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
assert H("pkg/m2t_biosim/config.py").startswith("4fbfd6fa"), "config must be E-262's frozen v0.3.0"
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E263.txt"))
for f in FR: assert H(f) == FR[f], f
P = json.load(open("pkg/params.json")); S = {s["name"]: s for s in scenarios.build(200)}
x = config.build(P, S["B0_nominal"])
leak = ('<Injector moduleName="Leak_Test"><potableWaterConsumer inputs="Potable_Water_Store" desiredFlowRates="10" maxFlowRates="10"/>'
        '<potableWaterProducer outputs="Leak_Test_Store" desiredFlowRates="10" maxFlowRates="10"/></Injector>')
assert x.count("<framework>") == 1; x = x.replace("<framework>", "<framework>" + leak, 1)
assert x.count("<water>") == 1; x = x.replace("<water>", '<water><PotableWaterStore moduleName="Leak_Test_Store" capacity="100000" level="0"/>', 1)
MODS = ["Crew_Group", "Greenhouse_BiomassPS", "Galley_Food_Processor", "WaterRS", "OGS_Backup", "Greenhouse_Dehumidifier", "Habitat_Dehumidifier", "Leak_Test"]
STORES = ["Potable_Water_Store", "Grey_Water_Store", "Dirty_Water_Store", "Leak_Test_Store"]
L_PER_MOL = 0.018015
def water_flows(m):
    out = []
    for side in ("consumers", "producers"):
        for d in m.get(side, []):
            if "ater" in d["type"]:
                out.append((side[:-1], d["type"], tuple(d.get("connections", [])), sum(d["rates"]["actualFlowRates"])))
    return out
srv = server.start()
try:
    c = client.BioSimClient("http://127.0.0.1:8009"); sim = c.start(x)
    def snap():
        s = {k: c.module(sim, k)["properties"]["currentLevel"] for k in STORES}
        for e in ("Habitat_Environment", "Greenhouse_Environment"): s[e + "_vapour_L"] = c.module(sim, e)["properties"]["vaporMoles"] * L_PER_MOL
        return s
    s0 = snap(); days = []; acc = collections.defaultdict(float)
    for t in range(60 * 24):
        c.tick(sim)
        for m in MODS:
            for side, typ, conn, v in water_flows(c.module(sim, m)): acc[(m, side, typ, conn)] += v
        if (t + 1) % 24 == 0:
            days.append(dict(day=(t + 1) // 24, stores=snap(), cum={"|".join([k[0], k[1], k[2], ",".join(k[3])]): round(v, 3) for k, v in acc.items()}))
    json.dump(dict(start=s0, days=days), open("trace_E263.json", "w"))
    print("done", len(days), "days")
finally:
    srv.terminate()
