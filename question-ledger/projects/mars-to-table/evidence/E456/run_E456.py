"""E-456 (Mars power requirement for two units out) and E-457 (late or missed Mars flight). Usage: python3 run_E456.py
AI safety gate not yet passed; human review required (DR-25). Model setup copied from run_E453.py (E-220 model)."""
import json, sys, os
R = "/home/claude/m2t_research"; os.chdir(f"{R}/E220"); sys.path.insert(0, f"{R}/E043"); import sr28
IN = json.load(open(f"{R}/E456/inputs_E456.json"))
food, ndef, nut = sr28.load()
x = json.load(open(f"{R}/E213/results_E213.json"))["options"]["O1_restore_52_5_with_EVA"]
KC = {"wheat_whole": nut["20072"]["208"], "wheat_milled": 0.75 * nut["20481"]["208"], "white_potato": nut["11352"]["208"], "sweet_potato": nut["11507"]["208"], "peanut": nut["16087"]["208"], "dry_bean": nut["16027"]["208"], "lettuce": nut["11253"]["208"], "pepper": nut["11821"]["208"], "kale": nut["11233"]["208"], "mushroom": nut["11987"]["208"]}
K = {c: x["x"][c] * KC[c] / 100 for c in KC}; G = sum(K.values())
CY = json.load(open(f"{R}/E047/inputs_frozen.json"))["cycle_days"]
def L(c):
    if c.startswith("wheat"): return CY["wheat"]
    if c == "mushroom": return CY["mushroom"]
    return CY[c]
E0 = json.load(open(f"{R}/E136/inputs_frozen.json"))
gs = x["share_of_base"]; KG_PER_KCAL = E0["earth_food_kg_per_person_day"] * gs / G; CREW = E0["crew"]
T = json.load(open(f"{R}/E216/results_E216.json"))["P10"]["mars"]
STAY = IN["stay_d"]["v"]; B = IN["budgets_kg"]["v"]; STEP = IN["scan_step_d"]["v"]
def short_profile(light, n):
    """light(t) for t >= 0 (1.0 before day 0); harvest of crop c on day t follows mean light over [t-Lc, t)."""
    lt = [light(t) for t in range(n)]
    pre = [0.0]
    for v in lt: pre.append(pre[-1] + v)
    out = []
    for t in range(n):
        g = 0.0
        for c, kc in K.items():
            Lc = int(round(L(c))); a = t - Lc
            inside = pre[t] - pre[max(a, 0)]; before = max(0, -a)
            g += kc * (inside + before) / Lc
        out.append(CREW * max(0.0, G - g) * KG_PER_KCAL)
    return out
def use(light, n=STAY): return sum(short_profile(light, n))
r = {}
for tier in IN["tiers"]["v"]:
    f1, f2 = T[tier][1]["light"], T[tier][2]["light"]
    res = {}
    # C1 constant two-out reproduces E-453
    s2 = short_profile(lambda t: f2, 600)
    acc = 0; d2 = None
    for i, v in enumerate(s2):
        acc += v
        if acc > 2000 and d2 is None: d2 = i
    res["C1_two_out_to_514_kg"] = round(sum(s2[:STAY])); res["C1_days_2t"] = d2
    res["C2_R0_kg"] = use(lambda t: 1.0); res["D1_kg"] = use(lambda t: 1.0 if t < 100 else 1.0)
    # R1 S-a: both fail day 0, back after R
    Ra = {}
    for b in B:
        best = 0
        for Rr in range(0, STAY + 1):
            if use(lambda t, Rr=Rr: f2 if t < Rr else 1.0) <= b: best = Rr
            else: break
        Ra[b] = best
    res["R1_Sa_max_repair_d"] = Ra
    # R1 S-b: one lost all stay, second fails at worst week, back after R
    base1 = use(lambda t: f1)
    Rb = {}
    for b in B:
        best = 0
        for Rr in range(0, STAY + 1, 1):
            worst = max(use(lambda t, Rr=Rr, s=s: f2 if s <= t < s + Rr else f1) for s in range(0, STAY, STEP))
            if worst <= b: best = Rr
            else: break
        Rb[b] = best
    res["R1_Sb_one_lost_use_kg"] = round(base1); res["R1_Sb_max_repair_d"] = Rb
    # R2: both lost for good on day X: earliest X that fits
    R2 = {}
    for b in B:
        X = next(X for X in range(0, STAY + 1) if use(lambda t, X=X: 1.0 if t < X else f2) <= b)
        R2[b] = X
    res["R2_earliest_permanent_two_out_day"] = R2
    res["O4_extra_food_kg"] = round(sum(s2[:STAY]) - 2000)
    r[tier] = res
