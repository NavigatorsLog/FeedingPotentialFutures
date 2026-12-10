"""E-370: register Rev EV values from the bigger-plan result files (E-369 sandbox, E-370 E-143 re-run); never read back from the drawings. Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF))
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, f"{p}[{i}]")
    elif isinstance(o, (int, float)) and not isinstance(o, bool): yield p, float(o)
new = []
for f, tag, src in (("../E369/sb_P10/E132/results_E132.json", "E132P10", "E-369"), ("../E369/sb_P10/E132/results_E132_A1.json", "E132A1P10", "E-369"),
                    ("../E369/sb_P10/E141/results_E141.json", "E141P10", "E-369"), ("sb_fix/E143/results_E143.json", "E143P10", "E-370"), ("sb_fix/E143/variants_E143.json", "E143varP10", "E-370")):
    for p, v in walk(json.load(open(f))): new.append({"v": v, "src": src, "what": tag + p})
shutil.copy(REGF, "registry_before_E370.json"); reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E370.json", "w"), indent=1); print(len(new))
