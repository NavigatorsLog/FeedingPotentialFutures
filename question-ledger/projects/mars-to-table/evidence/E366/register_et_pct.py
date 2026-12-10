"""E-366: register the pump shares as percentages (D-321 prints 100 x pump_frac), as E-195 did. Append-only."""
import json
REGF = "/home/claude/m2t_research/E331/checker/registry_e331.json"; reg = json.load(open(REGF)); R = json.load(open("run_P10/results_E195_P10.json"))
new = [{"v": 100 * x["pump_frac"], "src": "E-366", "what": f"E195P10 {k} {g} pump share of duty, %"} for k, F in R["fluids"].items() for g, x in F["by_module"].items()]
reg["values"].extend(new); json.dump(reg, open(REGF, "w"), indent=1)
a = json.load(open("registry_added_E366.json")); json.dump(a + new, open("registry_added_E366.json", "w"), indent=1); print(len(new))
