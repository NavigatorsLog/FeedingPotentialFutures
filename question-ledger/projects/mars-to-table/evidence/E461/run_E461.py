"""E-461 likelihood of a reactor-driven food shortfall on Mars. Usage: python3 run_E461.py
AI safety gate not yet passed; human review required (DR-25). Food model imported unchanged from run_E456.py."""
import json, math, random, sys, os, importlib.util, io, contextlib
R = "/home/claude/m2t_research"
IN = json.load(open(f"{R}/E461/inputs_E461.json")); v = lambda k: IN[k]["v"]
spec = importlib.util.spec_from_file_location("e456", f"{R}/E456/run_E456.py")
src = open(f"{R}/E456/run_E456.py").read().split("r = {}")[0]   # model setup and functions only, no E-456 runs
g = {"__name__": "e456"}; exec(compile(src, "run_E456_model", "exec"), g)
short_profile, T = g["short_profile"], g["T"]; os.chdir(f"{R}/E461")
STAY, N = v("stay_d"), v("units")
def use(light): return sum(short_profile(light, STAY))
def lam_years():
    lo, hi = v("lookA_system_R_eol"); L = v("lookA_life_y")
    A = [-math.log(hi) / L, -math.log(lo) / L]
    k, ud = v("lookB_failures"), v("lookB_unit_days") / 365.25
    c = v("chi2")
    B = [c["lo_4dof_0.05"] / 2 / ud, k / ud, c["hi_6dof_0.95"] / 2 / ud]
    return {"A_best": A[0], "A_worst": A[1], "B_low": B[0], "B_mid": B[1], "B_high": B[2]}
LAM = lam_years()
def p_unit(lam): return 1 - math.exp(-lam * STAY / 365.25)
def p_ge2(p): return 1 - (1 - p) ** N - N * p * (1 - p) ** (N - 1)
def draw_time(lam, rng):  # failure day given failure within the stay (truncated exponential)
    u = rng.random(); a = lam / 365.25
    return -math.log(1 - u * (1 - math.exp(-a * STAY))) / a
rng = random.Random(v("seed"))
r = {"lambda_per_year": {k: round(x, 5) for k, x in LAM.items()}, "p_unit_in_stay": {k: p_unit(x) for k, x in LAM.items()},
     "p_two_or_more": {k: p_ge2(p_unit(x)) for k, x in LAM.items()}}
# C1, C2
f2 = T["paused"][2]["light"]
r["C1_two_out_day0_kg"] = round(use(lambda t: f2)); r["C1_pass"] = r["C1_two_out_day0_kg"] == 3510
r["C2_pass"] = p_ge2(p_unit(0.0)) == 0
budgets = v("budgets_kg")
r["p_short"] = {}
for key, lam in LAM.items():
    p = p_unit(lam); pk = [math.comb(N, k) * p**k * (1-p)**(N-k) for k in range(N + 1)]
    w = [pk[k] for k in range(2, N + 1)]; tot = sum(w)
    out = {}
    for tier in ("paused", "avg_high"):
        lights = [t["light"] for t in T[tier]]
        uses = []
        for _ in range(v("samples")):
            k = rng.choices(range(2, N + 1), weights=w)[0]
            times = sorted(draw_time(lam, rng) for _ in range(k))
            uses.append(use(lambda t, times=times: lights[sum(1 for s in times if s <= t)]))
        for b, kg in budgets.items():
            if ("paused" in b and tier != "paused") or ("_on" in b and tier != "avg_high"): continue
            frac = sum(1 for x in uses if x > kg) / len(uses)
            out[f"{b}_{tier}"] = {"cond_share": round(frac, 4), "p_per_stay": tot * frac,
                                  "one_in": (round(1 / (tot * frac)) if tot * frac > 0 else None)}
    r["p_short"][key] = out
# C3: Monte Carlo share of >=2 failures vs binomial at B_low
lam = LAM["B_low"]; p = p_unit(lam); n = 20000
mc = sum(1 for _ in range(n) if sum(1 for _ in range(N) if rng.random() < p) >= 2) / n
r["C3_mc"] = mc; r["C3_formula"] = p_ge2(p); r["C3_pass"] = abs(mc - p_ge2(p)) < 0.02
pa, pb = r["p_two_or_more"]["A_worst"], r["p_two_or_more"]["B_low"]
r["looks_ratio_two_or_more"] = pb / pa
r["P1_right"] = r["p_two_or_more"]["A_worst"] < 1e-4 and r["p_two_or_more"]["B_mid"] > 0.5
r["P2_right"] = r["looks_ratio_two_or_more"] > 1000
json.dump(r, open(f"{R}/E461/results_E461.json", "w"), indent=1); print(json.dumps(r, indent=1))
