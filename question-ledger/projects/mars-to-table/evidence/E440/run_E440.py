"""E-440 run. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E440.json")); v = lambda k: I[k]["v"]; R = v("run_days")
cyc = v("crew_cycle"); P = cyc["stay"] + cyc["gap"]
an = v("apogee_anthesis_days"); w0, w1 = v("harvest_window_after_anthesis"); hd = v("seed_handling_days")
f0, f1 = v("full_maturity_days"); fh = v("full_hold_days"); L = v("lettuce_days"); lw = v("lettuce_window")
def plan(s):
    present = lambda d: (d + s) % P < cyc["stay"]
    if not present(0): return None
    # zone S: earliest crew-day harvest inside each window
    g, sow, events = 0, 0, []
    while True:
        opts = [d for d in range(sow + an + w0, sow + an + w1 + 1) if d <= R and present(d)]
        if not opts: break
        h = opts[0]; g += 1; events.append(("S harvest G%d seed" % g, h)); sow = h + hd
        if sow > R: break
    f = [d for d in range(f0, f1 + fh + 1) if d <= R and present(d)]
    fday = f[0] if f else None
    lh, t = [], 0
    while True:
        opts = [d for d in range(t + L - lw, t + L + lw + 1) if d <= R and present(d)]
        if opts: lh.append(opts[0]); t = opts[0]   # resow by water-start at harvest
        else:
            nxt = [d for d in range(t + 1, R + 1) if present(d + L - lw)]
            if not nxt or nxt[0] + L - lw > R: break
            t = nxt[0]  # remote water-start sowing timed so harvest lands in a stay
    return {"start_offset": s, "S_generations": g, "S_events": events, "F_harvest_day": fday, "lettuce_harvest_days": lh}
plans = [p for p in (plan(s) for s in range(P)) if p]
score = lambda p: (p["S_generations"], p["F_harvest_day"] is not None, len(p["lettuce_harvest_days"]))
best = max(plans, key=score)
part1 = {"best": best, "all_offsets_scores": {p["start_offset"]: score(p) for p in plans},
         "R2_vs_E439": {"S_generations_lost": 2 - best["S_generations"], "F_lost": best["F_harvest_day"] is None, "lettuce_lost": 4 - len(best["lettuce_harvest_days"])}}
# Part 2 classifier
LIM = {"co2_ppm": (400, 1500, 300, 3000), "o2_pct": (19.5, 23.5, 18, 25), "t_c": (18, 28, 15, 32), "leak_pct_d": (0, 10, 0, 12),
       "pump_lpm": (0.5, 5, 0.2, 8), "ppfd": (300, 1000, 100, 1200)}
def classify(tel):
    if tel["data_age_h"] > 24 or tel.get("blackout"): return "UNKNOWN"
    st = "GREEN"
    for k, (g0, g1, r0, r1) in LIM.items():
        series = tel[k]; x = series[-1]
        if x < r0 or x > r1: return "RED"
        if not (g0 <= x <= g1) or (len(set(series)) == 1 and k != "leak_pct_d"): st = "AMBER"
    return st
base = {"co2_ppm": [800, 820, 790, 810], "o2_pct": [21.0, 21.1, 21.0, 21.2], "t_c": [22, 22.4, 21.8, 22.1], "leak_pct_d": [3, 3, 3, 3],
        "pump_lpm": [2.0, 2.1, 1.9, 2.0], "ppfd": [600, 600, 610, 590], "data_age_h": 2}
def mod(**k):
    t = json.loads(json.dumps(base)); t.update(k); return t
scen = {"healthy": (base, "GREEN"), "leak_15": (mod(leak_pct_d=[3, 8, 12, 15]), "RED"), "pump_stop": (mod(pump_lpm=[2.0, 1.0, 0.1, 0.0]), "RED"),
        "lights_failed": (mod(ppfd=[600, 600, 0, 0]), "RED"), "stuck_co2": (mod(co2_ppm=[800, 800, 800, 800]), "AMBER"),
        "decoy_stale_healthy": (mod(data_age_h=120), "UNKNOWN")}
part2 = {k: {"got": classify(t), "expected": e, "ok": classify(t) == e} for k, (t, e) in scen.items()}
reserve = {n: round(n * v("collapse_reserve_kg_per_person")) for n in (4, 15)}
res = {"part1": part1, "part2_scenarios": part2, "part2_pass": all(x["ok"] for x in part2.values()), "collapse_reserve_kg": reserve,
       "classifier_limits": LIM}
json.dump(res, open("results_E440.json", "w"), indent=1); print(json.dumps({k: res[k] for k in ("part2_pass", "collapse_reserve_kg")}), json.dumps(part1["best"]), json.dumps(part1["R2_vs_E439"]), json.dumps(part2))
