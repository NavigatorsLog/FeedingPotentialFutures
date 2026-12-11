"""E-073 escape gas instrument (frozen). PIO2 and duration at cabin pressure."""
import json
KPA2MMHG = 7.50062
CASES = {"A": (56.5, 0.34), "B": (66.2, 0.285)}
V, ROUTE, RATED_FLOW, ATM = 80.0, 23.7, 40.0, 101.325
def pio2(p_kpa, fo2): return (p_kpa * KPA2MMHG - 47) * fo2
def duration(rated_min, p_kpa): return RATED_FLOW * rated_min * ATM / (V * p_kpa)
out = {"cabin_pio2": {c: round(pio2(p, f), 1) for c, (p, f) in CASES.items()}, "options": {}}
for name, fo2, rated in [("air 30 min", 0.21, 30), ("air 60 min", 0.21, 60), ("36% O2 60 min", 0.36, 60), ("40% O2 45 min", 0.40, 45), ("40% O2 60 min", 0.40, 60), ("100% O2 15 min (ISS PBA type)", 1.0, 15)]:
    row = {}
    for c, (p, f) in CASES.items():
        d = duration(rated, p); row[c] = dict(pio2=round(pio2(p, fo2), 1), duration_min=round(d, 1), margin=round(d / ROUTE, 2))
    ok = all(row[c]["pio2"] >= 128 and row[c]["margin"] >= 1.5 for c in CASES) and fo2 <= 0.40
    out["options"][name] = dict(fo2=fo2, rated_min=rated, cases=row, meets_R_A=ok)
out["control_air_fails_pio2"] = not all(out["options"]["air 60 min"]["cases"][c]["pio2"] >= 128 for c in CASES)
json.dump(out, open("e073_escape_gas_out.json", "w"), indent=1)