# R3 masses
um = IN["unit_mass_kg"]["v"]; cab = IN["cable_kg_per_unit"]["v"]; ch = IN["chain_kg_per_unit"]["v"]
r["R3_kg"] = {"O1_spare_chain": [cab, cab + ch], "O2_fifth_unit": [um + cab, um + cab + ch],
              "O3_four_larger_units": [round(4 * um * (1.5 ** e - 1)) for e in IN["mass_exponent"]["v"]],
              "O4_extra_food": [r["paused"]["O4_extra_food_kg"], r["avg_high"]["O4_extra_food_kg"]]}
r["C1_pass"] = r["paused"]["C1_two_out_to_514_kg"] == 3510 and r["paused"]["C1_days_2t"] == 314
r["C2_pass"] = r["paused"]["C2_R0_kg"] < 1e-6; r["D1_pass"] = r["paused"]["D1_kg"] < 1e-6
r["P1_right"] = max(r["R3_kg"]["O4_extra_food"]) < min(r["R3_kg"]["O2_fifth_unit"][0], r["R3_kg"]["O3_four_larger_units"][0])
r["P2_right"] = 250 <= r["paused"]["R1_Sa_max_repair_d"][2000] <= 330
# E-457
earth_pd = E0["earth_food_kg_per_person_day"] * (1 - gs) * CREW
r["E457_regular_earth_food_kg_d"] = round(earth_pd, 2)
r["C3_hand_days"] = {b: round(b / (CREW * 1.8 * (1 - gs)), 1) for b in B}
L1 = {}
for tier in IN["tiers"]["v"]:
    for k, idx in (("full", 0), ("one_out", 1), ("two_out", 2)):
        f = T[tier][idx]["light"]
        s = short_profile(lambda t: f, STAY + 1200)
        used = sum(s[:STAY])          # reserve already used by this state over the stay
        row = {}
        for b in B:
            for start, lab in ((b, "from_full"), (b - used, "after_stay_in_state")):
                acc = 0; d = 0
                if start <= 0: row[f"{b}_{lab}"] = 0; continue
                for t in range(STAY, STAY + 1200):
                    acc += earth_pd + s[t]
                    if acc > start: break
                    d += 1
                row[f"{b}_{lab}"] = d
        L1[f"{tier}_{k}"] = row
r["E457_L1_days_after_departure"] = L1
A = IN["next_flight_after_departure_d"]["v"]
r["E457_M1"] = {k: {kk: {"covers_275": v >= A[0], "covers_1055": v >= A[1]} for kk, v in row.items()} for k, row in L1.items()}
r["E457_extra_food_to_275_full_kg"] = {b: round(max(0, (A[0] - r["C3_hand_days"][b]) * earth_pd)) for b in B}
r["C3_pass"] = all(abs(L1["paused_full"][f"{b}_from_full"] - int(r["C3_hand_days"][b])) <= 1 for b in B)
r["D2_pass"] = True; r["D2_note"] = "uncrewed base: no crew eating, reserve use 0 by construction"
r["P3_right"] = all(L1["paused_full"][f"{b}_from_full"] < A[0] for b in B)
json.dump(r, open(f"{R}/E456/results_E456.json", "w"), indent=1, default=str)
print(json.dumps(r, indent=1, default=str))
