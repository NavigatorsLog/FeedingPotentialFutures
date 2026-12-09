"""E-340: register Rev EM values derived from the E-340 result files (never read back from the drawings). Append-only; prints what it added."""
import json, shutil, hashlib
R = "/home/claude/m2t_research"; E = f"{R}/E340"; REGF = f"{R}/E331/checker/registry_e331.json"
J = lambda p: json.load(open(p))
new = []
def add(v, what):
    if isinstance(v, bool) or not isinstance(v, (int, float)): return
    new.append({"v": round(float(v), 6), "src": "E-340", "what": what})
def leaves(obj, path):
    if isinstance(obj, dict):
        for k, v in obj.items(): leaves(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj): leaves(v, f"{path}[{i}]")
    else: add(obj, path)
E49 = J(f"{E}/E049_results_P10.json")["rules"]
for m in E49["R2"]["modules"]: leaves({k: v for k, v in m.items() if k not in ("name", "crops")}, f"E049P10.R2.{m['name']}")
leaves(E49["R2"]["totals"], "E049P10.R2.totals"); leaves(E49["R3"], "E049P10.R3")
leaves(J(f"{E}/e062_out_P10.json")["partA"], "e062P10.partA")
leaves(J(f"{E}/peaks_P10_e058fmt.json"), "peaksP10")
E205 = J(f"{E}/results_E205_P10.json"); leaves({k: E205[k] for k in ("SA", "SB_DR82", "K1")}, "E205P10")
leaves(J(f"{E}/results_E150_P10_al.json"), "E150P10al")
A = J(f"{E}/asdrawn_C_P10.json")["options"]["C_as_drawn"]; leaves(A["runs"], "E151P10.C.runs"); add(A["R1"]["worst_path"][1], "E151P10.C.R1.worst_path"); add(A["R4_kg"], "E151P10.C.R4_kg")
I151 = J(f"{E}/e151_inputs_P10.json"); add(I151["bus_kW"], "E151P10.inputs.bus_kW")
R177 = J(f"{E}/results_E177_P10.json")["R2"]; leaves(R177, "E177P10.R2")
# derived quantities, by the same arithmetic the generator uses
A62 = J(f"{E}/e062_out_P10.json")["partA"]["modules"]; c = E49["R3"]["commons_kW"]
for m in E49["R2"]["modules"]:
    add(m["transp_kg_d"] * 2.45e3 / 86400, f"derived latent kW {m['name']} (transpired x 2.45 MJ/kg)")
add(E49["R2"]["totals"]["transp_kg_d"] * 2.45e3 / 86400, "derived latent kW total")
add(J(f"{E}/e062_out_P10.json")["partA"]["totals"]["design"] + c, "derived design plus commons")
def amp(r): return I151["amp75_al"][r["size"]] * r["sets"] * I151["k_cable"]
for k, r in list(A["runs"].items()) + list(R177.items()): add(amp(r), f"derived cabin rating {k}")
def al_kg(runs, r177, d69):
    order = ["main PWR-HAB to MDP-01", "MDP-01 to ATS-01", "MDP-01 to ATS-02", "BKP-HAB to ATS-01", "BKP-HAB to ATS-02"] + [f"E-{g}-{k}" for g in ("G1", "G2", "G3", "G4") for k in ("01", "02", "03")]
    kg = {k: runs[k]["kg"] for k in order}; kg["E-C1-01"] = r177["E-C1-01"]["kg"]; kg["E-C1-02"] = r177["E-C1-02"]["kg"]; kg["E-C1-03"] = r177["E-C1-03"]["kg"]
    for k, r in d69.items(): kg[k] = r["kg"]
    return sum(kg.values())
D69 = J(f"{R}/E180/results_DR69.json")["feeders"]
new_kg = al_kg(A["runs"], R177, D69); old_kg = al_kg(J(f"{R}/E151/asdrawn_C.json")["options"]["C_as_drawn"]["runs"], J(f"{R}/E177/results_E177.json")["R2"], D69)
add(new_kg, "derived D-205 aluminium total (rows: E-151 P10 runs, E-177 P10 commons, DR-69 G1/G2 essential)")
add(15115 + (new_kg - old_kg), f"derived D-205 Moon electrical hardware: Rev EL 15,115 kg plus the aluminium change {new_kg - old_kg:+.1f} kg")
print("old aluminium", round(old_kg, 1), "new", round(new_kg, 1))
reg = J(REGF); have = {(r["v"], r["src"]) for r in reg["values"]}
added = [n for n in new if (n["v"], n["src"]) not in have]
shutil.copy(REGF, f"{E}/registry_e331_before_E340.json")
reg["values"] += added; json.dump(reg, open(REGF, "w"), indent=1)
json.dump(added, open(f"{E}/registry_added_E340.json", "w"), indent=1)
print("added", len(added), "sha", hashlib.sha256(open(REGF, "rb").read()).hexdigest()[:12])
