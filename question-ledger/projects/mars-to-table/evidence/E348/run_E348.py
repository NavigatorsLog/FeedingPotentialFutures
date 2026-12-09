import json, os, shutil, subprocess, hashlib, copy
R = "/home/claude/m2t_research"; S = f"{R}/E160/rerun_dr63/e160_run.py"
assert hashlib.sha256(open(S, "rb").read()).hexdigest().startswith("fe09bb7b")
def bay(inputs, tag):
    w = f"/tmp/e348_{tag}"; shutil.rmtree(w, ignore_errors=True); os.makedirs(w); shutil.copy(S, w)
    json.dump(inputs, open(f"{w}/inputs_frozen.json", "w"), indent=1)
    r = subprocess.run(["python3", "e160_run.py"], cwd=w, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    o = json.load(open(f"{w}/results_E160.json")); shutil.rmtree(w); return o
I63 = json.load(open(f"{R}/E160/rerun_dr63/inputs_frozen.json")); P63 = json.load(open(f"{R}/E160/rerun_dr63/results_E160.json"))
I161 = json.load(open(f"{R}/E344/inputs_E161_P10.json"))
out = {}
# controls
out["R_bay_reproduces_DR63"] = bay(I63, "ctl") == P63
def amps(n, v): return I161["P_preshed_kW"] * 1000 / I161["eta"] / (I161["series"] * v) / n
out["R_formula_9_3.0V"] = round(amps(9, I161["V_cell_load"]), 1); out["R_formula_ok"] = out["R_formula_9_3.0V"] == 121.9
lim = I161["margin_target"] * I161["I_cell_max_A"]
def case(n):
    I = copy.deepcopy(I63); I["unit"]["strings"] = n; I["unit"]["pack_kg"] = round(1385 * n / 8, 1)
    I["unit"]["src"] = f"E-348 (option B, OI-446): {n} strings; pack mass 1,385 x {n}/8 (E-159 factor, as DR-63)"
    I["duty"]["P_preshed_kW"] = I161["P_preshed_kW"]; I["duty"]["src"] = "E-160 duty with the bigger-plan pre-shed load 156.4 kW (E-344)"
    I["rack"]["src"] = "DR-63 rack kept, 5 x 4 slots [CL]"
    b = bay(I, f"n{n}"); slots = I["rack"]["cols"] * I["rack"]["rows"]
    r1 = {lab: dict(A=round(amps(n, v), 1), frac=round(amps(n, v) / I161["I_cell_max_A"], 3), pass_=amps(n, v) <= lim) for lab, v in (("3.0V", I161["V_cell_load"]), ("2.9V", I161["V_cell_cold"]))}
    kwh = n * 50 * 3.2 * 66 / 1000; usable = kwh * I161["usable_frac"]; need = I161["survival_kW"] + I161["heater_kW_mars"]
    rules = {"1_current": all(x["pass_"] for x in r1.values()), "2_slots": b["R1"]["modules"] <= slots, "3_heater": b["R2"]["pass_"], "4_temperature": b["R3"]["pass_"], "5_energy": need <= usable}
    return dict(inputs=I, bay=b, current=r1, slots=slots, spare_slots=slots - b["R1"]["modules"], kWh=round(kwh, 1), usable_kWh=round(usable, 1), need_kWh=round(need, 2), rules=rules, all_pass=all(rules.values()))
for n in (9, 10, 11): out[f"n{n}"] = case(n)
out["decoy_11_fails_slots"] = not out["n11"]["rules"]["2_slots"]
out["decoy_9_fails_current"] = not out["n9"]["rules"]["1_current"]
d = out["n10"]; add = 1385 / 8
out["mass"] = dict(add_kg_per_unit_vs_DR63=round(add, 0), add_t_two=round(2 * add / 1000, 2), pack_kg_each=d["inputs"]["unit"]["pack_kg"],
                   bay_shell_kg_each=d["bay"]["R4"]["kg_each"], bay_shell_change_vs_DR63=d["bay"]["R4"]["kg_each"] == P63["R4"]["kg_each"])
json.dump(out, open("results_E348.json", "w"), indent=1)
json.dump(d["inputs"], open("inputs_bay_n10.json", "w"), indent=1); json.dump(d["bay"], open("results_E160_n10.json", "w"), indent=1)
json.dump(dict(strings=10, cells=500, kWh=d["kWh"], pack_kg_each=d["inputs"]["unit"]["pack_kg"], bay=d["bay"], src="E-348, DR-106"), open("results_DR106.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if not k.startswith("n")}, indent=1))
for n in (9, 10, 11): print(n, out[f"n{n}"]["current"], out[f"n{n}"]["rules"], "spare", out[f"n{n}"]["spare_slots"], "T_end", out[f"n{n}"]["bay"]["R3"]["T_end_C"], "heater", out[f"n{n}"]["bay"]["R2"]["W"], "kWh", out[f"n{n}"]["kWh"], out[f"n{n}"]["usable_kWh"])
