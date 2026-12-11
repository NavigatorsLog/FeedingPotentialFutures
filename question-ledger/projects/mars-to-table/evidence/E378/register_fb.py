"""E-378: register Rev FB values from the result files (never read back from the drawings). Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF))
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, f"{p}[{i}]")
    elif isinstance(o, (int, float)) and not isinstance(o, bool): yield p, float(o)
new = [{"v": v, "src": "E-378", "what": tag + p} for f, tag in (("new/E073/e073_escape_gas_out.json", "E073r"), ("new/sb/E071/e071_safety_out.json", "E071r")) for p, v in walk(json.load(open(f)))]
shutil.copy(REGF, "registry_before_E378.json"); reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E378.json", "w"), indent=1); print(len(new))
