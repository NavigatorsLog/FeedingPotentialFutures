"""E-371: compare legs by the frozen classification."""
import json, re
R = "/home/claude/m2t_research"; J = lambda p: json.load(open(p))
FILES = [("E185", "results_E185.json"), ("E185", "posthoc_E185.json"), ("E186", "results_E186.json"), ("E186", "posthoc_E186.json"), ("E187", "results_E187.json")]
CAL = re.compile(r"^(E185/results_E185\.json:C1\.|E186/results_E186\.json:C1\.|E187/results_E187\.json:C1\.|E185/results_E185\.json:controls_pass$|E186/results_E186\.json:all_pass$|E187/results_E187\.json:all_pass$)")
SIZE = re.compile(r"tube|select|size|bore|_mm|m3|volume|_L_s|pump|sump|recommend", re.I)
def leaves(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, f"{p}.{k}" if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, f"{p}[{i}]")
    else: yield p, o
def load(base):
    out = {}
    for e, f in FILES:
        for p, v in leaves(J(f"{base}/{e}/{f}")): out[f"{e}/{f}:{p}"] = v
    return out
orig = load(R); ctrl = load("ctrl"); p10 = load("p10"); gal = load("gal")
control_exact = all(json.dumps(J(f"ctrl/{e}/{f}"), sort_keys=True) == json.dumps(J(f"{R}/{e}/{f}"), sort_keys=True) for e, f in FILES)
cal_ctrl = {k: v for k, v in ctrl.items() if CAL.match(k) and isinstance(v, bool)}
design = {k for k, v in orig.items() if isinstance(v, bool) and not CAL.match(k)}
d_change = {k: [orig[k], p10.get(k)] for k in sorted(design) if orig[k] != p10.get(k)}
g_rule = {k: [p10.get(k), gal.get(k)] for k in sorted(design) if p10.get(k) != gal.get(k)}
r2 = lambda v: round(v, 2) if isinstance(v, float) else v
sizes = {k for k, v in p10.items() if SIZE.search(k) and not isinstance(v, bool)}
g_size = {k: [p10[k], gal.get(k)] for k in sorted(sizes) if r2(p10[k]) != r2(gal.get(k))}
res = dict(control_exact=control_exact, calibration_on_control=cal_ctrl, n_design_rules=len(design), design_changed=d_change,
           galley_rule_changes=g_rule, n_drawn_sizes=len(sizes), galley_size_changes=g_size)
res["HOLD_154_resolved"] = control_exact and all(cal_ctrl.values()) and not d_change and not g_rule and not g_size
json.dump(res, open("results_E371.json", "w"), indent=1); print(json.dumps(res, indent=1)[:3000])
