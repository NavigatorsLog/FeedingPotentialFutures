"""Read the E-051 summary quantities from a run record (trace sampled every 24 ticks = 1 day)."""
import json
def metrics(rec, earth0):
    tr = rec["trace"]; ef = [r["Earth_Food_Store"] for r in tr]; pw = [r["Potable_Water_Store"] for r in tr]
    last_drop = max([i for i in range(1, len(ef)) if ef[i] < ef[i-1] - 1e-6] or [0])
    stop_day = tr[last_drop]["tick"] / 24
    pz = next((r["tick"] / 24 for r in tr if (r["Potable_Water_Store"] or 0) <= 0), None)
    bio = max((r["Biomass_Store"] or 0) for r in tr); grown = max((r["Grown_Food_Store"] or 0) for r in tr)
    cp = (rec.get("end_Crew_Group") or {}).get("properties", {}).get("crewPeople", [])
    return dict(crew_eating_stops_day=stop_day, earth_food_eaten_kg=earth0 - ef[-1], max_biomass_kg=bio, max_grown_food_kg=grown, potable_zero_day=pz,
                crew_dead=sum(1 for x in cp if x.get("currentActivity", {}).get("name") == "dead"), crew_total=len(cp))
if __name__ == "__main__":
    import sys
    E = json.load(open("/home/claude/m2t_research/E051/E051_results.json"))["run3"]
    for n in ("B0_nominal", "B1_lights_off_14d", "B2_no_water_30d", "B3_plus3_100d", "B4_eva_doubled"):
        r = json.load(open(f"/home/claude/m2t_research/E051/run3/{n}.json"))
        m = metrics(r, 3323.930718585923); e = E[n]
        print(n, {k: (round(m[k], 2) if isinstance(m[k], float) else m[k]) for k in m}, "| E-051:", e["crew_eating_stops_day"], round(e["earth_food_eaten_kg"], 2), e["potable_zero_day"], e["crew_dead"])
