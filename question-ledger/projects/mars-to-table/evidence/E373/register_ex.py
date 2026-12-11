"""E-373: register Rev EX values from the result files (never read back from the drawings). Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF))
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, f"{p}[{i}]")
    elif isinstance(o, (int, float)) and not isinstance(o, bool): yield p, float(o)
new = []
for f, tag in (("p10/E193/results_E193.json", "E193P10"), ("p10/E193/inputs_frozen.json", "E193iP10"), ("p10/E194/results_E194.json", "E194P10"), ("p10/E194/inputs_frozen.json", "E194iP10")):
    for p, v in walk(json.load(open(f))): new.append({"v": v, "src": "E-373", "what": tag + p})
R = json.load(open("../E340/E049_results_P10.json"))["rules"]
for p, v in (("R3 residue_loop kW", R["R3"]["zones"]["residue_loop"]["kW"]), ("R5 mushroom kW", R["R5"]["mushroom_nominal"]["kW"]), ("R5 straw_bran_dry_kg_d", R["R5"]["straw_bran_dry_kg_d"])):
    new.append({"v": v, "src": "E-340", "what": "E049P10 " + p})
shutil.copy(REGF, "registry_before_E373.json"); reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E373.json", "w"), indent=1); print(len(new))
