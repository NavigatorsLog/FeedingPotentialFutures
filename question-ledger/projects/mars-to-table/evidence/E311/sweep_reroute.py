"""E-311 amendment 1: re-answer stage 1 corrections whose target was closed or partly done, or which the ledger
reviewers rejected. Builds on the current ledger record; requires its fix to equal the stage 1 correction.
Usage: python3 sweep_reroute.py -> writes b_E311_R1.jsonl."""
import json, re
L = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table"
st = json.load(open("oi_state.json")); m = json.load(open("reroute_S1.json"))
s1 = {json.loads(l)["qid"]: json.loads(l)["fix"] for l in open(f"{L}/batches/b_E311_S1.jsonl")}
rej = set(json.load(open("/tmp/reroute_sets.json"))["rej"])
out = []; bad = []
for q, new in sorted(m.items()):
    h = json.load(open(f"{L}/answers/{q}.json"))["history"][-1]
    if h.get("fix") != s1[q]: bad.append(q); continue
    why = []
    if st.get(s1[q], "open") != "open": why.append(f"{s1[q]} is {st[s1[q]]}")
    if q in rej: why.append("both ledger blind reviewers objected")
    a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    a["basis"] = h["basis"] + f" [Fix changed from {s1[q]} to {new} under E-311 amendment 1 ({'; '.join(why)}); chosen by Claude [CL].]"
    a["fix"] = new
    for k in ("codes", "maturity", "stage", "reopen_if"):
        if h.get(k): a[k] = h[k]
    out.append(a)
open(f"{L}/batches/b_E311_R1.jsonl", "w").write("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in out))
print(len(out), "re-routes written;", len(bad), "skipped (fix changed)", bad)
