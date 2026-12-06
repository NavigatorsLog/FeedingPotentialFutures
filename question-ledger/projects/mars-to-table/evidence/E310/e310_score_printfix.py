"""E-310 scoring, frozen before any verdict was read. Usage: python3 e310_score.py <opus.json> <sonnet.json>"""
import json, sys, math
from scipy.stats import fisher_exact
key = json.load(open("key_E310.json"))
V = {m: json.load(open(p))["verdicts"] for m, p in zip(("opus", "sonnet"), sys.argv[1:3])}
norm = lambda v: (v or {}).get("verdict", "").strip().lower()
counted = []
for m, v in V.items():
    dec = [r for r, k in key.items() if k["kind"] == "decoy"]
    caught = sum(norm(v.get(r)) == "does not fit" for r in dec)
    print(f"{m}: decoys caught {caught} of {len(dec)}", "(counted)" if caught >= 3 else "(NOT counted)")
    if caught >= 3: counted.append(m)
def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - h) / d, 3), round((c + h) / d, 3))
out = {"counted": counted}
if len(counted) == 2:
    wrong = {r: all(norm(V[m].get(r)) == "does not fit" for m in counted) for r in key}
    for kind in ("flagged", "unflagged"):
        rs = [r for r, k in key.items() if k["kind"] == kind]; k_ = sum(wrong[r] for r in rs)
        out[kind] = {"wrong": k_, "n": len(rs), "rate": round(k_ / len(rs), 3), "wilson95": wilson(k_, len(rs))}
    a, b = out["flagged"]["wrong"], out["flagged"]["n"] - out["flagged"]["wrong"]
    c, d = out["unflagged"]["wrong"], out["unflagged"]["n"] - out["unflagged"]["wrong"]
    out["fisher_one_sided_p"] = round(fisher_exact([[a, b], [c, d]], alternative="greater")[1], 4)
    out["R_pass"] = out["fisher_one_sided_p"] < 0.05 and out["flagged"]["rate"] > out["unflagged"]["rate"]
    agree = sum(norm(V["opus"].get(r)) == norm(V["sonnet"].get(r)) for r in key); out["reviewer_agreement"] = f"{agree} of {len(key)}"
    out["wrong_items"] = sorted([(r, key[r]["kind"], key[r]["qid"], key[r]["fix"], V["opus"][r].get("better"), V["sonnet"][r].get("better")) for r in key if wrong[r] and key[r]["kind"] != "decoy"])
else:
    out["R_pass"] = None
print(json.dumps(out, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)))  # print-only fix after the frozen script crashed on a numpy bool
