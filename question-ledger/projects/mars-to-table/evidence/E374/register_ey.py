"""E-374: register Rev EY values from the result and input files (never read back from the drawings). Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF))
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, f"{p}[{i}]")
    elif isinstance(o, (int, float)) and not isinstance(o, bool): yield p, float(o)
new = []
for f, tag in (("p10/E188/results_E188.json", "E188P10"), ("p10/E188/inputs_frozen.json", "E188iP10"), ("p10/E188/knockon_results.json", "E188kP10"), ("p10/E166/results_E166.json", "E166P10"), ("p10/E166/inputs_frozen.json", "E166iP10")):
    for p, v in walk(json.load(open(f))): new.append({"v": v, "src": "E-374", "what": tag + p})
shutil.copy(REGF, "registry_before_E374.json"); reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E374.json", "w"), indent=1); print(len(new))
