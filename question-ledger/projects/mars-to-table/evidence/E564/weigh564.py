"""E-564: weight of the lamps' cooling, counted from the layout. python3 weigh564.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys
I = {  # written before the run; planning weights [CL] unless a source is named
 "rho_ti": [4510, "titanium grade 2, D-805"], "rho_al": [2700, "D-806"], "bends_tees": [1.2, "[CL] 20% on the pipe for bends, tees and sleeves"],
 "union_kg": [.06, "[CL] face-seal union for 3/8 inch tube"], "valve_kg": [.45, "[CL] ball valve for 16 to 25 mm"], "vent_kg": [.05, "[CL]"], "self_acting_valve_kg": [1.5, "[CL] brass or steel, SRC-523 size DN 20 to 32"], "jet_kg": [1.2, "[CL]"], "strainer_kg": [.8, "[CL]"], "check_valve_kg": [.3, "[CL] for the nitrogen push"], "hose_kg": [.4, "[CL] metal braid, 0.2 to 0.3 m"],
 "block_kg": [.35, "[CL] end block of a lamp, aluminium, drilled"], "clamp_extra_kg": [.05, "[CL] bolt and bush on each clamp"], "cold_wall_kg": [10, "[CL] plate of 1.2 x 0.6 m with its tube and a small fan, one in each cabinet"], "foam_kg_m": [.06, "[CL] foam sleeve on the 14 degC pipes"],
 "bars": [0, "the flat bars behind the lamp strips take the place of the maker's finned profiles, which are in the 20 kg a kW (C-131)"], "high": [1.6, "[CL] as M-69 and M-70"]}
v = {k: a[0] for k, a in I.items()}; WALL = {.0095: .5, .0159: .5, .0254: .5}; L = json.load(open("lamps.json")); inp = json.load(open("inputs_E564_A4.json")); net = json.load(open("net_E564.json")); R = {"planning": I, "rooms": {}}; tot = [0, 0]
ti = lambda d, w, m: math.pi * (d - w) * w * 1e-6 * m * v["rho_ti"]
for g in ("G1", "G2", "G3", "G4"):
    Y = json.load(open(f"lay_{g}.json")); n = len(L[g]); pl = lambda P: sum(math.dist(a, b) for a, b in zip(P, P[1:])); q = {}
    q["pipes"] = sum(ti(2000 * t["r"], {9.53: .5, 15.88: .5}.get(round(2000 * t["r"], 2), .5 if g in ("G1", "G2") and abs(2000 * t["r"] - 25.4) < .1 else .71), pl(t["P"])) for t in Y["tubes"] if "hose" not in t["id"]) * v["bends_tees"]
    bar = inp["bar_m"]["v"]; m = inp["middle"]["v"][g]; q["tubes_in_lamps"] = n * (2 * ti(9.53, .5, bar) + ti(*m, bar)); ids = [p["id"] for p in Y["parts"]]
    q["fittings"] = len(Y["joints"]) * v["union_kg"] + sum(i.endswith("valve") and len(i) > 8 for i in ids) * v["valve_kg"] + sum("vent" in i for i in ids) * v["vent_kg"] + 2 * (v["self_acting_valve_kg"] + v["jet_kg"] + v["strainer_kg"] + v["check_valve_kg"]) + 4 * v["hose_kg"]
    q["clamps"] = sum(8 * h["h"][0] * h["h"][1] * h["h"][2] * v["rho_al"] + v["clamp_extra_kg"] for h in Y["holds"]); q["end_blocks"] = n * v["block_kg"]; q["cold_walls"] = 2 * v["cold_wall_kg"]; q["foam"] = sum(pl(t["P"]) for t in Y["tubes"] if "drive" in t["id"]) * v["foam_kg_m"]
    dry = sum(q.values()); w = sum(net[g][h]["water_new_L"] for h in "AB"); R["rooms"][g] = dict(**{k: round(x, 1) for k, x in q.items()}, dry_kg=round(dry), water_kg=round(w), lamps=n, clamps_n=len(Y["holds"]), unions=len(Y["joints"]), valves=sum(i.endswith("valve") and len(i) > 8 for i in ids), pipe_m=round(sum(pl(t["P"]) for t in Y["tubes"]), 1)); tot[0] += dry + w; tot[1] += dry * v["high"] + w
    print(g, R["rooms"][g])
R["total_t"] = [round(x / 1000, 2) for x in tot]; R["dry_t"] = [round(sum(r["dry_kg"] for r in R["rooms"].values()) * k / 1000, 2) for k in (1, 1.6)]; R["water_t"] = round(sum(r["water_kg"] for r in R["rooms"].values()) / 1000, 2); print(R["total_t"], R["dry_t"], R["water_t"]); json.dump(R, open(sys.argv[1], "w"), indent=1)
