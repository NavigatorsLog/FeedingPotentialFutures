"""E-229: OI-306 remainder on the Moon. Crop loss combined with a late flight, failure later in the gap, and Earth stock
margin per shift, on the E-220 grown-food model (copied unchanged) with E-228's late-flight Earth-half draw.
Usage: python3 e229_sim.py results_E229.json"""
import json, sys
R = "/home/claude/m2t_research"; sys.path.insert(0, f"{R}/E043"); import sr28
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
gs = x["share_of_base"]; KG_PER_KCAL = E0["earth_food_kg_per_person_day"] * gs / G
CREW, RES, GAP = E0["crew"], E2["reserve_kg"], E2["gap_d"]
EARTH_HALF = CREW * E0["earth_food_kg_per_person_day"] * (1 - gs)
T = json.load(open(f"{R}/E216/results_E216.json"))["P10"]["moon"]
def run(f_light, lost=(), clean=7, delay=0, gap=GAP, margin=0, earth_draw=True, horizon=3000):
    """Failure (light f_light, crops in `lost` killed) on day 0; next flight due on day `gap`, arrives on gap+delay.
    The shift's Earth stock lasts gap+margin days; after that the Earth half comes from the reserve.
    Grown-food lines are E-220's run(), unchanged. Returns (run-out day or None, reserve on arrival, reserve used by day gap)."""
    res = RES; end = gap + delay; used_at_gap = None
    for t in range(horizon):
        if t == int(gap): used_at_gap = round(RES - res, 1)
        if t >= end: return None, round(res, 1), used_at_gap
        g = 0.0
        for c, kc in K.items():
            if c in lost or (c == "mushroom" and "wheat_whole" in lost):
                if t < clean + L(c) + (L("wheat_whole") if c == "mushroom" and c not in lost else 0): continue
            after = max(0.0, min(L(c), t)) if c not in lost else L(c)
            g += kc * (1.0 - (1.0 - f_light) * after / L(c))
        res -= CREW * max(0.0, G - g) * KG_PER_KCAL
        if earth_draw and t >= gap + margin: res -= EARTH_HALF
        if res < 0: return t, 0.0, used_at_gap
    return None, round(res, 1), used_at_gap
def max_delay(f, cap=1000, **kw):
    if run(f, delay=0, **kw)[0] is not None: return -1          # short even with an on-time flight
    d = 0
    while d < cap and run(f, delay=d + 1, **kw)[0] is None: d += 1
    return d
J = json.load(open("inputs_E229.json")); names = J["state_names"]
paused = [t["light"] for t in T["paused"]]; robots = [t["light"] for t in T["avg_high"]]
WHEAT = ("wheat_whole", "wheat_milled"); POTATO = ("white_potato",)
out = {"earth_half_kg_per_day": EARTH_HALF}
e228 = json.load(open("e228_results_frozen.json"))["R1_max_tolerated_delay_days"]
c1 = {names[i]: max_delay(f) for i, f in enumerate(paused)}
out["C1_reproduce_E228_R1"] = {"ours": c1, "E228": e228, "pass": all(c1[k] == e228[k] for k in e228 if e228[k] >= 0 and c1[k] >= 0)}
e220 = json.load(open("e220_results_frozen.json"))
_, _, u = run(1.0, lost=WHEAT, earth_draw=False, delay=10**5)
_, left4, _ = run(paused[1], lost=WHEAT, earth_draw=False, delay=0)
out["C2_reproduce_E220"] = {"wheat_used_over_gap": u, "E220": e220["R3_single_crop_loss"]["wheat_whole"]["reserve_used_kg_over_gap"], "R4_left": left4, "E220_R4": e220["R4_worst_crop_plus_one_out"]["reserve_left_at_gap_kg"]}
out["C2_reproduce_E220"]["pass"] = abs(u - out["C2_reproduce_E220"]["E220"]) <= 1 and abs(left4 - out["C2_reproduce_E220"]["E220_R4"]) <= 1
a = int((RES - u) / EARTH_HALF); m = max_delay(1.0, lost=WHEAT)
out["C3_full_power_wheat_analytic"] = {"analytic": a, "ours": m, "pass": abs(a - m) <= 1}
dz = max_delay(robots[1], lost=("not_a_crop",)); d0 = max_delay(robots[1])
out["DECOY_unknown_crop_equals_no_loss"] = {"decoy": dz, "no_loss": d0, "pass": dz == d0}
out["R1_wheat_loss_plus_late_flight_robots_on"] = {names[i]: max_delay(f, lost=WHEAT) for i, f in enumerate(robots)}
out["R2_potato_loss_plus_late_flight_robots_on"] = {names[i]: max_delay(f, lost=POTATO) for i, f in enumerate(robots)}
out["R3_failure_later_in_gap_robots_on"] = {str(tf): {names[i]: max_delay(f, gap=GAP - tf) for i, f in enumerate(robots)} for tf in J["failure_days"]}
out["R4_earth_stock_margin_robots_on"] = {str(mg): {names[i]: max_delay(f, margin=mg) for i, f in enumerate(robots)} for mg in J["margins"]}
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
