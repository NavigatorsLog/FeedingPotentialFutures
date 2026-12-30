"""E-534 stage 1: the frozen forecast, the rule of thumb and full rooms on set A in three worlds. python3 run_E534.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, statistics as Q
from multiprocessing import Pool
import sim_E534 as S
v = S.v; T = json.load(open('/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E407/inputs_E407.json'))
ms = lambda x: (lambda a, b: int(a) + int(b) / 60)(*(x[1] if isinstance(x, list) else x).split(":")); hms = lambda x: (lambda h, m, s: int(h) + int(m) / 60 + int(s) / 3600)(*x.split(":"))
def tray_min(crop, what):
    mp = T["proxy_map"][crop]; ev = mp.get("events", {}); tt = T["eden_task_minsec"]
    return sum(ms(tt[mp[k]][k]) * (ev.get(k, [1, 1, 1])[1] if k in ("harvest", "prune") else 1) for k in what if k in mp and k in tt[mp[k]])
SOW = {c: tray_min(c, ("sow", "transfer")) for c in S.CUR}; HAR = {c: tray_min(c, ("prune", "harvest", "inedible")) for c in S.CUR}
def upkeep(area, rooms):
    e = T["eden_maintenance_hms"]; r = area / e["area_m2"]; f = dict(zero=0, rooms=rooms, area=r, geomean=math.sqrt(rooms * r)); w = e["season_d"] / 7
    return sum(hms(e[k]) / w * f[T["maint_scaling"][k][1]] for k in ("daily_check", "illumination", "atmosphere", "nutrient_delivery", "water", "cleaning"))
def hours(r):
    c = v("crew_time"); out = []
    for t, n, s, cap, area, last in r["wk"]:
        if not n: continue
        k = t // 7; h = upkeep(area, int(last[1]) if last else 0); kg = 0.
        for crop, a in r["ev"]["sow"].get(k, []): h += a * c["trays_per_m2"] * SOW[crop] / 60
        for crop, a, g in r["ev"]["harvest"].get(k, []): h += a * c["trays_per_m2"] * HAR[crop] / 60; kg += a * T["plan"][crop]["g_m2_d"] * S.CUR[crop][0].__len__() * g / 1000
        pr = kg * c["processing_h_per_kg"]; out.append((n, h, c["nominal_h"] - c["cook_nominal_h_15"] * n / 15 - pr, c["conservative_h"] - c["cook_conservative_h_15"] * n / 15 - pr))
    return out
ONLY = {"growth": ("wheat", "other"), "breath": ("breath",), "outside work": ("eva",), "burning": ("lag", "burned", "stops")}
def one(a):
    (i, site, L, W), jobs = a; o = []
    for name, rule, kind, opt in jobs:
        if kind in ("W0", "W1"): w = S.world(None, kind, 0)
        elif kind == "W2": w = W
        else: b = S.world(None, "W1", 0); w = dict(W, **{k: b[k] for ks in ONLY.values() for k in ks if k not in ONLY[kind]})
        r = S.run(rule, L, w, opt); h = hours(r); d = dict(cal=i, site=site, job=name, ok=S.ok(r), hours=dict(over_nominal=round(sum(x[1] > x[2] for x in h) / len(h), 3), over_conservative=round(sum(x[1] > x[3] for x in h) / len(h), 3), median=round(Q.median(x[1] for x in h), 1), busiest=round(max(x[1] for x in h), 1), small=round(sum(x[1] > x[2] for x in h if x[0] <= 6) / max(1, sum(x[0] <= 6 for x in h)), 3), small_cons=round(sum(x[1] > x[3] for x in h if x[0] <= 6) / max(1, sum(x[0] <= 6 for x in h)), 3), small_weeks=sum(x[0] <= 6 for x in h), small_med=round(Q.median([x[1] for x in h if x[0] <= 6] or [0]), 1)))
        d.update({k: r[k] for k in ("brought_kg", "lowest_kg", "food_share", "lost_share", "sown_m2", "let_out_kg", "dimmed_share", "person_days", "days")}); d["books"] = abs(r["books"]); d["world"] = {k: (round(x, 3) if isinstance(x, float) else x) for k, x in w.items() if k != "stops"}; o.append(d)
    return o
def table(rows):
    out = {}
    for j in dict.fromkeys(r["job"] for r in rows):
        R = [r for r in rows if r["job"] == j]; n = len(R); x = sum(r["ok"] for r in R); b = sorted(r["brought_kg"] for r in R)
        out[j] = dict(n=n, passed=x, share=round(x / n, 3), lower=round(S.lower(x, n), 3), PASS=S.lower(x, n) >= v("pass_rule")["lower_bound"], moon=round(sum(r["ok"] for r in R if r["site"] == "Moon") / max(1, sum(r["site"] == "Moon" for r in R)), 3), mars=round(sum(r["ok"] for r in R if r["site"] == "Mars") / max(1, sum(r["site"] == "Mars" for r in R)), 3), brought_median=Q.median(b), brought_p90=b[int(.9 * n)], brought_max=b[-1], too_much_CO2=sum(r["brought_kg"] > 100 for r in R), too_much_lost=sum(r["lost_share"] > .05 for r in R), food_median=round(Q.median(r["food_share"] for r in R), 3), food_p10=sorted(r["food_share"] for r in R)[int(.1 * n)], over_nominal_median=Q.median(r["hours"]["over_nominal"] for r in R), over_conservative_median=Q.median(r["hours"]["over_conservative"] for r in R), small_over_nominal=Q.median([r["hours"]["small"] for r in R if r["hours"]["small_weeks"]] or [0]), small_over_conservative=Q.median([r["hours"]["small_cons"] for r in R if r["hours"]["small_weeks"]] or [0]), small_hours_week=Q.median([r["hours"]["small_med"] for r in R if r["hours"]["small_weeks"]] or [0]), hours_week=Q.median(r["hours"]["median"] for r in R), books_worst=max(r["books"] for r in R), dimmed_median=Q.median(r["dimmed_share"] for r in R))
    return out
def go(name, jobs):
    with Pool(2) as p: return [d for o in p.imap(one, [(c, jobs) for c in S.the_set(name)], chunksize=4) for d in o]
if __name__ == "__main__":
    J = [(f"{r} {w}", r, w, None) for r in ("forecast", "thumb") for w in ("W0", "W1", "W2")] + [("full W2", "full", "W2", None)] + [(f"forecast, only {k}", "forecast", k, None) for k in ONLY]
    rows = go("A", J); t = table(rows); json.dump(dict(table=t, rows=rows), open("results_E534_A.json", "w"), indent=0)
    for k, x in t.items(): print(k, {a: x[a] for a in ("passed", "share", "lower", "PASS", "moon", "mars", "brought_median", "brought_p90", "brought_max", "too_much_CO2", "too_much_lost", "food_median", "food_p10", "small_hours_week", "small_over_nominal", "small_over_conservative", "over_nominal_median", "books_worst")})
