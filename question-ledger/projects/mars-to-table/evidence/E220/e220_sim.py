"""E-220: day-by-day food reserve with harvest lag (OI-265). Usage: python3 e220_sim.py results_E220.json"""
import json, sys
R = "/home/claude/m2t_research"; sys.path.insert(0, f"{R}/E043"); import sr28
I = json.load(open("inputs_frozen.json"))
food, ndef, nut = sr28.load()
x = json.load(open(f"{R}/E213/results_E213.json"))["options"]["O1_restore_52_5_with_EVA"]
KC = {"wheat_whole": nut["20072"]["208"], "wheat_milled": 0.75 * nut["20481"]["208"], "white_potato": nut["11352"]["208"], "sweet_potato": nut["11507"]["208"], "peanut": nut["16087"]["208"], "dry_bean": nut["16027"]["208"], "lettuce": nut["11253"]["208"], "pepper": nut["11821"]["208"], "kale": nut["11233"]["208"], "mushroom": nut["11987"]["208"]}
K = {c: x["x"][c] * KC[c] / 100 for c in KC}; G = sum(K.values())
CY = json.load(open(f"{R}/E047/inputs_frozen.json"))["cycle_days"]
def L(c, s=1.0):
    if c.startswith("wheat"): return CY["wheat"] * s
    if c == "mushroom": return CY["mushroom"] * s
    return CY[c] * s
E0 = json.load(open(f"{R}/E136/inputs_frozen.json")); E2 = json.load(open(f"{R}/E200/inputs_frozen.json"))
gs = x["share_of_base"]; KG_PER_KCAL = E0["earth_food_kg_per_person_day"] * gs / G   # E-216 basis, per grown kcal
CREW, RES, GAP, MARG = E0["crew"], E2["reserve_kg"], E2["gap_d"], E2["margin_d"]
T = json.load(open(f"{R}/E216/results_E216.json"))["P10"]
def run(f_light, lag=True, scale=1.0, lost=(), clean=7, loss=0.0, horizon=2000):
    """f_light: crop light after the failure on day 0 (before: 1.0). lost: crops killed on day 0."""
    res, day, trace = RES, None, []
    for t in range(horizon):
        g = 0.0
        for c, kc in K.items():
            if c in lost or (c == "mushroom" and "wheat_whole" in lost):
                if t < clean + L(c, scale) + (L("wheat_whole", scale) if c == "mushroom" and c not in lost else 0): continue
                start = clean
            else: start = 0
            Lc = L(c, scale)
            if not lag: m = f_light
            else:
                w0 = t - Lc; under = max(0.0, min(Lc, t - max(w0, start - (0 if c not in lost else 0))))
                # fraction of the cohort window spent after the failure (day 0) at light f_light
                after = max(0.0, min(Lc, t)) if c not in lost else Lc
                m = 1.0 - (1.0 - f_light) * after / Lc
            g += kc * m
        g *= (1 - loss)
        short = CREW * max(0.0, (G - g)) * KG_PER_KCAL if not loss else CREW * max(0.0, G - g) * KG_PER_KCAL
        res -= short; trace.append(round(res, 1))
        if res < 0 and day is None: day = t; break
    return day, trace
out = {"G_kcal": G, "kg_per_grown_kcal_crew_day": CREW * KG_PER_KCAL}
out["C3_pass"] = abs(G / x["grown_kcal_pp_d"] - 1) < 0.005
tiers = {b: {k: [t["light"] for t in T[b][k]] for k in ("paused", "avg_high")} for b in ("moon", "mars")}
static = {b: [run(f, lag=False)[0] for f in tiers[b]["paused"][1:]] for b in ("moon", "mars")}
out["C1_static_days_moon"] = static["moon"]; out["E216_days_moon"] = [t["days"] for t in T["moon"]["paused"][1:]]
out["C1_pass"] = all(d is not None and abs(d - e) <= 1 for d, e in zip(static["moon"], out["E216_days_moon"]))
out["C2_pass"] = run(1.0)[0] is None
dyn = {b: {k: [run(f)[0] for f in tiers[b][k][1:]] for k in ("paused", "avg_high")} for b in ("moon", "mars")}
out["dynamic_days"] = dyn; out["static_days"] = static
one_left = dyn["moon"]["paused"][2]
out["D1_pass"] = (run(tiers["moon"]["paused"][3], scale=2.0)[0] or 10**6) > one_left
def verdict(d): return "covered with margin" if d is None or d >= GAP + MARG else ("gap only" if d >= GAP else ("extra flight needed" + (" (lasts past its 72-day lead)" if d >= I["extra_flight_lead_days"] else " (runs out before its 72-day lead)")))
out["R1_one_left"] = {"days": one_left, "verdict": verdict(one_left)}
out["R2"] = {"two_out": {"days": dyn["moon"]["paused"][1], "verdict": verdict(dyn["moon"]["paused"][1])}, "none_left": {"days": dyn["moon"]["paused"][3], "verdict": verdict(dyn["moon"]["paused"][3])}}
crops = ["wheat_whole", "white_potato", "sweet_potato", "peanut", "dry_bean", "lettuce", "pepper", "kale", "mushroom"]
R3 = {}
for c in crops:
    lost = ("wheat_whole", "wheat_milled") if c == "wheat_whole" else (c,)
    d, tr = run(1.0, lost=lost, horizon=int(GAP + MARG) + 1)
    R3[c] = {"runs_out_day": d, "reserve_used_kg_over_gap": round(RES - tr[int(GAP)] if d is None else RES, 0)}
worst = max(R3, key=lambda c: R3[c]["reserve_used_kg_over_gap"])
out["R3_single_crop_loss"] = R3; out["R3_worst"] = worst
lw = ("wheat_whole", "wheat_milled") if worst == "wheat_whole" else (worst,)
d4, tr4 = run(tiers["moon"]["paused"][1], lost=lw, horizon=int(GAP + MARG) + 1)
out["R4_worst_crop_plus_one_out"] = {"runs_out_day": d4, "reserve_left_at_gap_kg": None if d4 is not None else tr4[int(GAP)], "verdict": verdict(d4)}
out["R5_processing_loss_5pct_one_left"] = run(tiers["moon"]["paused"][3], loss=I["processing_loss_sensitivity"])[0]
out["R5_processing_loss_5pct_full_power_runs_out_day"] = run(1.0, loss=I["processing_loss_sensitivity"])[0]
out["R5_robots_on_one_left"] = dyn["moon"]["avg_high"][2]
out["P1_added_days"] = one_left - static["moon"][2]
json.dump(out, open(sys.argv[1], "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k not in ("R3_single_crop_loss",)}, indent=0)); print(json.dumps(R3))
