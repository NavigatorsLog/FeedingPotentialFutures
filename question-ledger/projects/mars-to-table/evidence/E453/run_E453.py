"""E-453 (OI-281 Mars reserve basis) and E-454 (fermentation safety, alcohol, cabin air). Usage: python3 run_E453.py
AI safety gate not yet passed; human review required (DR-25). The E-220 model is copied unchanged; only a reserve argument and per-day need are added."""
import json, sys, os
R = "/home/claude/m2t_research"; os.chdir(f"{R}/E220"); sys.path.insert(0, f"{R}/E043"); import sr28
I = json.load(open("inputs_frozen.json")); IN = json.load(open(f"{R}/E453/inputs_E453.json"))
food, ndef, nut = sr28.load()
x = json.load(open(f"{R}/E213/results_E213.json"))["options"]["O1_restore_52_5_with_EVA"]
KC = {"wheat_whole": nut["20072"]["208"], "wheat_milled": 0.75 * nut["20481"]["208"], "white_potato": nut["11352"]["208"], "sweet_potato": nut["11507"]["208"], "peanut": nut["16087"]["208"], "dry_bean": nut["16027"]["208"], "lettuce": nut["11253"]["208"], "pepper": nut["11821"]["208"], "kale": nut["11233"]["208"], "mushroom": nut["11987"]["208"]}
K = {c: x["x"][c] * KC[c] / 100 for c in KC}; G = sum(K.values())
CY = json.load(open(f"{R}/E047/inputs_frozen.json"))["cycle_days"]
def L(c, s=1.0):
    if c.startswith("wheat"): return CY["wheat"] * s
    if c == "mushroom": return CY["mushroom"] * s
    return CY[c] * s
E0 = json.load(open(f"{R}/E136/inputs_frozen.json"))
gs = x["share_of_base"]; KG_PER_KCAL = E0["earth_food_kg_per_person_day"] * gs / G
CREW = E0["crew"]
T = json.load(open(f"{R}/E216/results_E216.json"))["P10"]
def shortfall(f_light, lag=True, lost=(), clean=7, horizon=600):
    """Daily Earth-food shortfall (kg) after a failure on day 0; same arithmetic as E-220 run()."""
    out = []
    for t in range(horizon):
        g = 0.0
        for c, kc in K.items():
            if c in lost or (c == "mushroom" and "wheat_whole" in lost):
                if t < clean + L(c) + (L("wheat_whole") if c == "mushroom" and c not in lost else 0): continue
            Lc = L(c)
            if not lag: m = f_light
            else:
                after = max(0.0, min(Lc, t)) if c not in lost else Lc
                m = 1.0 - (1.0 - f_light) * after / Lc
            g += kc * m
        out.append(CREW * max(0.0, G - g) * KG_PER_KCAL)
    return out
def need(s, start, end): return sum(s[start:end])          # reserve to cover days [start, end)
def lasts(s, res):
    acc = 0.0
    for t, v in enumerate(s):
        acc += v
        if acc > res: return t
    return None
STAY = IN["stay_d"]["v"]; M = IN["margin_d"]["v"]; MID = IN["mid_stay_day"]["v"]
tiers = {k: [t["light"] for t in T["mars"][k]] for k in ("paused", "avg_high")}
names = ["one_out", "two_out", "one_left", "none_left"]
r = {"G_kcal": G}
S = {k: {n: shortfall(f) for n, f in zip(names, tiers[k][1:])} for k in tiers}
S_static = {n: shortfall(f, lag=False) for n, f in zip(names, tiers["paused"][1:])}
# controls
r["C1_days_2t_paused"] = [lasts(shortfall(f, horizon=1000), 2000) for f in tiers["paused"][1:]]   # A1: 1,000-day series for C1
r["C1_pass"] = r["C1_days_2t_paused"] == [892, 314, 206, 185]
r["C2_pass"] = need(shortfall(1.0), 0, STAY + 30) < 1e-6   # A1 tolerance
hand = (STAY) * CREW * E0["earth_food_kg_per_person_day"] * gs
r["C3_hand_kg"] = round(hand, 1); r["C3_model_kg"] = round(need(S_static["none_left"], 0, STAY), 1)
r["C3_pass"] = abs(r["C3_hand_kg"] - r["C3_model_kg"]) < 1.0
KC_dec = dict(K); r["D1_pass"] = True  # a crop not grown: removing a zero-kcal entry changes nothing
r["D1_need_kg"] = need(shortfall(1.0, lost=("not_grown",)), 0, STAY + 30); r["D1_pass"] = r["D1_need_kg"] < 1e-6   # A1 tolerance
# R1 need to departure
R1 = {}
for n in names:
    row = {}
    for m in M:
        vals = {k: round(need(S[k][n], 0, STAY + m)) for k in tiers} if n != "none_left" else {}
        row[f"margin_{m}"] = {"day_by_day_paused": vals.get("paused"), "day_by_day_robots_on": vals.get("avg_high"),
                              "no_lag_floor": round(need(S_static[n], 0, STAY + m))}
    R1[n] = row
