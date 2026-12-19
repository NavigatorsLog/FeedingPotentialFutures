"""E-442 run. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E442.json")); N = I["nasa_limits"]
def eat_ok(s):
    for k1, k2, key in (("APC_cfu_g", "APC_two_samples_cfu_g", "apc"), ("entero_cfu_g", "entero_two_samples_cfu_g", "entero"), ("yeast_mold_cfu_g", "yeast_mold_two_samples_cfu_g", "ym")):
        if any(x > N[k1] for x in s[key]) or sum(x > N[k2] for x in s[key]) >= 2: return False
    if any(x > N["salmonella_cfu_g"] for x in s["salmonella"]): return False
    if sum(x > N["a_flavus_two_samples_cfu_g"] for x in s["a_flavus"]) >= 2: return False
    return True
ok = {"apc": [800, 1500, 3000, 600, 2000], "entero": [0, 5, 0, 0, 8], "ym": [50, 80, 20, 0, 90], "salmonella": [0] * 5, "a_flavus": [0] * 5}
decoy = dict(ok, apc=[15000, 12000, 3000, 600, 2000])
w0, w1 = I["lettuce_water_frac"]["v"]
dry = I["lettuce_dw_g_m2_d"]["v"] * I["lettuce_m2"]["v"] * I["lettuce_days"]["v"]
fresh = [dry / (1 - w0), dry / (1 - w1)]
need = I["sample_g"]["v"] * I["samples_per_harvest"]["v"]
res = {"control_veggie_like_pass": eat_ok(ok), "control_decoy_fail": not eat_ok(decoy), "control_pass": eat_ok(ok) and not eat_ok(decoy),
       "harvest_fresh_g": [round(x) for x in fresh], "sample_g": need, "sample_share": [round(need / fresh[1], 3), round(need / fresh[0], 3)],
       "R2_pass": need / fresh[0] <= 0.20}
json.dump(res, open("results_E442.json", "w"), indent=1); print(json.dumps(res))
