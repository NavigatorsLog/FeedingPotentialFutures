"""E-371: control, bigger-plan and galley stress legs of E-185, E-186, E-187 (scripts unchanged). Usage: run_legs.py"""
import json, os, shutil, subprocess, hashlib
R = "/home/claude/m2t_research"; H = os.getcwd()
FROZEN = {"E185/e185_run.py": "9e21fe59dc02d9ad", "E185/posthoc_e185.py": "220218d506e00d2b", "E186/e186_run.py": "e861014b6c502445", "E186/posthoc_e186.py": "8ea282bd93fe8f8c", "E187/e187_run.py": "1457ab4554afeca7"}
for f, h in FROZEN.items(): assert hashlib.sha256(open(f"{R}/{f}", "rb").read()).hexdigest()[:16] == h, f
J = lambda p: json.load(open(p)); W = lambda p, d: json.dump(d, open(p, "w"), indent=1)
def setup(leg, src_inputs):
    for e, scripts in (("E185", ["e185_run.py", "posthoc_e185.py"]), ("E186", ["e186_run.py", "posthoc_e186.py"]), ("E187", ["e187_run.py"])):
        d = f"{leg}/{e}"; os.makedirs(d, exist_ok=True)
        for s in scripts: shutil.copy(f"{R}/{e}/{s}", d)
        shutil.copy(src_inputs[e], f"{d}/inputs_frozen.json")
def run(leg, script, e):
    subprocess.run(["python3", script], cwd=f"{leg}/{e}", check=True, stdout=subprocess.DEVNULL)
def e187_from_e185(leg):
    r = J(f"{leg}/E185/results_E185.json"); p = J(f"{leg}/E185/posthoc_E185.json"); f = f"{leg}/E187/inputs_frozen.json"; I = J(f)
    I["cond_kg_d"] = r["split"]["plan"]["cond"]; I["growth_makeup_plan_kg_d"] = r["C1"]["makeup"]; I["growth_makeup_bound_kg_d"] = sum(r["split"]["bound"]["makeup"].values())
    I["reserve_m3"] = r["reserve_tank_m3"]; I["e185_reported_autonomy_d"] = p["autonomy_days_700L"]["A"]["plan_d"]; W(f, I)
def go(leg, e187_map):
    run(leg, "e185_run.py", "E185"); run(leg, "posthoc_e185.py", "E185"); run(leg, "e186_run.py", "E186"); run(leg, "posthoc_e186.py", "E186")
    if e187_map: e187_from_e185(leg)
    run(leg, "e187_run.py", "E187")
# control: original inputs
setup("ctrl", {e: f"{R}/{e}/inputs_frozen.json" for e in ("E185", "E186", "E187")}); go("ctrl", False)
# bigger-plan leg: E-367 run_P10 inputs + harvest from E-369
L_old = J(f"{R}/E141/results_E141.json")["T2_T5"]; L_new = J(f"{R}/E369/sb_P10/E141/results_E141.json")["T2_T5"]
setup("p10", {e: f"{R}/E367/run_P10/{e}/inputs_frozen.json" for e in ("E185", "E186", "E187")})
I = J("p10/E185/inputs_frozen.json"); M = I["moisture"]
ro_new = {g: {c: [L_new[g]["lump"][c]["kg"], L_new[g]["lump"][c]["days_of_room_output"]] for c in I["room_output_kg_d"][g]} for g in I["room_output_kg_d"]}
S = lambda ro: sum(kg / d * M[c] for g in ro for c, (kg, d) in ro[g].items())
ro_old = {g: {c: [L_old[g]["lump"][c]["kg"], L_old[g]["lump"][c]["days_of_room_output"]] for c in I["room_output_kg_d"][g]} for g in I["room_output_kg_d"]}
assert ro_old == I["room_output_kg_d"], "E-185's room output is not E-141's lumps"
fw = 13.0 * S(ro_new) / S(ro_old)
I["room_output_kg_d"] = ro_new; I["src_room_output"] = "E-371: E-369 sb_P10 E-141 lumps (bigger crop plan)"
I["food_water_total_kg_d"] = fw; I["src_food"] = f"E-371: C-253 13.0 kg/d x {S(ro_new):.4f}/{S(ro_old):.4f} (harvested water, E-141 lumps x moisture) [CL]"; W("p10/E185/inputs_frozen.json", I)
I6 = J("p10/E186/inputs_frozen.json")
assert {g: {c: L_old[g]["plant_every_d"][c] for c in I6["plant_every_d"][g]} for g in I6["plant_every_d"]} == I6["plant_every_d"]
I6["plant_every_d"] = {g: {c: L_new[g]["plant_every_d"].get(c) for c in I6["plant_every_d"][g]} for g in I6["plant_every_d"]}
I6["blocks"] = {g: {c: L_new[g]["blocks"][c] for c in I6["blocks"][g]} for g in I6["blocks"]}; I6["src_events"] = "E-371: E-369 sb_P10 E-141 T2_T5 (bigger crop plan)"; W("p10/E186/inputs_frozen.json", I6)
go("p10", True)
# galley stress leg
shutil.rmtree("gal", ignore_errors=True); shutil.copytree("p10", "gal")
I = J("gal/E185/inputs_frozen.json"); I["galley_kg_d"] *= 1.5; W("gal/E185/inputs_frozen.json", I)
I7 = J("gal/E187/inputs_frozen.json")
for k in ("galley_cook_kg_d", "racks_per_sol", "sink_L_d", "cook_discard_L_d"): I7[k] *= 1.5
W("gal/E187/inputs_frozen.json", I7); go("gal", True)
print(json.dumps({"food_water_kg_d": fw, "S_old": S(ro_old), "S_new": S(ro_new), "plant_every_d": I6["plant_every_d"], "blocks": I6["blocks"]}))
