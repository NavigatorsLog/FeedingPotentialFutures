"""Build ledger re-answers from sweep_results.json for WRONG items with an agreed better item (or a Claude choice
given in choices.json as {qid: "OI-n"}). Skips answers already corrected by this sweep or changed since the prep.
Usage: python3 sweep_corrections.py <batch_label> -> writes a jsonl into the ledger batches folder, prints counts."""
import json, os, sys
L = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table"
R = json.load(open("sweep_results.json"))["items"]
choices = json.load(open("choices.json")) if os.path.exists("choices.json") else {}
ovr = json.load(open("overrides.json")) if os.path.exists("overrides.json") else {}
done = set(json.load(open("corrected.json"))) if os.path.exists("corrected.json") else set()
lab = sys.argv[1]; out = []; skipped = []
import re as _re
flt = _re.compile(sys.argv[2]) if len(sys.argv) > 2 else None
for x in R:
    if flt and not flt.match(x["id"]): continue
    if x["outcome"] != "WRONG" or x["qid"] in done: continue
    new = ovr.get(x["qid"]) or x["agreed_better"] or choices.get(x["qid"])
    if not new: continue
    h = json.load(open(f"{L}/answers/{x['qid']}.json"))["history"][-1]
    if h.get("fix") != x["fix"]: skipped.append(x["qid"]); continue
    a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    tag = (" (first choice was closed or partly done; re-routed under E-311 amendment 1, chosen by Claude [CL])" if x["qid"] in ovr else "" if x["agreed_better"] else " (reviewers did not agree on the better item; chosen by Claude [CL])")
    a["basis"] = h["basis"] + f" [Fix changed from {h['fix']} to {new} after the E-311 pointer sweep (both blind reviewers: does not fit){tag}.]"
    a["fix"] = new
    for k in ("codes", "maturity", "stage", "reopen_if"):
        if h.get(k): a[k] = h[k]
    out.append(a); done.add(x["qid"])
open(f"{L}/batches/b_E311_{lab}.jsonl", "w").write("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in out))
json.dump(sorted(done), open("corrected.json", "w"))
print(len(out), "corrections written;", len(skipped), "skipped (changed since prep)")
