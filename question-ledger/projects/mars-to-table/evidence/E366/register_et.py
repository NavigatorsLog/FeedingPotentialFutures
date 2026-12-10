"""E-366: register Rev ET values derived from the E-366 result file and E-340's bigger-plan heat (never read back from the drawings). Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF))
R = json.load(open("run_P10/results_E195_P10.json")); I = json.load(open("run_P10/inputs_frozen.json"))
new = []
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f"{p}.{k}")
    elif isinstance(o, (int, float)) and not isinstance(o, bool): yield p, float(o)
for p, v in walk(R): new.append({"v": v, "src": "E-366", "what": "E195P10" + p})
for g, q in I["heat_peak_kW"].items(): new.append({"v": q / 2, "src": "E-366", "what": f"E195P10 half-loop duty {g} (bigger-plan peak / 2)"})
new.append({"v": 2 * sum(R["fluids"]["W"]["by_module"][g]["pump_kW"] for g in ["G1", "G2", "G3", "G4"]), "src": "E-366", "what": "E195P10 eight pumps at peak, kW"})
A = json.load(open("../E340/e062_out_P10.json"))["partA"]["modules"]
for g in A: new.append({"v": A[g]["peak_design"] / 2, "src": "E-340", "what": f"e062P10 half of peak_design {g} (D-320 each half loop)"})
shutil.copy(REGF, "registry_before_E366.json"); reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E366.json", "w"), indent=1); print(len(new))
