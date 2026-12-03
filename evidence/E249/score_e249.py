"""E-249 scoring. Step 1 (blind): python3 score_e249.py blind  -> writes blind_list.json (merged, shuffled, no format)
Step 2: write judgments.json {"B01": "confirmed"|"not confirmed", ...}; then python3 score_e249.py final"""
import json, sys, random, os
KEY = json.load(open("/home/claude/ledger_keys/E249_key.json"))
V = {f: json.load(open(f"/tmp/rt_{f}/verdicts_E249_{f}.json"))["verdicts"] for f in ("old", "new")}
items = {i["item"]: i for i in json.load(open("packets/E249_old.json"))["items"]}
if sys.argv[1] == "blind":
    rows = []
    for f, v in V.items():
        for it, k in KEY.items():
            if k["kind"] == "real" and (v.get(it) or {}).get("verdict") == "disagree":
                rows.append({"fmt": f, "item": it, "qid": k["qid"], "question": items[it]["question"], "answer": items[it]["answer"],
                             "basis": items[it]["basis"], "fix": items[it]["fix"], "reason": v[it].get("reason", "")})
    random.Random(2491).shuffle(rows)
    hidden = [{"id": f"B{n:02d}", **{k: r[k] for k in ("qid", "question", "answer", "basis", "fix", "reason")}} for n, r in enumerate(rows, 1)]
    json.dump(hidden, open("blind_list.json", "w"), indent=1, ensure_ascii=False)
    json.dump({f"B{n:02d}": {"fmt": r["fmt"], "item": r["item"]} for n, r in enumerate(rows, 1)}, open("blind_map_SEALED.json", "w"), indent=1)
    print(len(hidden), "disagreements on real answers to judge")
else:
    J = json.load(open("judgments.json")); M = json.load(open("blind_map_SEALED.json"))
    out = {}
    for f, v in V.items():
        dec = [it for it, k in KEY.items() if k["kind"] == "decoy"]
        caught = [it for it in dec if (v.get(it) or {}).get("verdict") == "disagree"]
        mine = [b for b, m in M.items() if m["fmt"] == f]
        out[f] = {"decoys_caught": len(caught), "decoys": len(dec), "caught_types": sorted(KEY[i]["type"] for i in caught),
                  "missed": [(KEY[i]["type"], KEY[i]["change"]) for i in dec if i not in caught],
                  "real_disagreements": len(mine), "confirmed": sum(1 for b in mine if J[b] == "confirmed"),
                  "not_confirmed": sum(1 for b in mine if J[b] != "confirmed"), "items_answered": len(v)}
    json.dump(out, open("results_E249.json", "w"), indent=1); print(json.dumps(out, indent=1))
