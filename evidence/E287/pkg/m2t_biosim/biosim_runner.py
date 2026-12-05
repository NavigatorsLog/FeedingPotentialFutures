"""Run a REQ-015 scenario on a live BioSim server.

Power outage: the power source's producer flow drops to the non-lighting plus commons load (lighting shed first,
as in the ConOps) and returns at the end. Water interruption: the greenhouse and crew potable-water consumers drop
to zero. Crew size and metabolic changes are written into the configuration (arrival/departure ticks, EVA
schedule), because the documented REST API has no schedule endpoint.
"""
from . import config


def run(client, P, scenario, earth_food_kg=None, max_ticks=None, sample_every=24, modules=("Earth_Food_Store", "Grown_Food_Store", "Biomass_Store", "Main_Power_Store", "Potable_Water_Store")):
    xml = config.build(P, scenario, earth_food_kg)
    sim = client.start(xml)
    D_h = int(round(P["mission_days"] * 24)) if max_ticks is None else int(max_ticks)
    gen_W = (P["design_kW"] + P["commons_kW"]) * 1000; backup_W = (P["design_kW"] - P["lighting_kW"] + P["commons_kW"]) * 1000
    transp_L_h = P["transp_kg_d"] / 24
    events = []
    for (t0, t1, f) in scenario.get("lighting", []):
        events.append((t0, "power", backup_W + f * P["lighting_kW"] * 1000)); events.append((t1, "power", gen_W))
    for (t0, t1) in scenario.get("makeup_water", []):
        events.append((t0, "water", 0.0)); events.append((t1, "water", 1.0))
    events.sort(key=lambda e: e[0])
    trace = []; i = 0
    for t in range(D_h):
        while i < len(events) and events[i][0] <= t:
            _, kind, v = events[i]
            if kind == "power":
                client.set_producer(sim, "Main_Power_Source", "power", [v], ["Main_Power_Store"])
            else:
                client.set_consumer(sim, "Greenhouse_BiomassPS", "potableWater", [transp_L_h * v], ["Potable_Water_Store"])
                client.set_consumer(sim, "Crew_Group", "potableWater", [3 * P["crew"] * v], ["Potable_Water_Store"])
            i += 1
        client.tick(sim)
        if t % sample_every == 0:
            row = {"tick": t}
            for m in modules:
                row[m] = client.module(sim, m).get("properties", {}).get("currentLevel")
            trace.append(row)
    return dict(simId=sim, trace=trace, config_chars=len(xml))
