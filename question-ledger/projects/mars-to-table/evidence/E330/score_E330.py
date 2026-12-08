"""Score E-330 by the preregistered rule (prereg_E330.md). Written before any verdict existed."""
import json, sys
key = json.load(open("keys/E330_key.json"))
bank = {x["id"] for x in json.load(open("drawing_questions.json"))["questions"]}
base = {x["id"] for x in json.load(open("baseline_checklist.json"))["questions"]}
V = {m: {v["item"]: v for v in json.load(open(f"verdicts/verdicts_E330_{m}.json"))} for m in ("sonnet", "opus")}
def caught(v, which):
    c = (v.get(which) or {}); i = c.get("id")
    return bool(v.get("drawing")) and bool(c.get("caught")) and i in (bank if which == "bank" else base)
decoy_credit = {m: [i for i, k in key.items() if k == "decoy" and int(i) in V[m] and (caught(V[m][int(i)], "bank") or caught(V[m][int(i)], "baseline"))] for m in V}
held = [int(i) for i, k in key.items() if k == "held"]
dd = [i for i in held if all(V[m].get(i, {}).get("drawing") for m in V)]
res = {}
for w in ("bank", "baseline"):
    both = [i for i in dd if all(caught(V[m][i], w) for m in V)]
    res[w] = dict(caught=len(both), of=len(dd), pct=round(100 * len(both) / max(1, len(dd)), 1))
res["margin_points"] = round(res["bank"]["pct"] - res["baseline"]["pct"], 1)
res["per_question_asked"] = {w: round(res[w]["caught"] / (len(bank) if w == "bank" else len(base)), 3) for w in ("bank", "baseline")}
res["decoys_credited"] = decoy_credit
res["drawing_split"] = [i for i in held if len({bool(V[m].get(i, {}).get("drawing")) for m in V}) > 1]
res["bank_missed"] = [i for i in dd if not all(caught(V[m][i], "bank") for m in V)]
res["bank_split"] = [i for i in dd if len({caught(V[m][i], "bank") for m in V}) > 1]
p = res["bank"]["pct"]; any_decoy = any(decoy_credit.values())
if any_decoy or p < 50: verdict = "FAIL" + (" (decoy credited: review void, rerun once)" if any_decoy else "")
elif p >= 70 and res["margin_points"] >= 15: verdict = "WIN"
else: verdict = "PARTIAL"
res["verdict"] = verdict
json.dump(res, open("E330_result.json", "w"), indent=1); print(json.dumps(res, indent=1))
