"""E-372: register Rev EW values from the result files (never read back from the drawings). Append-only."""
import json, shutil
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF))
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, f"{p}[{i}]")
    elif isinstance(o, (int, float)) and not isinstance(o, bool): yield p, float(o)
new = []
for f, tag in (("water/E185/results_E185.json", "E185P10"), ("water/E185/posthoc_E185.json", "E185pP10"), ("water/E185/inputs_frozen.json", "E185iP10"), ("water/E186/results_E186.json", "E186P10"),
               ("water/E186/posthoc_E186.json", "E186pP10"), ("water/E186/inputs_frozen.json", "E186iP10"), ("water/E187/results_E187.json", "E187P10"), ("water/E187/inputs_frozen.json", "E187iP10"),
               ("p10p/results_model.json", "E148mP10"), ("p10p/timing.json", "E146tP10"), ("e196_p10/results_E196.json", "E196P10")):
    for p, v in walk(json.load(open(f))): new.append({"v": v, "src": "E-372", "what": tag + p})
M = json.load(open("../E340/E049_results_P10.json"))["rules"]["R2"]
for m in M["modules"] + [dict(M["totals"], name="Total")]:
    new.append({"v": m["transp_kg_d"] * 0.98, "src": "E-372", "what": f"E049P10 {m['name']} transpiration x 0.98 (D-300 condensate)"})
    new.append({"v": m["transp_kg_d"] * 0.02, "src": "E-372", "what": f"E049P10 {m['name']} transpiration x 0.02 (D-300 loss)"})
R = json.load(open("water/E185/results_E185.json")); I = json.load(open("water/E185/inputs_frozen.json"))
new.append({"v": R["C1"]["makeup"] - I["food_water_total_kg_d"], "src": "E-372", "what": "E185P10 make-up less food water (D-300 condensate loss line)"})
shutil.copy(REGF, "registry_before_E372.json"); reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1); json.dump(new, open("registry_added_E372.json", "w"), indent=1); print(len(new))
