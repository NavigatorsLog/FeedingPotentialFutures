"""E-376: register Rev FA values from the current-room result files (never read back from the drawings). Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF))
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, f"{p}[{i}]")
    elif isinstance(o, (int, float)) and not isinstance(o, bool) and abs(o) != float("inf"): yield p, float(o)
new = []
for f, tag in (("G/E068/e068_egress_out.json", "E068gG"), ("G/E068/e068_freeze_out.json", "E068fG"), ("G/E071/e071_safety_out.json", "E071G"), ("G/E061/e061_out.json", "E061G"), ("G/E062/e062_out.json", "E062G"), ("G/E060/e060_out.json", "E060G")):
    for p, v in walk(json.load(open(f))): new.append({"v": v, "src": "E-376", "what": tag + p})
shutil.copy(REGF, "registry_before_E376.json"); reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E376.json", "w"), indent=1); print(len(new))
