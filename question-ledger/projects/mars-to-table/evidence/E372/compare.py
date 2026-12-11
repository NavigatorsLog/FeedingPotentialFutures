"""E-372: compare P10-portioned against rev5-portioned (fair baseline), by the frozen rules (A1 totals script)."""
import json
J = lambda p: json.load(open(p))
def bools(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from bools(v, f"{p}.{k}" if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from bools(v, f"{p}[{i}]")
    elif isinstance(o, bool): yield p, o
out = {}
for arm in ("ctrl", "rev5p", "p10p"):
    t = J(f"{arm}/timing.json")["summary"]; m = J(f"{arm}/results_model.json")
    rules = {}
    for k, c in t["caps"].items(): rules[f"cap {k} feasible"] = c["feasible"]; rules[f"cap {k} R1_pass"] = c.get("R1_pass")
    rules["R2_pass_one_out"] = t["R2"]["R2_pass_one_out"]
    for i, tr in enumerate(t["R2"]["tiers"]):
        for k, v in tr.items():
            if k.startswith("burst_fits_margin"): rules[f"tier {i} {k}"] = v
    rules["C3 cap 3.27 infeasible"] = t["controls"]["C3_cap_3.27_infeasible"]
    for k, v in m["checks"].items():
        if k != "G8": rules[f"check {k} zero"] = (v == 0)
    cal = {"C1_pass": t["controls"]["C1_pass"], "C2_pass": t["controls"]["C2_pass"], "PASS_controls": t["PASS_controls"]}
    fig = dict(T1=m["T1"], peak_kW_13_52=t["caps"]["13.52"]["peak_kW"], max_stretch_13_52=t["caps"]["13.52"]["max_stretch_min"], R4=t["R4"],
               dw_water_L_per_sol=sum(s["racks"] * 2.8 for r in J(f"{arm}/model.json")["recipes"] for s in r["steps"] if s["stage"] == "clean"))
    out[arm] = dict(rules=rules, calibration=cal, figures=fig)
r5, p = out["rev5p"]["rules"], out["p10p"]["rules"]
out["changed_p10_vs_rev5p"] = {k: [r5[k], p.get(k)] for k in r5 if r5[k] != p.get(k)}
out["fail_to_pass"] = [k for k, v in out["changed_p10_vs_rev5p"].items() if v == [False, True]]
out["pass_to_fail"] = [k for k, v in out["changed_p10_vs_rev5p"].items() if v == [True, False]]
out["calibration_ok_on_control"] = all(out["ctrl"]["calibration"].values())
out["HOLD_157_resolved"] = out["calibration_ok_on_control"] and not out["pass_to_fail"]
f5, fp = out["rev5p"]["figures"], out["p10p"]["figures"]
# dishwasher water is a per-recipe total over the model; T1 water is per sol: use the model's share to remove it per sol
def nondw(arm):
    m = J(f"{arm}/results_model.json"); tot = sum(r["water_L"] for r in m["recipes"].values()); dw = out[arm]["figures"]["dw_water_L_per_sol"]
    return m["T1"]["water_L_per_sol"] * (1 - dw / tot)
out["W_ratio"] = nondw("p10p") / nondw("rev5p")
json.dump(out, open("results_E372.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ("changed_p10_vs_rev5p", "pass_to_fail", "fail_to_pass", "calibration_ok_on_control", "HOLD_157_resolved", "W_ratio")}, indent=1))
for a in ("ctrl", "rev5p", "p10p"): f = out[a]["figures"]; print(a, {k: f["T1"][k] for k in ("kWh_per_sol", "water_L_per_sol", "crew_h_per_sol", "crew_h_max_sol")}, "peak", f["peak_kW_13_52"], "late", f["max_stretch_13_52"])
