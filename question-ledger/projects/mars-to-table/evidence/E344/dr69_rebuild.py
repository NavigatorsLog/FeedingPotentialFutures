"""E-344: rebuild DR-69's panel converter table and raised G1/G2 essential feeders by rule.
Rows: normal = E-150 -01 feeder; A, B = max(E-150 essential feeder, E-180 K3 section load); diode OR = E-180 K2 new rating;
C1: normal = E-177 E-C1-01, A and B = E-177 E-C1-02, diode OR = E-179 S3_B C1. Raised feeders: E-151 layout C (unchanged)
with E-G1/G2-02/03 loads set to the E-180 section load. M control: on the earlier plan the rebuild must equal results_DR69.json."""
import json, os, shutil, subprocess, sys
R = "/home/claude/m2t_research"
def rows(e150, e180, e177, e179):
    F = {f["feeder"].split()[0]: f["kW"] for f in e150["feeders"]}; out = {}
    for g in ("G1", "G2", "G3", "G4"):
        s = max(F[f"E-{g}-02"], e180["K3"][g]["section_kW"])
        out[g] = {"normal_kW": F[f"E-{g}-01"], "A_kW": s, "B_kW": s, "dor_A": e180["K2"][g]["new_rating_A"]}
    out["C1"] = {"normal_kW": e177["E-C1-01"]["kW"], "A_kW": e177["E-C1-02"]["kW"], "B_kW": e177["E-C1-03"]["kW"], "dor_A": e179["S3_B"]["C1"]["device_rating_A"]}
    return out
def raised_feeders(i151, e180):
    I = json.loads(json.dumps(i151))
    for g in ("G1", "G2"):
        for k in ("02", "03"): I["loads_kW"][f"E-{g}-{k}"] = e180["K3"][g]["section_kW"]
    w = "/tmp/e344_dr69"; shutil.rmtree(w, ignore_errors=True); os.makedirs(w)
    shutil.copy(f"{R}/E151/asdrawn/e151_run.py", w); json.dump(I, open(f"{w}/inputs_frozen.json", "w"))
    r = subprocess.run(["python3", "e151_run.py", "o.json"], cwd=w, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-500:]
    o = json.load(open(f"{w}/o.json")); shutil.rmtree(w); C = o["options"]["C_as_drawn"]
    keys = ("kW", "A", "breaker_A", "size", "sets", "L_m", "vd_pct", "kg")
    return {f"E-{g}-{k}": {x: C["runs"][f"E-{g}-{k}"][x] for x in keys} for g in ("G1", "G2") for k in ("02", "03")}, C, I
if __name__ == "__main__":
    J = lambda p: json.load(open(p))
    pub = J(f"{R}/E180/results_DR69.json")
    r9 = rows(J(f"{R}/E150/sens_al160.json"), J(f"{R}/E180/results_E180.json"), J(f"{R}/E177/results_E177.json")["R2"], J(f"{R}/E179/results_E179.json"))
    f9, C9, _ = raised_feeders(J(f"{R}/E151/asdrawn/inputs_frozen.json"), J(f"{R}/E180/results_E180.json"))
    m = {"rows_match": r9 == pub["rows"], "feeders_match": f9 == pub["feeders"]}
    if not m["rows_match"]: m["rows_diff"] = {g: (r9[g], pub["rows"][g]) for g in r9 if r9[g] != pub["rows"][g]}
    if not m["feeders_match"]: m["feeders_diff"] = {k: (f9[k], pub["feeders"][k]) for k in f9 if f9[k] != pub["feeders"].get(k)}
    E = f"{R}/E344"
    r10 = rows(J(f"{R}/E340/results_E150_P10_al.json"), J(f"{E}/results_E180_P10.json"), J(f"{R}/E340/results_E177_P10.json")["R2"], J(f"{E}/results_E179_P10.json"))
    f10, C10, I10 = raised_feeders(J(f"{R}/E342/e151_inputs_P10_E342.json"), J(f"{E}/results_E180_P10.json"))
    out = {"M_control_P9": m, "rows_P10": r10, "feeders_P10": f10, "asdrawn_with_raised_P10": {"R1": C10["R1"], "R2_pass": C10["R2"]["pass_"], "R4_kg": C10["R4_kg"]}}
    json.dump(out, open(f"{E}/dr69_rebuild_E344.json", "w"), indent=1); json.dump(I10, open(f"{E}/e151_inputs_P10_E344.json", "w"), indent=1)
    o_full = C10; json.dump({"options": {"C_as_drawn": C10}}, open(f"{E}/asdrawn_C_P10_E344.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