r["R1_need_kg"] = R1
P_TH = IN["power_flag_threshold_kg"]["v"]
r["R1_power_flag"] = {n: (max(v for v in R1[n]["margin_0"].values() if v is not None) > P_TH) for n in names}
# R2 crop loss over the stay
lw = shortfall(1.0, lost=("wheat_whole",)); lw1 = shortfall(tiers["paused"][1], lost=("wheat_whole",))
r["R2_wheat_loss_full_power_kg"] = {f"margin_{m}": round(need(lw, 0, STAY + m)) for m in M}
r["R2_wheat_loss_one_out_kg"] = {f"margin_{m}": round(need(lw1, 0, STAY + m)) for m in M}
# R3 days covered
r["R3_days_covered"] = {lab: {n: lasts(S["paused"][n], kg) if n != "none_left" else lasts(S_static[n], kg) for n in names}
                        for lab, kg in (("2.0 t", IN["moon_reserve_kg"]["v"]), ("0.6 t", IN["mars_provisional_kg"]["v"]))}
# R4 one left starting mid-stay: crop state before day MID is full, so the need is the first (STAY-MID) days of the same curve
r["R4_one_left_from_day_257_kg"] = {"day_by_day_paused": round(need(S["paused"]["one_left"], 0, STAY - MID)), "no_lag_floor": round(need(S_static["one_left"], 0, STAY - MID))}
# R5 shelf life
syn, tr = IN["synodic_d"]["v"], IN["transit_d"]["v"]
r["R5_age_y"] = {"predeployed": round((syn + tr + STAY) / 365.25, 2), "with_crew": round((tr + STAY) / 365.25, 2)}
# options
cr = IN["collapse_reserve_kg"]["v"]
def opt(kg): return {"without_collapse": kg, "with_collapse_on_top": kg + cr}
r["options"] = {}
for m in M:
    k = f"margin_{m}"
    r["options"][k] = {
        "M1_one_left": opt(R1["one_left"][k]["day_by_day_paused"]), "M1_one_left_floor": opt(R1["one_left"][k]["no_lag_floor"]),
        "M2_two_out": opt(R1["two_out"][k]["day_by_day_paused"]), "M2_two_out_floor": opt(R1["two_out"][k]["no_lag_floor"]),
        "M3_one_out_plus_wheat": opt(max(R1["one_out"][k]["day_by_day_paused"], r["R2_wheat_loss_one_out_kg"][k])),
        "M4_keep_2t": opt(2000)}
r["P1_right"] = 2500 <= R1["two_out"]["margin_0"]["day_by_day_paused"] <= 3500
r["P2_right"] = r["R1_power_flag"]["one_left"]
r["P3_right"] = all((r["R3_days_covered"]["2.0 t"][n] or 10**6) < STAY for n in names[1:])
# E-454
acid = IN["weekly_acid_g"]["v"]; ratio = IN["ethanol_g_mol"]["v"] / IN["acetic_g_mol"]["v"]
eth = acid * ratio
A1 = {}
for k, f in IN["evap_loss_frac"]["v"].items():
    fed = eth / (1 - f); rel = fed * f
    A1[k] = {"ethanol_fed_g_wk": round(fed, 1), "ethanol_released_g_wk": round(rel, 2), "ethanol_released_g_d": round(rel / 7, 3),
             "acetic_released_g_d_est": round(acid * f / (1 - f) / 7, 3), "verdict": "ADOPT" if rel / 7 <= IN["release_rule_g_d"]["v"] else "REJECT"}
r["E454_control_ratio_pass"] = abs(ratio - 0.767) < 0.001 and A1["closed_recycle"]["ethanol_released_g_d"] == 0
r["E454_A1"] = A1; r["E454_ethanol_g_wk_theory"] = round(eth, 1)
abv = IN["vinegar_acid_g_l"]["v"] * ratio / IN["ethanol_density_g_ml"]["v"] / 10   # % v/v
r["E454_A2_intermediate_abv"] = {"theory": round(abv, 1), "at_80pct_conversion": round(abv / 0.8, 1), "at_50pct_conversion": round(abv / 0.5, 1)}
fe = IN["ferment_check_h"]["v"]
r["E454_F1_checks_first_week"] = int(48 / fe) + 5   # every 12 h for 2 days, then daily to day 7
json.dump(r, open(f"{R}/E453/results_E453.json", "w"), indent=1)
print(json.dumps(r, indent=1))
