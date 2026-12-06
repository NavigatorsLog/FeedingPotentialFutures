"""E-311: re-answers for split second looks in ledger packet P186. Choices by Claude [CL]."""
import json
L = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table"
out = []
def base(q):
    h = json.load(open(f"{L}/answers/{q}.json"))["history"][-1]; a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    for k in ("codes", "maturity", "stage", "reopen_if", "fix"):
        if h.get(k) is not None: a[k] = h[k]
    return h, a
def fixswap(q, new, why, extra=""):
    h, a = base(q); a["fix"] = new
    b = h["basis"]
    if extra: b = b.replace(extra[0], f"~~{extra[0]}~~ {extra[1]}", 1)
    a["basis"] = b + f" [Fix changed from {h['fix']} to {new} after ledger blind review P186 ({why}); chosen by Claude [CL].]"; out.append(a)
fixswap("Q-1957", "OI-361", "OI-361 demonstrates repair or replacement of each critical component; OI-295 does not name replaceability")
fixswap("Q-2201", "OI-392", "OI-392 tracks deferred tasks as resource debt; OI-295 does not name deferral")
fixswap("Q-1100", "OI-303", "OI-303's added scope (E-244) rechecks every hazard group's status against the current revision; OI-321 fixes drifted records only",
        extra=("the current revision (Rev EA)", "the current revision (Rev EG at release 2026-12-06)"))
open(f"{L}/batches/b_E311_RV3.jsonl", "w").write("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in out))
print(len(out), "re-answers"); print(out[-1]["basis"][:330])
