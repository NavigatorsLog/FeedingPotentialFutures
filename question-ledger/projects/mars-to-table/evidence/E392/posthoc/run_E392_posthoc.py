"""E-392 post hoc (exploratory, after seeing R1 = 175 kW and R2 FAIL): which starting choices keep the generator at the running-rule size (100 kW)?
Preload here leaves out the starting compressor's own running share (the frozen run kept it in, which is conservative). Soft starter halves starting kVA (Kohler water-utility example, 595 to 280 skVA, SRC-177)."""
import json
I = json.load(open("../inputs_E392.json")); R = json.load(open("../results_E392.json"))
worst = R["worst_kW"]; low = R["low_kW"]; cp = I["compressor"]; out = {}
for m, n in cp["n_compressors"].items():
    share = cp["chiller_elec_full_kW"] / n; skva = R["start"][m]["skVA"]
    for soft in (False, True):
        s = skva * (280 / 595 if soft else 1.0); need = (worst - share) / I["gen_pf"] + I["practical_start_factor"] * s
        size = next((k for k in I["standard_kW"] if k >= worst / I["max_running_frac"] and k / I["gen_pf"] >= need), None)
        out[f"{m}_compressors{'_soft_start' if soft else ''}"] = dict(need_kVA=round(need, 1), rating_kW=size, min_load_frac=(round(low / size, 3) if size else None))
json.dump(out, open("results_E392_posthoc.json", "w"), indent=1); print(json.dumps(out, indent=1))
