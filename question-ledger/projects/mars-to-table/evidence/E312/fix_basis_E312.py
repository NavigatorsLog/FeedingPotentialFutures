"""E-312 by-product: four ledger answers whose basis the E-312 blind reviewers found unsupported (checked against the repository by Claude [CL]). Answers and fixes kept; basis corrected with strike-through."""
import json
L = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table"
MR = "question-ledger/projects/mars-to-table/evidence/mass_register/mass_register_v1_7.csv"
out = []
def fix(q, old, new, why, ev=None):
    h = json.load(open(f"{L}/answers/{q}.json"))["history"][-1]; assert old in h["basis"], q
    a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    for k in ("codes", "maturity", "stage", "reopen_if", "fix"):
        if h.get(k) is not None: a[k] = h[k]
    a["basis"] = h["basis"].replace(old, f"~~{old}~~ {new}", 1) + f" [Basis corrected after the E-312 blind review: {why}; checked by Claude [CL].]"
    if ev: a["evidence"] = sorted(set(a["evidence"]) | set(ev))
    out.append(a)
fix("Q-0198", "(for example TP-02, TP-04, TP-06)", "(for example TP-02, TP-04, TP-05, TP-08 and TP-10)", "TP-06 states no retest", ["question-ledger/projects/mars-to-table/evidence/Earth_twin_test_procedures_v7.md"])
fix("Q-1584", "(ChatGPT and Gemini in R-03 and R-05; blind AI packets)", "(ChatGPT and Grok in R-03, ChatGPT and Gemini in R-05; blind AI packets)", "R-03 names ChatGPT and Grok, not Gemini", ["site/reports/R-03.html"])
fix("Q-1963", "Packaging, deployment equipment, spares and assembly hardware are not in the transport plan.", "Spares are a mass line (M-19, mass register v1.7; not yet in the current total, E-156), but packaging, deployment equipment, spares and assembly hardware are not placed in the transport plan.", "the mass register carries spares as M-19", [MR])
fix("CQ-25", "Mass lines lack boundary, source, maturity, uncertainty and owner.", "Mass register v1.7 gives every line a boundary, source, maturity, uncertainty basis and owner, but four lines (M-02, M-04, M-06, M-07) give no uncertainty value (not quantified).", "register v1.7 has all five fields on every line; the No now rests on the four unquantified lines", [MR])
open(f"{L}/batches/b_E312_basis.jsonl", "w").write("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in out))
print(len(out))
