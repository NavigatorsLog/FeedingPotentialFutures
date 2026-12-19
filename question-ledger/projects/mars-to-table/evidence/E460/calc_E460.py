"""E-460: OI-543 options B and D worked out from recorded values. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("/home/claude/m2t_research/E460/inputs_E460.json")); v = lambda k: I[k]["v"]
r = {}
r["B_fallback_value_h"] = round(v("W_saving_without_cell_h") + v("K_saving_without_cell_h"), 2)
r["B_bench_trays_freed"] = 2 * v("trays_per_module")
a = v("conservative_allowance_h")
for lab, h in (("best_combination", v("best_central_h")), ("test_path", v("test_path_h"))):
    short = h - a
    r[f"D_{lab}_shortfall_h"] = round(short, 2)
    r[f"D_{lab}_after_galley_h"] = [round(short - v("galley_pairs_h")[1], 2), round(short - v("galley_pairs_h")[0], 2)]
    r[f"D_{lab}_specialists"] = round(short / v("conservative_specialist_h"), 2)
    r[f"D_{lab}_per_other_crew_h"] = round(short / v("other_crew"), 2)
r["control_allowance"] = abs(45 - 26.25 - 9.79 - a) < 0.1
json.dump(r, open("/home/claude/m2t_research/E460/results_E460.json", "w"), indent=1); print(json.dumps(r, indent=1))
