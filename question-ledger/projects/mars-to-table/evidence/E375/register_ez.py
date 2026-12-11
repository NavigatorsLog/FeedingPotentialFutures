"""E-375: register Rev EZ values from leg P's result files (never read back from the drawings). Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF))
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, f"{p}[{i}]")
    elif isinstance(o, (int, float)) and not isinstance(o, bool) and abs(o) != float("inf"): yield p, float(o)
new = []
for f, tag in (("P/E069/e069_heat_out.json", "E069P10"), ("P/E069/e069_explore_out.json", "E069xP10"), ("P/E069/e069_amend_a1_out.json", "E069aP10")):
    for p, v in walk(json.load(open(f))): new.append({"v": v, "src": "E-375", "what": tag + p})
H = json.load(open("P/E069/e069_heat_out.json"))["results"]["mars_cons_100h"]["options"]["combustion"]["best"]
new.append({"v": (H["ch4_kg"] + H["o2_kg"]) / 1e3, "src": "E-375", "what": "E069P10 Mars conservative 100 h gas, CH4 + O2, t (D-340)"})
L = json.load(open("P/E069/e069_heat_out.json"))["results"]["moon_cons_100h"]["options"]["combustion"]["best"]
new.append({"v": L["added_kg"] / 1e3, "src": "E-375", "what": "E069P10 Moon conservative added mass, t (D-340)"})
shutil.copy(REGF, "registry_before_E375.json"); reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E375.json", "w"), indent=1); print(len(new))
