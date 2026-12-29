"""E-515: harvest against menu, crop by crop and sol by sol. Usage: python3 run_E515.py [repo]. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, os, collections
REPO = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/feedingpotentialfutures"; H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(f"{H}/inputs_E515.json"))
M = json.load(open(f"{REPO}/question-ledger/projects/mars-to-table/evidence/E372/p10p/model.json")); R = {r["id"]: r for r in M["recipes"]}; HV = I["harvest_g_pp_d"]
def grams(rid):
    d = collections.Counter()
    for k, g in R[rid]["ingredients_g_per_serving"].items():
        if k == "wheat_whole": d["wheat"] += g
        elif k == "flour": d["wheat"] += g / I["flour_extraction"]
        elif k in HV: d[k] += g
    return d
PLAN = [[p["breakfast"], p["lunch"], p["dinner"]] + p["supplemental"] for p in M["plan"]]
DEM = {c: [sum(grams(i)[c] for i in s) * I["crew"] / 1000 for s in PLAN] for c in HV}
def sim(dem, daily, N, off, loss=0.0, sols=364):
    """kg; picking every N sols (N shares at once) starting at sol `off`; returns smallest starting stock, oldest age eaten, largest stock."""
    got = lambda t: daily * N * (1 - loss) if (t - off) % N == 0 else 0.0
    low = run = 0.0
    for t in range(sols):
        run += got(t) - dem[t % 14]; low = min(low, run)
    s0 = -low; lots = collections.deque([[-N, s0]]) if s0 > 1e-9 else collections.deque(); age = 0; peak = 0.0
    for t in range(sols):
        g = got(t)
        if g: lots.append([t, g])
        peak = max(peak, sum(x[1] for x in lots)); need = dem[t % 14]
        while need > 1e-9 and lots:
            if t >= 56: age = max(age, t - lots[0][0])          # the first 8 weeks are left out so the starting stock is gone
            u = min(need, lots[0][1]); lots[0][1] -= u; need -= u
            if lots[0][1] <= 1e-9: lots.popleft()
    return dict(start_kg=round(s0, 2), oldest_sols=age, peak_kg=round(peak, 2), short=round(need, 3) if need > 1e-6 else 0.0)
def worst(c, N, daily=None):
    # surplus or deficit in the average would drift over a year, so the harvest is scaled to the menu's own average for the freshness test
    a = sum(DEM[c]) / 14; v = [sim(DEM[c], a, N, o) for o in range(N)]
    return dict(oldest_worst=max(x["oldest_sols"] for x in v), oldest_best=min(x["oldest_sols"] for x in v), start_kg_worst=max(x["start_kg"] for x in v), peak_kg_worst=max(x["peak_kg"] for x in v))
out = {"harvest_kg_per_14": {}, "R1": {}, "R4": {}}
for c in HV:
    h = HV[c] * I["crew"] * 14 / 1000; d = sum(DEM[c]); out["harvest_kg_per_14"][c] = [round(h, 2), round(d, 2)]; out["R1"][c] = round(h / d, 4); out["R4"][c] = {str(l): round(h * (1 - l) / d, 4) for l in (0.05, 0.10)}
out["R1_pass"] = all(v >= 0.99 for v in out["R1"].values()); out["R4_pass"] = {l: [c for c in HV if out["R4"][c][l] >= 0.99] for l in ("0.05", "0.1")}
out["R2"] = {}
for c, (lo, hi) in I["storage_life_d"].items():
    tab = {N: worst(c, N) for N in (7, 4, 3, 2, 1)}; ok = [N for N in tab if tab[N]["oldest_worst"] <= lo]
    out["R2"][c] = dict(low=lo, high=hi, by_interval=tab, weekly_passes_low=tab[7]["oldest_worst"] <= lo, weekly_passes_high=tab[7]["oldest_worst"] <= hi, adopt_interval=max(ok) if ok else None)
out["dry_and_root_stock_weekly_pick"] = {c: worst(c, 7) for c in HV if c not in I["storage_life_d"]}
FH = I["first_harvest_d"]; first = {r: max([FH[c] for c in HV if grams(r)[c] > 0] or [0]) for r in R}
out["R5_dishes_ready_by_day"] = {d: sum(1 for v in first.values() if v <= d) for d in (0, 28, 85, 90, 104, 118, 132)}; out["R5_no_grown_food"] = [r for r in R if first[r] == 0]
out["R5_servings_of_70_using"] = {c: sum(1 for s in PLAN for i in s if grams(i)[c] > 0) for c in HV}; out["servings_total"] = sum(len(s) for s in PLAN)
flat = [1.0] * 14; out["C1"] = sim(flat, 1.0, 1, 0); out["C1_pass"] = out["C1"]["oldest_sols"] <= 1; out["D1"] = worst("lettuce", 28); out["D1_caught"] = out["D1"]["oldest_worst"] > 7
json.dump(out, open(f"{H}/results_E515.json", "w"), indent=1); print(json.dumps(out, indent=0)[:6000])
