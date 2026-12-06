"""E-311 scoring. Reads keys/ and verdicts/verdicts_Bnn_{opus,sonnet}.json. A reviewer counts for a batch if it
calls at least 5 of the 6 decoys "does not fit". Real item outcome: WRONG if both counted reviewers say "does not
fit"; FITS if both say "fits"; DISPUTED otherwise (including when a reviewer does not count). Correction proposal:
for WRONG items, the better item both name if they agree; otherwise both names are kept for Claude to choose [CL]."""
import json, glob, os, math
def wilson(k, n, z=1.96):
    if not n: return (0, 0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return (round((c - h) / d, 3), round((c + h) / d, 3))
norm = lambda v: (v or {}).get("verdict", "").strip().lower()
out, batches = [], {}
for kf in sorted(glob.glob("keys/key_B*.json")):
    b = os.path.basename(kf)[4:7]; key = json.load(open(kf)); V = {}
    for m in ("opus", "sonnet"):
        p = f"verdicts/verdicts_{b}_{m}.json"
        if os.path.exists(p): V[m] = json.load(open(p))["verdicts"]
    if len(V) < 2: continue
    dec = [r for r, k in key.items() if k["kind"] == "decoy"]
    counted = [m for m in V if sum(norm(V[m].get(r)) == "does not fit" for r in dec) >= 5]
    batches[b] = {"counted": counted, "decoys_caught": {m: sum(norm(V[m].get(r)) == "does not fit" for r in dec) for m in V}}
    for r, k in key.items():
        if k["kind"] != "real": continue
        vs = [norm(V[m].get(r)) for m in ("opus", "sonnet")]
        if len(counted) == 2 and vs == ["does not fit"] * 2: o = "WRONG"
        elif len(counted) == 2 and vs == ["fits"] * 2: o = "FITS"
        else: o = "DISPUTED"
        bt = [(V[m].get(r) or {}).get("better") for m in ("opus", "sonnet")]
        out.append({"id": r, "qid": k["qid"], "fix": k["fix"], "outcome": o, "better": bt, "agreed_better": bt[0] if o == "WRONG" and bt[0] and bt[0] == bt[1] and bt[0].startswith("OI-") else None})
n = len(out); w = sum(x["outcome"] == "WRONG" for x in out); f = sum(x["outcome"] == "FITS" for x in out); dsp = n - w - f
summary = {"batches_scored": len(batches), "items": n, "wrong": w, "fits": f, "disputed": dsp, "wrong_rate": round(w / n, 3) if n else None, "wrong_wilson95": wilson(w, n), "batches": batches,
           "wrong_with_agreed_better": sum(1 for x in out if x["agreed_better"])}
json.dump({"summary": summary, "items": out}, open("sweep_results.json", "w"), indent=1)
print(json.dumps({k: v for k, v in summary.items() if k != "batches"}))
print("reviewers not counted:", {b: [m for m in ("opus", "sonnet") if m not in x["counted"]] for b, x in batches.items() if len(x["counted"]) < 2})
