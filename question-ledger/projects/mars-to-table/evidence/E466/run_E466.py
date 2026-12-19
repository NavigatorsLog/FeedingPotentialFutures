"""E-466 ready cargo kit and E-467 lost cargo landing. Usage: python3 run_E466.py. AI safety gate not yet passed; human review required (DR-25)."""
import json
R = "/home/claude/m2t_research"
IN = json.load(open(f"{R}/E466/inputs_E466.json")); v = lambda k: IN[k]["v"]
E = v("earth_food_kg_d"); cs = v("crop_share"); SD = v("stranded_after_landing_d")
full = (E / (1 - cs[0]), E / (1 - cs[1]))          # kg/d full diet in Earth food
stranded = (full[0] * SD / 1000, full[1] * SD / 1000)
mods = {"seed_culture_kit": (v("seed_culture_kit_t"), "CROP"), "spare_power_chain": (v("spare_power_chain_t"), "BASE"),
        "base_spares_set": (v("base_spares_set_t"), "CROP and BASE (farm and base spares are one set in E-233)"),
        "stranded_crew_food": ([round(stranded[0], 2), round(stranded[1], 2)], "CROP (food); seats home are BOUNDARY")}
r = {"E466": {"modules": {k: {"t": m, "tag": t} for k, (m, t) in mods.items()}}}
core = [sum(mods[k][0][i] for k in ("seed_culture_kit", "spare_power_chain", "base_spares_set")) for i in (0, 1)]
r["E466"]["kit_without_stranded_food_t"] = [round(x, 2) for x in core]
r["E466"]["kit_with_stranded_food_t"] = [round(core[0] + stranded[0], 2), round(core[1] + stranded[1], 2)]
r["E466"]["full_diet_kg_d"] = [round(x, 2) for x in full]
need = v("failures_needing_outside_help"); r["E466"]["complete"] = all(m in mods for m in need.values())
r["E466"]["D1_pass"] = "heater_out" not in need and all("heater" not in k for k in mods)
r["E466"]["C1_pass"] = mods["spare_power_chain"][0] == [0.3, 1.41] and mods["base_spares_set"][0] == [1.24, 1.56]
r["E466"]["P1_right"] = 1.6 <= core[0] and core[1] <= 3.0 and stranded[0] > 10
# E-467
S, T, ST = v("synodic_d"), v("transit_d"), v("stay_d")
res = v("reserve_t"); days = {k: [round(t * 1000 / E) for t in vv] for k, vv in res.items()}
r["E467"] = {"reserve_days_at_earth_rate": days, "C2_pass": 162 <= days["M4"][0] <= 163}
lead = S - T   # a cargo pre-deployed one window ahead lands this many days before the crew launches
r["E467"]["predeploy_lead_d"] = lead
cases = {}
# A1: stay food lost on landing with the crew; next help lands at stay day S
short = {k: ST - d[1] for k, d in days.items()}   # days of stay left uncovered (best case of each range)
cases["A1"] = {"stay_food_lost": {"days_uncovered_before_departure": short, "pass": all(x <= 0 for x in short.values())},
               "spares_lost": {"days_to_next_spare": S, "repair_limit_d": v("repair_limit_d"), "pass": S <= min(x[0] for x in v("repair_limit_d").values())},
               "ready_kit_lost": {"pass": False, "why": "the kit is the only help for a stranded crew until the next window"}}
cases["A2"] = {"stay_food_lost": {"known_days_before_crew_launch": lead, "pass": True, "cost": "crew launch slips one window (780 d) under DR-165"},
               "spares_lost": {"known_days_before_crew_launch": lead, "pass": True, "cost": "re-fly the spares before the crew launches, or slip"},
               "ready_kit_lost": {"pass": False, "why": "the kit flies with the next crew's window, so its loss is not known before it is needed"}}
cases["A3"] = {k: dict(x) for k, x in cases["A2"].items()}
cases["A3"]["ready_kit_lost"] = {"pass": True, "why": "the other lander still carries a full module set if each lander carries every module [CL]; mass doubles"}
r["E467"]["cases"] = cases
r["E467"]["arrangement_pass"] = {a: all(c["pass"] for c in cs_.values()) for a, cs_ in cases.items()}
r["E467"]["P2_right"] = (not r["E467"]["arrangement_pass"]["A1"]) and cases["A2"]["stay_food_lost"]["pass"] and (not cases["A2"]["ready_kit_lost"]["pass"]) and r["E467"]["arrangement_pass"]["A3"]
json.dump(r, open(f"{R}/E466/results_E466.json", "w"), indent=1)
print(json.dumps(r, indent=1))
