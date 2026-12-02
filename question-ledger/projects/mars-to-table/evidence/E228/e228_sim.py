"""E-228: late or failed resupply flights on the Moon, day by day (OI-306), on the frozen E-220 model.
Usage: python3 e228_sim.py results_E228.json
The grown-food model (cohort harvest lag, light tiers, reserve, crew, Earth-food basis) is copied unchanged from
evidence/E220/e220_sim.py; the only addition is the Earth-half draw while a crew and food flight is late."""
import json, sys
R = "/home/claude/m2t_research"; sys.path.insert(0, f"{R}/E043"); import sr28
I = json.load(open("e220_inputs_frozen.json")); J = json.load(open("inputs_E228.json"))
food, ndef, nut = sr28.load()
x = json.load(open(f"{R}/E213/results_E213.json"))["options"]["O1_restore_52_5_with_EVA"]
KC = {"wheat_whole": nut["20072"]["208"], "wheat_milled": 0.75 * nut["20481"]["208"], "white_potato": nut["11352"]["208"], "sweet_potato": nut["11507"]["208"], "peanut": nut["16087"]["208"], "dry_bean": nut["16027"]["208"], "lettuce": nut["11253"]["208"], "pepper": nut["11821"]["208"], "kale": nut["11233"]["208"], "mushroom": nut["11987"]["208"]}
K = {c: x["x"][c] * KC[c] / 100 for c in KC}; G = sum(K.values())
CY = json.load(open(f"{R}/E047/inputs_frozen.json"))["cycle_days"]
def L(c):
    if c.startswith("wheat"): return CY["wheat"]
    return CY[c]
E0 = json.load(open(f"{R}/E136/inputs_frozen.json")); E2 = json.load(open(f"{R}/E200/inputs_frozen.json"))
gs = x["share_of_base"]; KG_PER_KCAL = E0["earth_food_kg_per_person_day"] * gs / G
CREW, RES, GAP = E0["crew"], E2["reserve_kg"], E2["gap_d"]
EARTH_HALF = CREW * E0["earth_food_kg_per_person_day"] * (1 - gs)      # kg/d drawn from the reserve while the flight is late
T = json.load(open(f"{R}/E216/results_E216.json"))["P10"]
def run(f_light, delay=0, earth_draw=True, horizon=2000):
    """Failure (crop light f_light) on day 0 of the gap. The flight due on day GAP arrives on day GAP+delay.
    Returns the day the reserve runs out (None if it lasts until the flight arrives) and the reserve left on arrival."""
    res = RES; end = GAP + delay
    for t in range(horizon):
        if t >= end: return None, round(res, 1)
        g = 0.0
        for c, kc in K.items():
            Lc = L(c); after = max(0.0, min(Lc, t)); m = 1.0 - (1.0 - f_light) * after / Lc
            g += kc * m
        res -= CREW * max(0.0, G - g) * KG_PER_KCAL
        if earth_draw and t >= GAP: res -= EARTH_HALF
        if res < 0: return t, 0.0
    return None, round(res, 1)
def max_delay(f, **kw):
    d = 0
    while d < 2000 and run(f, delay=d + 1, **kw)[0] is None: d += 1
    return d
tiers = [t["light"] for t in T["moon"]["paused"]]
names = J["state_names"]
out = {"G_kcal": G, "earth_half_kg_per_day": EARTH_HALF}
# controls
e220 = json.load(open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E220/results_E220.json"))["dynamic_days"]["moon"]["paused"]
c1 = [run(f, delay=10**6, earth_draw=False)[0] for f in tiers[1:]]
out["C1_reproduce_E220"] = {"ours": c1, "E220": e220, "pass": c1 == e220}
a = int(RES / EARTH_HALF); m = max_delay(1.0)
out["C2_full_power_analytic"] = {"analytic_days": a, "ours": m, "pass": abs(a - m) <= 1}
out["DECOY_no_earth_draw_full_power"] = {"max_delay": max_delay(1.0, earth_draw=False), "pass": max_delay(1.0, earth_draw=False) >= 1999}
# results
R1 = {names[i]: max_delay(f) for i, f in enumerate(tiers)}
out["R1_max_tolerated_delay_days"] = R1
R2 = {}
for i, f in enumerate(tiers):
    R2[names[i]] = {str(D): (lambda r: {"runs_out_day": r[0], "reserve_left_on_arrival_kg": r[1]})(run(f, delay=D)) for D in J["delays"]}
out["R2_cases"] = R2
lead = I["extra_flight_lead_days"]
R3 = {}
for i, f in enumerate(tiers):
    r0 = run(f, delay=10**6)[0]
    R3[names[i]] = {"runs_out_day_if_no_flight": r0, "latest_call_day_for_72d_lead": None if r0 is None else r0 - lead}
out["R3_call_by"] = R3
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "R2_cases"}, indent=1))
