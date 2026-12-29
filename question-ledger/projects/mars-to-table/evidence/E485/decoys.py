"""E-485 gate A3: each rebuilt script with one constant 5% wrong must fail the building leg."""
import json, types
import build_leg as L
src = open("rebuilt.py").read()
D = {"E-195": ('* I["margin"]', '* I["margin"] * 1.05'), "E-178": ('S["reheat_kW"] * t', 'S["reheat_kW"] * t * 1.05'), "E-188": ("hf = 2450", "hf = 2450 * 1.05"), "E-188 knock-on": ('S["reheat_kW"] * t', 'S["reheat_kW"] * t * 1.05'),
     "E-179": ("dor[g] = round(kw, 2); a = kw * 1000 / Vl", "dor[g] = round(kw, 2); a = kw * 1050 / Vl"), "E-180": ('d = I["dor_other_kW"][g] + R', 'd = (I["dor_other_kW"][g] + R) * 1.05'), "E-150": ('A = kw * 1000 / I["V_min"]', 'A = kw * 1050 / I["V_min"]'),
     "E-151": ('A = kw * 1000 / I["V_min"]', 'A = kw * 1050 / I["V_min"]'), "E-161": ('a = I["P_preshed_kW"] * 1000', 'a = I["P_preshed_kW"] * 1050'), "E-166": ("ro2 = P * .032", "ro2 = P * .0336"), "E-205": ("* 24 / ph[c]", "* 25.2 / ph[c]"), "E-141": ('mv = 2 * E["fork_s"]', 'mv = 2.1 * E["fork_s"]')}
res = {}
for n, (a, b) in D.items():
    assert src.count(a) >= 1, n; m = types.ModuleType("rb"); exec(src.replace(a, b), m.__dict__); L.B = m
    res[n] = len(next(L.diff(x, y) for k, x, y in L.legs() if k == n))
out = dict(values_that_differ=res, all_caught=all(v > 0 for v in res.values())); json.dump(out, open("results_A3_decoys.json", "w"), indent=1); print(out)
