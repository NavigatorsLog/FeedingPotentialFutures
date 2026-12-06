"""E-306 instrument: water boiling temperature at a given absolute pressure, two independent methods.
Method I: IAPWS-IF97 saturation line (iapws package). Method II: Antoine equation, Dortmund constants
(mmHg, degC): 1-100 degC A=8.07131 B=1730.63 C=233.426; 99-374 degC A=8.14019 B=1810.94 C=244.485.
Output: results_E306.json. Frozen before the drawing work; no project value is read in here."""
import json, math
from iapws import IAPWS97
def t_if97(kpa): return IAPWS97(P=kpa / 1000.0, x=0).T - 273.15
def t_antoine(kpa):
    mmhg = kpa * 7.500617
    for A, B, C, lo, hi in ((8.07131, 1730.63, 233.426, 1, 100), (8.14019, 1810.94, 244.485, 99, 374)):
        t = B / (A - math.log10(mmhg)) - C
        if lo <= t <= hi: return t
    return t
CABIN = 56.5
pts = {"sea_level": 101.325, "cabin": CABIN, "stock_70kPa_gauge": CABIN + 70.0, "stock_40kPa_gauge": CABIN + 40.0, "drawn_170kPa_abs": 170.0}
out = {k: {"kPa_abs": round(p, 3), "T_IF97": round(t_if97(p), 2), "T_Antoine": round(t_antoine(p), 2)} for k, p in pts.items()}
# minimum gauge rating that reaches 100 degC in the cabin: bisection on each method
def p_for(T, f):
    lo, hi = 50.0, 200.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < T else (lo, mid)
    return (lo + hi) / 2
out["min_gauge_for_100C"] = {"IF97": round(p_for(100.0, t_if97) - CABIN, 2), "Antoine": round(p_for(100.0, t_antoine) - CABIN, 2)}
json.dump(out, open("results_E306.json", "w"), indent=1)
