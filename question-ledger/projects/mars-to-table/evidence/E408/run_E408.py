"""E-408 automation and small-change screen. Usage: python3 run_E408.py out.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys, math, copy
H = os.path.dirname(os.path.abspath(__file__)); I = json.load(open(os.path.join(H, "inputs_E408.json")))
B = json.load(open(os.path.join(H, I["e407"]["path"])))
def ms(s): a, b = s.split(":"); return int(a) + int(b) / 60
def hms(s): h, m, x = s.split(":"); return int(h) + int(m) / 60 + int(x) / 3600
def pick(v, k): return ms(v[k]) if isinstance(v, list) else ms(v)
def model(b, case, sow_override=None, drop=(), events_override=None):
    T, P, M = b["eden_task_minsec"], b["plan"], b["proxy_map"]; lines = {}
    for crop, mp in M.items():
        if crop == "src": continue
        ev = P[crop]["trays"] * 7 / P[crop]["cycle_d"]
        for task in ("sow", "transfer", "prune", "harvest", "inedible"):
            if task not in mp or task not in T[mp[task]] or f"{crop}:{task}" in drop: continue
            n = mp.get("events", {}).get(task, [1, 1, 1])[case]
            if events_override and f"{crop}:{task}" in events_override: n = events_override[f"{crop}:{task}"]
            m = pick(T[mp[task]][task], case)
            if sow_override and f"{crop}:{task}" in sow_override: m = sow_override[f"{crop}:{task}"][case]
            lines[f"{crop}:{task}"] = ev * n * m / 60
    EM, S = b["eden_maintenance_hms"], b["maint_scaling"]; ra = S["lit_m2"] / EM["area_m2"]; ro = S["rooms"]
    fac = {"zero": 0, "rooms": ro, "area": ra, "geomean": math.sqrt(ro * ra)}
    for k in ("daily_check", "illumination", "atmosphere", "nutrient_delivery", "water", "cleaning"):
        lines[f"maint:{k}"] = hms(EM[k]) / (EM["season_d"] / 7) * fac[S[k][case]]
    return lines, fac
def automate(lines, fac, case):
    L = dict(lines); S = B["maint_scaling"]
    a1 = I["A1_daily_check"]; review = a1["review_h_per_wk_eden"] * fac[S["daily_check"][case]]
    L["maint:daily_check"] = review + lines["maint:daily_check"] * a1["physical_walks_per_wk"] / 7
    L["maint:nutrient_delivery"] = lines["maint:nutrient_delivery"] * I["A2_nutrient"]["residual_frac"][case]
    L["wheat:inedible"] = lines["wheat:inedible"] * I["A3_wheat_straw"]["residual_frac"][case]
    up = I["automation_upkeep_factor"]["value"][case]
    for k in L:
        if k.startswith("maint:"): L[k] *= up
    return L
tot = lambda d: sum(d.values())
R = {}; names = ("low", "central", "high")
base = {n: model(B, i) for i, n in enumerate(names)}
R["C1"] = dict(central=round(tot(base["central"][0]), 1), PASS=abs(round(tot(base["central"][0]), 1) - I["e407"]["central_h"]) < 0.05)
auto = {n: automate(*base[n], i) for i, n in enumerate(names)}
R["R1"] = {n: dict(before=round(tot(base[n][0]), 1), after=round(tot(auto[n]), 1)) for n in names}
R["R1"]["three_lines_central_after"] = {k: round(auto["central"][k], 1) for k in ("maint:daily_check", "maint:nutrient_delivery", "wheat:inedible")}
R["R1"]["PASS"] = R["R1"]["central"]["after"] <= I["e407"]["allow_nominal_h"]
C = I["candidates"]; P = B["plan"]; rule = I["screen_rule"]["min_save_h"]
def delta(case, **kw):
    l, f = model(B, case, **kw); return tot(automate(base[names[case]][0], base[names[case]][1], case)) - tot(automate(l, f, case))
scr = {}
for i, n in enumerate(names):
    s = {}
    s["S1_wheat_seed_mats"] = delta(i, sow_override={"wheat:sow": C["S1_wheat_seed_mats"]["sow_min_per_tray"]})
    # S2: kale harvest and inedible lines replaced in proportion to tip greens over kale output
    tips = C["S2_sweet_potato_tips"]["g_fresh_per_plant_cycle"] / 1000 * 4 * P["sweet_potato"]["trays"] / P["sweet_potato"]["cycle_d"] * 7
    kale = P["kale"]["area_m2"] * P["kale"]["g_m2_d"] * 7 / 1000
    share = min(1.0, tips / kale); lk = base[n][0]
    kale_h = sum(v for k, v in lk.items() if k.startswith("kale:"))
    s["S2_sweet_potato_tips"] = share * kale_h
    s["S3_kale_single_harvest"] = delta(i, events_override={"kale:harvest": 1})
    s["S4_pepper_no_prune"] = delta(i, drop=("pepper:prune",))
    s["S5_direct_seed"] = delta(i, drop=tuple(k for k in lk if k.endswith(":transfer")))
    ev = sum(P[c]["trays"] * 7 / P[c]["cycle_d"] for c in P if c != "src")
    wash = ev * C["S6_tray_washer"]["manual_min_per_tray"][i] / 60
    s["S6_tray_washer"] = -wash * C["S6_tray_washer"]["washer_residual_frac"]
    s["S0_decoy_skip_checks"] = auto[n]["maint:daily_check"]
    scr[n] = {k: round(v, 2) for k, v in s.items()}
    if n == "central": R["tip_greens_kg_wk"] = round(tips, 2); R["kale_kg_wk"] = round(kale, 2)
verdict = {}
for k, v in scr["central"].items():
    if C[k].get("contradicts_record"): verdict[k] = "REJECT"
    elif k == "S6_tray_washer": verdict[k] = "ADD (missing task)"
    elif v < rule: verdict[k] = "REJECT"
    elif any(x.startswith("-") for x in C[k]["knock_ons"]): verdict[k] = "CHECK"
    else: verdict[k] = "ADOPT"
R["R2"] = dict(saving_h=scr, verdict=verdict, knock_ons={k: C[k]["knock_ons"] for k in C})
R3 = {}
for n in names:
    a = tot(auto[n]); add = -scr[n]["S6_tray_washer"]
    ad = sum(scr[n][k] for k, v in verdict.items() if v == "ADOPT"); ch = sum(scr[n][k] for k, v in verdict.items() if v == "CHECK")
    R3[n] = dict(auto_plus_washer=round(a + add, 1), plus_adopt=round(a + add - ad, 1), plus_check=round(a + add - ad - ch, 1))
R3["vs_nominal_central"] = {k: v <= I["e407"]["allow_nominal_h"] for k, v in R3["central"].items()}
R3["vs_conservative_central"] = {k: v <= I["e407"]["allow_conservative_h"] for k, v in R3["central"].items()}
R["R3"] = R3
R["R4"] = dict(decoy_verdict=verdict["S0_decoy_skip_checks"], PASS=verdict["S0_decoy_skip_checks"] == "REJECT")
json.dump(R, open(sys.argv[1], "w"), indent=1); print(json.dumps(R, indent=1))
