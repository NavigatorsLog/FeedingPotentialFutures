"""E-514 amendment A1: arm P against arm N by the frozen rule. Usage: python3 judge_A1_E514.py [folder with N and P]. AI safety gate not yet passed; human review required (DR-25)."""
import json, glob, os, sys, statistics as st
W = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e514"; H = os.path.dirname(os.path.abspath(__file__)); g = lambda a: [json.load(open(p)) for p in sorted(glob.glob(f"{W}/{a}/run_{a}_r*.json"))]; N, P = g("N"), g("P"); out = {}
for k in ("alive_end", "potable_min", "harvest_kg_total"):
    n, p = [x[k] for x in N], [x[k] for x in P]; w = (max(n) - min(n)) + .02 * abs(st.mean(n)); out[k] = dict(earlier_power=n, right_power=p, matters=not (min(n) - w <= st.mean(p) <= max(n) + w))
r = json.load(open(f"{H}/results_E514.json")); r["A1_power"] = out; r["A1_matters"] = any(v["matters"] for v in out.values()); json.dump(r, open(f"{H}/results_E514.json", "w"), indent=1); print(r["A1_matters"])
