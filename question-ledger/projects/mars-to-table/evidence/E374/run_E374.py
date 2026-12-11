"""E-374: control and bigger-plan legs of E-166, E-188 and the E-188 knock-on (scripts unchanged)."""
import json, os, shutil, subprocess, hashlib
R = "/home/claude/m2t_research"; J = lambda p: json.load(open(p)); W = lambda p, d: json.dump(d, open(p, "w"), indent=1); G = ["G1", "G2", "G3", "G4"]
for f, h in (("E166/e166_run.py", "e39f0a3c3afd46ab"), ("E188/e188_run.py", "dc5d0b6b03e468df"), ("E188/knockon_e178_with_e188_fans.py", "1ab9ed45e20fe876")):
    assert hashlib.sha256(open(f"{R}/{f}", "rb").read()).hexdigest()[:16] == h, f
def setup(leg, e178_in, asdrawn):
    shutil.rmtree(leg, ignore_errors=True)
    for d in ("E166", "E188", "E178", "E151"): os.makedirs(f"{leg}/{d}")
    shutil.copy(f"{R}/E166/e166_run.py", f"{leg}/E166"); shutil.copy(f"{R}/E166/inputs_frozen.json", f"{leg}/E166")
    for s in ("e188_run.py", "knockon_e178_with_e188_fans.py", "inputs_frozen.json"): shutil.copy(f"{R}/E188/{s}", f"{leg}/E188")
    shutil.copy(e178_in, f"{leg}/E178/inputs_frozen.json"); shutil.copy(asdrawn, f"{leg}/E151/asdrawn_C.json")
def go(leg):
    subprocess.run(["python3", "e166_run.py"], cwd=f"{leg}/E166", check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["python3", "e188_run.py"], cwd=f"{leg}/E188", check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["python3", "knockon_e178_with_e188_fans.py", "knockon_results.json"], cwd=f"{leg}/E188", check=True, stdout=subprocess.DEVNULL)
setup("ctrl", f"{R}/E178/inputs_frozen.json", f"{R}/E151/asdrawn_C.json"); go("ctrl")
setup("p10", f"{R}/E344/inputs_E178_P10.json", f"{R}/E344/asdrawn_C_P10_E344.json")
A = J(f"{R}/E340/e062_out_P10.json")["partA"]["modules"]; M = {m["name"]: m for m in J(f"{R}/E340/E049_results_P10.json")["rules"]["R2"]["modules"]}
PK = J(f"{R}/E340/peaks_P10_e058fmt.json")["peaks"]; E178 = J(f"{R}/E344/results_E178_P10.json"); R6 = J(f"{R}/E340/E049_results_P10.json")["rules"]["R6"]
I = J("p10/E188/inputs_frozen.json")
I.update(heat_peak_kW={g: round(A[g]["peak_design"], 1) for g in G}, heat_avg_kW={g: round(A[g]["design_kW"], 1) for g in G}, allowance_kW={g: A[g]["nonlight_design"] for g in G},
         latent_avg_kW={g: round(M[g]["transp_kg_d"] * 2450 / 86400, 1) for g in G}, light_peak_kW={g: round(PK[g]["peak_light"], 1) for g in G},
         lit_area_m2={g: round(M[g]["lit_area_m2"], 1) for g in G}, transp_kg_d={g: round(M[g]["transp_kg_d"], 2) for g in G}, o2_kg_d={g: round(M[g]["o2_kg_d"], 3) for g in G},
         planned_fan_kW={g: E178["equipment"][g]["motors_kW"][f"FN-{g}-A"] for g in G}, planned_running_kW={g: E178["K1"][g]["running_kW"] for g in G}, room_free_m3=round(R6["growth_modules_m3"] / 4, 1))
I["src_loads"] = "E-374: bigger crop plan (E-340 partA, E049_results_P10, peaks_P10); " + I["src_loads"]; I["src_planned"] = "E-374: E-344 results_E178_P10 (bigger crop plan); allowance E-340 partA nonlight_design"
W("p10/E188/inputs_frozen.json", I)
I6 = J("p10/E166/inputs_frozen.json"); I6["o2_kg_d"] = {g: round(M[g]["o2_kg_d"], 3) for g in G}; I6["lit_m2"] = {g: round(M[g]["lit_area_m2"], 2) for g in G}
I6["src_o2"] = "E-374: E-340 E049_results_P10 R2 modules (bigger crop plan)"; W("p10/E166/inputs_frozen.json", I6)
go("p10"); print("ran")
