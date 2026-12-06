"""E-311: re-answers for split items in ledger packet P187. Choices by Claude [CL]."""
import json
L = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table"
out = []
def base(q):
    h = json.load(open(f"{L}/answers/{q}.json"))["history"][-1]; a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    for k in ("codes", "maturity", "stage", "reopen_if", "fix"):
        if h.get(k) is not None: a[k] = h[k]
    return h, a
h, a = base("CQ-26"); old = "Every vehicle-fit statement is labelled desk analysis: the adopt page, the drawings page (label added by E-224) and the ledger answer Q-0244."
assert old in h["basis"]
a["basis"] = h["basis"].replace(old, f"~~{old}~~ The adopt page, the drawings page (label added by E-224) and the ledger answer Q-0244 carry the desk analysis label, but decision DR-77 and some report pages (for example E-197) state the 0.15 m and about 12 flights without it.", 1) + " [Answer changed from Yes back to No after ledger blind review P187: the Yes overclaimed 'every'; chosen by Claude [CL].]"
a.update(answer="No", codes=["MI"], fix="OI-372"); a.pop("maturity", None); a.pop("reopen_if", None); out.append(a)
h, a = base("Q-2395"); old = "An extended stay without the planned resupply is not analysed."
assert old in h["basis"]
a["basis"] = h["basis"].replace(old, f"~~{old}~~ Late Moon flights are modelled (E-228, E-229: tolerance by reactor state) and food cover past the interval is set (E-220); an extended stay without resupply is not analysed for Mars or for non-food resources.", 1) + f" [Basis corrected and fix changed from {h['fix']} to OI-378 after ledger blind review P187 (OI-378 covers survival across food, water, oxygen and power); chosen by Claude [CL].]"
a["fix"] = "OI-378"; a["evidence"] = ["E-228", "E-229", "E-220"]; out.append(a)
open(f"{L}/batches/b_E311_RV4.jsonl", "w").write("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in out))
print(len(out), "re-answers")
