"""E-311: re-answers for split and disagree items from ledger packets P181, P183 and P184. Choices by Claude [CL]."""
import json
L = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table"
out = []
def base(q):
    h = json.load(open(f"{L}/answers/{q}.json"))["history"][-1]; a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    for k in ("codes", "maturity", "stage", "reopen_if", "fix"):
        if h.get(k) is not None: a[k] = h[k]
    return h, a
def fixswap(q, new, pk, why):
    h, a = base(q); a["fix"] = new
    a["basis"] = h["basis"] + f" [Fix changed from {h['fix']} to {new} after ledger blind review {pk} ({why}); chosen by Claude [CL].]"; out.append(a)
fixswap("Q-0950", "OI-346", "P181", "OI-346 names a backup tool and cross-check for each workflow; OI-355 is code review")
fixswap("Q-2081", "OI-398", "P181", "both reviewers: OI-398 names processing-lost food in the days of cover")
fixswap("Q-1995", "OI-378", "P181", "both reviewers: OI-378 covers survival duration across food, water, oxygen and power")
fixswap("Q-2608", "OI-392", "P181", "both reviewers: OI-392 redoes spares and replacement intervals")
fixswap("Q-2070", "OI-373", "P181", "OI-373 asks how the mission fails with all modelled targets met; OI-306's open scope is a Mars resupply plan")
fixswap("Q-2654", "OI-378", "P181", "sequential resource run-down fits OI-378; OI-306's Moon cases are done")
fixswap("Q-2988", "OI-370", "P183", "both reviewers: OI-370 names sensor placement in the test procedures")
fixswap("Q-2582", "OI-377", "P183", "OI-377 plans the agriculture restart without using power held for survival")
fixswap("Q-0773", "OI-351", "P184", "OI-351 sets the trade standard covering materials and processes")
h, a = base("Q-2538"); old = "but protection when routine delivery is late is not analysed."
assert old in h["basis"]
a["basis"] = h["basis"].replace(old, f"~~{old}~~ late Moon flights are modelled day by day (E-228, E-229) and DR-91 adds a 30-day Earth food margin per flight; protecting the reserve when a Mars delivery is late is not analysed.", 1) + " [Basis corrected after ledger blind review P184: the old sentence ignored E-228, E-229 and DR-91; the No now rests on the Mars case, which OI-306 still covers.]"
a["evidence"] = sorted(set(a["evidence"]) | {"E-228", "E-229", "DR-91"}); out.append(a)
open(f"{L}/batches/b_E311_RV2.jsonl", "w").write("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in out))
print(len(out), "re-answers")
