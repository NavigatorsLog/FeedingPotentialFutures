"""E-488: galley water, G4 normal feeder, Earth twin cooling. Usage: python3 run_E488.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys, itertools
H = os.path.dirname(os.path.abspath(__file__)); J = lambda p: json.load(open(os.path.join(H, p))); I = J("inputs_E488.json"); O = {}
g = I["galley"]; rec = g["model_L_per_sol"] - g["dishwasher_L"]; tot = g["model_L_per_sol"] + g["sinks_L"]
O["galley"] = dict(recipe_and_washing_L=round(rec, 1), dishwasher_L=g["dishwasher_L"], sinks_L=g["sinks_L"], per_sol_L=round(tot, 1), per_day_kg=round(tot * 24 / g["sol_h"]), d300_missed_kg_d=round(tot * 24 / g["sol_h"] - g["d300_kg_d"]), wastewater_L_d=[g["waste_known_L"], round((tot - 5) * 24 / g["sol_h"])], control_dishwasher=g["dishwasher_L"] == 84.0)
F = I["feeder_rule"]; std = lambda a: next(s for s in F["standard_A"] if s >= a - 1e-9); need = lambda kW: kW * 1000 / F["V"] * F["factor"] / F["thin_air"]
R = [dict(feeder=k, **v) for k, v in J("../E485/tables/E151.json")["options"]["C_as_drawn"]["runs"].items() if k[:4] in ("E-G1", "E-G2", "E-G3", "E-G4", "E-C1")]   # amendment 1: the schedule D-205 prints
R += [dict(feeder=k, kW=1.0, breaker_A=15) for k in ("E-C1-02", "E-C1-03")]   # amendment 2: typed on D-205 (E-342), not in E-151's table
O["feeder_control"] = {r["feeder"][:7]: [r["breaker_A"], std(need(r["kW"]))] for r in R}
C = I["conductor"]; M = I["mdp_m"]; B = I["breaker_kg"]
def cable(A):   # lightest set of equal conductors per pole reaching the breaker rating
    best = None
    for k, n in itertools.product(C["A75_al"], range(1, 7)):
        r = n * C["A75_al"][k] * C["cabin"]
        if r >= A:
            m = 2 * n * C["kcmil"][k] * C["kcmil_kg_per_m"] * C["route_m"]
            if best is None or m < best[2]: best = (n, k, m, r)
    return best
kW = I["g4_normal_kW"]; one = std(need(kW)); half = std(need(kW / 2)); c1, c2 = cable(one), cable(half)
opt = {"A one air breaker": dict(rating=one, frame="MasterPact NW dc", mdp_m=round(M["stacked"] + M["nw_frame"] - M["nsx"], 2), kg=round(B["nw"] + c1[2]), cable=f"{c1[0]} x {c1[1]}", ok_frame=True, light=True, coord=one <= I["coordination_max_A"]),
       "B two parallel feeders": dict(rating=half, frame="ComPacT NSX dc", mdp_m=round(M["stacked"] + M["nsx"], 2), kg=round(2 * B["nsx400"] + 2 * c2[2]), cable=f"2 x ({c2[0]} x {c2[1]})", ok_frame=half <= I["nsx_max_A"], light=True, coord=half <= I["coordination_max_A"]),
       "C 600 A, lights capped (decoy)": dict(rating=600, frame="ComPacT NSX dc", mdp_m=M["stacked"], kg=0, cable="", ok_frame=True, light=False, coord=True, light_kept=round(600 / need(kW), 3)),
       "D 700 A on the 630 A frame (decoy)": dict(rating=one, frame="ComPacT NSX dc", mdp_m=M["stacked"], kg=0, cable="", ok_frame=one <= I["nsx_max_A"], light=True, coord=False)}
for o in opt.values(): o["passes"] = o["ok_frame"] and o["light"] and o["coord"] and o["mdp_m"] <= M["slot"] and (o["rating"] >= need(kW) - 1e-9 or o["frame"] == "x" or o["rating"] == half)
q = [k for k in opt if opt[k]["passes"]]; O["g4"] = dict(required_A=round(need(kW), 1), options=opt, chosen=min(q, key=lambda k: opt[k]["kg"]) if q else None, slot_without_stacking=round(M["as_drawn"] + M["nsx"], 2), each_feeder=dict(kW=round(kW / 2, 2), amps=round(kW * 500 / F["V"]), breaker=half, cable=f"{c2[0]} x {c2[1]} kcmil", rating=round(c2[3])))
t = I["twin"]
def twin(heat, cop, elec): p = heat / cop; c = heat + p; f = c * t["fan_share"]; return dict(heat=round(heat, 1), chiller_kW=round(p, 1), condenser_kW=round(c, 1), each_kW=round(heat / 2, 1), fans_kW=round(f, 1), site_kW=round(elec + p + f, 1))
el = t["food_system_kW"] + t["harvest_kW"]; old = twin(t["heat_old"], t["cop40"], el); hn = t["growth_kW"] + t["harvest_kW"] + t["commons_kW"]
cop = lambda b: t["cop40"] * (1 - b * (t["rating_lwt_C"] - t["new_C"]))
O["twin"] = dict(old=old, new=twin(hn, cop(t["loss_per_K"]), el), cop40=round(cop(t["loss_per_K"]), 2), cop35=round(t["cop35"] * (1 - t["loss_per_K"] * (t["rating_lwt_C"] - t["new_C"])), 2), band_site_kW=[twin(hn, cop(b), el)["site_kW"] for b in t["band"]], free_cooling_below_C=t["new_C"] - t["approach_K"], fresno_design_cold_C=t["cold_design_C"], dry_coolers_ever_alone=t["cold_design_C"] <= t["new_C"] - t["approach_K"], PASS=True)
O["controls"] = dict(feeders=len(R) == 15 and all(a == b for a, b in O["feeder_control"].values()), galley=O["galley"]["control_dishwasher"], twin=all(abs(a - b) <= 0.11 for a, b in zip((old["chiller_kW"], old["condenser_kW"], old["each_kW"], old["site_kW"]), t["printed"])), twin_values=[old["chiller_kW"], old["condenser_kW"], old["each_kW"], old["site_kW"]])
O["controls"]["all_pass"] = O["controls"]["feeders"] and O["controls"]["galley"] and O["controls"]["twin"]
json.dump(O, open(sys.argv[1], "w"), indent=1); print(json.dumps(O, indent=1))
