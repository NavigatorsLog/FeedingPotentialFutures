"""E-345 triage of the reopen queue (prereg_E345.md)."""
import json, sys
QL = "/home/claude/feedingpotentialfutures/question-ledger"; P = f"{QL}/projects/mars-to-table"
REL = json.load(open("/home/claude/feedingpotentialfutures/site/release.json"))["release"]
def norm(x): return x if x not in (None, "None", "none", "") else None
def current(q):
    h = [x for x in json.load(open(f"{P}/answers/{q}.json"))["history"] if x.get("release") == REL]
    return h[0] if h else None
def item(pk, q):
    try: its = json.load(open(f"{P}/reviews/packets/{pk}.json"))["items"]
    except FileNotFoundError: return None
    m = [i for i in its if i["qid"] == q]; return m[0] if m else None
def classify(e):
    it = item(e["packet"], e["qid"]); c = current(e["qid"])
    if it is None or c is None: return "missing", None
    same = it["answer"] == c["answer"] and it["basis"] == c["basis"] and norm(str(it.get("fix"))) == norm(c.get("fix"))
    return ("open" if same else "superseded"), c
if __name__ == "__main__":
    L = json.load(open(f"{P}/reviews/reopen.json")); res = {"superseded": [], "open": [], "missing": []}
    for i, e in enumerate(L):
        if e.get("closed"): continue
        k, c = classify(e); res[k].append({"idx": i, "qid": e["qid"], "packet": e["packet"], "kind": e["kind"], "outcome": e["outcome"], "current_review": (c or {}).get("review", {}).get("packet") if c else None})
    ctl = {q: k for k in res for x in res[k] for q in [x["qid"] + "@" + x["packet"]]}
    res["C1"] = {k: ctl.get(k) for k in ("Q-1721@P248", "Q-1061@P252", "Q-0359@P257")}
    res["C2_decoy_Q-0006@P256"] = ctl.get("Q-0006@P256")
    res["counts"] = {k: len(res[k]) for k in ("superseded", "open", "missing")}
    json.dump(res, open("triage_E345.json", "w"), indent=1); print(json.dumps({"counts": res["counts"], "C1": res["C1"], "C2": res["C2_decoy_Q-0006@P256"]}))
