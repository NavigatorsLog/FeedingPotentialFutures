"""E-392: rate the Earth twin standby generator (OI-200, HOLD 84) on DR-126's insulated rooms plus one chiller (E-389). Usage: python3 run_E392.py"""
import json, bisect
I = json.load(open("inputs_E392.json")); E = json.load(open("../E389/results_E389.json"))["cases"]
C = {k: v for k, v in E.items() if k.startswith("insulated")}
def gen_kW(c):
    ac = c["chiller_kW"] + c["dry_cooler_fans_kW"] + c["plant_pumps_kW"]; dc = c["total_kW"] - ac
    return ac + dc / I["rectifier_eff"]["value"], ac, dc
run = {k: round(gen_kW(c)[0], 1) for k, c in C.items()}
worst = max(run.values()); low = min(run.values()); wk = max(run, key=run.get)
cp = I["compressor"]
def start_need(n):
    hp = cp["chiller_elec_full_kW"] / n / cp["motor_eff"] / 0.746; skva = hp * I["skVA_per_hp"]
    pre_kva = (worst - cp["chiller_elec_full_kW"] / n * 0) / I["gen_pf"]   # everything else already running at worst load (conservative preload) [CL]
    return dict(hp=round(hp, 1), skVA=round(skva, 1), conservative_kVA=round(pre_kva + skva, 1), practical_kVA=round(pre_kva + I["practical_start_factor"] * skva, 1))
S = {m: start_need(n) for m, n in cp["n_compressors"].items()}
need_run_kW = worst / I["max_running_frac"]
def pick(kva_need):
    for s in I["standard_kW"]:
        if s >= need_run_kW and s / I["gen_pf"] >= kva_need: return s
    return None
pick_practical = pick(max(v["practical_kVA"] for v in S.values())); pick_conservative = pick(max(v["conservative_kVA"] for v in S.values()))
def gph(size, frac):
    t = I["fuel_gph"][str(size)]; xs = [0.25, 0.5, 0.75, 1.0]
    if frac <= 0.25: return t[0] * frac / 0.25 if frac > 0 else 0
    i = bisect.bisect_left(xs, frac); x0, x1 = xs[i - 1], xs[i]; return t[i - 1] + (t[i] - t[i - 1]) * (frac - x0) / (x1 - x0)
R = {"running_kW_at_gen": run, "worst_case": wk, "worst_kW": worst, "low_kW": low, "start": S,
     "R1_rating_kW_practical": pick_practical, "R1_rating_kW_conservative": pick_conservative}
g = pick_practical
R["R2_min_load_frac"] = round(low / g, 3); R["R2_ok"] = low / g >= I["min_load_frac"]
fw = gph(g, worst / g); fl = gph(g, low / g)
R["R3_fuel_gph"] = {"worst": round(fw, 2), "low": round(fl, 2)}
R["R3_tank_L_worst"] = {h: round(fw * h * I["L_per_gal"]) for h in I["runtime_h_options"]}
# controls
R["C1_ok"] = abs(max(c["total_kW"] for c in C.values()) - 63.1) < 0.05 and abs(min(c["total_kW"] for c in C.values()) - 35.7) < 0.05
R["C2_ok"] = all(abs(gph(int(s), f) - I["fuel_gph"][s][i]) < 1e-9 for s in I["fuel_gph"] for i, f in enumerate([0.25, 0.5, 0.75, 1.0]))
R["C3_ok"] = pick(0) == min(s for s in I["standard_kW"] if s >= need_run_kW)   # with no motor start the running rule alone decides
R["controls_ok"] = R["C1_ok"] and R["C2_ok"] and R["C3_ok"]
json.dump(R, open("results_E392.json", "w"), indent=1); print(json.dumps(R, indent=1))
