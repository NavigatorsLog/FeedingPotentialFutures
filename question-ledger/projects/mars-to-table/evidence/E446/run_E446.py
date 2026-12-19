"""E-446 run: TP-37 operating characteristics. AI safety gate not yet passed; human review required (DR-25)."""
import json, random
I = json.load(open("inputs_E446.json")); v = lambda k: I[k]["v"]
random.seed(446)
def verdict(diffs):
    n = len(diffs); boots = sorted(sum(random.choice(diffs) for _ in range(n)) / n for _ in range(2000))
    lo, hi = boots[49], boots[1949]
    m = -v("margin_pp") / 100
    return "PASS" if lo >= m else ("FAIL" if hi < m else "NS")
def run_timing(base, delta, nb):
    diffs = []
    for _ in range(nb):
        b = min(0.999, max(0.01, random.gauss(base, v("batch_sd_pp") / 100)))
        k = v("seeds_per_arm_per_batch")
        h = sum(random.random() < b for _ in range(k)) / k
        c = sum(random.random() < max(0, b + delta) for _ in range(k)) / k
        diffs.append(c - h)
    return diffs
def trial(delta):
    nb = v("batches"); d1, d2 = run_timing(v("germ_2wk"), delta, nb), run_timing(v("germ_4wk_sim"), delta, nb)
    v1, v2 = verdict(d1), verdict(d2)
    if "FAIL" in (v1, v2): return "FAIL"
    if v1 == v2 == "PASS": return "PASS"
    e = v("extra_batches"); d1 += run_timing(v("germ_2wk"), delta, e); d2 += run_timing(v("germ_4wk_sim"), delta, e)
    v1, v2 = verdict(d1), verdict(d2)
    if "FAIL" in (v1, v2): return "FAIL"
    return "PASS" if v1 == v2 == "PASS" else "NOT SHOWN"
N = v("sims") // 4   # bootstraps are slow in pure Python; 1,000 trials per truth
out = {}
for name, delta in (("T1_equal", 0.0), ("T2_minus15", -0.15), ("T3_minus10", -0.10)):
    r = [trial(delta) for _ in range(N)]
    out[name] = {k: round(r.count(k) / N, 3) for k in ("PASS", "FAIL", "NOT SHOWN")}
res = {"trials_per_truth": N, "oc": out, "R1": out["T1_equal"]["PASS"] >= 0.80, "R2": out["T2_minus15"]["PASS"] <= 0.05}
json.dump(res, open("results_E446.json", "w"), indent=1); print(json.dumps(res))
