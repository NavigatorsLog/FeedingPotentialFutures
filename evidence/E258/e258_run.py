"""E-258: E-047's closed form rerun on crop baseline P10 (DR-87). Ramp profiles dropped (not needed for the question)."""
import json, hashlib, sys
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
FR = dict(l.split()[::-1] for l in open("FROZEN_HASHES_E258.txt"))
for f in ["inputs_frozen.json", "prereg_E258.md"]: assert H(f) == FR[f], f
I = json.load(open("inputs_frozen.json"))
sys.path.insert(0, "../E043"); import sr28
food, ndef, nut = sr28.load()
KC = {"wheat_whole": nut["20072"]["208"], "wheat_milled": 0.75 * nut["20481"]["208"], "white_potato": nut["11352"]["208"], "sweet_potato": nut["11507"]["208"], "peanut": nut["16087"]["208"], "dry_bean": nut["16027"]["208"], "lettuce": nut["11253"]["208"], "pepper": nut["11821"]["208"], "kale": nut["11233"]["208"], "mushroom": nut["11987"]["208"]}
CY = I["cycle_days"]; D = I["mission_days"]; demand = 3020.0 + 2 * 800 / 14
def L(c): return CY["wheat"] + CY["mushroom"] if c == "mushroom" else CY["wheat"] if c.startswith("wheat") else CY[c]
def run(x):
    k = {c: x[c] * KC[c] / 100 for c in KC}
    share = lambda lead=0.0: sum(k[c] * (D - max(0.0, L(c) - lead)) for c in k) / (D * demand)
    days_over = lambda lead=0.0: sum(1 for t in range(int(D)) if 1 - sum(k[c] for c in k if t + lead >= L(c)) / demand > 0.5)
    lo, hi = 0.0, 132.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if share(mid) < 0.5 else (lo, mid)
    return dict(steady=sum(k.values()), S0=share(0), S0_days_earth_over_half=days_over(0), S1=share(132), S2_lead=hi, scale_for_S0_50=0.5 / share(0))
E213 = json.load(open("../E213/results_E213.json"))["options"]
P10 = run(E213["O1_restore_52_5_with_EVA"]["x"])
P9 = run(json.load(open("../E046/E046_partA_results.json"))["P9_final"]["x"])
C1 = P10["steady"] / 1645.5 - 1
out = dict(script_hash=H(__file__), P10=P10, K1_P9_S0=P9["S0"], K1_pass=abs(P9["S0"] - 0.408) < 0.001 or abs(P9["S0"] - json.load(open("../E047/E047_results.json"))["scenarios"]["S0"]["share"]) < 0.001,
           C1=C1, C1_pass=abs(C1) < 0.005,
           predictions=dict(P1=0.41 <= P10["S0"] <= 0.44, P2=60 <= P10["S2_lead"] <= 100, P3=0.52 <= P10["S1"] <= 0.53),
           R1_baseline_A1_pass=P10["S0"] > 0.5)
json.dump(out, open("results_E258.json", "w"), indent=1); print(json.dumps(out, indent=1))
