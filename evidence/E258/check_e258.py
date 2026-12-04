"""E-258 independent check, adapted from E-047's check (P10 grams; S2 lead from E-258). Independent check of E-047 (does not import e047_run.py or sr28.py): day-by-day cohort simulation. Each crop is planted in weekly cohorts of one seventh... (each cohort yields one week of steady output when harvested L days after planting); planting stops when a cohort could not be harvested by day D. Energy per crop from the SQLite SR28 build."""
import json, sqlite3, math
I = json.load(open("inputs_frozen.json")); R = json.load(open("results_E258.json")); x = json.load(open("../E213/results_E213.json"))["options"]["O1_restore_52_5_with_EVA"]["x"]
db = sqlite3.connect("file:/home/claude/alyssaq/usda-sqlite/usda.sql3?mode=ro", uri=True)
kc = lambda ndb: db.execute("select amount from nutrition where food_id=? and nutrient_id=208", (ndb,)).fetchone()[0] / 100
KC = dict(wheat_whole=kc(20072), wheat_milled=0.75 * kc(20481), white_potato=kc(11352), sweet_potato=kc(11507), peanut=kc(16087), dry_bean=kc(16027), lettuce=kc(11253), pepper=kc(11821), kale=kc(11233), mushroom=kc(11987))
CY = I["cycle_days"]; D = I["mission_days"]; Dd = int(round(D))
Lc = {c: (CY["wheat"] if c.startswith("wheat") else CY["wheat"] + CY["mushroom"] if c == "mushroom" else CY[c]) for c in KC}
demand = 3020 + 2 * 800 / 14
def sim(lead):
    eaten = 0.0; daily = [0.0] * Dd
    for c, Lx in Lc.items():
        weekly = 7 * x[c] * KC[c]  # kcal per person from one cohort (one week of steady output)
        p = -lead
        while p + Lx < D:
            h = p + Lx  # harvest day of this cohort; its week of food is eaten over days h .. h+7 within the stay
            for d in range(7):
                t = int(math.floor(h)) + d
                if 0 <= t < Dd: daily[t] += weekly / 7
            p += 7
    return sum(daily) / (Dd * demand), daily
s0, d0 = sim(0); s1, _ = sim(132); s2, _ = sim(R["P10"]["S2_lead"])
over = sum(1 for v in d0 if 1 - v / demand > 0.5)
issues = []
if abs(s0 - R["P10"]["S0"]) > 0.01: issues.append(("S0", s0))
if abs(s1 - R["P10"]["S1"]) > 0.01: issues.append(("S1", s1))
if abs(s2 - 0.5) > 0.01: issues.append(("S2", s2))
if abs(over - R["P10"]["S0_days_earth_over_half"]) > 7: issues.append(("days over half", over))
out = dict(sim_S0=s0, sim_S1=s1, sim_S2=s2, sim_days_over_half=over, issues=issues, PASS=not issues)
json.dump(out, open("check_E258.json", "w"), indent=1); print(out)
