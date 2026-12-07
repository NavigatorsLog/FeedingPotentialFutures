"""E-312 scoring per prereg_E312.md. Usage: python3 score_E312.py verdicts_opus.json verdicts_sonnet.json"""
import json, sys, math
K = json.load(open("key_E312.json"))
def wil(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z*z/n; c = p + z*z/(2*n); h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)); return (round((c-h)/d, 3), round((c+h)/d, 3))
res = {}
for f in sys.argv[1:]:
    V = json.load(open(f))["verdicts"]; m = json.load(open(f)).get("model", f)
    dec = [r for r, k in K.items() if k["kind"] == "decoy"]
    caught = sum(1 for r in dec if V[r]["C1"] == "no" or V[r]["C2"] == "no")
    out = {"decoys_caught": caught, "counts": caught >= 3}
    for kind in ("current", "extended"):
        rs = [r for r, k in K.items() if k["kind"] == kind]; n = len(rs)
        for c, good in (("C1", "yes"), ("C2", "yes"), ("C3", "no")):
            k = sum(1 for r in rs if V[r][c] == good); out[f"{kind}_{c}"] = {"k": k, "n": n, "rate": round(k/n, 3), "wilson95": wil(k, n)}
    e, c = out, out
    out["meets"] = out["extended_C1"]["rate"] >= .85 and out["extended_C2"]["rate"] >= .85 and out["extended_C3"]["rate"] >= .90
    out["gap_C1"] = round(out["extended_C1"]["rate"] - out["current_C1"]["rate"], 3); out["gap_C2"] = round(out["extended_C2"]["rate"] - out["current_C2"]["rate"], 3)
    out["gap_ok"] = out["gap_C1"] >= .30 and out["gap_C2"] >= .30
    res[m] = out
counted = [m for m, o in res.items() if o["counts"]]
if len(counted) == 2 and all(res[m]["meets"] and res[m]["gap_ok"] for m in counted): v = "WIN"
elif any(res[m]["meets"] for m in counted): v = "PARTIAL"
else: v = "FAIL"
res["verdict"] = v; res["reviewers_counted"] = counted
json.dump(res, open("score_E312.json", "w"), indent=1); print(json.dumps(res, indent=1))
