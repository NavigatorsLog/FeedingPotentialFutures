"""E-340: re-answer the two P248 reopen items (Q-1721 both reviewers disagree; Q-1645 split on the fix). Old text struck."""
import json
P = "projects/mars-to-table"; REL = "2026-12-08-RevEM-E-340"
def cur(q): return [h for h in json.load(open(f"{P}/answers/{q}.json"))["history"] if h.get("release") == REL][0]
K = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
out = []
a = {k: v for k, v in cur("Q-1721").items() if k in K and v is not None}; a["qid"] = "Q-1721"
a["basis"] = "~~" + a["basis"] + "~~ No: only the P10 change has a traced follow-on list (OI-262, still open); there is no standing step that checks each change for its effect on engineering decisions, and the impact list for a changed assumption is still open (OI-274). [Re-answered for release " + REL + " after blind review P248: both reviewers disagreed with the Yes as an overclaim from one open trace; agreed; chosen by Claude [CL].]"
a.update(answer="No", codes=["ND"], fix="OI-274", evidence=["OI-262", "OI-274"]); a.pop("reopen_if", None); a.pop("maturity", None); out.append(a)
b = {k: v for k, v in cur("Q-1645").items() if k in K and v is not None}; b["qid"] = "Q-1645"
b["basis"] += " [Fix changed from OI-274 to OI-439 after blind review P248: the remaining gap the basis names is D-205 disagreeing with itself, which OI-439 owns; chosen by Claude [CL].]"
b["fix"] = "OI-439"; out.append(b)
with open("/home/claude/m2t_research/E340/reopen_EM_P248.jsonl", "w") as f:
    for x in out: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print("wrote", len(out))
